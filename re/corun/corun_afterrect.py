#!/usr/bin/env python3
"""Who writes the work screen after the filled rectangle (24ff:002a) of a tick: counts of bytes per writing instruction (cs:ip) from the rectangle's entry to the next present entry (2546:0109).
Usage: re/.venv/bin/python corun/corun_afterrect.py frames tick"""
import sys, struct, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_orig as O
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_WRITE
from unicorn.x86_const import *
frames, want = int(sys.argv[1]), int(sys.argv[2])
st = dict(on=False); cnt = collections.Counter(); seq = []
def setup(c, uc, rig, rd):
    def rect(uc_, a, s, u):
        if rd(0x2E1A) == want and not st['on']:
            st['on'] = True; st['seg'] = rd(0x59F2); st['off'] = rd(0x59F0)
    def wr(uc_, access, address, size, value, ud):
        if st['on']:
            base = st['seg']*16 + st['off']
            if base <= address < base + 64000:
                cs, ip = uc.reg_read(UC_X86_REG_CS), uc.reg_read(UC_X86_REG_IP)
                cnt[(cs, ip)] += size
                if not seq or seq[-1][0] != (cs, ip): seq.append(((cs, ip), 0))
                seq[-1] = (seq[-1][0], seq[-1][1] + size)
    def pres(u, a, s, x):
        st['on'] = False
    uc.hook_add(UC_HOOK_CODE, pres, begin=0x2546*16+0x109, end=0x2546*16+0x109)
    uc.hook_add(UC_HOOK_CODE, rect, begin=0x24FF*16+0x2A, end=0x24FF*16+0x2A)
    uc.hook_add(UC_HOOK_MEM_WRITE, wr, begin=0, end=0xFFFFF)
O.run(frames, setup=setup)
for (k, v) in cnt.most_common(15): print('%04x:%04x %d bytes' % (k[0], k[1], v))
print('sequence (first 20 runs):', [('%04x:%04x' % k, n) for k, n in seq[:20]])
