import json, os, time, urllib.request, urllib.parse
BOOKS=[("Genesis",50),("Exodus",40),("Leviticus",27),("Numbers",36),("Deuteronomy",34)]
V="english|The Holy Scriptures: A New Translation (JPS 1917)"
out={}
if os.path.exists('raw/jps1917.json'): out=json.load(open('raw/jps1917.json'))
for b,n in BOOKS:
    for c in range(1,n+1):
        k=f'{b}.{c}'
        if k in out: continue
        url=f'https://www.sefaria.org/api/v3/texts/{urllib.parse.quote(k)}?version={urllib.parse.quote(V)}'
        for t in range(4):
            try:
                d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'bina-builder/1.0'}),timeout=40)); break
            except Exception: time.sleep(3+t*3)
        out[k]=d['versions'][0]['text']; time.sleep(0.2)
    json.dump(out,open('raw/jps1917.json','w'),ensure_ascii=False)
print('chapters',len(out), sum(len(v) for v in out.values()),'verses')
