# Generuje decyzje/kolejka_decyzji.md: decyzje przekrojowe posortowane według liczby tekstów,
# których dotyczą, z policzonymi wariantami obecnymi dziś w tłumaczeniu (plik .ts z Transifex).
# Użycie: python narzedzia/kolejka_decyzji.py <plik.ts>
# Liczby są orientacyjne: wzorce łapią słowa, nie znaczenia (np. „grid” to także siatka w układzie wydruku).
import sys, re, json, os, collections
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TS = sys.argv[1]

# zagadnienie (jak w dane/decyzje_przekrojowe.json) -> lista (etykieta, wzorzec EN, {wariant: wzorzec PL})
POMIARY = {
    'feature vs item': [('item', r'\bitems?\b(?!.*\bfeature)', {'element': r'element', 'obiekt': r'obiekt', 'pozycja': r'pozycj'})],
    'select vs choose': [('select', r'\bselect(s|ed|ion|ions|ing)?\b', {'zaznacz-': r'zaznacz', 'wybierz / wybór': r'wybierz|wybier|wybór|wybor|wybran'}),
                         ('choose', r'\bchoos(e|es|ing)\b|\bchosen\b', {'wybierz / wybór': r'wybierz|wybier|wybór|wybor|wybran', 'zaznacz-': r'zaznacz'})],
    'Manager': [('manager', r'\bmanager\b', {'Menedżer': r'mened[żz]er', 'Zarządzanie / Zarządzaj': r'zarządza'})],
    'mesh vs grid': [('mesh', r'\bmesh(es)?\b', {'siatka': r'siatk', 'mesh (bez tłumaczenia)': r'\bmesh'}),
                     ('grid', r'\bgrids?\b', {'siatka': r'siatk', 'grid (bez tłumaczenia)': r'\bgrid'})],
    'Zoom': [('zoom', r'\bzoom', {'powiększ / pomniejsz': r'powiększ|pomniejsz', 'przybliż / oddal': r'przybli[żz]|oddal', 'zoom (bez tłumaczenia)': r'\bzoom'})],
    'Remove vs Delete': [('remove', r'\bremov(e|es|ed|ing|al)\b', {'usuń / usuwanie': r'usu[ńnw]'}),
                         ('delete', r'\bdelet(e|es|ed|ing|ion)\b', {'usuń / usuwanie': r'usu[ńnw]', 'skasuj / kasowanie': r'kas[ou]'})],
    'CRS': [('CRS', r'\bCRS\b|coordinate reference system', {'układ współrzędnych': r'układ\w* współrzędn', 'układ odniesienia': r'układ\w* odniesien', 'system odniesienia': r'system\w* odniesien', 'CRS (skrót)': r'\bCRS\b'})],
    'Zapożyczenia': [('renderer', r'\brenderers?\b', {'renderer': r'renderer', 'styl / symbolizacja': r'styl|symboliz'}),
                     ('resampling', r'\bresampl', {'resampling': r'resampl', 'przepróbkowanie': r'przepróbkow'}),
                     ('halo', r'\bhalo\b', {'halo': r'\bhalo', 'otoczka / obwódka': r'otoczk|obwódk'}),
                     ('atlas', r'\batlas', {'atlas': r'atlas', 'seria map': r'seri\w* map'})],
    'Typy multi': [('multi…', r'\bmulti[- ]?(point|line|linestring|polygon|curve|surface|part)', {'multi-': r'multi', 'wielo-': r'wielo'})],
    'tab vs bookmark': [('tab', r'\btabs?\b', {'zakładka': r'zakładk', 'karta': r'\bkart'})],
    'Dissolve vs Aggregate': [('dissolve', r'\bdissolv', {'agreguj / agregacja': r'agreg', 'rozpuść': r'rozpu', 'złącz / scal / połącz': r'złącz|scal|połącz'}),
                              ('aggregate', r'\baggregat', {'agreguj / agregacja': r'agreg', 'złącz / scal / połącz': r'złącz|scal|połącz'})],
    'color ramp: skala barw vs paleta': [('color ramp', r'\bcolou?r ramps?\b', {'paleta (kolorów)': r'palet', 'skala barw': r'skal\w* barw', 'gradient': r'gradient'})],
    'Raster calculator': [('raster calculator', r'\braster calculator', {'Kalkulator rastra': r'kalkulator\w* rastra', 'Kalkulator rastrów': r'kalkulator\w* rastrów'})],
    'data-defined': [('data-defined', r'\bdata[- ]defined', {'oparte na danych': r'opart\w* na danych', 'definiowane danymi': r'definiowan\w* (przez )?dan', 'zależne od danych': r'zależn\w* od danych'})],
    'precision': [('precision', r'\bprecision\b', {'precyzja': r'precyzj', 'dokładność': r'dokładno'}),
                  ('accuracy', r'\baccura', {'dokładność': r'dokładno', 'precyzja': r'precyzj'})],
    'unikalny vs unikatowy': [('unique', r'\buniqu', {'unikalny': r'unikaln', 'unikatowy': r'unikatow', 'niepowtarzalny': r'niepowtarzal'})],
    'commit / rollback': [('commit', r'\bcommit', {'zatwierdź': r'zatwierd', 'zapisz': r'zapis'}),
                          ('rollback', r'\broll ?back', {'wycofaj': r'wycof', 'cofnij': r'\bcofn'})],
}

teksty = []
dane_ts = open(TS, 'rb').read()
assert b'<!ENTITY' not in dane_ts, 'plik .ts zawiera deklaracje encji'
for m in ET.fromstring(dane_ts).iter('message'):
    src = m.findtext('source') or ''
    tr = m.find('translation')
    if tr is None:
        continue
    f = [n.text or '' for n in tr.findall('numerusform')] or [tr.text or '']
    if f[0].strip():
        teksty.append((src, f[0]))

dec = json.load(open(os.path.join(ROOT, 'dane', 'decyzje_przekrojowe.json'), encoding='utf-8'))['wiersze']
assert set(POMIARY) <= {d['Zagadnienie'] for d in dec}, set(POMIARY) - {d['Zagadnienie'] for d in dec}
wyniki = []
for d in dec:
    tab, razem = [], 0
    for etyk, en_re, warianty in POMIARY.get(d['Zagadnienie'], []):
        pasuje = [pl for src, pl in teksty if re.search(en_re, src, re.I)]
        licz = collections.Counter()
        for pl in pasuje:
            traf = [w for w, r in warianty.items() if re.search(r, pl, re.I)]
            licz[' + '.join(traf) if traf else 'inne tłumaczenie'] += 1
        tab.append((etyk, len(pasuje), licz))
        razem += len(pasuje)
    wyniki.append((razem, d, tab))
wyniki.sort(key=lambda x: -x[0])

L = ['# Kolejka decyzji przekrojowych', '',
     f'Plik generowany skryptem `narzedzia/kolejka_decyzji.py` z `dane/decyzje_przekrojowe.json` i eksportu Transifex `{os.path.basename(TS)}` '
     f'({len(teksty)} przetłumaczonych tekstów). Nie edytować ręcznie.', '',
     'Decyzje są ułożone od tej, która dotyczy największej liczby tekstów. Liczby są orientacyjne: skrypt szuka słów w tekście '
     'angielskim i rdzeni w polskim tłumaczeniu, więc łapie także inne znaczenia tego samego słowa. Pokazują skalę, a nie dokładną listę poprawek.', '',
     '| Nr | Zagadnienie | Tekstów z terminem | Decyzja grupy |', '|---|---|---|---|']
for i, (razem, d, tab) in enumerate(wyniki, start=1):
    L.append(f"| {i} | {d['Zagadnienie']} | {razem if tab else 'nie policzono'} | {d['Decyzja grupy'] or '—'} |")
for i, (razem, d, tab) in enumerate(wyniki, start=1):
    L += ['', f"## {i}. {d['Zagadnienie']}", '', f"**Problem.** {d['Opis problemu']}", '', f"**Warianty.** {d['Warianty']}", '']
    if d['Uwagi']:
        L += [f"**Uwagi.** {d['Uwagi']}", '']
    if tab:
        L += ['**Stan w tłumaczeniu dziś:**', '', '| Termin EN | Tekstów | Jak jest przetłumaczone |', '|---|---|---|']
        for etyk, n, licz in tab:
            L.append(f"| {etyk} | {n} | " + '; '.join(f'{w}: {c}' for w, c in licz.most_common()) + ' |')
    else:
        L.append('Stan w tłumaczeniu: nie da się policzyć prostym wzorcem (zagadnienie dotyczy formy, nie jednego słowa).')
    L += ['', f"**Decyzja grupy:** {d['Decyzja grupy'] or 'brak'}"]
json.dump({'eksport': os.path.basename(TS), 'tekstow': len(teksty),
           'decyzje': [{'nr': i, 'zagadnienie': d['Zagadnienie'], 'problem': d['Opis problemu'], 'warianty': d['Warianty'], 'uwagi': d['Uwagi'],
                        'decyzja': d['Decyzja grupy'], 'tekstow': razem if tab else None,
                        'pomiary': [{'termin': e, 'tekstow': n, 'warianty': licz.most_common()} for e, n, licz in tab]}
                       for i, (razem, d, tab) in enumerate(wyniki, start=1)]},
          open(os.path.join(ROOT, 'dane', 'kolejka_decyzji.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(ROOT, 'decyzje'), exist_ok=True)
open(os.path.join(ROOT, 'decyzje', 'kolejka_decyzji.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
for razem, d, tab in wyniki:
    print(f"{razem:5}  {d['Zagadnienie']}")
    for etyk, n, licz in tab:
        print(f"         {etyk:18} {n:5}  {dict(licz.most_common(5))}")
