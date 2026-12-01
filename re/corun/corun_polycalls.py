#!/usr/bin/env python3
"""Dump the polygon fill calls (1fc3:000a) of the original's co-run between two ticks: offsets, colour, clip window and the points, as a JSON list, to replay them on the engine's fill.
Usage: re/.venv/bin/python corun/corun_polycalls.py frames first_tick last_tick out.json"""
import sys, struct, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_orig as O
import corun_rig as C
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
frames, t0, t1, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
calls = []
def setup(c, uc, rig, rd):
    def entry(uc_, addr, size, ud):
        tick = rd(0x2E1A)
        if not (t0 <= tick <= t1): return
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        w = struct.unpack('<9H', bytes(uc.mem_read(ss * 16 + sp, 18)))
        xo, yo, poff, pseg, count, col = w[2], w[3], w[4], w[5], w[6], w[7]
        s16 = lambda v: v - 65536 if v >= 32768 else v
        pts = struct.unpack('<%dh' % (2 * count), bytes(uc.mem_read(pseg * 16 + poff, 4 * count)))
        clip = struct.unpack('<4h', bytes(uc.mem_read(C.DS * 16 + 0x192, 8)))
        calls.append(dict(tick=tick, xoff=s16(xo), yoff=s16(yo), count=count, colour=col & 255, clip=clip, points=[(pts[2 * i], pts[2 * i + 1]) for i in range(count)]))
    uc.hook_add(UC_HOOK_CODE, entry, begin=0x1FC3 * 16 + 0x0A, end=0x1FC3 * 16 + 0x0A)
c, snaps = O.run(frames, setup=setup)
json.dump(calls, open(out, 'w'))
for k in calls: print('tick', k['tick'], 'offset', k['xoff'], k['yoff'], 'points', k['count'], 'colour', k['colour'], 'clip', k['clip'])
