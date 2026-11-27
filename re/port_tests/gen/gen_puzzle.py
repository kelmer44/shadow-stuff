#!/usr/bin/env python3
"""Case generator for kind=puzzle (harness H2, row F023 of re/FLOPPY_WORKLIST.md, floppy): the puzzle loop's frame rules.
Original: the REAL floppy puzzle routine 132c:0566 (with its real slides 132c:004f / 132c:0290, solved test 132c:0473 and field drawing 132c:04d9) in Unicorn
(tools/floppy_rig.py; screen, loader, wait and present callees stubbed). The start board DS:0334 is overwritten by the case's board; at the top of every frame the
script sets the key state the keyboard interrupt would have left (DS:41C4 direction bits, DS:41C8 last key: 0, Esc 1 or Enter 0x1C); after the script the
player presses Esc. Observed: the selection (row DS:497A, column DS:4978), the board DS:037C (36 words), the return value (0 left, 2 solved).
Engine: GuiPuzzle::floppyFrameStep + slideRowTiles/slideColumnTiles per frame (the loop's own helpers; the loop around them is read, not run).
Run with the project venv:  re/.venv/bin/python gen/gen_puzzle.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig

START = [0,0,0,0,0,0, 0,0,4,10,15,0, 0,5,11,13,12,0, 0,8,1,2,6,0, 0,3,7,9,14,0, 0,0,0,0,0,0]    # the game's start board, [column][row]
SOLVED = [0] * 36
for c in range(1, 5):
    for r in range(1, 5): SOLVED[c * 6 + r] = (r - 1) * 4 + (c - 1)
LAST = {'N': 0, 'E': 1, 'R': 0x1C}


def run_original(rig, board, bits, keys):
    rig.reset()
    for a, v in zip(range(0x334, 0x334 + 72, 2), board): rig.setw(a, v)
    rig.setw(0x41CE, 0)
    st = {'f': 0}
    def top(r):
        f = st['f']; st['f'] += 1
        r.setb(0x41C4, bits[f] if f < len(bits) else 0); r.setb(0x41C8, LAST[keys[f]] if f < len(keys) else 1)
    rig.on(0x132C, 0x05A6, top)
    rig.call(0x132C, 0x0566, max_ins=20000000)
    from unicorn.x86_const import UC_X86_REG_AX; ret = rig.uc.reg_read(UC_X86_REG_AX)
    brd = [rig.w(0x37C + 2 * i) for i in range(36)]
    return rig.w(0x497A), rig.w(0x4978), brd, ret


def rotate(board, kind, idx, d):
    b = [board[i:i + 6] for i in range(0, 36, 6)]     # b[column][row]
    if kind == 'col':
        line = [b[idx][r] for r in range(1, 5)]
        line = line[1:] + line[:1] if d < 0 else line[-1:] + line[:-1]
        for r in range(1, 5): b[idx][r] = line[r - 1]
    return b


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 400; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    rnd = random.Random(seed); rig = FloppyRig(); w = CaseWriter('puzzle')
    for nm, a in (('clip', (0x1F43, 0x01AC, 2)), ('clip2', (0x1F43, 0x01BF, 2)), ('elem', (0x1C3C, 0x0483, 5)), ('present', (0x2071, 0x0111, 0)), ('load', (0x1B3B, 0x000F, 3)),
                  ('free', (0x1E79, 0x0069, 2)), ('wait', (0x108B, 0x0003, 0)), ('copy', (0x1F93, 0x000A, 0))):
        rig.stub(*a[:2], nm, a[2])
    cases = []
    cases.append(('start_esc', START, [], ''))
    cases.append(('solved', SOLVED, [0], 'N'))
    cases.append(('solved_esc', SOLVED, [0], 'E'))
    for i in range(n):
        board = rnd.choice([START, SOLVED, START])
        if board is SOLVED and rnd.random() < 0.7:        # nearly solved: one slide away from solved (or not), so the solved test fires after a move
            board = list(SOLVED); col = rnd.randrange(1, 5); d = rnd.choice([-1, 1])
            line = [board[col * 6 + r] for r in range(1, 5)]; line = line[1:] + line[:1] if d < 0 else line[-1:] + line[:-1]
            for r in range(1, 5): board[col * 6 + r] = line[r - 1]
        else: board = list(board)
        L = rnd.randrange(1, 30)
        bits = [rnd.choice([0, 0, 1, 2, 4, 8, 1 | 4, 1 | 8, 2 | 4, 2 | 8, 3, 12, 15]) for _ in range(L)]
        keys = ''.join(rnd.choice('NNNNRRRRRE') if rnd.random() < 0.9 else 'N' for _ in range(L))
        cases.append((f'r{i}', board, bits, keys))
    for name, board, bits, keys in cases:
        row, col, brd, ret = run_original(rig, board, bits, keys)
        w.add(name, 'puzzle', None, group='frames', board=','.join(map(str, board)), bits=','.join(map(str, bits)) or '0', keys=keys or 'N',
              exp_row=row, exp_col=col, exp_board=','.join(map(str, brd)), exp_ret=ret & 0xFFFF)
    p = w.close(); print(f'{w.n} puzzle cases written to {p}')


if __name__ == '__main__':
    main()
