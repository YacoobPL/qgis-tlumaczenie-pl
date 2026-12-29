# Buduje z plików dane/*.json arkusz glosariusz_QGIS_PL.xlsx oraz CSV z glosariuszem dla Transifex.
# Użycie: python narzedzia/buduj.py [katalog_wyjsciowy]
import sys, json, os, re, csv, collections
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DANE = os.path.join(ROOT, 'dane')
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT
FILL = {'wysoka': 'FFE2F0D9', 'średnia': 'FFFFF2CC', 'niska': 'FFF8CBAD'}
ZOLTY, NAGL = 'FFFFFF99', 'FF2F5D50'
TOP = Alignment(wrap_text=True, vertical='top')


def wczytaj(n):
    return json.load(open(os.path.join(DANE, n + '.json'), encoding='utf-8'))


def naglowek(ws, kolumny, szer):
    for j, k in enumerate(kolumny, start=1):
        c = ws.cell(1, j, k)
        c.font = Font(name='Calibri', bold=True, color='FFFFFFFF')
        c.fill = PatternFill('solid', fgColor=NAGL)
        c.alignment = TOP
        ws.column_dimensions[get_column_letter(j)].width = szer[j - 1]
    ws.freeze_panes = 'B2'


def komorka(ws, r, c, v, fill=None, bold=False):
    x = ws.cell(r, c, v if v != '' else None)
    x.font = Font(name='Calibri', size=11, bold=bold)
    x.alignment = TOP
    if fill:
        x.fill = PatternFill('solid', fgColor=fill)


g = wczytaj('glosariusz')
hasla, NG = g['hasla'], g['naglowki']
KL = list(NG)                                   # kolejność pól = kolejność kolumn
SZ_G = [24, 18, 40, 26, 28, 40, 34, 11, 11, 10, 12, 60, 50, 22, 30]
STRONA = 'https://yacoobpl.github.io/qgis-tlumaczenie-pl/#/haslo/'    # strona glosariusza (GitHub Pages)
pu = os.path.join(DANE, 'uzycia_indeks.json')            # tworzy go narzedzia/uzycia.py
UZYCIA = json.load(open(pu, encoding='utf-8')) if os.path.exists(pu) else {}
KOL_UZYC = 'Hasło na stronie (użycia w QGIS)'
STATUSY = ('przyjęte przez grupę', 'do potwierdzenia', 'do dyskusji')
assert len({h['en'] for h in hasla}) == len(hasla), 'zduplikowane hasła EN'
for h in hasla:
    assert h['pewnosc'] in FILL and h['status'] in STATUSY, h['en']


def wiersz_hasla(h):
    v = dict(h)
    v['rozbieznosc'] = 'TAK' if h['rozbieznosc'] else ''
    v['teksty_do_poprawy'] = h['teksty_do_poprawy'] if h['teksty_do_poprawy'] is not None else ''
    v['zrodla'] = '\n'.join(h['zrodla'])
    return [v[k] for k in KL]


def arkusz_hasel(wb, nazwa, lista, walidacja=False):
    ws = wb.create_sheet(nazwa)
    naglowek(ws, [NG[k] for k in KL] + ([KOL_UZYC] if UZYCIA else []), SZ_G + [16])
    for i, h in enumerate(lista, start=2):
        for j, v in enumerate(wiersz_hasla(h), start=1):
            komorka(ws, i, j, v, ZOLTY if KL[j - 1] in ('decyzja_grupy', 'uwagi_grupy') else FILL[h['pewnosc']])
        u = UZYCIA.get(h['en'])
        if u:
            c = ws.cell(i, len(KL) + 1, f"{u['tekstow']} tekstów")
            c.hyperlink = STRONA + u['slug']
            c.font = Font(name='Calibri', size=11, color='FF0563C1', underline='single')
            c.alignment = TOP
    last = len(lista) + 1
    ws.auto_filter.ref = f'A1:{get_column_letter(len(KL) + (1 if UZYCIA else 0))}{last}'
    if walidacja:
        dv = DataValidation(type='list', formula1='"' + ','.join(STATUSY) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f'{get_column_letter(KL.index("status") + 1)}2:{get_column_letter(KL.index("status") + 1)}{last}')


wb = openpyxl.Workbook()
wb.remove(wb.active)
# --- Legenda
stat = collections.Counter(h['status'] for h in hasla)
bez = sum(1 for h in hasla if not any(re.search(r'https?://', z) for z in h['zrodla']))
zmian = sum(1 for h in hasla if h['zmiana_w_qgis'].strip().lower() != 'bez zmian')
LICZBY = (f'Haseł: {len(hasla)} (w tym nowych: {sum(h["nowe"] for h in hasla)}); ' + '; '.join(f'{s}: {stat[s]}' for s in STATUSY) + '; '
          f'z rozbieżnością względem QGIS: {sum(h["rozbieznosc"] for h in hasla)}; ze zmianą w tłumaczeniu QGIS: {zmian}; '
          f'bez źródła zewnętrznego (terminy własne QGIS, terminy interfejsu opisane tylko praktyką, nazwy własne, nie znaleziono): {bez}.')
wl = wb.create_sheet('Legenda')
wl.column_dimensions['A'].width, wl.column_dimensions['B'].width = 30, 110
for i, x in enumerate(wczytaj('legenda'), start=1):
    a = wl.cell(i, 1, x['a'] or None)
    b = wl.cell(i, 2, (LICZBY if x['b'] == '{LICZBY}' else x['b']) or None)
    a.alignment = b.alignment = TOP
    a.font = {'tytul': Font(name='Calibri', bold=True, size=13), 'czerwony': Font(name='Calibri', bold=True, color='FFC00000'),
              'naglowek': Font(name='Calibri', bold=True)}.get(x['styl'], Font(name='Calibri', size=11))
    b.font = Font(name='Calibri', bold=True) if x['styl'] == 'naglowek' else Font(name='Calibri', size=11)
# --- arkusze haseł
arkusz_hasel(wb, 'Glosariusz', hasla, walidacja=True)
arkusz_hasel(wb, 'Do dyskusji', [h for h in hasla if h['status'] == 'do dyskusji'])
arkusz_hasel(wb, 'Rozbieżności', sorted([h for h in hasla if h['rozbieznosc']], key=lambda h: -(h['teksty_do_poprawy'] or 0)))
arkusz_hasel(wb, 'Nowe hasła', [h for h in hasla if h['nowe']])
# --- arkusze raportów
RAPORTY = [('Weryfikacja propozycji', 'weryfikacja_propozycji', [26, 30, 30, 18, 30, 10, 60, 60, 25]),
           ('Weryfikacja źródeł', 'weryfikacja_zrodel', [28, 20, 60, 50, 60]),
           ('Uzupełnienie źródeł', 'uzupelnienie_zrodel', [26, 18, 28, 20, 26, 26, 11, 16, 20, 60, 70, 25]),
           ('Decyzje przekrojowe', 'decyzje_przekrojowe', [28, 60, 55, 45, 30]),
           ('Znalezione błędy', 'znalezione_bledy', [34, 40, 36, 36, 40, 18])]
for nazwa, plik, szer in RAPORTY:
    d = wczytaj(plik)
    ws = wb.create_sheet(nazwa)
    naglowek(ws, d['kolumny'], szer)
    kp = next((k for k in d['kolumny'] if k.startswith('Pewność (było')), None)
    for i, w in enumerate(d['wiersze'], start=2):
        tlo = FILL.get(str(w[kp]).split('→')[-1].strip()) if kp else None
        for j, k in enumerate(d['kolumny'], start=1):
            zolte = k in ('Decyzja grupy', 'Poprawione w Transifex?')
            komorka(ws, i, j, w[k], ZOLTY if zolte else tlo, bold=bool(kp) and j == 1)
    ws.auto_filter.ref = f'A1:{get_column_letter(len(d["kolumny"]))}{len(d["wiersze"]) + 1}'
os.makedirs(OUT, exist_ok=True)
wb.save(os.path.join(OUT, 'glosariusz_QGIS_PL.xlsx'))
# --- CSV z glosariuszem dla Transifex (uwagi bez dopisków roboczych, do 300 znaków)
with open(os.path.join(OUT, 'glosariusz_QGIS_PL_transifex.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['term', 'pos', 'comment', 'translation_pl', 'comment_pl'])
    for h in hasla:
        uw = re.sub(r'(\s*\[\d\d\.\d\d\.\d{4}: [^\]]*\])+$', '', h['uwagi'])
        w.writerow([h['en'], '', h['definicja'], h['propozycja_pl'], uw[:300]])
print('zbudowano:', LICZBY)
