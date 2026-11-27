#!/usr/bin/env python3
"""Compares the script opcode handler tables of the CD and the floppy program, slot by slot.
Tables: CD `DS:43B8` (data segment 27C4), floppy `DS:38A6` (data segment 213A); 104 far pointers each (4 bytes: offset, segment).
Each handler is cut at the next known function start (ledger / Ghidra list) or handler start and reduced to a normalised skeleton (tools/skel.py).
Output: re/floppy_opcodes.txt (and prints the summary). Usage: re/.venv/bin/python re/tools/floppy_opcodes.py"""
import json, struct, sys, difflib, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import skel
RE = Path(__file__).resolve().parents[1]
def load(p):
    d = open(p, 'rb').read(); h = struct.unpack_from('<14H', d, 0); return d[h[4] * 16:]
cd = load('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'); fl = load(RE / 'floppy' / 'SHADOW.EXE')
def table(img, ds, off, n=104):
    base = (ds - 0x1000) * 16 + off; out = []
    for i in range(n):
        o, s = struct.unpack_from('<HH', img, base + 4 * i); out.append((s + 0x1000, o))
    return out
T = {'cd': table(cd, 0x27C4, 0x43B8), 'fl': table(fl, 0x213A, 0x38A6)}
starts = {'cd': set(), 'fl': set()}
for r in json.load(open(RE / 'ledger.json')): starts['cd'].add((int(r['seg'], 16), int(r['off'], 16)))
for r in json.load(open(RE / 'floppy_functions.json')): s, o = r['addr'].split(':'); starts['fl'].add((int(s, 16), int(o, 16)))
for k in T: starts[k] |= set(T[k])
def sk(img, k, seg, off):
    nxt = sorted(o for (s, o) in starts[k] if s == seg and o > off); end = nxt[0] if nxt else off + 160
    return skel.tokens(img, (seg - 0x1000) * 16 + off, min(end - off, 600)), end - off
rows = []; cnt = collections.Counter()
for i in range(104):
    (cs, co), (fs, fo) = T['cd'][i], T['fl'][i]
    a, asz = sk(cd, 'cd', cs, co); b, bsz = sk(fl, 'fl', fs, fo)
    r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a or b else 1.0
    hang_a = len(a) <= 2 and a[:1] == ['retf ']; hang_b = len(b) <= 2 and b[:1] == ['retf ']
    cls = 'both-hang' if hang_a and hang_b else 'same' if r == 1 else 'tweaked' if r >= .9 else 'changed' if r >= .6 else 'different'
    cnt[cls] += 1; rows.append((i, cls, r, '%04x:%04x' % (cs, co), asz, '%04x:%04x' % (fs, fo), bsz, hang_a, hang_b))
lines = ['slot class ratio CD-handler (bytes) floppy-handler (bytes)']
for r in rows: lines.append('%02x %-9s %.2f  CD %s (%3dB)  floppy %s (%3dB)%s' % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], '  CD hang' if r[7] and not r[8] else '  floppy hang' if r[8] and not r[7] else ''))
txt = 'Handler slots compared: 104. ' + ', '.join('%s %d' % kv for kv in sorted(cnt.items())) + '\n\n' + '\n'.join(lines) + '\n'
(RE / 'floppy_opcodes.txt').write_text(txt); print(txt[:txt.index('\n\n')]); print('\n'.join(l for l in lines[1:] if ' different' in l or ' changed' in l or 'hang' in l))
