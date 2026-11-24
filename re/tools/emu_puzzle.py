#!/usr/bin/env python3
"""Run the sliding-puzzle logic of SHADOW.EXE in Unicorn and compare it with a Python model written from the assembly.

Usage: re/.venv/bin/python re/tools/emu_puzzle.py <SHADOW.EXE> [rounds]

Functions run (real code):  14ce:044a  is_solved()            -> AX = 1 if the inner 4x4 is in order
                             14ce:0295  slide_row(y, dir)       -> shifts row y, dir -1 = left, +1 = right
                             14ce:0072  slide_column(x, dir)    -> shifts column x, dir -1 = up,  +1 = down
The drawing/animation calls inside the slides are replaced by stubs that just return:
14ce:0005, 14ce:0055, 247b:01b0, 2546:0109 (and 1fb1:0036, sound, not reached from these two).
Board: 6x6 words at DS:0A34, element (x, y) at DS:0A34 + x*12 + y*2; the inner 4x4 is x,y in 1..4, x/y 0 and 5 are wrap slots.
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_implode import load_image, BASE
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_CODE
from unicorn.x86_const import *

DS = 0x27C4; BOARD = 0xA34
STK_SEG, STUB_SEG = 0xA000, 0x9F80
STUBS = {(0x14CE, 0x0005), (0x14CE, 0x0055), (0x247B, 0x01B0), (0x2546, 0x0109)}   # all called far-style (retf)


class Puzzle:
    def __init__(self, exe):
        self.uc = Uc(UC_ARCH_X86, UC_MODE_16)
        self.uc.mem_map(0, 0x100000)
        self.uc.mem_write(BASE * 16, load_image(exe))
        self.uc.mem_write(STUB_SEG * 16, b'\xf4')
        self.stubbed = 0
        self.ss = STK_SEG          # the game runs with SS == DS (stack inside the data group); rasteriser code reads globals through SS:
        for seg, off in STUBS:
            a = seg * 16 + off
            self.uc.hook_add(UC_HOOK_CODE, self._stub, begin=a, end=a)

    def _stub(self, uc, addr, size, ud):
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        ip, cs = struct.unpack('<HH', bytes(uc.mem_read(ss * 16 + sp, 4)))
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)
        self.stubbed += 1

    def set_board(self, b):
        self.uc.mem_write(DS * 16 + BOARD, struct.pack('<36h', *[b[x][y] for x in range(6) for y in range(6)]))

    def get_board(self):
        w = struct.unpack('<36h', bytes(self.uc.mem_read(DS * 16 + BOARD, 72)))
        return [[w[x * 6 + y] for y in range(6)] for x in range(6)]

    def call(self, seg, off, args=()):
        uc = self.uc
        sp = 0xFFF0
        stack = struct.pack('<HH', 0, STUB_SEG) + struct.pack(f'<{len(args)}h', *args)
        sp -= len(stack); uc.mem_write(self.ss * 16 + sp, stack)
        for r, v in ((UC_X86_REG_SS, self.ss), (UC_X86_REG_SP, sp), (UC_X86_REG_DS, DS), (UC_X86_REG_ES, DS),
                     (UC_X86_REG_CS, seg), (UC_X86_REG_IP, off), (UC_X86_REG_BP, 0), (UC_X86_REG_EFLAGS, 2)):
            uc.reg_write(r, v)
        uc.emu_start(seg * 16 + off, STUB_SEG * 16, count=5_000_000)
        return uc.reg_read(UC_X86_REG_AX)


# ---- Python model written from the assembly (reading, not emulation)
def model_solved(b):
    return int(sum(b[x][y] == (y - 1) * 4 + (x - 1) for x in range(1, 5) for y in range(1, 5)) == 16)

def _rotate(line, d):
    """line = values at positions 1..4 (inner cells). d = -1: every cell moves one step toward position 1 (cyclic); +1: toward 4."""
    return line[1:] + line[:1] if d == -1 else line[-1:] + line[:-1]

def model_slide_row(b, y, d):         # 14ce:0295: x runs along the row
    b = [r[:] for r in b]
    new = _rotate([b[x][y] for x in range(1, 5)], d)
    for x in range(1, 5): b[x][y] = new[x - 1]
    b[0][y] = b[4][y]; b[5][y] = b[1][y]          # wrap slots mirror the opposite inner cell (found by comparing with the emulation)
    return b

def model_slide_col(b, x, d):         # 14ce:0072: y runs along the column
    b = [r[:] for r in b]
    new = _rotate([b[x][y] for y in range(1, 5)], d)
    for y in range(1, 5): b[x][y] = new[y - 1]
    b[x][0] = b[x][4]; b[x][5] = b[x][1]
    return b


def main():
    exe = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    rnd = random.Random(1994); p = Puzzle(exe)
    ok = {'solved': 0, 'row': 0, 'col': 0}; bad = []
    for n in range(rounds):
        vals = list(range(16)); rnd.shuffle(vals)
        b = [[rnd.randrange(-20, 20) for _ in range(6)] for _ in range(6)]       # random border junk too
        for i, v in enumerate(vals): b[1 + i % 4][1 + i // 4] = v
        if n % 5 == 0:                                                           # sometimes already solved
            for x in range(1, 5):
                for y in range(1, 5): b[x][y] = (y - 1) * 4 + (x - 1)
        if n % 7 == 0:                                                           # or one swap away
            b[1][1], b[2][1] = b[2][1], b[1][1]
        p.set_board(b)
        got = p.call(0x14CE, 0x044A) & 0xFFFF
        if got == model_solved(b): ok['solved'] += 1
        else: bad.append(('solved', b, got))
        for k in range(1, 5):
            for d in (-1, 1):
                p.set_board(b); p.call(0x14CE, 0x0295, (k, d))
                if p.get_board() == model_slide_row(b, k, d): ok['row'] += 1
                else: bad.append(('row', k, d, b, p.get_board()))
                p.set_board(b); p.call(0x14CE, 0x0072, (k, d))
                if p.get_board() == model_slide_col(b, k, d): ok['col'] += 1
                else: bad.append(('col', k, d, b, p.get_board()))
    print(f'rounds {rounds}: is_solved matches {ok["solved"]}/{rounds}; row slides {ok["row"]}/{rounds*8}; column slides {ok["col"]}/{rounds*8}; stubbed drawing calls {p.stubbed}')
    for x in bad[:3]: print('  MISMATCH', x[:3])


if __name__ == '__main__':
    main()
