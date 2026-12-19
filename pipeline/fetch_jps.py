import json, os, time, urllib.request, urllib.parse
BOOKS=[("Genesis",50),("Exodus",40),("Leviticus",27),("Numbers",36),("Deuteronomy",34),("Joshua",24),("Judges",21),("I Samuel",31),("II Samuel",24),("I Kings",22),("II Kings",25),
 ("Isaiah",66),("Jeremiah",52),("Ezekiel",48),("Hosea",14),("Joel",4),("Amos",9),("Obadiah",1),("Jonah",4),("Micah",7),("Nahum",3),("Habakkuk",3),("Zephaniah",3),("Haggai",2),("Zechariah",14),("Malachi",3),
 ("Psalms",150),("Proverbs",31),("Job",42),("Song of Songs",8),("Ruth",4),("Lamentations",5),("Ecclesiastes",12),("Esther",10),("Daniel",12),("Ezra",10),("Nehemiah",13),("I Chronicles",29),("II Chronicles",36)]
V="english|The Holy Scriptures: A New Translation (JPS 1917)"
out={}
if os.path.exists('raw/jps1917.json'): out=json.load(open('raw/jps1917.json'))
for b,n in BOOKS:
    for c in range(1,n+1):
        k=f'{b}.{c}'
        if k in out: continue
        url=f'https://www.sefaria.org/api/v3/texts/{urllib.parse.quote(k)}?version={urllib.parse.quote(V)}'
        d=None
        for t in range(4):
            try:
                d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'bina-builder/1.0'}),timeout=40)); break
            except Exception: time.sleep(3+t*3)
        try: out[k]=d['versions'][0]['text']
        except Exception: print('FAIL',k); continue
        time.sleep(0.2)
        if len(out)%25==0: json.dump(out,open('raw/jps1917.json','w'),ensure_ascii=False)
    json.dump(out,open('raw/jps1917.json','w'),ensure_ascii=False)
print('chapters',len(out), sum(len(v) for v in out.values()),'verses')
