# Mechaniczna kontrola cytatów: pobiera każde źródło oznaczone jako „otwarte” i sprawdza,
# czy cytat podany w opisie rzeczywiście występuje w dokumencie.
# Uruchamiać: python -I sprawdz_cytaty.py <katalog_wynikow> <katalog_pobran> [plik_wyjsciowy]
import sys, json, glob, os, re, html, subprocess, hashlib, unicodedata, concurrent.futures as cf

sys.stdout.reconfigure(encoding='utf-8')
RES, DL = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else os.path.join(RES, 'kontrola_cytatow.json')
os.makedirs(DL, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'


def fetch(url):
    key = hashlib.sha1(url.encode()).hexdigest()[:16]
    path = os.path.join(DL, key + '.bin')
    hdr = os.path.join(DL, key + '.hdr')
    if not os.path.exists(path):
        r = subprocess.run(['curl', '-sS', '-L', '--max-time', '60', '--connect-timeout', '20', '-A', UA,
                            '-H', 'Accept-Language: pl,en;q=0.8', '-D', hdr, '-o', path, '--', url],
                           capture_output=True, text=True, errors='replace')
        if r.returncode != 0:
            if os.path.exists(path):
                os.remove(path)
            return None, 'curl: ' + (r.stderr or '').strip()[:120]
    try:
        heads = open(hdr, encoding='latin-1').read()
    except OSError:
        heads = ''
    codes = re.findall(r'^HTTP/\S+\s+(\d+)', heads, re.M)
    code = codes[-1] if codes else '?'
    data = open(path, 'rb').read()
    if code not in ('200', '?'):
        return None, 'HTTP ' + code
    if len(data) < 200:
        return None, 'pusta odpowiedź'
    if data[:5] == b'%PDF-':
        texts = []
        for flags in (['-layout'], []):
            r = subprocess.run(['pdftotext', *flags, '-enc', 'UTF-8', path, '-'], capture_output=True)
            texts.append(r.stdout.decode('utf-8', 'replace'))
        t = '\n'.join(texts)
        if len(t.strip()) < 200:
            return None, 'PDF bez warstwy tekstowej (skan?)'
        return t, 'pdf'
    m = re.search(rb'charset=["\']?([\w-]+)', data[:4000]) or re.search(r'charset=([\w-]+)', heads)
    enc = (m.group(1).decode() if m and isinstance(m.group(1), bytes) else (m.group(1) if m else 'utf-8'))
    try:
        t = data.decode(enc, 'strict')
    except (LookupError, UnicodeDecodeError):
        try:
            t = data.decode('utf-8', 'strict')
        except UnicodeDecodeError:
            t = data.decode('cp1250', 'replace')
    t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    return html.unescape(t), 'html'


def compact(s):
    s = unicodedata.normalize('NFKC', s).lower().replace('\u00ad', '')
    s = re.sub(r'-\s*\n\s*', '', s)            # dzielenie wyrazów w PDF
    return re.sub(r'[^0-9a-ząćęłńóśźż]+', '', s)


def quotes(opis):
    q = re.findall(r'„([^”]{8,})”', opis) or re.findall(r'"([^"]{8,})"', opis)
    return q


def check(text, opis):
    qs = quotes(opis)
    if not qs:
        return 'brak cytatu w opisie', 0.0
    ct = compact(text)
    best = 0.0
    for q in qs:
        segs = [compact(x) for x in re.split(r'…|\.\.\.|\[\.\.\.\]|\(\.\.\.\)|\[…\]|\(…\)', q)]
        segs = [x for x in segs if len(x) >= 10]
        if not segs:
            continue
        hit = sum(1 for x in segs if x in ct) / len(segs)
        if hit < 1:
            # przybliżenie: udział 4-wyrazowych okien cytatu obecnych w tekście
            words = re.findall(r'[0-9a-ząćęłńóśźż]+', unicodedata.normalize('NFKC', q).lower())
            if len(words) >= 4:
                wins = [''.join(words[i:i + 4]) for i in range(len(words) - 3)]
                hit = max(hit, sum(1 for x in wins if x in ct) / len(wins))
        best = max(best, hit)
    if best >= 0.999:
        return 'cytat znaleziony', best
    if best >= 0.6:
        return 'cytat znaleziony w przybliżeniu', best
    return 'cytatu nie znaleziono', best


jobs = []
for f in sorted(glob.glob(os.path.join(RES, 'uzup_zrodla_*_wynik.json')) + glob.glob(os.path.join(RES, 'kandydaci_*_wynik.json'))):
    d = json.load(open(f, encoding='utf-8'))
    for e in d['hasla'] if isinstance(d, dict) else d:
        for s in e.get('zrodla', []):
            if isinstance(s, dict) and s.get('otwarte') and s.get('url', '').startswith('http'):
                jobs.append((os.path.basename(f), e['en'], s))
urls = sorted({s['url'] for _, _, s in jobs})
print('źródeł otwartych:', len(jobs), '; unikalnych URL:', len(urls))
with cf.ThreadPoolExecutor(8) as ex:
    got = dict(zip(urls, ex.map(fetch, urls)))
out = []
for fn, en, s in jobs:
    text, info = got[s['url']]
    if text is None:
        res, score = 'nie udało się pobrać (' + info + ')', None
    else:
        res, score = check(text, s['opis'])
    out.append({'plik': fn, 'en': en, 'url': s['url'], 'rodzaj': s.get('rodzaj', ''), 'kontrola': res,
                'zgodnosc': score, 'opis': s['opis']})
json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print(collections.Counter(re.sub(r' \(.*', '', o['kontrola']) for o in out))
for o in out:
    if o['kontrola'] == 'cytatu nie znaleziono':
        print('  NIE:', o['en'], '|', o['url'][:80], '|', round(o['zgodnosc'], 2))
