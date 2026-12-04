#!/usr/bin/env python3
"""Matches the functions of the program open in Ghidra (DEMO1.EXE) to the floppy program and to demo 2's symbols (BA2.EXE).
Method as floppy_match.py: instruction skeletons (tools/skel.py), candidates found by the first instructions at any offset.
Function sizes come from GhidraMCP (read-only). Output: re/demo1_match.txt. Usage: re/.venv/bin/python re/tools/demo_match.py"""
import collections, difflib, json, re, struct, sys, urllib.request
from pathlib import Path
RE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RE / 'tools'))
import skel

def image(p):
    d = p.read_bytes(); return d[struct.unpack_from('<14H', d)[4] * 16:]

def get(p): return urllib.request.urlopen('http://127.0.0.1:8089/' + p, timeout=30).read().decode('latin-1')

def lin(a): s, o = (int(x, 16) for x in a.split(':')); return (s - 0x1000) * 16 + o

demo = image(RE / 'demo' / 'DEMO1.EXE')
funcs = []
for m in re.finditer(r' at ([0-9a-f]{4}:[0-9a-f]{4})', get('list_functions')):
    b = re.search(r'Body: \w{4}:(\w{4}) - \w{4}:(\w{4})', get('get_function_by_address?address=' + m[1]))
    funcs.append((m[1], int(b[2], 16) - int(b[1], 16) + 1 if b else 0))
floppy = image(RE / 'floppy' / 'SHADOW.EXE')
ba2 = image(RE / 'demo' / 'DEMO2_BA2.EXE')
syms = {}
for line in (RE / 'demo' / 'BA2_symbols.txt').read_text().split('\n'):
    if line:
        a, _, n = line.split(' ', 2); s, o = (int(x, 16) for x in a.split(':')); syms[s * 16 + o] = n
flnames = {lin(r['addr']): r['addr'] for r in json.load(open(RE / 'floppy_functions.json'))}

def index(img):
    idx = collections.defaultdict(list)
    for o in range(min(len(img), 0x14000)): idx['|'.join(skel.tokens(img, o, 24)[:6])].append(o)
    return idx

targets = {'floppy': (floppy, index(floppy)), 'ba2': (ba2, index(ba2))}
rows = []
for a, size in funcs:
    sk = skel.tokens(demo, lin(a), size)
    row = [a, size]
    for key, (img, idx) in targets.items():
        best = (0, None)
        for c in idx.get('|'.join(sk[:6]), [])[:60]:
            t = skel.tokens(img, c, size + 80)
            r = max(difflib.SequenceMatcher(None, sk, t[:n], autojunk=False).ratio() for n in range(max(1, len(sk) - 2), len(sk) + 3))
            names = flnames if key == 'floppy' else syms
            if (r, c in names) > (best[0], best[1] in names): best = (r, c)
        row.append(best)
    rows.append(row)
out = []
cnt = collections.Counter()
for a, size, (fr, fo), (br, bo) in rows:
    cls = 'same' if fr == 1 else 'tweaked' if fr >= .9 else 'changed' if fr >= .6 else 'absent'
    cnt[cls] += 1
    out.append(f'{a} {size:5d} floppy {fr:.3f} {flnames.get(fo, "-"):10s} ba2 {br:.3f} {syms.get(bo, "-")}')
(RE / 'demo1_match.txt').write_text(f'{len(rows)} functions; against floppy: {dict(cnt)}\n' + '\n'.join(out) + '\n')
print(out and (RE / 'demo1_match.txt').read_text())
