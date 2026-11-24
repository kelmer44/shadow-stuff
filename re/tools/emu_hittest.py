#!/usr/bin/env python3
"""Run the game's rectangle hit test 1f95:000f in Unicorn on the puzzle's real 21-rectangle table (DS:0A7C) and random points,
and compare with a Python model: first rectangle (in table order) with x1<=x<=x2 and y1<=y<=y2 (inclusive) wins, else the default.
Usage: re/.venv/bin/python re/tools/emu_hittest.py <SHADOW.EXE>"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_puzzle import Puzzle, DS, STK_SEG, STUB_SEG
from unicorn.x86_const import *

def main():
    p = Puzzle(sys.argv[1]); uc = p.uc
    table = [struct.unpack_from('<5h', bytes(uc.mem_read(DS * 16 + 0xA7C + 10 * i, 10))) for i in range(21)]
    rnd = random.Random(7); good = bad = 0; hits = {}
    pts = [(rnd.randrange(-5, 330), rnd.randrange(-5, 210)) for _ in range(3000)]
    pts += [(x, y) for (x1, y1, x2, y2, _) in table for x in (x1 - 1, x1, x2, x2 + 1) for y in (y1 - 1, y1, y2, y2 + 1)]   # all edges
    for x, y in pts:
        want = next((r[4] for r in table if r[0] <= x <= r[2] and r[1] <= y <= r[3]), -1)
        # stack: ret, then x, y, table far ptr (off, seg), count, default
        sp = 0xFFF0
        stack = struct.pack('<HH', 0, STUB_SEG) + struct.pack('<hhHHhh', x, y, 0xA7C, DS, 21, -1)
        sp -= len(stack); uc.mem_write(STK_SEG * 16 + sp, stack)
        for r, v in ((UC_X86_REG_SS, STK_SEG), (UC_X86_REG_SP, sp), (UC_X86_REG_DS, DS), (UC_X86_REG_ES, DS), (UC_X86_REG_CS, 0x1F95),
                     (UC_X86_REG_IP, 0x000F), (UC_X86_REG_BP, 0), (UC_X86_REG_EFLAGS, 2)):
            uc.reg_write(r, v)
        uc.emu_start(0x1F95 * 16 + 0x000F, STUB_SEG * 16, count=100000)
        got = uc.reg_read(UC_X86_REG_AX); got = got - 65536 if got > 32767 else got
        hits[want] = hits.get(want, 0) + 1
        if got == want: good += 1
        else: bad += 1; print('MISMATCH', (x, y), 'game', got, 'model', want)
    print(f'{good + bad} points ({len(pts) - 3000} of them on rectangle edges): game == model on {good}, differs on {bad}; ids hit: {len(hits)} of 22 possible')

main()
