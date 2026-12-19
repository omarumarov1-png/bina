# 200 words beyond the Torah-600, ranked by frequency in the whole Tanakh (ids 601-800), with Tanakh example verses.
import json, collections, re
d=json.load(open('tahot_parsed.json')); W=d['words']; LX=d['lemmas']
base=lambda l: 'H'+re.match(r'H(\d+)',l).group(1).lstrip('0') if l and re.match(r'H(\d+)',l) else (l or '?')
top=[x['key'] for x in json.load(open('lemmas_top600.json'))]; TOP=set(top)
freq=collections.Counter(base(w['lem']) for w in W if not base(w['lem']).startswith('H90'))
ex=[k for k,_ in freq.most_common() if k not in TOP][:200]
info={}
for w in W:
    b=base(w['lem']); x=LX.get(w['lem'])
    if b not in info and x: info[b]=x['heb'].split(',')[0].strip().rstrip('־')
verses=collections.OrderedDict()
for i,w in enumerate(W): verses.setdefault(f"{w['b']}:{w['hc']}:{w['hv']}",[]).append(i)
occ=collections.defaultdict(set)
for k,ix in verses.items():
    for i in ix: occ[base(W[i]['lem'])].add(k)
FAVB=[27,12,28,9,10,31,19]   # Psalms, Isaiah, Proverbs, Samuel, Ruth, Jonah first
def score(k):
    b,c,v=map(int,k.split(':')); n=len(verses[k])
    return (0 if 4<=n<=12 else (1 if n<=16 else 3), FAVB.index(b) if b in FAVB else 9, abs(n-8), b, c, v)
out=[]
for r,key in enumerate(ex,601):
    keys=sorted(occ[key],key=score); exs=[]; used=set()
    for k in keys:
        ch=k.rsplit(':',1)[0]
        if ch in used or len(verses[k])>16: continue
        exs.append(k); used.add(ch)
        if len(exs)==3: break
    forms=collections.Counter(''.join(W[i]['segs']) for k in occ[key] for i in verses[k] if base(W[i]['lem'])==key)
    out.append({'rank':r,'key':key,'heb':info[key],'count':freq[key],'forms':[f for f,_ in forms.most_common(4)],'examples':exs})
json.dump(out,open('lemmas_extra200.json','w'),ensure_ascii=False,indent=1)
print(len(out), out[0], out[-1]['heb'], sum(len(x['examples'])<3 for x in out))
