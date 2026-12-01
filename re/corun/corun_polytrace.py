#!/usr/bin/env python3
"""Trace of the original's polygon fill (1fc3:000a) in the co-run: which rows of its two edge tables the scanline fill reads without the edge walk of the SAME call having written them (stale rows).
Table A = DS:498E + 2 * y, table B = DS:47FE + 2 * y (also the polygon routine's second vertex buffer). A write is attributed to the call and to the phase (vertex copy / clip, edge walk) by the instruction pointer.
Usage: re/.venv/bin/python corun/corun_polytrace.py [frames] [first_tick] [last_tick]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_orig as O
import corun_rig as C
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_WRITE
from unicorn.x86_const import *

frames = int(sys.argv[1]) if len(sys.argv) > 1 else 140
t0 = int(sys.argv[2]) if len(sys.argv) > 2 else 100
t1 = int(sys.argv[3]) if len(sys.argv) > 3 else 135
A0, B0, END = 0x498E, 0x47FE, 0x4B1E
state = dict(call=0, tick=0, args=None)
last = {}                                   # word address -> (call id, phase)
stale = []                                  # (tick, call, table, row, value, last writer)
calls = []                                  # (tick, call, args, rows read, stale rows)
cur = dict(read=0, stale=0)

def setup(c, uc, rig, rd):
    DSB = C.DS * 16
    def phase(ip): return 'walk' if 0x1B8 <= ip <= 0x1D4 else 'prep'
    def entry(uc_, addr, size, ud):
        if state['call']: calls.append((state['tick'], state['call'], state['args'], cur['read'], cur['stale']))
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        import struct
        w = struct.unpack('<9H', bytes(uc.mem_read(ss * 16 + sp, 18)))
        state.update(call=state['call'] + 1, tick=rd(0x2E1A), args=w[2:])
        cur.update(read=0, stale=0)
    def wr(uc_, access, address, size, value, ud):
        off = address - DSB
        if B0 <= off < END:
            for a in range(off & ~1, off + size, 2): last[a] = (state['call'], phase(uc.reg_read(UC_X86_REG_IP)))
    def rowread(uc_, addr, size, ud):
        ip = uc.reg_read(UC_X86_REG_IP)
        reg = uc.reg_read(UC_X86_REG_BX) if ip == 0x20A else uc.reg_read(UC_X86_REG_SI)
        tab = 'A' if reg >= A0 else 'B'; base = A0 if tab == 'A' else B0
        row = (reg - base) // 2
        # the 2 table pointers can be swapped by the walk: judge by address only
        cur['read'] += 1
        w = last.get(reg & ~1)
        if not (w and w[0] == state['call'] and w[1] == 'walk'):
            cur['stale'] += 1
            if t0 <= state['tick'] <= t1:
                val = int.from_bytes(uc.mem_read(DSB + reg, 2), 'little')
                stale.append((state['tick'], state['call'], tab, row, val, w))
    uc.hook_add(UC_HOOK_CODE, entry, begin=0x1FC3 * 16 + 0x0A, end=0x1FC3 * 16 + 0x0A)
    uc.hook_add(UC_HOOK_MEM_WRITE, wr, begin=DSB + B0, end=DSB + END - 1)
    uc.hook_add(UC_HOOK_CODE, rowread, begin=0x1FC3 * 16 + 0x20A, end=0x1FC3 * 16 + 0x20A)
    uc.hook_add(UC_HOOK_CODE, rowread, begin=0x1FC3 * 16 + 0x20F, end=0x1FC3 * 16 + 0x20F)

c, snaps = O.run(frames, setup=setup)
print('frames', len(snaps), 'polygon calls', state['call'])
per = {}
for tick, call, args, nread, nstale in calls:
    d = per.setdefault(tick, [0, 0, 0]); d[0] += 1; d[1] += nread; d[2] += nstale
for tick in sorted(per):
    if t0 <= tick <= t1: print('tick %4d: %3d polygon calls, %5d rows read, %5d rows read without being written by the same call' % ((tick,) + tuple(per[tick])))
print('first stale reads:')
for s in stale[:12]: print('  tick %d call %d table %s row %d value %d last written by %s' % s)
