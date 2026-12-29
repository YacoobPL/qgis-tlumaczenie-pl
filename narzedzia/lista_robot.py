# Pilotaż „listy robót”: teksty z pliku Transifex (.ts), które łamią PRZYJĘTE decyzje terminologiczne.
# Użycie: python -I lista_robot.py <plik.ts> <wyjscie.csv>
# Każda reguła: wzorzec w tekście źródłowym (EN), rdzeń wymagany w tłumaczeniu (PL), wyjątki.
# Wynik to kandydaci do przejrzenia przez człowieka, nie automatyczny wyrok.
import sys, re, csv, collections
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
TS, OUT = sys.argv[1], sys.argv[2]

REGULY = [
    # (decyzja, wzorzec EN, wymagany rdzeń PL, wyjątki EN (wtedy pomijamy), podejrzane rdzenie PL do opisu)
    ('item = element', r'\bitems?\b', r'element', r'\b(feature|object|menu item)s?\b', r'obiekt\w*|pozycj\w*'),
    ('constraint = ograniczenie', r'\bconstraints?\b', r'ogranicz', r'\bconstrain(ed|s)?\b(?! )', r'relacj\w*|więz\w*|warun\w*'),
    ('join = złączenie', r'\bjoin(s|ed|ing)?\b', r'złącz', r'\bjoin style|line join|\bjoin by lines|pen join|join strategy for', r'przyłącz\w*|połącz\w*|dołącz\w*|łącz\w*'),
    ('datum = układ odniesienia', r'\bdatums?\b', r'układ\w* odniesienia|układu odniesienia', r'$^', r'datum\w*|elipsoid\w*'),
    ('projection = odwzorowanie', r'\b(map )?projections?\b', r'odwzorowa', r'\breprojection|on[- ]the[- ]fly|\bprojection (file|string)', r'projekcj\w*|rzut\w*|układ\w* współrzędnych|układ\w*'),
    ('feature = obiekt', r'\bfeatures?\b', r'obiek', r'\b(new|experimental|this|advanced|pro|the following|supported) features?\b|feature (request|freeze)', r'element\w*|cech\w*|funkcj\w*|geometri\w*|rekord\w*|wiersz\w*'),
]

dane_ts = open(TS, 'rb').read()
assert b'<!ENTITY' not in dane_ts, 'plik .ts zawiera deklaracje encji'
root = ET.fromstring(dane_ts)
wiersze, licz, razem = [], collections.Counter(), collections.Counter()
for ctx in root.iter('context'):
    name = ctx.findtext('name') or ''
    for m in ctx.iter('message'):
        src = m.findtext('source') or ''
        tr = m.find('translation')
        if tr is None:
            continue
        forms = [n.text or '' for n in tr.findall('numerusform')] or [tr.text or '']
        pl = forms[0]
        if not pl.strip():
            continue
        loc = m.find('location')
        plik = loc.get('filename', '') if loc is not None else ''
        for dec, en_re, pl_req, wyj, podejrz in REGULY:
            if not re.search(en_re, src, re.I):
                continue
            if re.search(wyj, src, re.I):
                continue
            razem[dec] += 1
            if all(re.search(pl_req, f, re.I) for f in forms):
                continue
            znal = sorted({x.lower() for x in re.findall(podejrz, pl, re.I)})
            licz[dec] += 1
            wiersze.append({'decyzja': dec, 'kontekst': name, 'plik_zrodlowy': plik, 'tekst_EN': src, 'tlumaczenie_PL': pl,
                            'co_jest_zamiast': ', '.join(znal), 'dlugosc': len(src)})
wiersze.sort(key=lambda w: (w['decyzja'], w['dlugosc'], w['tekst_EN'].lower()))
with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
    k = ['decyzja', 'kontekst', 'plik_zrodlowy', 'tekst_EN', 'tlumaczenie_PL', 'co_jest_zamiast']
    w = csv.DictWriter(f, fieldnames=k, extrasaction='ignore', delimiter=';')
    w.writeheader(); w.writerows(wiersze)
for dec, *_ in REGULY:
    print(f'{dec:28} tekstów z terminem: {razem[dec]:5} | kandydatów do poprawy: {licz[dec]:4}')
    top = collections.Counter(w['co_jest_zamiast'] for w in wiersze if w['decyzja'] == dec).most_common(5)
    print('     najczęściej zamiast:', top)
    for w in [x for x in wiersze if x['decyzja'] == dec][:4]:
        print('       •', repr(w['tekst_EN'][:60]), '→', repr(w['tlumaczenie_PL'][:60]))
