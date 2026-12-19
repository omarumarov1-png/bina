import asyncio, json, os, edge_tts
L=json.load(open('../app/public/data/lemmas.json'))['lemmas']
OUT='../app/public/audio/w/'
SAY={3:'אֲדֹנָי',608:'אֱלֹהִים'}
sem=None
async def one(l):
    p=f"{OUT}{l['id']:03d}.mp3"
    if os.path.exists(p) and os.path.getsize(p)>500: return
    text=SAY.get(l['id'], l['ar'].replace('־',' '))
    async with sem:
        for t in range(4):
            try: await edge_tts.Communicate(text,'he-IL-AvriNeural',rate='-15%').save(p); return
            except Exception as e: await asyncio.sleep(2+t*3)
        print('FAIL',l['id'])
async def main():
    global sem; sem=asyncio.Semaphore(6)
    await asyncio.gather(*(one(l) for l in L))
asyncio.run(main()); print('done', len(os.listdir(OUT)))
