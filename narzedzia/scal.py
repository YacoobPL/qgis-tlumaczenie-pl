# Scala wyniki uzupełniania źródeł (uzup_zrodla_NN_wynik.json) z arkuszem glosariusza.
# Użycie: python scal.py <katalog_projektu> <plik_wyjsciowy.xlsx> [--zapisz-zmiany plik.json]
import sys, json, glob, os, re, copy, collections
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
P, OUTX = sys.argv[1], sys.argv[2]
RES = P + '/zrodla/2026-12-28'
DATA = '28.12.2026'
FILL = {'wysoka': 'FFE2F0D9', 'średnia': 'FFFFF2CC', 'niska': 'FFF8CBAD'}
WERDYKTY = {'potwierdza propozycję', 'potwierdza częściowo', 'literatura wskazuje inną formę',
            'termin własny QGIS – brak literatury', 'nie wymaga źródła', 'nie znaleziono'}
MOCNE = {'akt prawny', 'norma', 'słownik'}
ZAKAZ = re.compile(r'esri|arcgis|autodesk|bentley\.com|hexagon|mapinfo|globalmapper|earthengine', re.I)

# ---------- wyniki agentów ----------
wyn = {}
for f in sorted(glob.glob(RES + '/uzup_zrodla_??_wynik.json')):
    src = json.load(open(f.replace('_wynik', ''), encoding='utf-8'))
    out = json.load(open(f, encoding='utf-8'))
    a, b = [e['en'] for e in src], [e['en'] for e in out]
    if sorted(a) != sorted(b):
        if '--czesciowe' in sys.argv:
            print('pomijam niepełny plik', os.path.basename(f)); continue
        raise SystemExit(f'niepełny wynik: {os.path.basename(f)} {set(a) ^ set(b)}')
    for e in out:
        w = e['werdykt'].strip()
        if w not in WERDYKTY:
            w2 = [x for x in WERDYKTY if x.split(' –')[0] in w or w in x]
            assert len(w2) == 1, (e['en'], w)
            w = w2[0]
        e['werdykt'] = w
        e['plik'] = os.path.basename(f)
        wyn[e['en']] = e
r2 = collections.Counter()
for f in sorted(glob.glob(RES + '/uzup_zrodla_r2_?_wynik.json')):
    src = {e['en'] for e in json.load(open(f.replace('_wynik', ''), encoding='utf-8'))}
    out = json.load(open(f, encoding='utf-8'))
    if {e['en'] for e in out} != src:
        if '--czesciowe' in sys.argv:
            print('pomijam niepełny plik', os.path.basename(f)); continue
        raise SystemExit(f'niepełny wynik: {os.path.basename(f)}')
    for e in out:
        w = e['werdykt'].strip()
        assert w in WERDYKTY, (e['en'], w)
        assert wyn[e['en']]['werdykt'] == 'nie znaleziono', e['en']
        e['werdykt'] = w
        e['plik'] = os.path.basename(f)
        e['tura'] = 2
        r2[w] += 1
        wyn[e['en']] = e
print('wyników:', len(wyn), '| druga tura:', dict(r2))
kp2 = RES + '/korekty_werdyktow.json'            # ręczne korekty werdyktów agentów (z uzasadnieniem)
if os.path.exists(kp2):
    for k in json.load(open(kp2, encoding='utf-8')):
        e = wyn[k['en']]
        assert k['werdykt'] in WERDYKTY
        e['uzasadnienie'] = (e.get('uzasadnienie', '') + f" [Korekta przy scalaniu: werdykt agenta „{e['werdykt']}” zmieniono na „{k['werdykt']}”. {k['powod']}]").strip()
        e['werdykt'] = k['werdykt']
        if k.get('zrodla_jako_pomocnicze'):
            for z in e.get('zrodla', []):
                z['rodzaj'] = 'pomocnicze'
        print('korekta:', k['en'], '→', k['werdykt'])

# ---------- kontrola cytatów (jeśli jest) ----------
kontrola = {}
kp = RES + '/kontrola_cytatow.json'
if os.path.exists(kp):
    for k in json.load(open(kp, encoding='utf-8')):
        kontrola[(k['en'], k['url'], k['opis'])] = k['kontrola']
reczna = {}
rp = RES + '/kontrola_cytatow_reczna.json'       # wynik ponownej, ręcznej weryfikacji cytatów spornych
if os.path.exists(rp):
    for k in json.load(open(rp, encoding='utf-8')):
        reczna[(k['en'], k['url'])] = k


def ocen_zrodlo(en, s):
    """Zwraca (kategoria, etykieta): 'ok' liczy się jako potwierdzenie, reszta nie."""
    url = s.get('url', '') or ''
    if ZAKAZ.search(url) or ZAKAZ.search(s.get('opis', '')):
        return 'zakaz', ''
    rodzaj = (s.get('rodzaj') or '').strip()
    if rodzaj.startswith('kurs QGIS'):
        return 'kurs', '[kurs QGIS – powtarza interfejs, nie liczy się jako potwierdzenie]'
    if not s.get('otwarte'):
        return 'nieotwarte', '[NIEZWERYFIKOWANE: tylko wynik wyszukiwania, nie otwarto]'
    r = reczna.get((en, url))
    if r:
        if r['werdykt'] == 'potwierdzony':
            return ('pomoc' if rodzaj == 'pomocnicze' else 'ok'), f'[otwarto i sprawdzono cytat {DATA}]'
        return 'niepotw', f'[NIEZWERYFIKOWANE: cytatu nie odnaleziono w dokumencie {DATA}]'
    k = kontrola.get((en, url, s.get('opis', '')))
    if k == 'cytatu nie znaleziono':
        return 'niepotw', f'[NIEZWERYFIKOWANE: cytatu nie odnaleziono w dokumencie {DATA}]'
    if k and k.startswith('nie udało się pobrać'):
        return 'niepotw', f'[NIEZWERYFIKOWANE: dokumentu nie udało się pobrać w kontroli {DATA}]'
    if k == 'brak cytatu w opisie':
        return 'niepotw', '[otwarto, ale bez cytatu z terminem – nie liczy się jako potwierdzenie]'
    if k and k.startswith('cytat znaleziony'):
        et = f'[otwarto i sprawdzono cytat {DATA}]'
    else:
        et = f'[otwarto {DATA}; cytatu nie dało się sprawdzić automatycznie]'
    if rodzaj == 'pomocnicze':
        return 'pomoc', et + ' [źródło pomocnicze]'
    return 'ok', et


def tekst_zrodel(e):
    lin, kat = [], collections.Counter()
    for s in e.get('zrodla', []):
        k, et = ocen_zrodlo(e['en'], s)
        kat[k] += 1
        if k in ('zakaz', 'kurs'):
            continue
        opis = s['opis'].strip().rstrip(':')
        url = (s.get('url') or '').strip()
        lin.append((0 if k == 'ok' else 1 if k == 'pomoc' else 2, f'{opis} {et}' + (f': {url}' if url else '')))
    lin.sort(key=lambda t: t[0])
    return [t[1] for t in lin], kat


BRAK = {
    'termin własny QGIS – brak literatury': f'Termin własny QGIS – literatura fachowa go nie zna (sprawdzono {DATA}).',
    'nie wymaga źródła': f'Nazwa własna lub skrót – nie wymaga źródła (sprawdzono {DATA}).',
    'nie znaleziono': f'Nie znaleziono polskiego źródła fachowego (ponowne poszukiwanie {DATA}).',
}
NOTA = {
    'potwierdza propozycję': 'źródło uzupełniono – potwierdza propozycję.',
    'potwierdza częściowo': 'znalezione źródło potwierdza propozycję tylko częściowo – szczegóły w arkuszu „Uzupełnienie źródeł”.',
    'termin własny QGIS – brak literatury': 'termin własny QGIS – literatura fachowa go nie zna.',
    'nie wymaga źródła': 'nazwa własna lub skrót – nie wymaga źródła.',
    'nie znaleziono': 'ponowne poszukiwanie – nie znaleziono źródła fachowego.',
}

# ---------- arkusz ----------
wb = openpyxl.load_workbook(P + '/glosariusz_QGIS_PL.xlsx')
ws = wb['Glosariusz']
H = [c.value for c in ws[1]]
col = {n: i + 1 for i, n in enumerate(H)}
C_OBEC = [n for n in H if n.startswith('Obecnie w QGIS')][0]
raport, zm_status, zm_pewn = [], [], []
for r in range(2, ws.max_row + 1):
    en = ws.cell(r, 1).value
    e = wyn.get(en)
    if not e:
        continue
    get = lambda n: ws.cell(r, col[n]).value
    assert 'Brak zweryfikowanego' in (get('Źródła') or ''), en
    w = e['werdykt']
    linie, kat = tekst_zrodel(e)
    potw = kat['ok']                       # otwarte, dozwolone, cytat nieobalony
    rozb = (get('Rozbieżność z QGIS') or '') == 'TAK'
    st0, pw0 = get('Status'), get('Pewność')
    # werdykt skuteczny: „potwierdza” wymaga co najmniej jednego źródła, które przeszło kontrolę
    w_eff = w
    if w in ('potwierdza propozycję', 'potwierdza częściowo', 'literatura wskazuje inną formę') and potw == 0:
        w_eff = 'nie znaleziono'
    # --- Źródła
    if linie:
        zr = '\n'.join(linie)
        if w_eff in BRAK and w_eff != w:
            zr = BRAK[w_eff] + '\n' + zr
        elif w_eff in BRAK:
            zr = BRAK[w_eff] + ' Materiały pomocnicze:\n' + zr
    else:
        zr = BRAK.get(w_eff, BRAK['nie znaleziono'])
    # --- Pewność
    pw1 = pw0
    if w_eff in ('potwierdza propozycję', 'potwierdza częściowo', 'literatura wskazuje inną formę'):
        pw1 = e.get('proponowana_pewnosc', pw0).strip()
        if pw1 not in FILL:
            pw1 = pw0
        mocne = any((s.get('rodzaj') or '').strip() in MOCNE and ocen_zrodlo(en, s)[0] == 'ok' for s in e['zrodla'])
        if pw1 == 'wysoka' and not (w_eff == 'potwierdza propozycję' and (mocne or potw >= 2)):
            pw1 = 'średnia'
        if w_eff == 'literatura wskazuje inną formę' and pw1 == 'wysoka':
            pw1 = 'średnia'
        RANGA = {'niska': 0, 'średnia': 1, 'wysoka': 2}
        if w_eff == 'potwierdza propozycję' and RANGA[pw1] < RANGA.get(pw0, 0):
            pw1 = pw0                      # znalezione potwierdzenie nie obniża dotychczasowej pewności
    # --- Status
    st1 = st0
    if st0 == 'do decyzji' and w_eff in ('potwierdza propozycję', 'nie wymaga źródła') and not rozb \
            and e.get('proponowany_status', '').strip() == 'ustalone' and pw1 != 'niska':
        st1 = 'ustalone'
    if st0 == 'ustalone' and w_eff == 'literatura wskazuje inną formę':
        st1 = 'do decyzji'
    # --- Uwagi
    if w_eff == 'literatura wskazuje inną formę':
        nota = f'literatura używa formy „{e.get("forma_w_literaturze", "").strip()}” – do decyzji grupy; szczegóły w arkuszu „Uzupełnienie źródeł”.'
    else:
        nota = NOTA[w_eff]
    uw = ((get('Uwagi') or '').rstrip() + f' [{DATA}: {nota}]').strip()
    ws.cell(r, col['Źródła']).value = zr
    ws.cell(r, col['Uwagi']).value = uw
    ws.cell(r, col['Pewność']).value = pw1
    ws.cell(r, col['Status']).value = st1
    if pw1 != pw0:
        for c in range(1, col['Źródła'] + 1):
            ws.cell(r, c).fill = PatternFill('solid', fgColor=FILL[pw1])
        zm_pewn.append((en, pw0, pw1))
    if st1 != st0:
        zm_status.append((en, st0, st1))
    wszystkie = []
    for s in e.get('zrodla', []):
        k, et = ocen_zrodlo(en, s)
        if k == 'zakaz':
            continue
        wszystkie.append(f"{s['opis'].strip()} {et}" + (f": {s.get('url')}" if s.get('url') else ''))
    raport.append({
        'Termin EN': en, 'Kategoria': get('Kategoria'), 'Propozycja PL': get('Propozycja PL'),
        'Typ hasła': e.get('typ', ''), 'Werdykt weryfikacji': w_eff + ('' if w_eff == w else ' (jest tylko źródło pomocnicze, nieotwarte albo z niepotwierdzonym cytatem)'),
        'Forma w literaturze': e.get('forma_w_literaturze', '') if w_eff == 'literatura wskazuje inną formę' or w == 'potwierdza częściowo' else '',
        'Rozbieżność z QGIS': 'TAK' if rozb else '',
        'Pewność (było → jest)': pw0 if pw0 == pw1 else f'{pw0} → {pw1}',
        'Status (było → jest)': st0 if st0 == st1 else f'{st0} → {st1}',
        'Uzasadnienie': e.get('uzasadnienie', '') + (' [wynik drugiej, głębszej tury poszukiwań]' if e.get('tura') == 2 else ''), 'Źródła i wynik kontroli': '\n'.join(wszystkie),
        'Decyzja grupy': '', '_w': w_eff, '_pw': pw1,
    })
assert len(raport) == len(wyn), (len(raport), len(wyn))


# ---------- arkusze pochodne ----------
def przebuduj(nazwa, warunek):
    w2 = wb[nazwa]
    gl = {ws.cell(r, 1).value: r for r in range(2, ws.max_row + 1)}
    stare = [w2.cell(r, 1).value for r in range(2, w2.max_row + 1) if w2.cell(r, 1).value]
    chce = [en for en in stare if warunek(gl[en])] + [en for en, r in gl.items() if warunek(r) and en not in stare]
    for i, en in enumerate(chce, start=2):
        sr = gl[en]
        for c in range(1, len(H) + 1):
            a, b = ws.cell(sr, c), w2.cell(i, c)
            b.value = a.value
            b._style = copy.copy(a._style)
    last = len(chce) + 1
    if w2.max_row > last:
        w2.delete_rows(last + 1, w2.max_row - last)
    w2.auto_filter.ref = f'A1:{get_column_letter(len(H))}{last}'
    return len(chce)


n_dd = przebuduj('Do decyzji', lambda r: ws.cell(r, col['Status']).value == 'do decyzji')
n_rb = przebuduj('Rozbieżności', lambda r: ws.cell(r, col['Rozbieżność z QGIS']).value == 'TAK')
nowe_en = {wb['Nowe hasła'].cell(r, 1).value for r in range(2, wb['Nowe hasła'].max_row + 1)}
n_nw = przebuduj('Nowe hasła', lambda r: ws.cell(r, 1).value in nowe_en)

# ---------- arkusz raportu ----------
NAZWA = 'Uzupełnienie źródeł'
if NAZWA in wb.sheetnames:
    del wb[NAZWA]
wr = wb.create_sheet(NAZWA, wb.sheetnames.index('Weryfikacja źródeł') + 1)
KOL = [k for k in raport[0] if not k.startswith('_')]
SZER = [26, 18, 28, 20, 26, 26, 11, 16, 20, 60, 70, 25]
ref = wb['Weryfikacja propozycji']
for j, k in enumerate(KOL, start=1):
    c = wr.cell(1, j, k)
    c._style = copy.copy(ref.cell(1, 1)._style)
    wr.column_dimensions[get_column_letter(j)].width = SZER[j - 1]
kolej = {'literatura wskazuje inną formę': 0, 'potwierdza częściowo': 1, 'nie znaleziono': 2,
         'termin własny QGIS – brak literatury': 3, 'potwierdza propozycję': 4, 'nie wymaga źródła': 5}
raport.sort(key=lambda x: (kolej[x['_w']], x['Kategoria'], x['Termin EN'].lower()))
for i, x in enumerate(raport, start=2):
    for j, k in enumerate(KOL, start=1):
        c = wr.cell(i, j, x[k])
        c.alignment = Alignment(wrap_text=True, vertical='top')
        c.font = Font(name='Calibri', size=11, bold=(j == 1))
        c.fill = PatternFill('solid', fgColor='FFFFFF99' if k == 'Decyzja grupy' else FILL[x['_pw']])
wr.freeze_panes = 'B2'
wr.auto_filter.ref = f'A1:{get_column_letter(len(KOL))}{len(raport) + 1}'

# ---------- legenda ----------
wl = wb['Legenda']
stat = collections.Counter(ws.cell(r, col['Status']).value for r in range(2, ws.max_row + 1))
bez = sum(1 for r in range(2, ws.max_row + 1) if not re.search(r'https?://', ws.cell(r, col['Źródła']).value or ''))
zmian = sum(1 for r in range(2, ws.max_row + 1) if (ws.cell(r, col['Zmiana względem 11.2026']).value or 'bez zmian').strip().lower() not in ('bez zmian', 'nowe hasło'))
for row in wl.iter_rows():
    a, b = row[0], row[1]
    if a.value == 'Liczby':
        stare = b.value
        m = re.search(r'ze zmianą w tłumaczeniu QGIS: (\d+)', stare)
        b.value = (f'Haseł: {ws.max_row - 1} (w tym nowych: {n_nw}); ustalone: {stat["ustalone"]}; do decyzji: {stat["do decyzji"]}; '
                   f'z rozbieżnością względem QGIS: {n_rb}; ze zmianą w tłumaczeniu QGIS: {m.group(1) if m else "?"}; '
                   f'bez źródła zewnętrznego (terminy własne QGIS, terminy interfejsu opisane tylko praktyką, nazwy własne, nie znaleziono): {bez}.')
    if a.value and str(a.value).startswith('Stan na:'):
        if 'Uzupełnienie źródeł' not in a.value:
            a.value = a.value.rstrip() + f' Uzupełnienie źródeł: 2026-12-28 ({len(raport)} haseł, które po usunięciu Esri nie miały źródła – arkusz „Uzupełnienie źródeł”).'
    if a.value == 'Źródła':
        b.value = ('Strony faktycznie sprawdzone podczas weryfikacji (bez Esri/ArcGIS). Oznaczenia: [otwarto i sprawdzono cytat …] = cytat odnaleziony w dokumencie; '
                   '[NIEZWERYFIKOWANE: …] = źródło nieotwarte albo cytatu nie odnaleziono, nie liczy się jako potwierdzenie; [źródło pomocnicze] = np. Wikipedia.')
last = wl.max_row
if not any((r[0].value or '') == f'Arkusz „{NAZWA}”' for r in wl.iter_rows()):
    for j, v in enumerate([f'Arkusz „{NAZWA}”', f'Wynik poszukiwania źródeł ({DATA}) dla {len(raport)} haseł bez źródła. Werdykt: potwierdza propozycję / potwierdza częściowo / '
                           'literatura wskazuje inną formę (propozycji NIE zmieniano – decyzja grupy) / termin własny QGIS / nie wymaga źródła / nie znaleziono. '
                           'Status zmieniano tylko według reguły z legendy: „do decyzji” → „ustalone”, gdy sprawdzone źródło potwierdza propozycję i nie ma rozbieżności z QGIS; '
                           '„ustalone” → „do decyzji”, gdy literatura wskazuje inną formę.'], start=1):
        c = wl.cell(last + 1, j, v)
        c._style = copy.copy(wl.cell(last, j)._style)

wb.save(OUTX)
print('zapisano', OUTX)
print('werdykty:', collections.Counter(x['_w'] for x in raport).most_common())
print('status:', dict(stat), '| Do decyzji:', n_dd, '| Rozbieżności:', n_rb, '| Nowe:', n_nw, '| bez URL:', bez)
print('zmiany statusu:', collections.Counter((a, b) for _, a, b in zm_status))
print('zmiany pewności:', collections.Counter((a, b) for _, a, b in zm_pewn))
if '--zapisz-zmiany' in sys.argv:
    json.dump({'status': zm_status, 'pewnosc': zm_pewn,
               'inna_forma': [(x['Termin EN'], x['Propozycja PL'], x['Forma w literaturze']) for x in raport if x['_w'] == 'literatura wskazuje inną formę']},
              open(sys.argv[sys.argv.index('--zapisz-zmiany') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
