"""Synodal (eBible russyn USFM) text for a TAHOT word's verse. Per Synodal chapter we use whichever numbering
(English/KJV or Hebrew) gives the same verse count; Psalms are moved to the LXX psalm numbers the Synodal follows."""
import glob, re, collections, usfm
TAN = ['Gen','Exo','Lev','Num','Deu','Jos','Jdg','1Sa','2Sa','1Ki','2Ki','Isa','Jer','Ezk','Hos','Jol','Amo','Oba','Jon','Mic','Nam','Hab','Zep','Hag','Zec','Mal',
       'Psa','Pro','Job','Sng','Rut','Lam','Ecc','Est','Dan','Ezr','Neh','1Ch','2Ch']
R = {re.search(r'\d+-(\w{3})russyn', f).group(1): usfm.read(f) for f in glob.glob('raw/russyn/*.usfm')}
def psalm(hc, hv):
    """Hebrew psalm ref -> Synodal (LXX numbering; verses counted as in Hebrew, titles included)."""
    if hc <= 8: return hc, hv
    if hc == 9: return 9, hv
    if hc == 10: return 9, hv + 21
    if hc <= 113: return hc - 1, hv
    if hc == 114: return 113, hv
    if hc == 115: return 113, hv + 8
    if hc == 116: return (114, hv) if hv <= 9 else (115, hv - 9)
    if hc <= 146: return hc - 1, hv
    if hc == 147: return (146, hv) if hv <= 11 else (147, hv - 11)
    return hc, hv
def _job(hc, hv, ec, ev):
    if ec == 40 and ev <= 5: return (39, 30 + ev)
    if ec == 40: return (40, ev - 5)
    if ec == 41 and ev <= 8: return (40, 19 + ev)
    if ec == 41: return (41, ev - 8)
    return False
FIX = {   # Hebrew (hc, hv) / English (ec, ev) -> Synodal (c, v); None = no separate Synodal verse
    'Jos': lambda hc, hv, ec, ev: ((5, 16) if hv == 1 else (6, hv - 1)) if hc == 6 else False,
    'Isa': lambda hc, hv, ec, ev: (None if hv == 23 else (3, hv - 1) if hv > 23 else False) if hc == 3 else False,
    'Sng': lambda hc, hv, ec, ev: (None if hv == 1 else (1, hv - 1)) if hc == 1 else False,
    'Job': _job,
}
def build(W):
    """-> {(b,hc,hv): (syn chapter, syn verse)} for books 6+"""
    eng = collections.defaultdict(set); heb = collections.defaultdict(set); refs = {}
    for w in W:
        if w['b'] < 6: continue
        eng[(w['b'], w['ec'])].add(w['ev']); heb[(w['b'], w['hc'])].add(w['hv']); refs.setdefault((w['b'], w['hc'], w['hv']), (w['ec'], w['ev']))   # first word's English ref
    out = {}
    for (b, hc, hv), (ec, ev) in refs.items():
        S = R[TAN[b-1].upper()]
        bk = TAN[b-1]
        if bk == 'Psa':
            if hc == 142: out[(b, hc, hv)] = None if hv == 1 else (141, hv - 1)   # Synodal leaves this title out of the count
            else: out[(b, hc, hv)] = psalm(hc, hv)
            continue
        fix = FIX.get(bk, lambda hc, hv, ec, ev: False)(hc, hv, ec, ev)
        if fix is not False: out[(b, hc, hv)] = fix; continue
        n = lambda c: len([k for k in S.get(c, {}) if isinstance(k, int)])
        if n(ec) == len(eng[(b, ec)]): out[(b, hc, hv)] = (ec, ev)
        elif n(hc) == len(heb[(b, hc)]): out[(b, hc, hv)] = (hc, hv)
        else: out[(b, hc, hv)] = (ec, ev)
    # two Hebrew verses on one Synodal verse: move the second to the next Synodal verse if that one is free, else note it
    used = set(); free = lambda b, c, v: text(b, c, v) and (b, c, v) not in used
    for k in sorted(out):
        t = out[k]
        if t is None: continue
        if (k[0],) + t in used:
            nxt = (t[0], t[1] + 1); out[k] = nxt if free(k[0], *nxt) else None
        if out[k]: used.add((k[0],) + out[k])
    return out
def text(b, c, v):
    S = R[TAN[b-1].upper()]; ch = S.get(c, {}); t = ch.get(v, '')
    if v == 1 and t and ch.get('d'): t = ch['d'] + ' ' + t   # psalm titles kept as \d in the USFM open verse 1 in print
    return t
