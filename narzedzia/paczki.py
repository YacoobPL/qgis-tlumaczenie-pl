import sys, json, os, collections
import openpyxl
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1]
OUT = P + '/zrodla/2026-12-28'
os.makedirs(OUT, exist_ok=True)
wb = openpyxl.load_workbook(P + '/glosariusz_QGIS_PL.xlsx', read_only=True)
r = list(wb['Glosariusz'].iter_rows(values_only=True))
h = [str(c) if c else '' for c in r[0]]
g = [dict(zip(h, x)) for x in r[1:] if any(x)]
brak = [x for x in g if 'Brak zweryfikowanego' in (x['Źródła'] or '')]
def rec(x):
    return {"en": x['Termin EN'], "kategoria": x['Kategoria'], "definicja": x['Definicja'],
            "propozycja_pl": x['Propozycja PL'], "alternatywy": x['Alternatywy'] or '',
            "obecnie_w_qgis": x['Obecnie w QGIS (Transifex 7.12.2026)'] or '',
            "rozbieznosc_z_qgis": (x['Rozbieżność z QGIS'] or '') == 'TAK',
            "pewnosc": x['Pewność'], "status": x['Status'], "uwagi": x['Uwagi'] or ''}
bykat = collections.defaultdict(list)
for x in brak: bykat[x['Kategoria']].append(rec(x))
def half(l): m = (len(l)+1)//2; return [l[:m], l[m:]]
plan = []
plan += half(bykat['Raster i chmury punktów'])
plan += half(bykat['Sieci, GPS i czas'])
plan += [bykat['Kartografia i wizualizacja'], bykat['Bazy danych, formaty i usługi'], bykat['Symbole, etykiety i wydruk'],
         bykat['Dane i geometria'] + bykat['Geometria i wyrażenia'],
         bykat['Analizy i Processing'] + bykat['Układy odniesienia i georeferencja']]
assert sum(len(p) for p in plan) == len(brak) == 203
for i, p in enumerate(plan):
    json.dump(p, open(f'{OUT}/uzup_zrodla_{i:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(i, len(p), sorted(set(e['kategoria'] for e in p)))
