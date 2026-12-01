#!/usr/bin/env python3
"""For the polygon fill calls of one tick of the co-run: the set of screen bytes the call WROTE in context (memory write hook on the work screen between entry and return of 1fc3:000a),
against the set the same call writes alone on a clean screen (tools/emu_raster.py Real). Usage: re/.venv/bin/python corun/corun_polywrites.py frames tick"""
import sys, struct
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import corun_orig as O
import corun_rig as C
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_WRITE
from unicorn.x86_const import *
frames, want = int(sys.argv[1]), int(sys.argv[2])
rec = []
cur = {}
def setup(c, uc, rig, rd):
    DSB = C.DS * 16
    def entry(uc_, addr, size, ud):
        tick = rd(0x2E1A)
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        w = struct.unpack('<9H', bytes(uc.mem_read(ss * 16 + sp, 18)))
        s16 = lambda v: v - 65536 if v >= 32768 else v
        pts = struct.unpack('<%dh' % (2 * w[6]), bytes(uc.mem_read(w[5] * 16 + w[4], 4 * w[6])))
        off, seg = rd(0x59F0), rd(0x59F2)
        cur.clear(); cur.update(tick=tick, on=(tick == want), written=set(), seg=seg, off=off, colour=w[7] & 255, xo=s16(w[2]), yo=s16(w[3]),
                                clip=struct.unpack('<4h', bytes(uc.mem_read(DSB + 0x192, 8))), pts=[(pts[2 * i], pts[2 * i + 1]) for i in range(w[6])])
    def wr(uc_, access, address, size, value, ud):
        if cur.get('on') and cur['seg'] * 16 + cur['off'] <= address < cur['seg'] * 16 + cur['off'] + 64000:
            for a in range(address, address + size): cur['written'].add(a - (cur['seg'] * 16 + cur['off']))
    def leave(uc_, addr, size, ud):
        if cur.get('on'): rec.append(dict(cur, written=set(cur['written'])))
    uc.hook_add(UC_HOOK_CODE, entry, begin=0x1FC3 * 16 + 0x0A, end=0x1FC3 * 16 + 0x0A)
    uc.hook_add(UC_HOOK_MEM_WRITE, wr, begin=0x00000, end=0xFFFFF)
    uc.hook_add(UC_HOOK_CODE, leave, begin=0x1FC3 * 16 + 0x23C, end=0x1FC3 * 16 + 0x23C)
c, snaps = O.run(frames, setup=setup)
from emu_raster import Real
real = Real('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE')
for k, r in enumerate(rec):
    y1, y2, x1, x2 = r['clip']
    real.setup((x1, y1, x2, y2)); real.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in r['pts']))
    real.run(0x1FC3, 0x000A, (r['xo'] & 0xFFFF, r['yo'] & 0xFFFF, 0, 0x7000, len(r['pts']), r['colour']))
    scr = real.screen(); alone = {i for i in range(64000) if scr[i]}
    ctx = r['written']
    print('tick %d call %d: %d points colour %d: written in context %d bytes, alone on a clean screen %d bytes; only in context %d, only alone %d' % (r['tick'], k, len(r['pts']), r['colour'], len(ctx), len(alone), len(ctx - alone), len(alone - ctx)))
