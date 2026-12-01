#!/usr/bin/env python3
"""Order of polygon fills (1fc3:000a) and filled rectangles (24ff:002a) in the original between two ticks.
Usage: re/.venv/bin/python corun/corun_order.py frames first_tick last_tick"""
import sys, struct
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_orig as O
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
frames, t0, t1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ev = []
def setup(c, uc, rig, rd):
    def poly(uc_, a, s, u):
        t = rd(0x2E1A)
        if t0 <= t <= t1:
            ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
            w = struct.unpack('<9H', bytes(uc.mem_read(ss*16+sp, 18)))
            ev.append((t, 'poly', w[6], w[7] & 255))
    def rect(uc_, a, s, u):
        t = rd(0x2E1A)
        if t0 <= t <= t1:
            ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
            w = struct.unpack('<6h', bytes(uc.mem_read(ss*16+sp+2, 12)))
            ev.append((t, 'rect', w))
    uc.hook_add(UC_HOOK_CODE, poly, begin=0x1FC3*16+0x0A, end=0x1FC3*16+0x0A)
    uc.hook_add(UC_HOOK_CODE, rect, begin=0x24FF*16+0x2A, end=0x24FF*16+0x2A)
O.run(frames, setup=setup)
for e in ev: print(e)
