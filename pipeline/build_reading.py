# Reading practice data for Bina («Чтение»): easy real Torah words + short verses, with the
# STEPBible TAHOT transliteration already in the chapter files (nothing is invented here).
# Output: app/public/data/reading.json and the list of texts to voice (reading_tts.json).
import json, glob, re, collections
ROOT = '../app/public/'
CH = sorted(glob.glob(ROOT + 'data/ch/*.json'))
books = json.load(open(ROOT + 'data/books.json'))
lemmas = {l['id']: l for l in json.load(open(ROOT + 'data/lemmas.json'))['lemmas']}
LET = re.compile('[א-ת]')
OK = re.compile('^[א-ת֑-ׇ]+$')
NAME = re.compile('יהוה')

def clean_en(g):
    g = re.sub(r'<[^>]*>', '', g); g = re.sub(r'[\[\]]', '', g)
    return re.sub(r'\s+', ' ', g).strip(' ,;')

chapters = {}   # s -> verses
for f in CH:
    s = int(f[-8:-5]); chapters[s] = json.load(open(f))['v']

# ---- easy words: the most frequent pointed forms, graded by number of letters -------------
forms = collections.Counter(); info = {}
for s, vs in chapters.items():
    for v in vs:
        for w in v['w']:
            h = w[0].rstrip('־')
            if not OK.match(h) or NAME.search(''.join(LET.findall(h))): continue
            en = clean_en(w[2])
            if not en or en[0].isupper() and not en.startswith('God'): continue   # skip proper names
            if not re.match(r"^[a-zA-Zàáéíóúâêîôûäëïöü'\-]+$", w[1]): continue
            forms[h] += 1
            info.setdefault(h, collections.Counter())[(w[1], en, w[3], w[4])] += 1
def level(h, aff):
    n = len(LET.findall(h))
    if aff: return 4 if n <= 5 else None
    return {2: 1, 3: 2, 4: 3}.get(n)
PLAN = {1: 3, 2: 5, 3: 4, 4: 4}   # lessons per level, 8 words each
PER = 8
byLevel = collections.defaultdict(list); seenTl = set()
for h, n in forms.most_common():
    (tl, en, rank, aff), _ = info[h].most_common(1)[0]
    lv = level(h, aff)
    if not lv or len(byLevel[lv]) >= PLAN[lv] * PER or tl in seenTl: continue
    seenTl.add(tl)
    L = lemmas.get(rank) if rank else None
    ru = L['ru'] if L else ''
    base = L['ar'].rstrip('־') if L and L['ar'].rstrip('־') != h else ''   # dictionary form when this is an inflected form
    byLevel[lv].append({'h': h, 'tl': tl, 'en': en, 'ru': ru, 'b': base, 'n': n})
lessons = []
for lv in sorted(byLevel):
    ws = byLevel[lv]
    for i in range(0, len(ws) - PER + 1, PER): lessons.append({'lv': lv, 'w': ws[i:i + PER]})

# ---- verses: a few famous ones + the shortest verses of the Torah ------------------------------
def sOf(b, c): return next(x['s'] for x in books['chapters'] if x['b'] == b and x['c'] == c)
FAMOUS = [(1, 1, 1, 'Начало Торы', 'The first verse'), (1, 1, 3, '«Да будет свет»', '“Let there be light”'),
          (2, 3, 14, '«Я есмь Сущий»', '“I am who I am”'), (2, 15, 11, '«Кто как Ты»', '“Who is like You”'),
          (3, 19, 2, '«Святы будьте»', '“You shall be holy”'), (3, 19, 18, '«Люби ближнего своего»', '“Love your neighbour”'),
          (4, 6, 24, 'Благословение коэнов · 1', 'Priestly blessing · 1'), (4, 6, 25, 'Благословение коэнов · 2', 'Priestly blessing · 2'),
          (4, 6, 26, 'Благословение коэнов · 3', 'Priestly blessing · 3'), (5, 6, 4, '«Шма, Исраэль»', '“Hear, O Israel”'),
          (5, 6, 5, '«Люби Господа»', '“Love the LORD”'), (5, 16, 20, '«Правды, правды ищи»', '“Justice, justice pursue”')]
def verse(s, a):
    v = next(x for x in chapters[s] if x['a'] == a)
    return {'k': f'{s}:{a}', 'w': [w[:4] for w in v['w']], 'ru': v.get('ru', ''), 'en': v.get('en', '')}
famous = [{**verse(sOf(b, c), a), 'tru': ru, 'ten': en} for b, c, a, ru, en in FAMOUS]
fk = {v['k'] for v in famous}
short = []
for s, vs in chapters.items():
    for v in vs:
        n = len(v['w'])
        if 3 <= n <= 6 and f"{s}:{v['a']}" not in fk: short.append((n, s, v['a']))
short = [verse(s, a) for n, s, a in sorted(short)[:40]]
short.sort(key=lambda v: tuple(map(int, v['k'].split(':'))))

# ---- audio: one file per distinct word, one per verse -------------------------------------------
say = lambda h: re.sub('יְהוָה|יְהֹוָה|יהוה', 'אֲדֹנָי', h).replace('־', ' ').strip()
words = {}
def wid(h):
    h = h.rstrip('־')
    if h not in words: words[h] = len(words) + 1
    return words[h]
for L in lessons:
    for w in L['w']: w['a'] = wid(w['h'])
for v in famous + short:
    v['wa'] = [wid(w[0]) for w in v['w']]
verses = {v['k']: i + 1 for i, v in enumerate(famous + short)}
for v in famous + short: v['va'] = verses[v['k']]
json.dump({'lessons': lessons, 'famous': famous, 'short': short}, open(ROOT + 'data/reading.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump({'w': {str(i): say(h) for h, i in words.items()},
           'v': {str(i): say(' '.join(w[0] for w in next(x for x in famous + short if x['k'] == k)['w'])) for k, i in verses.items()}},
          open('reading_tts.json', 'w'), ensure_ascii=False, indent=0)
print('lessons', len(lessons), collections.Counter(L['lv'] for L in lessons), 'famous', len(famous), 'short', len(short), 'word audio', len(words), 'verse audio', len(verses))
for L in lessons[:16:3]: print(L['lv'], [(w['h'], w['tl'], w['ru'] or w['en']) for w in L['w']])
for v in famous[:3] + short[:3]: print(v['k'], ' '.join(w[1] for w in v['w']))
