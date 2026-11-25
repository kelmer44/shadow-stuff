#!/usr/bin/env python3
"""Byte-scan SHADOW.EXE for 16-bit displacements (little endian) that equal a data-segment offset, report seg:off of the 2 bytes and the nearest ledger function.
Usage: python3 -I re/tools/dsrefs.py 5a04 2e28 ...   (hits include false positives: check the disassembly)"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
rows = json.loads((R / 'ledger.json').read_text())
img = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE', 'rb').read()[0x1c0 * 16:]
fn = sorted(((int(r['addr'][:4], 16) * 16 + int(r['addr'][5:], 16)) - 0x10000, r['addr'], r['name'] or '') for r in rows)
def near(p):
    best = None
    for l, a, n in fn:
        if l <= p: best = (a, n)
        else: break
    return best
for a in sys.argv[1:]:
    v = int(a, 16); pat = bytes([v & 255, v >> 8]); p = img.find(pat); print(f'== DS:{v:04x}')
    while p >= 0 and p < 0x20000 + 0x40000:
        if p < 0x27c40 - 0x10000 + 0x10000 and p < 0x17c40 + 0x0: pass
        n = near(p)
        if p < 0x17c40: print(f'  img+{p:05x}  in {n[0]} {n[1]}   ctx {img[p-2:p+4].hex()}')
        p = img.find(pat, p + 1)
