// Glosariusz QGIS – logika strony. Dane: dane/glosariusz.json, dane/decyzje.json, dane/uzycie/<hasło>.json
// (generowane skryptami z katalogu narzedzia/ w repozytorium). Cała treść trafia do dokumentu jako tekst,
// nigdy jako HTML, bo teksty z QGIS i z Transifex zawierają własne znaczniki.
(function () {
  'use strict';

  var REPO = 'https://github.com/YacoobPL/qgis-tlumaczenie-pl';
  var KOD_QGIS = 'https://github.com/qgis/QGIS/blob/master/';
  var widok = document.getElementById('widok');
  var dane = null, decyzje = null, wgSluga = {}, przewiniecieListy = 0, pomijajHash = false;
  var filtry = { q: '', kat: '', st: '', pew: '', roz: false };

  // ---------- pomocnicze ----------
  function el(znacznik, atrybuty) {
    var w = document.createElement(znacznik);
    for (var k in (atrybuty || {})) {
      var v = atrybuty[k];
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') w.className = v;
      else if (k === 'text') w.textContent = v;
      else if (k.slice(0, 2) === 'on') w.addEventListener(k.slice(2), v);
      else w.setAttribute(k, v === true ? '' : v);
    }
    for (var i = 2; i < arguments.length; i++) {
      var d = arguments[i];
      if (d === null || d === undefined || d === false) continue;
      w.appendChild(typeof d === 'string' ? document.createTextNode(d) : d);
    }
    return w;
  }

  function norm(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
  }

  function odmiana(n, jeden, kilka, wiele) {
    var d = n % 10, s = n % 100;
    return n + ' ' + (n === 1 ? jeden : (d >= 2 && d <= 4 && (s < 12 || s > 14) ? kilka : wiele));
  }

  // Tekst z adresami zamienionymi na odsyłacze (tylko http i https).
  function zLinkami(tekst) {
    var f = document.createDocumentFragment();
    (tekst || '').split(/(https?:\/\/[^\s<>"„”]+)/).forEach(function (cz, i) {
      if (i % 2 === 0) { if (cz) f.appendChild(document.createTextNode(cz)); return; }
      var ogon = '';
      while (/[.,;:]$/.test(cz) || (/\)$/.test(cz) && cz.indexOf('(') === -1)) { ogon = cz.slice(-1) + ogon; cz = cz.slice(0, -1); }
      var krotki = cz.replace(/^https?:\/\/(www\.)?/, '');
      f.appendChild(el('a', { href: cz, rel: 'noopener', text: krotki.length > 70 ? krotki.slice(0, 67) + '…' : krotki }));
      if (ogon) f.appendChild(document.createTextNode(ogon));
    });
    return f;
  }

  function akapity(tekst) {
    var f = document.createDocumentFragment();
    (tekst || '').split(/\n+/).forEach(function (a) { if (a.trim()) f.appendChild(el('p', null, zLinkami(a.trim()))); });
    return f;
  }

  var STATUSY = ['przyjęte przez grupę', 'do potwierdzenia', 'do dyskusji'];
  var KLASA_STATUSU = { 'przyjęte przez grupę': 'przyjete', 'do potwierdzenia': 'dopotwierdzenia', 'do dyskusji': 'dodyskusji' };
  var PODSTAWA = {
    cytat: ['Co najmniej jeden cytat sprawdzono w dokumencie źródłowym.', false],
    niesprawdzone: ['Cytaty z tych źródeł nie przeszły jeszcze ponownej kontroli w dokumentach.', false],
    niezweryfikowane: ['Źródła nie udało się otworzyć i sprawdzić. Propozycja wymaga potwierdzenia w innym źródle.', true],
    transifex: ['Jedyną podstawą jest obecna praktyka w Transifex. To opis stanu, a nie źródło.', true],
    brak: ['Hasło nie ma źródła.', true]
  };
  function znakStatusu(st) { return el('span', { class: 'znak znak-' + (KLASA_STATUSU[st] || 'dodyskusji'), 'aria-hidden': 'true' }); }

  function pokaz(wezel, tytul) {
    widok.replaceChildren(wezel);
    document.title = (tytul ? tytul + ' – ' : '') + 'Glosariusz QGIS';
  }

  function zaznaczNawigacje(ktora) {
    document.querySelectorAll('[data-nav]').forEach(function (a) {
      if (a.getAttribute('data-nav') === ktora) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
  }

  function kopiuj(tekst, przycisk, poKopii) {
    var przed = przycisk.textContent;
    function gotowe() { przycisk.textContent = poKopii; setTimeout(function () { przycisk.textContent = przed; }, 1600); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(tekst).then(gotowe, function () {});
  }

  // ---------- adres ----------
  function hashListy() {
    var p = new URLSearchParams();
    if (filtry.q) p.set('q', filtry.q);
    if (filtry.kat) p.set('kat', filtry.kat);
    if (filtry.st) p.set('status', filtry.st);
    if (filtry.pew) p.set('pewnosc', filtry.pew);
    if (filtry.roz) p.set('do-zmiany', '1');
    var s = p.toString();
    return '#/' + (s ? '?' + s : '');
  }

  function zapiszHash() {
    var h = hashListy();
    if (location.hash !== h && !(h === '#/' && location.hash === '')) { pomijajHash = true; history.replaceState(null, '', h); pomijajHash = false; }
  }

  function trasa() {
    var h = location.hash.replace(/^#\/?/, '');
    var m = /^haslo\/([a-z0-9-]+)$/.exec(h);
    if (m) return pokazHaslo(m[1]);
    if (h === 'decyzje' || /^decyzje\//.test(h)) return pokazDecyzje(h.split('/')[1]);
    if (h === 'o-projekcie') return pokazOProjekcie();
    var p = new URLSearchParams(h.replace(/^\?/, ''));
    filtry = { q: p.get('q') || '', kat: p.get('kat') || '', st: p.get('status') || '', pew: p.get('pewnosc') || '', roz: p.get('do-zmiany') === '1' };
    pokazListe();
  }

  // ---------- lista haseł ----------
  function pasuje(h) {
    if (filtry.kat && h.kat !== filtry.kat) return false;
    if (filtry.st && h.st !== filtry.st) return false;
    if (filtry.pew && h.pew !== filtry.pew) return false;
    if (filtry.roz && !h.roz) return false;
    return true;
  }

  // Ranga dopasowania: 0 = termin angielski zgodny w całości … 5 = trafienie w treści hasła; -1 = brak.
  function ranga(h, q) {
    if (!q) return 0;
    if (h._en === q) return 0;
    if (h._en.indexOf(q) === 0) return 1;
    if (h._pl === q || h._pl.indexOf(q) === 0) return 2;
    if ((' ' + h._en).indexOf(' ' + q) !== -1 || (' ' + h._pl).indexOf(' ' + q) !== -1) return 3;
    if (h._en.indexOf(q) !== -1 || h._pl.indexOf(q) !== -1) return 4;
    if (h._reszta.indexOf(q) !== -1) return 5;
    return -1;
  }

  function wierszHasla(h) {
    var bok = el('span', { class: 'haslo-bok' });
    if (h.roz) bok.appendChild(el('span', { class: 'plakietka plakietka-rozbieznosc', text: h.doPoprawy ? 'do zmiany: ok. ' + h.doPoprawy : 'do zmiany w QGIS' }));
    bok.appendChild(el('span', { text: h.n ? odmiana(h.n, 'tekst', 'teksty', 'tekstów') + ' w QGIS' : 'brak tekstów w QGIS' }));
    return el('li', null, el('a', { class: 'haslo-wiersz', href: '#/haslo/' + h.s },
      znakStatusu(h.st),
      el('span', null, el('span', { class: 'haslo-en', text: h.en }), el('span', { class: 'haslo-pl', text: h.pl }), el('span', { class: 'przeskocz', text: ' (' + h.st + ')' })),
      bok));
  }

  function pokazListe() {
    zaznaczNawigacje('hasla');
    var lista = el('ol', { class: 'hasla' });
    var stan = el('p', { class: 'stan', role: 'status', 'aria-live': 'polite' });
    var pole = el('input', { type: 'search', id: 'szukaj', autocomplete: 'off', spellcheck: 'false', placeholder: 'np. buffer, warstwa, CRS', value: filtry.q,
      oninput: function () { filtry.q = pole.value; odswiez(); } });
    var wyczysc = el('button', { type: 'button', class: 'wyczysc', text: 'Wyczyść filtry', onclick: function () { filtry = { q: '', kat: '', st: '', pew: '', roz: false }; pole.value = ''; zbudujObjasnienia(); odswiez(); } });
    var objasnienia = el('aside', { class: 'objasnienia', 'aria-label': 'Objaśnienia znaków i filtry' });

    function przelacznik(nazwa, liczba, aktywny, znak, klik) {
      return el('li', null, el('button', { type: 'button', class: 'filtr', 'aria-pressed': aktywny ? 'true' : 'false', onclick: klik }, znak,
        el('span', { class: 'filtr-nazwa', text: nazwa }), el('span', { class: 'filtr-liczba', text: String(liczba) })));
    }
    function ile(warunek) { return dane.hasla.filter(warunek).length; }
    function ustaw(pole2, wartosc) { return function () { filtry[pole2] = filtry[pole2] === wartosc ? (pole2 === 'roz' ? false : '') : wartosc; zbudujObjasnienia(); odswiez(); }; }

    function zbudujObjasnienia() {
      var status = el('ul');
      STATUSY.forEach(function (s) {
        status.appendChild(przelacznik(s, ile(function (h) { return h.st === s; }), filtry.st === s, znakStatusu(s), ustaw('st', s)));
      });
      status.appendChild(
        przelacznik('do zmiany w QGIS', ile(function (h) { return h.roz; }), filtry.roz, el('span', { class: 'znak znak-rozbieznosc', 'aria-hidden': 'true' }), ustaw('roz', true)));
      var pewnosc = el('ul', null, ['wysoka', 'średnia', 'niska'].map(function (p) {
        return przelacznik(p, ile(function (h) { return h.pew === p; }), filtry.pew === p, el('span', { class: 'znak znak-pewnosc ' + norm(p), 'aria-hidden': 'true' }), ustaw('pew', p));
      }).reduce(function (f, li) { f.appendChild(li); return f; }, document.createDocumentFragment()));
      var kategorie = el('ul', null, dane.kategorie.map(function (k) {
        return przelacznik(k[0], k[1], filtry.kat === k[0], null, ustaw('kat', k[0]));
      }).reduce(function (f, li) { f.appendChild(li); return f; }, document.createDocumentFragment()));
      objasnienia.replaceChildren(
        el('h2', { text: 'Objaśnienia' }),
        el('p', { class: 'objasnienia-pomoc', text: 'Kliknij znak, żeby zawęzić listę.' }),
        el('h3', { text: 'Stan hasła' }), status,
        el('h3', { text: 'Pewność propozycji' }), pewnosc,
        el('h3', { text: 'Dziedzina' }), kategorie,
        wyczysc);
    }

    function odswiez() {
      var q = norm(filtry.q.trim());
      var wynik = [];
      dane.hasla.forEach(function (h) { if (!pasuje(h)) return; var r = ranga(h, q); if (r >= 0) wynik.push([r, h]); });
      wynik.sort(function (a, b) { return a[0] - b[0] || a[1]._en.localeCompare(b[1]._en); });
      var f = document.createDocumentFragment();
      wynik.forEach(function (w) { f.appendChild(wierszHasla(w[1])); });
      lista.replaceChildren(f);
      var filtrowane = q || filtry.kat || filtry.st || filtry.pew || filtry.roz;
      wyczysc.hidden = !filtrowane;
      if (!wynik.length) {
        stan.textContent = 'Żadne hasło nie pasuje.';
        lista.replaceChildren(el('li', { class: 'pusto' },
          el('p', { text: 'W glosariuszu nie ma hasła pasującego do „' + filtry.q.trim() + '”' + (filtry.kat || filtry.st || filtry.pew || filtry.roz ? ' przy włączonych filtrach.' : '.') }),
          el('p', null, 'Jeśli terminu brakuje, ', el('a', { href: REPO + '/issues/new?title=' + encodeURIComponent('Brakujące hasło: ' + filtry.q.trim()), rel: 'noopener', text: 'zgłoś brakujące hasło' }), '.')));
      } else {
        stan.textContent = filtrowane ? odmiana(wynik.length, 'hasło', 'hasła', 'haseł') + ' z ' + dane.hasla.length : odmiana(dane.hasla.length, 'hasło', 'hasła', 'haseł') + ', ułożone alfabetycznie według terminu angielskiego';
      }
      zapiszHash();
    }

    zbudujObjasnienia();
    pokaz(el('div', { class: 'lista-uklad' }, objasnienia,
      el('section', { 'aria-label': 'Hasła' },
        el('div', { class: 'szukaj' }, el('label', { for: 'szukaj', text: 'Jak to się nazywa po polsku?' }), pole),
        stan, lista)), '');
    odswiez();
    window.scrollTo(0, przewiniecieListy);
  }

  // ---------- hasło ----------
  function sekcja(tytul, tresc, klasa) {
    if (!tresc || (typeof tresc === 'string' && !tresc.trim())) return null;
    return el('section', { class: 'sekcja' + (klasa ? ' ' + klasa : '') }, el('h2', { text: tytul }), typeof tresc === 'string' ? akapity(tresc) : tresc);
  }

  function pokazHaslo(slug) {
    zaznaczNawigacje('hasla');
    var h = wgSluga[slug];
    if (!h) {
      return pokaz(el('div', { class: 'pusto' }, el('p', { text: 'Nie ma hasła o takim adresie. Mogło zmienić nazwę.' }), el('p', null, el('a', { href: '#/', text: 'Przejdź do listy haseł' }))), 'Nie znaleziono');
    }
    var adres = location.origin + location.pathname + '#/haslo/' + h.s;
    var znaki = el('div', { class: 'haslo-znaki' },
      el('span', { class: 'plakietka plakietka-' + (KLASA_STATUSU[h.st] || 'dodyskusji') }, znakStatusu(h.st), h.st),
      el('span', { class: 'plakietka plakietka-zwykla' }, el('span', { class: 'znak znak-pewnosc ' + norm(h.pew), 'aria-hidden': 'true' }), 'pewność ' + h.pew),
      h.roz ? el('span', { class: 'plakietka plakietka-rozbieznosc' }, el('span', { class: 'znak znak-rozbieznosc', 'aria-hidden': 'true' }), h.doPoprawy ? 'do zmiany w QGIS: ok. ' + odmiana(h.doPoprawy, 'tekst', 'teksty', 'tekstów') : 'do zmiany w QGIS') : null);

    var zrodla = null;
    if (h.zrodla && h.zrodla.length) {
      var lista = el('ul', { class: 'zrodla' });
      h.zrodla.forEach(function (z) { lista.appendChild(el('li', null, zLinkami(z))); });
      var p = PODSTAWA[h.podstawa];
      zrodla = el('div', null, p ? el('p', { class: 'podstawa' + (p[1] ? ' podstawa-slaba' : ''), text: p[0] }) : null, lista);
    }
    var dzis = el('div', null, akapity(h.dzis));
    if (h.zmiana) dzis.appendChild(el('p', { class: 'dopisek' }, 'Zmiana od listopada 2026: ' + h.zmiana));

    var kopiujLink = el('button', { type: 'button', class: 'przycisk przycisk-drugi', text: 'Kopiuj link do hasła', onclick: function () { kopiuj(adres, kopiujLink, 'Skopiowano link'); } });
    var bok = el('aside', { class: 'bok', 'aria-label': 'Decyzja grupy i zgłaszanie uwag' },
      el('h2', { text: 'Decyzja grupy' }),
      h.decyzja ? akapity(h.decyzja) : el('p', { text: 'Grupa nie podjęła jeszcze decyzji. Status „' + h.st + '” to ocena autora opracowania.' }),
      h.uwagiGrupy ? akapity(h.uwagiGrupy) : null,
      el('hr'),
      el('h2', { text: 'Masz uwagę albo źródło?' }),
      el('p', { text: 'Zgłoszenie otwiera się w serwisie GitHub z wpisaną nazwą hasła.' }),
      el('a', { class: 'przycisk', rel: 'noopener', href: REPO + '/issues/new?title=' + encodeURIComponent('Hasło: ' + h.en) + '&body=' + encodeURIComponent('Hasło: ' + adres + '\n\nUwaga:\n\n\nŹródło (jeśli jest):\n'), text: 'Zgłoś uwagę do hasła' }),
      el('div', null, kopiujLink));

    var uzycia = el('section', { class: 'uzycia', 'aria-label': 'Użycia w QGIS' }, el('h2', { text: 'Gdzie to jest w QGIS' }), el('p', { class: 'ladowanie', text: 'Wczytywanie listy tekstów…' }));

    pokaz(el('article', null,
      el('a', { class: 'powrot', href: hashListy(), text: 'Wszystkie hasła' }),
      el('header', { class: 'haslo-naglowek' },
        el('p', { class: 'haslo-kategoria', text: h.kat }),
        el('h1', { lang: 'en', text: h.en }),
        el('p', { class: 'haslo-propozycja', text: h.pl }),
        znaki),
      el('div', { class: 'haslo-uklad' },
        el('div', null,
          sekcja('Definicja', h.def),
          sekcja('Dziś w QGIS', dzis, h.roz ? 'sekcja-rozbieznosc' : ''),
          sekcja('Inne warianty', h.alt),
          sekcja('Uwagi', h.uwagi),
          sekcja('Źródła', zrodla)),
        bok),
      uzycia), h.en + ' → ' + h.pl);
    window.scrollTo(0, 0);

    fetch('dane/uzycie/' + h.s + '.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (u) { if (wgSluga[slug] === h && widok.contains(uzycia)) zbudujUzycia(uzycia, u, h); })
      .catch(function () { uzycia.replaceChildren(el('h2', { text: 'Gdzie to jest w QGIS' }), el('p', { class: 'blad', text: 'Nie udało się wczytać listy tekstów. Odśwież stronę.' })); });
  }

  function zbudujUzycia(kontener, u, h) {
    var naglowek = el('h2', { text: 'Gdzie to jest w QGIS' });
    if (!u.wiersze.length) {
      kontener.replaceChildren(naglowek, el('p', { class: 'uzycia-opis', text: 'W tekstach interfejsu nie znaleziono tego terminu. To hasło opisowe albo termin występuje pod inną nazwą.' }));
      return;
    }
    var opis = 'Termin występuje w ' + odmiana(u.tekstow, 'tekście', 'tekstach', 'tekstach') + ' interfejsu' +
      (u.roznych > u.wiersze.length ? '; poniżej ' + u.wiersze.length + ' najkrótszych z ' + u.roznych + ' różnych.' : '.') +
      ' Wyszukiwanie łapie słowo, a nie znaczenie, więc mogą tu być także inne użycia tego wyrazu. Żeby poprawić tłumaczenie, skopiuj tekst angielski i wklej go w wyszukiwarkę edytora Transifex.';
    var tbody = el('tbody');
    var licznik = el('span', { role: 'status', 'aria-live': 'polite' });
    var wiersze = u.wiersze.map(function (w) {
      var przycisk = el('button', { type: 'button', class: 'kopiuj', text: 'kopiuj', 'aria-label': 'Kopiuj tekst angielski', onclick: function () { kopiuj(w.en, przycisk, 'skopiowano'); } });
      var kod = w.plik ? el('a', { rel: 'noopener', href: KOD_QGIS + w.plik.split('/').map(encodeURIComponent).join('/') + (w.w ? '#L' + encodeURIComponent(w.w) : ''), text: w.plik.split('/').pop() }) : el('span', { class: 'slabe', text: 'brak' });
      var tr = el('tr', null,
        el('td', { 'data-etykieta': 'Tekst w QGIS', lang: 'en' }, w.en, w.n > 1 ? el('span', { class: 'ile', text: ' ×' + w.n }) : null, przycisk),
        el('td', { 'data-etykieta': 'Obecne tłumaczenie' }, w.pl || el('span', { class: 'slabe', text: 'nieprzetłumaczone' })),
        el('td', { 'data-etykieta': 'Gdzie', class: w.r === 'klasa' ? 'slabe' : '' }, w.m),
        el('td', { 'data-etykieta': 'Kod źródłowy' }, kod));
      return { tr: tr, szukaj: norm(w.en + ' ' + w.pl + ' ' + w.m) };
    });
    function filtruj(q) {
      var f = document.createDocumentFragment(), n = 0;
      wiersze.forEach(function (w) { if (!q || w.szukaj.indexOf(q) !== -1) { f.appendChild(w.tr); n++; } });
      tbody.replaceChildren(f);
      licznik.textContent = q ? odmiana(n, 'wiersz', 'wiersze', 'wierszy') + ' z ' + wiersze.length : '';
    }
    var pole = el('input', { type: 'search', id: 'filtr-uzyc', placeholder: 'np. menu, Processing, właściwości', oninput: function () { filtruj(norm(pole.value.trim())); } });
    kontener.replaceChildren(naglowek, el('p', { class: 'uzycia-opis', text: opis }),
      el('div', { class: 'uzycia-filtr' }, el('label', { for: 'filtr-uzyc', text: 'Zawęź listę:' }), pole, licznik),
      el('table', { class: 'tabela-uzyc' },
        el('thead', null, el('tr', null, el('th', { scope: 'col', text: 'Tekst w QGIS' }), el('th', { scope: 'col', text: 'Obecne tłumaczenie' }), el('th', { scope: 'col', text: 'Gdzie w QGIS' }), el('th', { scope: 'col', text: 'Kod źródłowy' }))),
        tbody));
    filtruj('');
  }

  // ---------- decyzje ----------
  function pokazDecyzje(kotwica) {
    zaznaczNawigacje('decyzje');
    function id(d) { return 'decyzja-' + d.nr; }
    var spis = el('ol', { class: 'spis-decyzji' });
    var lista = el('div');
    decyzje.decyzje.forEach(function (d) {
      spis.appendChild(el('li', null, el('span', { class: 'nr', text: d.nr + '.' }),
        el('a', { href: '#/decyzje/' + d.nr, text: d.zagadnienie, onclick: function (e) { e.preventDefault(); document.getElementById(id(d)).scrollIntoView(); history.replaceState(null, '', '#/decyzje/' + d.nr); } }),
        el('span', { class: 'ile', text: d.tekstow === null ? 'nie policzono' : odmiana(d.tekstow, 'tekst', 'teksty', 'tekstów') })));
      var dl = el('dl', null, el('dt', { text: 'Problem' }), el('dd', { text: d.problem }), el('dt', { text: 'Warianty' }), el('dd', { text: d.warianty }));
      if (d.uwagi) { dl.appendChild(el('dt', { text: 'Uwagi' })); dl.appendChild(el('dd', { text: d.uwagi })); }
      var tresc = el('div', null, el('h2', { text: d.zagadnienie }), dl);
      d.pomiary.forEach(function (p) {
        var max = p.warianty.reduce(function (m, w) { return Math.max(m, w[1]); }, 1);
        var slupki = el('ul', { class: 'slupki' });
        p.warianty.forEach(function (w) {
          var pasek = el('i'); pasek.style.width = (100 * w[1] / max).toFixed(1) + '%';
          slupki.appendChild(el('li', null, el('span', { text: w[0] }), el('span', { class: 'slupek', 'aria-hidden': 'true' }, pasek), el('span', { class: 'ile', text: String(w[1]) })));
        });
        tresc.appendChild(el('div', { class: 'pomiar' }, el('h3', null, 'Jak dziś przetłumaczono „' + p.termin + '” ', el('span', { text: '(' + odmiana(p.tekstow, 'tekst', 'teksty', 'tekstów') + ')' })), slupki));
      });
      if (!d.pomiary.length) tresc.appendChild(el('p', { class: 'decyzja-stan dopisek', text: 'Stanu w tłumaczeniu nie da się policzyć prostym wzorcem: zagadnienie dotyczy formy, a nie jednego słowa.' }));
      tresc.appendChild(el('p', { class: 'decyzja-stan' }, el('strong', { text: 'Decyzja grupy: ' }), d.decyzja || 'jeszcze nie podjęta'));
      lista.appendChild(el('section', { class: 'decyzja', id: id(d) }, el('p', { class: 'decyzja-nr', 'aria-hidden': 'true', text: d.nr + '.' }), tresc));
    });
    pokaz(el('div', null,
      el('header', { class: 'naglowek-widoku' },
        el('h1', { text: 'Decyzje, które porządkują setki tekstów naraz' }),
        el('p', { text: 'Każde z tych zagadnień dotyczy całej rodziny tekstów, więc jedna decyzja grupy zastępuje wiele pojedynczych sporów. Kolejność: od zagadnienia obejmującego najwięcej tekstów. Liczby są orientacyjne, bo skrypt liczy słowa, a nie znaczenia.' })),
      spis, lista), 'Decyzje');
    var cel = kotwica && document.getElementById('decyzja-' + kotwica);
    if (cel) cel.scrollIntoView(); else window.scrollTo(0, 0);
  }

  function pokazOProjekcie() {
    zaznaczNawigacje('o-projekcie');
    var tresc = document.getElementById('szablon-o-projekcie').content.cloneNode(true);
    var pole = tresc.querySelector('[data-pole="eksport"]');
    if (pole) pole.textContent = 'plik ' + dane.eksport + ', ' + dane.tekstowWEksporcie + ' przetłumaczonych tekstów';
    pokaz(tresc, 'O projekcie');
    window.scrollTo(0, 0);
  }

  // ---------- start ----------
  window.addEventListener('scroll', function () { if (/^#?\/?(\?.*)?$/.test(location.hash)) przewiniecieListy = window.scrollY; }, { passive: true });
  window.addEventListener('hashchange', function () { if (!pomijajHash) { trasa(); widok.focus({ preventScroll: true }); } });

  Promise.all(['dane/glosariusz.json', 'dane/decyzje.json'].map(function (u) {
    return fetch(u).then(function (r) { if (!r.ok) throw new Error(u + ': ' + r.status); return r.json(); });
  })).then(function (w) {
    dane = w[0]; decyzje = w[1];
    dane.hasla.forEach(function (h) {
      wgSluga[h.s] = h;
      h._en = norm(h.en); h._pl = norm(h.pl);
      h._reszta = norm([h.alt, h.dzis, h.def, h.kat].join(' '));
    });
    trasa();
  }).catch(function () {
    pokaz(el('p', { class: 'blad', text: 'Nie udało się wczytać danych glosariusza. Odśwież stronę; jeśli to nie pomoże, glosariusz jest też dostępny jako arkusz w repozytorium projektu.' }), 'Błąd');
  });
})();
