#!/usr/bin/env python3
"""The floppy copy protection (139a:0284, "ENCUENTRA LA PLAZA") twice: the REAL routine in Unicorn (tools/floppy_rig.py, drawing, text, loader, wait and present
callees stubbed, the random generator 2136:0013 (a value 0..32767 in AX, used as `value mod n` by 13f2:0681) and the keyboard state scripted) and a Python model written from reading the routine; they are compared on
random games. Step 79.
Model (what the routine does):
  sheet = A05.PAK entry 18 (PRO.TEK): 11 letters x 16 numbers cells of 22 words (count, then count x (x, y, element)); loaded to DS:03D0; DS:03CC = 11.
  for round in 0, 1:  repeat until the round is passed or 3 wrong answers (the wrong counter is reset when a round is passed):
      letter = rand(11), number = rand(16), answer column = rand(3), answer row = rand(3)
      for column 0..2, for row 0..2: take rl = rand(11), rn = rand(16); the answer cell gets sheet[number][letter]; every other cell gets sheet[rn][rl],
          re-rolled (rl, rn) while (rl, rn) == (letter, number), also for the answer cell
      the player moves a selection (starts at column 0, row 0; up / down / left / right bits 1 / 2 / 4 / 8, clamped 0 to 2, one step per press) and presses Enter
      right cell: wrong counter := 0, next round; otherwise the wrong counter grows and a new grid is generated
  result 1 when the wrong counter is 0 at the end (both rounds passed), else 0 (the caller then ends the program).
Usage: re/.venv/bin/python re/tools/protection_model.py [games] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec
from floppy_rig import FloppyRig
from unicorn.x86_const import UC_X86_REG_AX, UC_X86_REG_DX


def sheet_bytes():
    d = Path('/Users/gabriel/Desktop/ags/SHADOW/A05.PAK').read_bytes(); es = list(pakdec.entries(d)); i, off, disc, usize, typ, flags, name, ds = es[18]
    return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]


SHEET = sheet_bytes(); WORDS = struct.unpack('<%dH' % (len(SHEET) // 2), SHEET)
def cell(number, letter): i = (number * 11 + letter) * 22; return WORDS[i:i + 22]


def model(rands, presses):
    """rands: iterator of random values; presses: list of (up, down, left, right, enter) per frame -> (result, [(round, letter, number, grid)...], frames used)"""
    R = iter(rands); P = iter(presses)
    rnd = lambda n: 0 if n < 2 else next(R) % n
    rnum = 0; wrong = 0; grids = []
    while rnum < 2 and wrong != 3:
        letter = rnd(11); number = rnd(16); acol = rnd(3); arow = rnd(3)
        grid = {}
        for c in range(3):
            for r in range(3):
                rl = rnd(11); rn = rnd(16)
                while (rl, rn) == (letter, number): rl = rnd(11); rn = rnd(16)       # the check runs for the answer cell too (it only costs it random numbers)
                grid[(c, r)] = cell(number, letter) if (c == acol and r == arow) else cell(rn, rl)
        grids.append((rnum, letter, number, tuple(grid[(c, r)] for r in range(3) for c in range(3))))
        scol = srow = 0
        while True:
            up, down, left, right, enter = next(P)
            if up and srow > 0: srow -= 1
            if down and srow < 2: srow += 1
            if left and scol > 0: scol -= 1
            if right and scol < 2: scol += 1
            if enter: break
        if scol == acol and srow == arow: wrong = 0; rnum += 1
        else: wrong += 1
    return (0 if wrong else 1), grids


def run_real(rig, rands, presses):
    rig.reset()
    for a in range(0x23a2, 0x23a2 + 8): pass
    R = iter(rands); P = iter(presses); st = {'f': 0}; grids = []
    rig.uc.mem_write(0x6000 * 16, SHEET)                              # the loaded resource 0x12 (the sheet)
    def ptr(r, seg, off): r.uc.reg_write(UC_X86_REG_DX, seg); r.uc.reg_write(UC_X86_REG_AX, off)
    rig.stub(0x1B3B, 0x000F, 'load', 3, None, lambda r: ptr(r, 0x6000 if r.w_arg(2) == 0x12 else 0x6800, 0))
    rig.stub(0x1E79, 0x000C, 'alloc', 2, None, lambda r: ptr(r, 0x7000, 0))
    rig.stub(0x1E79, 0x0069, 'free', 2); rig.stub(0x13F2, 0x09A6, 'text', 4); rig.stub(0x1C3C, 0x0483, 'elem', 5); rig.stub(0x2071, 0x0111, 'present', 0)
    rig.stub(0x1F43, 0x01AC, 'clipx', 2); rig.stub(0x1F43, 0x01BF, 'clipy', 2); rig.stub(0x108B, 0x207D, 'text2', 6); rig.stub(0x2050, 0x0006, 'frame', 5)
    rig.stub(0x2054, 0x0196, 'width', 2, 40); rig.stub(0x1E96, 0x0008, 'itoa', 1, None, lambda r: ptr(r, 0x7000, 0x100)); rig.stub(0x15FE, 0x08A1, 'fadein', 0)
    rig.stub(0x108B, 0x0003, 'waitkeys', 0)
    def rand(r):
        v = next(R); r.uc.reg_write(UC_X86_REG_AX, v)       # the original's generator returns 0..32767 in AX; 13f2:0681 sign-extends AX and takes the remainder
    rig.stub(0x2136, 0x0013, 'rand', 0, None, rand)
    def newgrid(r):                                                    # after the grid is generated, before the selection loop
        grids.append((r.w(0x4988), r.w(0x498A), bytes(r.uc.mem_read(0x213A * 16 + 0x2210, 9 * 44))))
    rig.on(0x139A, 0x0455, newgrid)
    def frame(r):                                                      # top of the selection loop: set the key state this frame
        try: up, down, left, right, enter = next(P)
        except StopIteration: raise RuntimeError('ran out of key presses')
        r.setb(0x41C4, up | (down << 1) | (left << 2) | (right << 3)); r.setb(0x41C8, 0x1C if enter else 0)
    rig.on(0x139A, 0x046E, frame)
    rig.call(0x139A, 0x0284, max_ins=20000000)
    return rig.uc.reg_read(UC_X86_REG_AX) & 0xFFFF, grids


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    import floppy_rig
    FloppyRig.w_arg = lambda self, i: struct.unpack('<H', bytes(self.uc.mem_read(self.uc.reg_read(__import__('unicorn.x86_const', fromlist=['x']).UC_X86_REG_SS) * 16 + self.uc.reg_read(__import__('unicorn.x86_const', fromlist=['x']).UC_X86_REG_SP) + 4 + 2 * i, 2)))[0]
    rnd = random.Random(seed); rig = FloppyRig(); ok = bad = 0; kinds = {}
    for g in range(n):
        rands = [rnd.randrange(32768) for _ in range(4000)]
        # a player: some games always right, some wrong now and then, some always wrong; presses are random walks ending with Enter
        mode = rnd.choice(['right', 'right', 'mixed', 'wrong'])
        presses = []
        # the model needs the answer to decide: so build presses from a first model pass with a recording player
        R2 = iter(rands); recorded = []
        def player_model():
            # replay the model while choosing key presses that aim at (or away from) the answer
            Rr = iter(rands); rr = lambda k: 0 if k < 2 else next(Rr) % k
            rnum = 0; wrong = 0; out = []
            while rnum < 2 and wrong != 3:
                letter = rr(11); number = rr(16); acol = rr(3); arow = rr(3)
                for c in range(3):
                    for r in range(3):
                        a = rr(11); b = rr(16)
                        while (a, b) == (letter, number): a = rr(11); b = rr(16)
                want = (acol, arow) if (mode == 'right' or (mode == 'mixed' and rnd.random() < 0.6)) else ((acol + 1) % 3, arow)
                # random extra presses first (including out-of-range moves), then walk to the wanted cell, then Enter
                for _ in range(rnd.randrange(0, 4)): out.append(tuple(rnd.random() < 0.3 for _ in range(4)) + (False,))
                out += [(False, False, True, False, False)] * 3 + [(True, False, False, False, False)] * 3        # to the top-left
                out += [(False, False, False, True, False)] * want[0] + [(False, True, False, False, False)] * want[1]
                out.append((False, False, False, False, True))
                if want == (acol, arow): wrong = 0; rnum += 1
                else: wrong += 1
            return out
        presses = player_model()
        exp_res, exp_grids = model(rands, presses)
        got_res, got_grids = run_real(rig, rands, presses)
        same = got_res == exp_res and len(got_grids) == len(exp_grids) and all(
            gg[0] == eg[1] and gg[1] == eg[2] and gg[2] == b''.join(struct.pack('<22H', *c) for c in eg[3]) for gg, eg in zip(got_grids, exp_grids))
        kinds[(mode, exp_res)] = kinds.get((mode, exp_res), 0) + 1
        if same: ok += 1
        else:
            bad += 1
            if bad <= 3: print('DIFF game', g, 'mode', mode, 'result real', got_res, 'model', exp_res, 'grids real', len(got_grids), 'model', len(exp_grids))
    print(f'copy protection 139a:0284: {ok}/{n} games identical (result and every generated grid with its reference), {bad} different, seed {seed}; by player and result: {kinds}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
