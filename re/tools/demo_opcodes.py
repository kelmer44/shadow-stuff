#!/usr/bin/env python3
"""Compares the script opcode handler tables of the two demo programs (and prints where each table is).
The table offsets are those of the interpreters' indirect calls. Handlers are cut at the next handler or symbol start and
compared as instruction skeletons (tools/skel.py). Usage: re/.venv/bin/python re/tools/demo_opcodes.py"""
import difflib, struct, sys
from pathlib import Path
RE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RE / 'tools'))
import skel
from script_parse import OPS

def load(n):
    d = (RE / 'demo' / n).read_bytes(); return d[struct.unpack_from('<14H', d)[4] * 16:struct.unpack_from('<14H', d)[2] * 512]

# the table's offset, read from the interpreter's `call far [bx+table]`
TABLE = {'DEMO1.EXE': 0x38b6, 'DEMO2_BA2.EXE': 0x172e}

def table(img, name):
    ds = img.find(b'Turbo-C') - 4
    t = []
    for i in range(104):
        o, s = struct.unpack_from('<HH', img, ds + TABLE[name] + 4 * i)
        if t and s != t[0][0]: break
        t.append((s, o))
    return t

res = {}
for n in ('DEMO1.EXE', 'DEMO2_BA2.EXE'):
    img = load(n); t = table(img, n)
    print(n, 'table at DS:%04x, %d entries, segment %04x' % (TABLE[n], len(t), t[0][0]))
    starts = sorted({s * 16 + o for s, o in t})
    res[n] = []
    for s, o in t:
        a = s * 16 + o; nxt = [x for x in starts if x > a]
        res[n].append(skel.tokens(img, a, min((nxt[0] if nxt else a + 200) - a, 600)))
A, B = res.values()
for i in range(max(len(A), len(B))):
    if i >= len(A) or i >= len(B):
        print('%02x only in one' % i); continue
    r = difflib.SequenceMatcher(None, A[i], B[i], autojunk=False).ratio()
    if r < 1: print('%02x %-18s ratio %.3f  %d / %d instructions' % (i, OPS.get(i, ('?',))[0], r, len(A[i]), len(B[i])))
