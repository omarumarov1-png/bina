# Builds the app's static data from TAHOT (STEPBible, CC BY) + Synodal (PD) + JPS 1917 (PD, via Sefaria).
# Whole Tanakh; the Torah keeps chapter ids 1-187 and word ids 1-600 (saved progress), books 6-39 follow.
import json, re, collections, unicodedata, synmap
OUT='../app/public/data/'
d=json.load(open('tahot_parsed.json')); W=d['words']
L=json.load(open('lemmas_top600.json'))+json.load(open('lemmas_extra200.json'))
G={}
for line in open('glosses.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('|'); G[int(p[0])]=p
for line in open('glosses_extra.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('|'); G[int(p[0])]=p
syn=json.load(open('raw/ru_synodal.json',encoding='utf-8-sig')); jps=json.load(open('raw/jps1917.json'))
BOOKS=[('Genesis','Бытие','Берешит','בְּרֵאשִׁית'),('Exodus','Исход','Шмот','שְׁמוֹת'),('Leviticus','Левит','Ваикра','וַיִּקְרָא'),('Numbers','Числа','Бемидбар','בְּמִדְבַּר'),('Deuteronomy','Второзаконие','Дварим','דְּבָרִים'),
 ('Joshua','Иисус Навин','Йеошуа','יְהוֹשֻׁעַ'),('Judges','Судьи','Шофтим','שֹׁפְטִים'),('1 Samuel','1 Царств','Шмуэль I','שְׁמוּאֵל א'),('2 Samuel','2 Царств','Шмуэль II','שְׁמוּאֵל ב'),
 ('1 Kings','3 Царств','Млахим I','מְלָכִים א'),('2 Kings','4 Царств','Млахим II','מְלָכִים ב'),('Isaiah','Исаия','Йешаяу','יְשַׁעְיָהוּ'),('Jeremiah','Иеремия','Ирмеяу','יִרְמְיָהוּ'),
 ('Ezekiel','Иезекииль','Йехезкель','יְחֶזְקֵאל'),('Hosea','Осия','Ошеа','הוֹשֵׁעַ'),('Joel','Иоиль','Йоэль','יוֹאֵל'),('Amos','Амос','Амос','עָמוֹס'),('Obadiah','Авдий','Овадья','עֹבַדְיָה'),
 ('Jonah','Иона','Йона','יוֹנָה'),('Micah','Михей','Миха','מִיכָה'),('Nahum','Наум','Нахум','נַחוּם'),('Habakkuk','Аввакум','Хавакук','חֲבַקּוּק'),('Zephaniah','Софония','Цфанья','צְפַנְיָה'),
 ('Haggai','Аггей','Хагай','חַגַּי'),('Zechariah','Захария','Зхарья','זְכַרְיָה'),('Malachi','Малахия','Малахи','מַלְאָכִי'),
 ('Psalms','Псалмы','Теилим','תְּהִלִּים'),('Proverbs','Притчи','Мишлей','מִשְׁלֵי'),('Job','Иов','Иов','אִיּוֹב'),('Song of Songs','Песнь песней','Шир а-Ширим','שִׁיר הַשִּׁירִים'),
 ('Ruth','Руфь','Рут','רוּת'),('Lamentations','Плач Иеремии','Эйха','אֵיכָה'),('Ecclesiastes','Екклесиаст','Коэлет','קֹהֶלֶת'),('Esther','Есфирь','Эстер','אֶסְתֵּר'),
 ('Daniel','Даниил','Даниэль','דָּנִיֵּאל'),('Ezra','Ездра','Эзра','עֶזְרָא'),('Nehemiah','Неемия','Нехемья','נְחֶמְיָה'),('1 Chronicles','1 Паралипоменон','Диврей а-Ямим I','דִּבְרֵי הַיָּמִים א'),
 ('2 Chronicles','2 Паралипоменон','Диврей а-Ямим II','דִּבְרֵי הַיָּמִים ב')]
JPSN=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','I Samuel','II Samuel','I Kings','II Kings','Isaiah','Jeremiah','Ezekiel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi',
 'Psalms','Proverbs','Job','Song of Songs','Ruth','Lamentations','Ecclesiastes','Esther','Daniel','Ezra','Nehemiah','I Chronicles','II Chronicles']
PAR_RU='Берешит Ноах Лех-Леха Ваера|Хаей Сара|Толдот Ваеце Ваишлах Ваешев Микец Ваигаш Ваехи Шмот Ваэра Бо Бешалах Итро Мишпатим Трума Тецаве|Ки Тиса|Ваякгель Пкудей Ваикра Цав Шмини Тазриа Мецора|Ахарей Мот|Кдошим Эмор Беар Бехукотай Бемидбар Насо Беаалотха Шлах Корах Хукат Балак Пинхас Матот Масэй Дварим Ваэтханан Экев Рээ Шофтим|Ки Теце|Ки Таво|Ницавим Ваелех Аазину|Ве-Зот а-Браха'
par_ru=[]
for tok in PAR_RU.split(' '):
    par_ru += [x for x in tok.split('|')] if '|' in tok else [tok]
# tokens like "Ваера|Хаей Сара|Толдот" were split on spaces first: rebuild properly
par_ru=[]; buf=PAR_RU
for part in re.findall(r'[^|]+',buf):
    pass
names=re.split(r'\|',PAR_RU)   # segments separated by | contain space-separated single-word names, except multiword ones at boundaries
par_ru=[]
for i,seg in enumerate(names):
    words=seg.split(' ')
    if i%2==1: par_ru.append(seg)       # odd segments are the multi-word names
    else: par_ru+= [w for w in words if w]
assert len(par_ru)==54, len(par_ru)
def base(l): m=re.match(r'H(\d+)',l or ''); return 'H'+m.group(1).lstrip('0') if m else (l or '?')
rank={x['key']:x['rank'] for x in L}
# translit: syllables split by '.', stressed syllable capitalised → lowercase + acute
ACU={'a':'á','e':'é','i':'í','o':'ó','u':'ú'}
def tl_seg(s):
    out=[]; sy=s.split('.'); up=[i for i,x in enumerate(sy) if any(c.isupper() for c in x)]
    stressed=sy[up[-1]] if up else None
    for i,syl in enumerate(sy):
        syl=syl if not (up and i!=up[-1]) else syl.lower()
        if up and i==up[-1]:
            syl=syl.lower(); syl=re.sub(r'[aeiou]',lambda m: ACU[m.group(0)],syl,count=1)
        out.append(syl)
    return ''.join(out).replace("'",'').replace('’','')
def translit(tr, main):
    segs=tr.split('/'); m=main if main is not None else 0
    t=''
    for i,x in enumerate(segs):
        x=x.strip('-')
        if not x: continue
        if i>0 and segs[i-1].strip('-') in ('va','vai','va.') and t.endswith('va-') :
            t=t[:-1]; x=re.sub(r'^[iy]\.?','y',x)        # vav-consecutive: va + yyómer -> vayómer
        t+=tl_seg(x)+('-' if i<m else '')   # hyphen only after prefixes; suffixes attach
    return t.strip('-')
AFFX={'H9001':'vay','H9002':'ve','H9009':'ha','H9003':'be','H9005':'le','H9006':'mi','H9004':'ke','H9008':'hq','H9011':'dir',
      'H9020':'i','H9030':'i','H9021':'kha','H9031':'kha','H9023':'o','H9033':'o','H9024':'ah','H9034':'ah','H9025':'nu','H9035':'nu','H9026':'khem','H9036':'khem','H9028':'hem','H9038':'hem'}
# chapters (Hebrew numbering), global index s
chap={}; order=[]
for i,w in enumerate(W):
    k=(w['b'],w['hc'])
    if k not in chap: chap[k]=len(order)+1; order.append(k)
verses=collections.OrderedDict()
for i,w in enumerate(W):
    s=chap[(w['b'],w['hc'])]; key=f"{s}:{w['hv']}"
    v=verses.setdefault(key,{'s':s,'a':w['hv'],'b':w['b'],'hc':w['hc'],'eng':(w['b'],w['ec'],w['ev']),'w':[]})
    yhwh=base(w['lem'])=='H3068'; yhwh2=base(w['lem'])=='H3069'   # H3069: the Name read as Elohim (after Adonai)
    affs=[AFFX[s_] for j,s_ in enumerate(w['strongs']) if j!=w['main'] and s_ in AFFX]
    tr=translit(w['tr'],w['main'])
    en=w['en'].replace('  ',' ')
    if yhwh:
        segs_tr=[x for x in w['tr'].split('/') if x]; pre='-'.join(tl_seg(x) for x in segs_tr[:-1]); tr=(pre+'-' if pre else '')+'adonái'
        en=en.replace('Yahweh','the LORD')
    if yhwh2:
        segs_tr=[x for x in w['tr'].split('/') if x]; pre='-'.join(tl_seg(x) for x in segs_tr[:-1]); tr=(pre+'-' if pre else '')+'elohím'
        en=en.replace('Yahweh','GOD')
    if w.get('par'): v['p']=w['par']
    v['w'].append([''.join(w['segs']), tr, en, rank.get(base(w['lem']),0), ','.join(dict.fromkeys(affs)), w['segs'], [AFFX.get(x,'') for x in w['strongs']]])
def syn_get(b,c,v):
    try: return syn[b-1]['chapters'][c-1][v-1]
    except IndexError: return ''
SYNMAP=synmap.build(W)
NOTE_RU='(в Синодальном переводе этот стих входит в соседний)'
def syn_ru(b,ec,ev,hc,hv):
    if b>5:
        t=SYNMAP.get((b,hc,hv))
        return synmap.text(b,*t) if t else NOTE_RU
    # Synodal versification differs from the KJV-style English refs TAHOT gives in a few places
    if b==4 and (hc,hv)==(25,19): return 'После сего поражения'
    if b==4 and (hc,hv)==(26,1): return syn_get(4,26,1).replace('После сего поражения сказал','Сказал',1)
    if b==4 and ec==12 and ev==16: return syn_get(4,13,1)
    if b==4 and ec==13: return syn_get(4,13,ev+1)
    if b==4 and ec==29 and ev==40: return syn_get(4,30,1)
    if b==4 and ec==30: return syn_get(4,30,ev+1)
    if b==3 and ec==14 and ev in (55,56,57):
        a,bb=syn_get(3,14,55).split(' и об опухоли',1)
        return {55:a.rstrip(', '),56:'и об опухоли'+bb,57:syn_get(3,14,56)}[ev]
    return syn_get(b,ec,ev)
def jps_en(b,c,a):
    if b==4 and (c,a)==(25,19): return 'And it came to pass after the plague,'
    if b==4 and (c,a)==(26,1): return jps['Numbers.26'][0].replace('And it came to pass after the plague, that the','The',1)
    ch=jps.get(f"{JPSN[b-1]}.{c}",[])
    # Decalogue: JPS joins 4 short commandments into one verse (Ex 20:13 / Deut 5:17); TAHOT keeps them apart
    for (bb,cc,first) in ((2,20,13),(5,5,17)):
        if b==bb and c==cc and a>=first:
            if a<first+4:
                parts=[x.strip() for x in re.split(r'(?<=[.;])\s+',strip(ch[first-1])) if x.strip()]
                return parts[a-first] if len(parts)==4 else (strip(ch[first-1]) if a==first else '')
            a-=3
    try: return strip(ch[a-1])
    except IndexError: return ''
strip=lambda h: re.sub(r'<[^>]+>','',h).strip()
for k,v in verses.items():
    b,ec,ev=v['eng']
    v['ru']=syn_ru(b,ec,ev,v['hc'],v['a'])
    v['en']=jps_en(b,v['hc'],v['a'])
miss=[k for k,v in verses.items() if not v['ru'] or not v['en']]; print('verses',len(verses),'missing tr',len(miss),miss[:5])
pack=lambda v,full=False: {'a':v['a'],'w':[x[:5] for x in v['w']],'ru':v['ru'],'en':v['en'],**({'p':v['p']} if v.get('p') else {})}
# chapter files
bych=collections.defaultdict(list)
for k,v in verses.items(): bych[v['s']].append(v)
for s,vs in bych.items(): json.dump({'v':[pack(v) for v in vs]},open(f'{OUT}ch/{s:03d}.json','w'),ensure_ascii=False,separators=(',',':'))
# chapter meta + books + parashot
chapters=[{'s':chap[k],'b':k[0],'c':k[1],'verses':len(bych[chap[k]])} for k in order]
par=json.load(open('raw/parashot.json'))
BK={b[0]:i+1 for i,b in enumerate(BOOKS)}
plist=[]
for i,p in enumerate(par):
    m=re.match(r'(\w+) (\d+):(\d+)-(?:(\d+):)?(\d+)$',p['ref']); b=BK[m.group(1)]
    c2=int(m.group(4) or m.group(2))
    plist.append({'n':i+1,'b':b,'en':p['en'],'ru':par_ru[i],'he':p['he'],'from':[chap[(b,int(m.group(2)))],int(m.group(3))],'to':[chap[(b,c2)],int(m.group(5))]})
books=[{'b':i+1,'en':x[0],'ru':x[1],'tr':x[2],'he':x[3],'chapters':[c['s'] for c in chapters if c['b']==i+1]} for i,x in enumerate(BOOKS)]
json.dump({'books':books,'chapters':chapters,'parashot':plist},open(OUT+'books.json','w'),ensure_ascii=False,separators=(',',':'))
# lemmas
POS=lambda g: 'Np' if g.startswith('Np') else g[:1]
posof=collections.defaultdict(collections.Counter); posT=collections.defaultdict(collections.Counter)
for w in W:
    if w['main'] is None: continue
    g=w['gram'].split('/')[w['main']] if len(w['gram'].split('/'))>w['main'] else ''
    if g.startswith('H'): g=g[1:]
    posof[base(w['lem'])][POS(g)]+=1
    if w['b']<=5: posT[base(w['lem'])][POS(g)]+=1
tcount=collections.Counter(base(w['lem']) for w in W)
lemmas=[]; counts=[]
examples={}
def vkey(k): b,c,v=map(int,k.split(':')); return f"{chap[(b,c)]}:{v}"
for x in L:
    r=x['rank']; g=G[r]; he=g[3] if len(g)>3 and g[3] else x['heb']
    exk=[vkey(k) for k in x['examples']]
    if r>600: he=he.split(',')[0].strip().rstrip('־')
    lemmas.append({'id':r,'ar':he,'pos':(posT if r<=600 else posof)[x['key']].most_common(1)[0][0],'count':tcount[x['key']],'ru':g[1],'en':g[2],'forms':[f for f in x['forms'] if f!=he][:3],'ex':exk})
    counts.append(tcount[x['key']])
    for k in exk: examples[k]=pack(verses[k])
# affixes ("keys")
AF=[('ve','pre','וְ','и','and'),('vay','pre','וַ','и (в повествовании: «и сказал»)','and (narrative: “and he said”)'),('ha','pre','הַ','определённый артикль («этот»)','the'),('be','pre','בְּ','в, с помощью','in, with'),('le','pre','לְ','к, для','to, for'),
    ('mi','pre','מִ','из, от','from'),('ke','pre','כְּ','как','like, as'),('hq','pre','הֲ','ли? (вопрос)','question marker'),('dir','suf','־ָה','направление: «в сторону…»','direction: “-ward”'),
    ('i','suf','◌ִי','мой; меня, мне','my; me'),('kha','suf','־ךָ','твой; тебя, тебе','your; you (m.)'),('o','suf','־וֹ','его; ему','his; him'),('ah','suf','־הָ','её; ей','her'),
    ('nu','suf','־נוּ','наш; нас, нам','our; us'),('khem','suf','־כֶם','ваш; вас, вам','your; you (pl.)'),('hem','suf','־ם','их; им','their; them')]
LESS=[['ve','vay','ha','be','le'],['mi','ke','hq','dir'],['i','kha','o','ah'],['nu','khem','hem']]
FAV=[(1,1),(5,6),(2,20),(1,2),(1,3),(5,5),(2,3),(1,12)]
def vscore(k):
    v=verses[k]; n=len(v['w']); fav=(v['b'],v['hc'])
    return (0 if 4<=n<=11 else 1 if n<=15 else 3, FAV.index(fav) if fav in FAV else 20, n)
occ=collections.defaultdict(list); cnt=collections.Counter()
for k,v in verses.items():
    for wi,w in enumerate(v['w']):
        for si,a in enumerate(w[6]):
            if a: occ[a].append((k,wi,si)); cnt[a]+=1
items=[]
for idn,kind,ar,ru,en in AF:
    ex=[]; used=set()
    for k,wi,si in sorted(occ[idn],key=lambda t: vscore(t[0])):
        ch=k.split(':')[0]
        if ch in used: continue
        w=verses[k]['w'][wi]
        if len(w[5])<2: continue
        ex.append({'k':k,'wi':wi,'segs':w[5],'hi':si}); used.add(ch)
        if len(ex)==3: break
    for e in ex: examples[e['k']]=pack(verses[e['k']])
    items.append({'id':idn,'kind':kind,'ar':ar,'ru':ru,'en':en,'count':cnt[idn],'ex':ex})
json.dump({'items':items,'lessons':LESS},open(OUT+'affixes.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'lemmas':lemmas,'counts':counts,'totalWords':len(W)},open(OUT+'lemmas.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(examples,open(OUT+'examples.json','w'),ensure_ascii=False,separators=(',',':'))
stats=[]
for c in chapters:
    cc=collections.Counter(w[3] for v in bych[c['s']] for w in v['w'] if w[3])
    stats.append({'t':sum(len(v['w']) for v in bych[c['s']]),'c':dict(cc)})
json.dump(stats,open(OUT+'chapter_stats.json','w'),separators=(',',':'))
print('chapters',len(chapters),'lemmas',len(lemmas),'examples',len(examples),'affix counts',{i['id']:i['count'] for i in items})
print('sample', verses['1:1:1' if False else list(verses)[0]]['w'][:3])
