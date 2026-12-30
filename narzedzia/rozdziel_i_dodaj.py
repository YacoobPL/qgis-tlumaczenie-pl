# Jednorazowo (29.12.2026): rozdziela hasła zlepione z kilku terminów i dodaje nowe hasła z listy kandydatów.
# Wejście: zrodla/2026-12-29/podzial_N_wynik.json i kandydaci_N_wynik.json. Kontrola cytatów: kontrola_cytatow.json (sprawdz_cytaty.py).
# Użycie: python -I -X utf8 narzedzia/rozdziel_i_dodaj.py [--zapisz]
import json, os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'zrodla', '2026-12-29')
czytaj = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
PLIK = os.path.join(ROOT, 'dane', 'glosariusz.json')
D = json.load(open(PLIK, encoding='utf-8')); G = D['hasla']; POLA = list(G[0]); M = {x['en']: x for x in G}
PRZEKIEROWANIA = {'tab (karta w oknie / formularzu)': 'tab (karta w oknie / formularzu)', 'export / import': 'import'}

zamiana, dopiski = {}, []
for k in range(4):
    for r in czytaj(W, f'podzial_{k}_wynik.json'):
        if r['decyzja'] == 'rozdziel':
            zamiana[r['en_stare']] = r['hasla']; dopiski += [(s['en'], s['dopisek']) for s in r['scalic']]
nowe = [h for x in G for h in zamiana.get(x['en'], [x])]
M2 = {x['en']: x for x in nowe}
for en, t in dopiski:
    h = M2[PRZEKIEROWANIA.get(en, en)]
    if t not in h['uwagi']: h['uwagi'] = (h['uwagi'] + ' ' + t).strip()

# kandydaci: źródła w postaci tekstu, z wynikiem mechanicznej kontroli cytatu
try: KC = {(x['en'], x['url']): x['kontrola'] for x in czytaj(W, 'kontrola_cytatow.json')}
except FileNotFoundError: KC = {}
licz = collections.Counter(); dod = []; odrz = []
for k in range(4):
    d = czytaj(W, f'kandydaci_{k}_wynik.json'); odrz += [(x['en'], x['powod']) for x in d['odrzucone']]
    for h in d['hasla']:
        z = []; pewne = 0
        for s in h['zrodla']:
            if isinstance(s, str): z.append(s); continue
            c = KC.get((h['en'], s['url']), ''); ok = s.get('otwarte') and c.startswith('cytat znaleziony')
            pewne += bool(ok) and s['rodzaj'] != 'pomocnicze'
            z.append(s['opis'] + (' [otwarto i sprawdzono cytat 29.12.2026]' if ok else ' [NIEZWERYFIKOWANE]') + (' [źródło pomocnicze]' if s['rodzaj'] == 'pomocnicze' else '') + ': ' + s['url'])
        h = {p: h[p] for p in POLA}; h['zrodla'] = z; h['zmiana_w_qgis'] = 'nowe hasło'; h['nowe'] = True; v = h['teksty_do_poprawy']; h['teksty_do_poprawy'] = int(re.search(r'\d+', v)[0]) if isinstance(v, str) and re.search(r'\d+', v) else None if isinstance(v, str) else v; h['decyzja_grupy'] = h['uwagi_grupy'] = ''
        if not pewne:                     # bez sprawdzonego cytatu nic nie uchodzi za pewne
            h['status'] = 'do dyskusji'; h['pewnosc'] = 'niska' if h['pewnosc'] == 'niska' else 'średnia'
        licz[h['status']] += 1; licz['ze sprawdzonym źródłem'] += bool(pewne); dod.append(h)
nowe += dod
ile = collections.Counter(x['en'].lower() for x in nowe); dub = [e for e, n in ile.items() if n > 1]
assert not dub, dub
for x in nowe:
    assert list(x) == POLA or set(x) == set(POLA), x['en']
    assert x['pewnosc'] in ('wysoka', 'średnia', 'niska') and x['status'] in ('do potwierdzenia', 'do dyskusji'), x['en']
    assert x['propozycja_pl'].strip() and x['definicja'].strip() and x['zrodla'], x['en']
    assert not re.search(r'https?://\S*(esri|arcgis)', ' '.join(x['zrodla']), re.I), x['en']
print('było', len(G), '| rozdzielone', len(zamiana), '| dodane', len(dod), dict(licz), '| odrzucone', odrz, '| razem', len(nowe))
if '--zapisz' in sys.argv:
    D['hasla'] = [{p: x[p] for p in POLA} for x in nowe]
    json.dump(D, open(PLIK, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
