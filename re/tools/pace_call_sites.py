#!/usr/bin/env python3
"""Every call of the CD frame-pacing wait 168f:0000 in SHADOW.EXE (far calls 9A 0000:068F in the load image, near calls inside segment 168f),
with the enclosing segment:offset. Step 87: the game tick reaches it twice (168f:12f1 portrait step, via step-all-animations 168f:1438,
and the end-of-tick 1b34:0003); the clip player 1b34:10d1 once per frame and once per repetition. Usage: python3 re/tools/pace_call_sites.py"""
import struct, re
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
SEGS = [0x168f, 0x1b34]   # segments whose bases are known to hold the callers (load segment 1000)
d = open(EXE, 'rb').read(); img = d[struct.unpack_from('<H', d, 8)[0] * 16:]
def where(lin):
    seg = max(s for s in SEGS if (s - 0x1000) * 16 <= lin)
    return '%04x:%04x' % (seg, lin - (seg - 0x1000) * 16)
for m in re.finditer(rb'\x9a\x00\x00\x8f\x06', img):
    print('far  call at', where(m.start()))
base = (0x168f - 0x1000) * 16
for a in range(base, base + 0xFFFD):
    if img[a] == 0xE8 and (a - base + 3 + struct.unpack_from('<h', img, a + 1)[0]) & 0xFFFF == 0:
        print('near call at 168f:%04x' % (a - base))
