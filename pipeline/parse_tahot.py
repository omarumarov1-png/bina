import re, json, collections, unicodedata
# Tanakh order: Torah, Nevi'im, Ketuvim (book numbers 1-5 unchanged, so Torah chapters keep their ids)
TANAKH=['Gen','Exo','Lev','Num','Deu','Jos','Jdg','1Sa','2Sa','1Ki','2Ki','Isa','Jer','Ezk','Hos','Jol','Amo','Oba','Jon','Mic','Nam','Hab','Zep','Hag','Zec','Mal',
        'Psa','Pro','Job','Sng','Rut','Lam','Ecc','Est','Dan','Ezr','Neh','1Ch','2Ch']
BK={b:i+1 for i,b in enumerate(TANAKH)}
FILES=['raw/tahot_torah.txt','raw/tahot_Jos-Est.txt','raw/tahot_Job-Sng.txt','raw/tahot_Isa-Mal.txt']
CANT=re.compile('[֑-ֽ֯׀׃ׅׄ]')   # te'amim, meteg, paseq, sof pasuq, upper/lower dots
def clean(h): return CANT.sub('', h).replace('־','־')
words=[]; lemmas={}
import itertools
for line in itertools.chain.from_iterable(open(f,encoding='utf-8') for f in FILES):
    m=re.match(r'^([1-3]?[A-Z][a-z]+)\.(\d+)\.(\d+)(?:\((\d+)\.(\d+)\))?#(\d+)=(\S+)\t',line)
    if not m or m.group(1) not in BK: continue
    if not m: continue
    typ=m.group(7)
    if typ.startswith('X') or typ.startswith('K'): continue
    c=line.rstrip('\n').split('\t')
    heb, tr, en, ds, gram, exp = c[1], c[2], c[3], c[4], c[5], c[11] if len(c)>11 else ''
    b=BK[m.group(1)]; ec,ev=int(m.group(2)),int(m.group(3)); hc,hv=(int(m.group(4)),int(m.group(5))) if m.group(4) else (ec,ev)
    rawsegs=[clean(s).replace('\\','') for s in heb.split('/')]
    par=next((m.group(1) for m in [re.search(r'\s+([ספ])\s*$',rawsegs[-1])] if m),'')
    segs=[re.sub(r'\s+[ספ]\s*$','',x).strip() for x in rawsegs]; strongs=[re.sub(r'\\.*$','',s) for s in ds.split('/')]   # drop "\H9014" punctuation tags
    main=next((i for i,s in enumerate(strongs) if s.startswith('{')), None)
    lem=re.match(r'\{([^}]+)\}',strongs[main]).group(1) if main is not None else None
    strongs=[x.strip('{}') for x in strongs]
    # lemma form + gloss from expanded tags: {H7225G=רֵאשִׁית=: beginning»first:1_beginning}
    if lem and lem not in lemmas:
        mm=re.search(r'\{'+re.escape(lem)+r'=([^=]+)=([^}]*)\}', exp)
        if mm:
            g=mm.group(2).lstrip(': ').split('»')[0].split(':')[0].strip()
            lemmas[lem]={'heb':clean(mm.group(1)),'gloss':g}
    words.append({'n':int(m.group(6)),'b':b,'ec':ec,'ev':ev,'hc':hc,'hv':hv,'segs':segs,'strongs':strongs,'main':main,'lem':lem,'tr':tr,'en':en.replace('/',' ').strip(),'gram':gram,'par':par})
words.sort(key=lambda w:(w['b'],w['hc'],w['hv'],w['n']))   # Hebrew order (TAHOT lines follow English numbering)
json.dump({'words':words,'lemmas':lemmas},open('tahot_parsed.json','w'),ensure_ascii=False)
freq=collections.Counter(w['lem'] for w in words if w['lem'])
tot=len(words); print('words',tot,'with lemma',sum(freq.values()),'lemmas',len(freq))
cum=0
for i,(l,c) in enumerate(freq.most_common(),1):
    cum+=c
    if i in (10,50,100,200,300,500,600,1000): print(f'top {i}: {cum/tot:.1%}')
print([(lemmas.get(l,{}).get('heb'),lemmas.get(l,{}).get('gloss'),c) for l,c in freq.most_common(25)])
aff=collections.Counter()
for w in words:
    for i,s in enumerate(w['strongs']):
        if i!=w['main']: aff[s]+=1
print('affix strongs', aff.most_common(20))
