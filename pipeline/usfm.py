"""Minimal USFM reader: {chapter: {verse: text}}; a verse runs on over \\p, \\q, \\m … lines; headings, notes and cross-refs are dropped."""
import re
def read(path):
    B = {}; c = 0; v = None
    def cl(x):
        x = re.sub(r'\\f .*?\\f\*|\\x .*?\\x\*', '', x)
        x = re.sub(r'\\w ([^|\\]*)\|[^\\]*\\w\*', r'\1', x)
        x = re.sub(r'\\\+?\w+\*?', '', x)
        return re.sub(r'\s+', ' ', x).strip()
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        m = re.match(r'\\c (\d+)', line)
        if m: c = int(m.group(1)); B[c] = {}; v = None; continue
        if re.match(r'\\(s\d?|ms\d?|mt\d?|h|toc\d|id|ide|r|d|cl|rem|sp)\b', line):
            if line.startswith('\\d') and c: B[c].setdefault('d', cl(line[2:]))
            continue
        for part in re.split(r'(?=\\v \d)', line):
            m = re.match(r'\\v (\d+)(?:-(\d+))?\w* ?(.*)', part)
            if m and c:
                v = int(m.group(1)); B[c][v] = cl(m.group(3))
                if m.group(2): B[c].setdefault('ranges', []).append((v, int(m.group(2))))
            elif v and c and cl(part):
                B[c][v] = (B[c][v] + ' ' + cl(part)).strip()
    return B
