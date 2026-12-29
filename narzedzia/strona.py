# Buduje dane strony glosariusza (GitHub Pages, katalog docs/): docs/dane/glosariusz.json i docs/dane/decyzje.json.
# Użycie: python narzedzia/strona.py
# Kolejność po nowym eksporcie z Transifex: kolejka_decyzji.py, uzycia.py (tworzy docs/dane/uzycie/*.json), buduj.py, strona.py.
# Sama strona (docs/index.html, docs/styl.css, docs/app.js) jest pisana ręcznie i czyta te pliki.
import json, os, sys, collections

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DANE = os.path.join(ROOT, 'dane')
WWW = os.path.join(ROOT, 'docs', 'dane')


def wczytaj(nazwa):
    return json.load(open(os.path.join(DANE, nazwa), encoding='utf-8'))


def zapisz(nazwa, obiekt):
    os.makedirs(WWW, exist_ok=True)
    with open(os.path.join(WWW, nazwa), 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obiekt, ensure_ascii=False, separators=(',', ':')))


g = wczytaj('glosariusz.json')
uz = wczytaj('uzycia_indeks.json')            # tworzy go narzedzia/uzycia.py
kol = wczytaj('kolejka_decyzji.json')         # tworzy go narzedzia/kolejka_decyzji.py

BEZ_ZMIAN = ('bez zmian', 'nowe')


def podstawa(zrodla):
    """Na czym opiera się propozycja: sprawdzony cytat, źródło niesprawdzone, źródło nieotwarte albo sama praktyka Transifex."""
    if not zrodla:
        return 'brak'
    if all('Transifex' in z for z in zrodla):
        return 'transifex'
    razem = ' '.join(zrodla)
    if 'otwarto i sprawdzono' in razem:
        return 'cytat'
    return 'niezweryfikowane' if 'NIEZWERYFIKOWANE' in razem else 'niesprawdzone'


hasla = []
for h in g['hasla']:
    u = uz[h['en']]
    assert os.path.exists(os.path.join(WWW, 'uzycie', u['slug'] + '.json')), 'brak danych użyć, uruchom uzycia.py: ' + h['en']
    zm = h['zmiana_w_qgis'].strip()
    hasla.append({
        's': u['slug'], 'en': h['en'], 'kat': h['kategoria'], 'def': h['definicja'], 'pl': h['propozycja_pl'],
        'alt': h['alternatywy'], 'dzis': h['obecnie_w_qgis'], 'zmiana': '' if zm.lower().rstrip('.').startswith(BEZ_ZMIAN) and len(zm) < 12 else zm,
        'roz': h['rozbieznosc'], 'doPoprawy': h['teksty_do_poprawy'], 'pew': h['pewnosc'], 'st': h['status'],
        'uwagi': h['uwagi'], 'zrodla': h['zrodla'], 'podstawa': podstawa(h['zrodla']), 'decyzja': h['decyzja_grupy'], 'uwagiGrupy': h['uwagi_grupy'], 'n': u['tekstow']})
hasla.sort(key=lambda x: x['en'].lower())
assert len({x['s'] for x in hasla}) == len(hasla)

kat = collections.Counter(x['kat'] for x in hasla)
zapisz('glosariusz.json', {
    'eksport': kol['eksport'], 'tekstowWEksporcie': kol['tekstow'],
    'kategorie': sorted(kat.items(), key=lambda kv: kv[0].lower()),
    'hasla': hasla})
zapisz('decyzje.json', kol)
print(f"strona: {len(hasla)} haseł, {len(kol['decyzje'])} decyzji, eksport {kol['eksport']}")
