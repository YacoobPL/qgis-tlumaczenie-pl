# Indeks użyć: dla każdego hasła glosariusza lista tekstów QGIS, w których występuje termin angielski –
# dokładny tekst, obecne tłumaczenie, miejsce w interfejsie (jeśli da się je ustalić) i plik źródłowy.
# Użycie: python -I narzedzia/uzycia.py <plik.ts> [katalog_ze_zrodlami_QGIS]
# Katalog ze źródłami QGIS (wystarczą pliki .ui, np. rzadki klon z src/ui) pozwala wyprowadzić ścieżki
# „menu → okno → karta → grupa”. Bez niego zostaje tylko nazwa klasy i plik.
import sys, re, json, os, collections, glob
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TS = sys.argv[1]
SRC = sys.argv[2] if len(sys.argv) > 2 else None
OUT = os.path.join(ROOT, 'uzycie')
LIMIT = 150                      # najwyżej tyle wierszy w tabeli jednego hasła (pełna liczba jest w nagłówku)
OUT_WWW = os.path.join(ROOT, 'docs', 'dane', 'uzycie')     # te same dane dla strony glosariusza (JSON na hasło)
LIMIT_WWW = 500
GH = 'https://github.com/qgis/QGIS/blob/master/'


def parsuj(path):
    """Parsuje XML, odrzucając pliki z deklaracjami encji (ochrona przed XXE i „billion laughs”)."""
    dane = open(path, 'rb').read()
    if b'<!ENTITY' in dane:
        raise ValueError('plik zawiera deklaracje encji, pomijam: ' + path)
    return ET.fromstring(dane)


def czysc(s):
    """Tekst etykiety bez skrótu klawiszowego (&) i wielokropka."""
    return re.sub(r'\s+', ' ', re.sub(r'&(?!&)', '', s or '')).strip().rstrip('…').rstrip('.').strip() if s else ''


# ---------- 1. teksty z pliku .ts ----------
teksty, tlum = [], {}
for ctx in parsuj(TS).iter('context'):
    name = ctx.findtext('name') or ''
    for m in ctx.iter('message'):
        src = m.findtext('source') or ''
        tr = m.find('translation')
        forms = [n.text or '' for n in tr.findall('numerusform')] if tr is not None else []
        pl = (forms[0] if forms else (tr.text or '' if tr is not None else ''))
        loc = m.find('location')
        plik = (loc.get('filename', '') if loc is not None else '').replace('../', '', 1)
        teksty.append({'ctx': name, 'en': src, 'pl': pl, 'plik': plik, 'wiersz': loc.get('line') if loc is not None else None,
                       'extra': m.findtext('extracomment') or ''})
        tlum.setdefault((name, src), pl)


def T(ctx, en):
    """Polski odpowiednik etykiety z tego samego okna (albo oryginał, gdy brak tłumaczenia)."""
    return czysc(tlum.get((ctx, en)) or en)


# ---------- 2. ścieżki w interfejsie z plików .ui ----------
sciezki = {}                     # (klasa okna, tekst EN) -> opis miejsca
okna = {}                        # klasa okna -> tytuł PL
NIJAKIE = {'form', 'dialog', 'widget', 'mainwindow', 'main window', 'dockwidget', ''}
NAZWANE = {'QgsLayoutDesignerBase': 'okno układu wydruku', 'QgsModelDesignerDialogBase': 'okno projektanta modeli Processing'}


def napis(el, nazwa, znacznik='property'):
    for p in el.findall(znacznik):
        if p.get('name') == nazwa:
            return p.findtext('string') or ''
    return ''


def wczytaj_ui(path):
    try:
        root = parsuj(path)
    except (ET.ParseError, ValueError):
        return
    klasa = root.findtext('class') or ''
    top = root.find('widget')
    if top is None or not klasa:
        return
    tytul_en = napis(top, 'windowTitle')
    glowne = klasa == 'MainWindow' and os.path.basename(path) == 'qgisapp.ui'
    if glowne:
        okno = 'Okno główne QGIS'
    elif klasa in NAZWANE:
        okno = NAZWANE[klasa]
    elif czysc(tytul_en).lower() in NIJAKIE:
        okno = f'panel `{klasa}`'
    else:
        okno = f'okno „{T(klasa, tytul_en)}”'
    okna[klasa] = okno
    akcje_w = collections.defaultdict(list)       # nazwa akcji/menu -> ścieżki menu lub pasków

    # rekurencja po bezpośrednich potomkach, z pominięciem warstw układu
    def dzieci(el):
        for ch in el:
            if ch.tag == 'widget':
                yield ch
            elif ch.tag in ('layout', 'item'):
                yield from dzieci(ch)

    def idz2(w, sciezka):
        cls = w.get('class', '')
        tu = list(sciezka)
        etykieta = None
        if cls == 'QMenu' and napis(w, 'title'):
            t = T(klasa, napis(w, 'title'))
            etykieta = f'menu „{t}”' if not any(x.startswith('menu') for x in tu) else f'„{t}”'
        elif cls == 'QToolBar' and napis(w, 'windowTitle'):
            etykieta = f'pasek narzędzi „{T(klasa, napis(w, "windowTitle"))}”'
        elif 'GroupBox' in cls and napis(w, 'title'):
            etykieta = f'grupa „{T(klasa, napis(w, "title"))}”'
        elif 'DockWidget' in cls and w is not top and napis(w, 'windowTitle'):
            etykieta = f'panel „{T(klasa, napis(w, "windowTitle"))}”'
        karta = napis(w, 'title', 'attribute') or napis(w, 'label', 'attribute')
        if karta:
            tu.append(f'karta „{T(klasa, karta)}”')
        if etykieta:
            tu.append(etykieta)
        if cls in ('QMenu', 'QToolBar'):
            for a in w.findall('addaction'):
                akcje_w[a.get('name')].append(list(tu))
        rodzic = ' → '.join([okno] + tu[:-1]) if (etykieta or karta) else None
        tutaj = ' → '.join([okno] + tu)
        for p in list(w.findall('property')) + list(w.findall('attribute')):
            s = p.findtext('string')
            if s:
                wlasna = p.get('name') in ('title', 'windowTitle', 'label')
                sciezki.setdefault((klasa, s), rodzic if (wlasna and rodzic) else tutaj)
        for it in w.findall('item') + w.findall('column') + w.findall('row'):        # pozycje list rozwijanych, nagłówki tabel
            for s in it.iter('string'):
                if s.text:
                    sciezki.setdefault((klasa, s.text), tutaj)
        for ch in dzieci(w):
            idz2(ch, tu)

    idz2(top, [])
    for a in root.iter('action'):
        nazwa = a.get('name')
        gdzie = akcje_w.get(nazwa) or []
        menu = [g for g in gdzie if g and g[0].startswith('menu')]
        paski = [g for g in gdzie if g and g[0].startswith('pasek')]
        wyb = (menu or paski or [[]])[0]
        opis = ' → '.join([okno] + wyb)
        if menu and paski:
            opis += f' (także {paski[0][0]})'
        for p in a.findall('property'):
            s = p.findtext('string')
            if s:
                sciezki[(klasa, s)] = opis


if SRC:
    for f in glob.glob(os.path.join(SRC, '**', '*.ui'), recursive=True):
        wczytaj_ui(f)


def miejsce(t):
    s = sciezki.get((t['ctx'], t['en']))
    if s:
        return s, 'ścieżka'
    c, plik, ex = t['ctx'], t['plik'], t['extra']
    if c in ('GrassAlgorithm', 'grasslabels') or 'grass' in plik.lower():
        return 'Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu)', 'kategoria'
    if ex == 'algnames' or re.search(r'(Algorithm|AlgorithmProvider)$', c) or '/processing/' in plik:
        return 'Panel algorytmów Processing (nazwa, parametr lub opis algorytmu)', 'kategoria'
    if c in ('QgsExpression', 'function_help', 'variable_help') or 'expression' in c.lower():
        return 'Kreator wyrażeń (lista funkcji i ich pomoc)', 'kategoria'
    for kand in (c, c + 'Base', c + 'WidgetBase', c + 'DialogBase', c.replace('Dialog', 'DialogBase'), c.replace('Widget', 'WidgetBase')):
        if kand in okna and not okna[kand].startswith('panel `'):
            return f'{okna[kand]} (tekst ustawiany w kodzie)', 'okno'
    return (f'kod: klasa `{c}`' if c and c != 'QObject' else 'kod programu (bez przypisanej klasy)'), 'klasa'


# ---------- 3. wzorce terminów ----------
hasla = json.load(open(os.path.join(ROOT, 'dane', 'glosariusz.json'), encoding='utf-8'))['hasla']
pw = os.path.join(ROOT, 'dane', 'wzorce_uzyc.json')          # ręczne poprawki wzorców: {"termin EN": "wyrażenie regularne"}
WLASNE = json.load(open(pw, encoding='utf-8')) if os.path.exists(pw) else {}


def wzorzec(en):
    if en in WLASNE:
        return WLASNE[en], True
    alt = []
    for nawias in re.findall(r'\(([^()]*)\)', en):
        if re.fullmatch(r'[A-Z0-9]{2,8}', nawias.strip()):
            alt.append(nawias.strip())                              # skrót w nawiasie, np. (TRI)
    glowa = re.sub(r'\([^()]*\)', ' ', en)
    if re.fullmatch(r'\s*[A-Z0-9]{2,8}\s*', glowa):                 # hasło-skrót z rozwinięciem w nawiasie, np. IDW (…)
        alt += [x.strip() for x in re.findall(r'\(([^()]*)\)', en) if re.fullmatch(r'[A-Za-z][A-Za-z \-]{5,}', x.strip())]
    for cz in re.split(r'\s*/\s*|\s*;\s*|\s*:\s*|\s+vs\.?\s+', glowa):
        cz = cz.strip(' .…')
        if len(cz) >= 2 and re.search(r'[A-Za-z]', cz):
            alt.append(cz)
    czesci = []
    for a in dict.fromkeys(alt):
        slowa = [re.escape(w) for w in re.split(r'[\s\-]+', a) if w]
        if not slowa:
            continue
        skrot = re.fullmatch(r'[A-Z0-9]{2,8}', a) is not None
        rdzen = r'[\s\-]*'.join(slowa)
        czesci.append(rf'(?-i:\b{rdzen}\b)' if skrot else rf'\b{rdzen}(?:s|es|ed|d|ing)?\b')
    return '|'.join(czesci), False


def md(s, n=260):
    surowy = re.sub(r'\s+', ' ', s or '').strip()
    s = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', surowy)).strip() or surowy.replace('<', '&lt;').replace('>', '&gt;')
    if len(s) > n:
        s = s[:n].rstrip() + '…'
    return s.replace('|', '\\|').replace('`', "'") or '—'


def czysty(s, n=320):
    """Tekst do wyświetlenia na stronie: bez znaczników HTML i nadmiarowych odstępów, przycięty."""
    surowy = re.sub(r'\s+', ' ', s or '').strip()
    s = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', surowy)).strip() or surowy
    return s[:n].rstrip() + '…' if len(s) > n else s


def slug(en, zajete):
    s = re.sub(r'[^a-z0-9]+', '-', en.lower()).strip('-')[:60].strip('-') or 'haslo'
    b, i = s, 2
    while s in zajete:
        s, i = f'{b}-{i}', i + 1
    zajete.add(s)
    return s


os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT_WWW, exist_ok=True)
for f in glob.glob(os.path.join(OUT, '*.md')) + glob.glob(os.path.join(OUT_WWW, '*.json')):
    os.remove(f)
zajete, indeks, stat = set(), [], collections.Counter()
for h in hasla:
    rx, reczny = wzorzec(h['en'])
    sl = slug(h['en'], zajete)
    rxc = re.compile(rx, re.I) if rx else None      # kompilacja raz na hasło (pamięć podręczna modułu re jest za mała na 635 wzorców)
    traf = [t for t in teksty if rxc.search(t['en'])] if rxc else []
    grupy = collections.OrderedDict()
    for t in traf:
        m, rodzaj = miejsce(t)
        stat[rodzaj] += 1
        k = (t['en'], t['pl'], m)
        g = grupy.setdefault(k, {'n': 0, 'plik': t['plik'], 'wiersz': t['wiersz'], 'rodzaj': rodzaj})
        g['n'] += 1
    wiersze = sorted(grupy.items(), key=lambda kv: (len(kv[0][0]), kv[0][0].lower()))
    L = [f"# {h['en']} → {h['propozycja_pl']}", '',
         f"Status: **{h['status']}**, pewność: {h['pewnosc']}. " + (f"Rozbieżność z obecnym tłumaczeniem: tak (szac. {h['teksty_do_poprawy']} tekstów do poprawy)." if h['rozbieznosc'] else 'Bez rozbieżności z obecnym tłumaczeniem.'),
         '', f"Tekstów QGIS zawierających termin: **{len(traf)}** (eksport Transifex `{os.path.basename(TS)}`). "
         f"Szukano wzorcem{' (ustawionym ręcznie)' if reczny else ''}: `{rx}`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.", '']
    if wiersze:
        if len(wiersze) > LIMIT:
            L += [f'Tabela pokazuje {LIMIT} najkrótszych z {len(wiersze)} różnych tekstów.', '']
        L += ['Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).', '',
              '| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |', '|---|---|---|---|']
        for (en, pl, m), g in wiersze[:LIMIT]:
            kod = '—'
            if g['plik']:
                kod = f"[{os.path.basename(g['plik'])}]({GH}{g['plik']}" + (f"#L{g['wiersz']}" if g['wiersz'] else '') + ')'
            L.append(f"| {md(en)}{f' (×{g[chr(110)]})' if g['n'] > 1 else ''} | {md(pl)} | {m} | {kod} |")
    else:
        L.append('Nie znaleziono tekstów z tym terminem (termin opisowy albo wzorzec wymaga ręcznej poprawki w `dane/wzorce_uzyc.json`).')
    open(os.path.join(OUT, sl + '.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
    www = {'tekstow': len(traf), 'roznych': len(wiersze), 'wzorzec': rx, 'reczny': reczny,
           'wiersze': [{'en': czysty(en), 'pl': czysty(pl), 'm': m.replace('`', ''), 'r': g['rodzaj'], 'plik': g['plik'], 'w': g['wiersz'], 'n': g['n']}
                       for (en, pl, m), g in wiersze[:LIMIT_WWW] if czysty(en)]}
    open(os.path.join(OUT_WWW, sl + '.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(www, ensure_ascii=False, separators=(',', ':')))
    indeks.append((h['en'], h['propozycja_pl'], h['kategoria'], len(traf), sl))

L = ['# Gdzie terminy glosariusza występują w QGIS', '',
     f'Indeks generowany skryptem `narzedzia/uzycia.py` z eksportu Transifex `{os.path.basename(TS)}`' + (' i plików okien (.ui) z repozytorium QGIS' if SRC else '') + '. Nie edytować ręcznie.', '',
     'Każda strona hasła zawiera dokładne teksty z interfejsu, ich obecne tłumaczenie, miejsce w QGIS i link do pliku źródłowego. '
     'Miejsce jest podane jako ścieżka (menu → okno → karta → grupa) tam, gdzie tekst pochodzi z pliku okna; dla tekstów ustawianych w kodzie '
     'znana jest tylko kategoria (np. algorytm Processing) albo nazwa klasy.', '',
     '| Termin EN | Propozycja PL | Kategoria | Tekstów | Strona |', '|---|---|---|---|---|']
for en, pl, kat, n, sl in sorted(indeks, key=lambda x: x[0].lower()):
    L.append(f'| {md(en)} | {md(pl, 80)} | {kat} | {n} | [użycia]({sl}.md) |')
open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
json.dump({en: {'strona': f'uzycie/{sl}.md', 'slug': sl, 'tekstow': n} for en, pl, kat, n, sl in indeks},
          open(os.path.join(ROOT, 'dane', 'uzycia_indeks.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
lic = [x[3] for x in indeks]
print('okien z plików .ui:', len(okna), '| tekstów z ustaloną ścieżką:', len(sciezki))
print('haseł:', len(indeks), '| bez trafień:', sum(1 for n in lic if n == 0), '| mediana:', sorted(lic)[len(lic) // 2], '| >1000:', sum(1 for n in lic if n > 1000))
print('rodzaj informacji o miejscu (wszystkie trafienia):', dict(stat))
print('bez trafień:', [x[0] for x in indeks if x[3] == 0][:40])
