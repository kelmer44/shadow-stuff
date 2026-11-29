#!/usr/bin/env python3
"""Case generator for kind=protection (harness H2, row F010 of re/FLOPPY_WORKLIST.md, floppy): the copy protection's rules.
Original: the REAL floppy routine 139a:0284 in Unicorn (tools/protection_model.py run_real: drawing, text, loader, wait, present and fade callees stubbed; the
random generator and the key state scripted per frame). Observed: the return value (1 passed, 0 failed) and every generated grid: the asked letter and number
and the 22 words of each of the nine cells (DS:2210, 44 bytes a cell). The words are mapped back to the sheet reference (letter, number) of the cell; a game is
only written when every cell maps to exactly one reference (the sheet's cells are all different) and the Python model of the rules agrees with the real routine.
Engine: GuiProtection::makeGrid / applyDirectionBits / answered / playing per frame (the loop's own helpers; the loop with the drawing around them is read, not run).
Run with the project venv:  re/.venv/bin/python gen/gen_protection.py [games] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import protection_model as pm
from floppy_rig import FloppyRig
from unicorn.x86_const import UC_X86_REG_SS, UC_X86_REG_SP

FloppyRig.w_arg = lambda self, i: struct.unpack('<H', bytes(self.uc.mem_read(self.uc.reg_read(UC_X86_REG_SS) * 16 + self.uc.reg_read(UC_X86_REG_SP) + 4 + 2 * i, 2)))[0]
INDEX = {}
for n in range(16):
    for l in range(11): INDEX.setdefault(pm.cell(n, l), []).append((l, n))


def walker(rnd):
    out = []
    for _ in range(80):                                   # random walks of single presses (down, right and diagonals too) ending with Enter: the edges of the grid
        for _ in range(rnd.randrange(0, 9)): out.append(tuple(rnd.random() < 0.35 for _ in range(4)) + (False,))
        out.append((False, False, False, False, True))
    return out


def player(rnd, rands, mode):
    if mode == 'walk': return walker(rnd)
    Rr = iter(rands); rr = lambda k: 0 if k < 2 else next(Rr) % k
    rnum = 0; wrong = 0; out = []
    while rnum < 2 and wrong != 3:
        letter = rr(11); number = rr(16); acol = rr(3); arow = rr(3)
        for c in range(3):
            for r in range(3):
                a = rr(11); b = rr(16)
                while (a, b) == (letter, number): a = rr(11); b = rr(16)
        want = (acol, arow) if (mode == 'right' or (mode == 'mixed' and rnd.random() < 0.6)) else ((acol + 1) % 3, arow)
        for _ in range(rnd.randrange(0, 4)): out.append(tuple(rnd.random() < 0.3 for _ in range(4)) + (False,))
        out += [(False, False, True, False, False)] * 3 + [(True, False, False, False, False)] * 3
        out += [(False, False, False, True, False)] * want[0] + [(False, True, False, False, False)] * want[1]
        out.append((False, False, False, False, True))
        if want == (acol, arow): wrong = 0; rnum += 1
        else: wrong += 1
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 150; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    rnd = random.Random(seed); rig = FloppyRig(); w = CaseWriter('protection'); skipped = 0
    for g in range(n):
        rands = [rnd.randrange(32768) for _ in range(4000)]
        mode = rnd.choice(['right', 'right', 'mixed', 'wrong', 'walk', 'walk'])
        presses = player(rnd, rands, mode)
        exp_res, exp_grids = pm.model(rands, presses)
        got_res, got_grids = pm.run_real(rig, rands, presses)
        same = got_res == exp_res and len(got_grids) == len(exp_grids) and all(
            gg[0] == eg[1] and gg[1] == eg[2] and gg[2] == b''.join(struct.pack('<22H', *c) for c in eg[3]) for gg, eg in zip(got_grids, exp_grids))
        if not same: raise SystemExit('the model and the real routine differ in game %d' % g)
        text = []
        ok = True
        for gg in got_grids:
            cells = []
            for i in range(9):
                words = struct.unpack('<22H', gg[2][i * 44:(i + 1) * 44]); refs = INDEX.get(words, [])
                if len(refs) != 1: ok = False; break
                cells.append('%d.%d' % refs[0])
            if not ok: break
            text.append('%d,%d;%s' % (gg[0], gg[1], ','.join(cells)))
        if not ok: skipped += 1; continue
        used = 0
        # keep only the random values the game consumed: re-run the index model with a counting iterator
        class Cnt:
            def __init__(s): s.i = 0
            def __iter__(s): return s
            def __next__(s): v = rands[s.i]; s.i += 1; return v
        c = Cnt(); pm.model(c, presses)
        fl = [(1 if up else 0) | (2 if dn else 0) | (4 if lf else 0) | (8 if rt else 0) | (16 if en else 0) for up, dn, lf, rt, en in presses]
        w.add(f'g{g}', 'protection', None, group=mode, rands=','.join(map(str, rands[:c.i])), presses=','.join(map(str, fl)), exp_ret=exp_res, exp_grids='|'.join(text))
    p = w.close(); print(f'{w.n} protection cases written to {p} ({skipped} games skipped: a cell without exactly one sheet reference)')


if __name__ == '__main__':
    main()
