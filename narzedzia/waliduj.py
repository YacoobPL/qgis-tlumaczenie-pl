import sys, openpyxl, collections, re, json
sys.stdout.reconfigure(encoding='utf-8')
a = openpyxl.load_workbook(sys.argv[1]); b = openpyxl.load_workbook(sys.argv[2])
print('arkusze:', b.sheetnames)
ga, gb = a['Glosariusz'], b['Glosariusz']
H = [c.value for c in ga[1]]
assert ga.max_row == gb.max_row == 636 and [c.value for c in gb[1]] == H
zm = collections.Counter(); wiersze = set()
for r in range(2, 637):
    for c in range(1, 16):
        if ga.cell(r, c).value != gb.cell(r, c).value:
            zm[H[c-1]] += 1; wiersze.add(r)
print('zmienione komórki w Glosariuszu wg kolumn:', dict(zm), '| wierszy:', len(wiersze))
FILL = {'wysoka': 'FFE2F0D9', 'średnia': 'FFFFF2CC', 'niska': 'FFF8CBAD'}
ip, ist, ir, izr = H.index('Pewność')+1, H.index('Status')+1, H.index('Rozbieżność z QGIS')+1, H.index('Źródła')+1
bad = [gb.cell(r,1).value for r in range(2,637) if gb.cell(r,1).fill.fgColor.rgb != FILL[gb.cell(r,ip).value] or gb.cell(r,izr).fill.fgColor.rgb != FILL[gb.cell(r,ip).value]]
print('wiersze z kolorem niezgodnym z pewnością:', bad)
g = {gb.cell(r,1).value: [gb.cell(r,c).value for c in range(1,16)] for r in range(2,637)}
for name, cond in (('Do decyzji', lambda v: v[ist-1]=='do decyzji'), ('Rozbieżności', lambda v: v[ir-1]=='TAK')):
    w = b[name]; rows = [[w.cell(r,c).value for c in range(1,16)] for r in range(2, w.max_row+1)]
    exp = {k for k,v in g.items() if cond(v)}
    print(name, len(rows), 'oczekiwane', len(exp), 'zgodne treści:', all(g[x[0]]==x for x in rows), 'zbiór zgodny:', {x[0] for x in rows}==exp, 'filtr', w.auto_filter.ref)
for name in ('Weryfikacja propozycji','Weryfikacja źródeł','Decyzje przekrojowe','Znalezione błędy','Nowe hasła'):
    wa, wb_ = a[name], b[name]
    same = all(wa.cell(r,c).value == wb_.cell(r,c).value for r in range(1, wa.max_row+1) for c in range(1, wa.max_column+1)) and wa.max_row==wb_.max_row
    print(name, 'bez zmian:' if name!='Nowe hasła' else 'treść jak w oryginale:', same)
txt = ' '.join(str(gb.cell(r,c).value or '') for r in range(2,637) for c in (izr,))
print('esri/arcgis w źródłach:', len(re.findall(r'https?://\S*(esri|arcgis)', txt, re.I)), '| „Brak zweryfikowanego”:', txt.count('Brak zweryfikowanego'))
print('znaczniki:', collections.Counter(re.findall(r'\[(otwarto i sprawdzono cytat|NIEZWERYFIKOWANE|źródło pomocnicze|otwarto, ale bez cytatu|otwarto \d)', txt)))
u = b['Uzupełnienie źródeł']; print('Uzupełnienie źródeł:', u.max_row-1, 'wierszy;', [c.value for c in u[1]])
print(collections.Counter(u.cell(r,5).value.split(' (')[0] for r in range(2,u.max_row+1)))
for r in b['Legenda'].iter_rows(values_only=True):
    if r[0] and str(r[0]).startswith(('Liczby','Arkusz')): print('LEG', r[0], '|', r[1])
d = json.load(open(sys.argv[3], encoding='utf-8'))
print('STATUS:', d['status']); print('INNA FORMA:'); [print('   ', x) for x in d['inna_forma']]
