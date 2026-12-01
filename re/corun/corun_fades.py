#!/usr/bin/env python3
"""Calls of the palette fades 18dd:0942 (in) and 18dd:0a75 (out) in the co-run of the original, with the tick, the step DS:6096 and the number of DAC data writes (port 3C9) until the routine returns.
Usage: re/.venv/bin/python corun/corun_fades.py frames"""
import sys, struct
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_orig as O
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
frames = int(sys.argv[1]); ev = []
def setup(c, uc, rig, rd):
    cur = {}
    def entry(kind):
        def h(u, a, s, x):
            cur.update(kind=kind, tick=rd(0x2E1A), step=rd(0x6096), logn=len(rig.log))
        return h
    def leave_hook(u, a, s, x):
        pass
    uc.hook_add(UC_HOOK_CODE, entry('in'), begin=0x18DD*16+0x0942, end=0x18DD*16+0x0942)
    uc.hook_add(UC_HOOK_CODE, entry('out'), begin=0x18DD*16+0x0A75, end=0x18DD*16+0x0A75)
    # the fade-in returns at its own retf; record DAC writes on the next present instead
    def pres(u, a, s, x):
        if cur:
            n = sum(1 for e in rig.log[cur['logn']:] if e[0] == 'out' and e[1] == 969)
            ev.append((cur['kind'], cur['tick'], cur['step'], n)); cur.clear()
    uc.hook_add(UC_HOOK_CODE, pres, begin=0x2546*16+0x109, end=0x2546*16+0x109)
O.run(frames, setup=setup)
for e in ev: print(e[0], 'tick', e[1], 'step', e[2], 'dac data bytes until next present', e[3])
