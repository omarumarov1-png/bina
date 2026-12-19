import json, collections, re
d=json.load(open('tahot_parsed.json')); W_ALL=d['words']; LX=d['lemmas']
W=[w for w in W_ALL if w['b']<=5]   # the 600 learning words stay ranked by the Torah alone (lemma id = rank = saved progress)
def base(l): m=re.match(r'H(\d+)',l or ''); return 'H'+m.group(1).lstrip('0') if m else (l or '?')
# verse keys: Hebrew numbering b:c:v (used for JPS); English numbering kept for Synodal
verses=collections.OrderedDict()
for i,w in enumerate(W):
    k=f"{w['b']}:{w['hc']}:{w['hv']}"
    v=verses.setdefault(k,{'eng':f"{w['b']}:{w['ec']}:{w['ev']}",'w':[]}); v['w'].append(i)
AFF=lambda b: b.startswith('H90')
freq=collections.Counter(base(w['lem']) for w in W if not AFF(base(w['lem'])))
info={}
for w in W:
    b=base(w['lem']); x=LX.get(w['lem'])
    if b not in info and x and w['lem'].startswith('H'): info[b]={'heb':x['heb'],'gloss':x['gloss'].replace('_',' ')}
for w in W:   # non-H codes (e.g. Os3m): use the word itself
    b=base(w['lem'])
    if b not in info: info[b]={'heb':''.join(w['segs']),'gloss':w['en']}
FAV=['1:1','5:6','2:20','3:19','4:6','1:2','1:3','1:12','1:28','1:22','1:15','1:17','5:5','5:4','5:30','5:31','5:32','5:33','5:34']
def score(k):
    b,c,v=map(int,k.split(':')); n=len(verses[k]['w']); bc=f'{b}:{c}'
    return (0 if 4<=n<=12 else (1 if n<=16 else 3), FAV.index(bc) if bc in FAV else 30, abs(n-8))
occ=collections.defaultdict(list)
for k,v in verses.items():
    for i in v['w']: occ[base(W[i]['lem'])].append(k)
out=[]
for rank,(b,c) in enumerate(freq.most_common(600),1):
    keys=sorted(set(occ[b]),key=score); ex=[]; used=set()
    for lim in (16,999):
        for k in keys:
            ch=k.rsplit(':',1)[0]
            if ch in used or len(verses[k]['w'])>lim: continue
            ex.append(k); used.add(ch)
            if len(ex)==3: break
        if len(ex)==3: break
    forms=collections.Counter(''.join(W[i]['segs']) for k in set(occ[b]) for i in verses[k]['w'] if base(W[i]['lem'])==b)
    gl=collections.Counter(W[i]['en'] for k in set(occ[b]) for i in verses[k]['w'] if base(W[i]['lem'])==b)
    out.append({'rank':rank,'key':b,'heb':info[b]['heb'],'gloss':info[b]['gloss'],'count':c,'forms':[f for f,_ in forms.most_common(3)],'en_glosses':gl.most_common(3),'examples':ex})
json.dump(out,open('lemmas_top600.json','w'),ensure_ascii=False,indent=1)
json.dump({k:v for k,v in verses.items()},open('verses_idx.json','w'))
tot=len(W); cum=0
for i,(l,c) in enumerate(freq.most_common(),1):
    cum+=c
    if i in (300,600): print(f'merged top {i}: {cum/tot:.1%}')
print('verses', len(verses))
