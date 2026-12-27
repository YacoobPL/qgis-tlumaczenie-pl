# Przenosi treść arkusza glosariusz_QGIS_PL.xlsx do plików dane/*.json (źródło prawdy w repozytorium).
# Używać, gdy ktoś uzupełnił arkusz w Excelu (np. kolumny „Decyzja grupy”): python narzedzia/importuj_z_xlsx.py
import sys, json, os
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'glosariusz_QGIS_PL.xlsx')
DANE = os.path.join(ROOT, 'dane')
os.makedirs(DANE, exist_ok=True)

POLA = [('en', 'Termin EN'), ('kategoria', 'Kategoria'), ('definicja', 'Definicja'), ('propozycja_pl', 'Propozycja PL'),
        ('alternatywy', 'Alternatywy'), ('obecnie_w_qgis', 'Obecnie w QGIS'), ('zmiana_w_qgis', 'Zmiana względem'),
        ('rozbieznosc', 'Rozbieżność z QGIS'), ('teksty_do_poprawy', 'Tekstów do poprawy'), ('pewnosc', 'Pewność'),
        ('status', 'Status'), ('uwagi', 'Uwagi'), ('zrodla', 'Źródła'), ('decyzja_grupy', 'Decyzja grupy'), ('uwagi_grupy', 'Uwagi grupy')]
ARKUSZE = {'Weryfikacja propozycji': 'weryfikacja_propozycji', 'Weryfikacja źródeł': 'weryfikacja_zrodel',
           'Uzupełnienie źródeł': 'uzupelnienie_zrodel', 'Decyzje przekrojowe': 'decyzje_przekrojowe',
           'Znalezione błędy': 'znalezione_bledy'}


def zapisz(nazwa, obj):
    with open(os.path.join(DANE, nazwa + '.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


wb = openpyxl.load_workbook(XLSX)
ws = wb['Glosariusz']
H = [c.value for c in ws[1]]
idx = {k: next(i for i, h in enumerate(H) if h.startswith(pref)) for k, pref in POLA}
nowe = {r[0].value for r in wb['Nowe hasła'].iter_rows(min_row=2) if r[0].value}
hasla = []
for r in ws.iter_rows(min_row=2, values_only=True):
    if not r[0]:
        continue
    e = {k: (r[i] if r[i] is not None else '') for k, i in idx.items()}
    e['rozbieznosc'] = e['rozbieznosc'] == 'TAK'
    e['teksty_do_poprawy'] = e['teksty_do_poprawy'] if e['teksty_do_poprawy'] != '' else None
    e['zrodla'] = [x for x in str(e['zrodla']).split('\n') if x.strip()]
    e['nowe'] = r[0] in nowe
    hasla.append(e)
zapisz('glosariusz', {'naglowki': {k: H[i] for k, i in idx.items()}, 'hasla': hasla})
for ark, plik in ARKUSZE.items():
    w = wb[ark]
    hh = [c.value for c in w[1]]
    zapisz(plik, {'kolumny': hh, 'wiersze': [{h: (v if v is not None else '') for h, v in zip(hh, r)}
                                             for r in w.iter_rows(min_row=2, values_only=True) if any(r)]})
leg = []
for r in wb['Legenda'].iter_rows():
    a, b = r[0], r[1]
    styl = 'tytul' if (a.font.b and a.font.sz == 13) else 'czerwony' if (a.font.b and a.font.color is not None and a.font.color.rgb == 'FFC00000') else 'naglowek' if (a.font.b and b.font.b) else ''
    bv = b.value or ''
    if a.value == 'Liczby':
        bv = '{LICZBY}'
    leg.append({'a': a.value or '', 'b': bv, 'styl': styl})
zapisz('legenda', leg)
print('zapisano dane/: haseł', len(hasla), '| nowych', len(nowe))
