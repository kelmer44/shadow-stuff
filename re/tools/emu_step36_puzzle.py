#!/usr/bin/env python3
"""Step 36 (a): the REAL sliding-puzzle screen 14ce:0524 in Unicorn (rig = tools/input_rig.py: SHADOW.EXE at 1000 with relocations, SS == DS) against tools/step36_puzzle_model.py.
Real code that runs: the screen, memmove, hit test, is_solved, slide_row, slide_column, draw_field / tile / finger, both clip setters.  Stand-ins (log their arguments): cursor wrapper, PAK
loader (returns a scripted far pointer), sample stop / play, EMS map, PAK load-into, DOS free, copy_screen, draw_element, present, wait_released.  The input words (DS:5A0C, 5A06, 5A04, 5A14, 5A16)
are changed by the present and wait stand-ins from a script (the same script drives the model).  A run ends when the routine returns, or after LIMIT main-loop presents (the real routine
spins forever when nothing is pressed: that is reported as 'limit', never swallowed), or when the instruction budget runs out ('timeout' = reported as a failure of the harness).
Compared: end kind, AX, the whole data segment (0xF000 bytes) and the ordered log of every stand-in call with its arguments (a present call also says whether it came from the main loop or from a slide).
Usage: re/.venv/bin/python re/tools/emu_step36_puzzle.py [rounds] [seed]     MUT=1..n wrong models"""
import random, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import step36_puzzle_model as M
from step35_fx_model import DS as DSV
from unicorn.x86_const import *

MUT = M.MUT
LIMIT = 60
MAIN_RET = 0x075D                                                      # return address of the present call in the main loop
SLIDE_RETS = {0x030B, 0x03DA, 0x0100, 0x020B}                         # the four present calls inside the slides (checked below, not guessed)
S = {(0x1062, 0x01A1): ('cursor', 2), (0x1ECD, 0x000A): ('pak_load_entry', 3), (0x1FB1, 0x007C): ('sample_stop', 0), (0x1F04, 0x000B): ('ems_map', 4),
     (0x2436, 0x000C): ('pak_load_into', 5), (0x1FB1, 0x0036): ('sample_play', 2), (0x238F, 0x0067): ('dos_free', 2), (0x24CB, 0x000E): ('copy_screen', 4),
     (0x207C, 0x0483): ('draw_element', 5), (0x2546, 0x0109): ('present', 0), (0x112A, 0x0006): ('wait_released', 0)}


class Live:
    """the data segment of the running emulator, same interface as the model's DS"""
    def __init__(self, r): self.r = r; self.b = self
    def w(self, o): return struct.unpack('<H', bytes(self.r.uc.mem_read(DS * 16 + (o & 0xFFFF), 2)))[0]
    def sw(self, o, v): self.r.uc.mem_write(DS * 16 + (o & 0xFFFF), struct.pack('<H', v & 0xFFFF))
    def __setitem__(self, o, v): self.r.uc.mem_write(DS * 16 + o, bytes([v & 255]))
    def __getitem__(self, o): return bytes(self.r.uc.mem_read(DS * 16 + o, 1))[0]


def ret_ip(r):
    ss, sp = r.uc.reg_read(UC_X86_REG_SS), r.uc.reg_read(UC_X86_REG_SP)
    return struct.unpack('<H', bytes(r.uc.mem_read(ss * 16 + sp, 2)))[0]


def install(rig, script, pak_ret, seen):
    def present_fmt(r, a):
        ip = ret_ip(r)
        if ip == MAIN_RET: return (0,)
        seen['slide_rets'].add(ip); return (1,)
    def present_ret(r, a):
        if ret_ip(r) == MAIN_RET: script.on_present(Live(r))
        return 0
    def wait_ret(r, a):
        script.on_wait(Live(r)); return 0
    def pak_ret_fn(r, a): return pak_ret
    for (sg, of), (nm, na) in S.items():
        fmt = present_fmt if nm == 'present' else None
        ret = present_ret if nm == 'present' else wait_ret if nm == 'wait_released' else pak_ret_fn if nm == 'pak_load_entry' else None
        rig.stub(sg, of, nm, na, ret, fmt)


# ---------------- random data
def rr(seed, i): return random.Random(zlib.crc32(f'{seed}:{i}'.encode()))


def rot(vals, d): return vals[1:] + vals[:1] if d < 0 else vals[-1:] + vals[:-1]


def make_board(rnd, mode, slide=None):
    """36 words, element (x, y) at index x*6 + y; returns (words, solving_slide or None)"""
    bd = [[rnd.randrange(65536) if rnd.random() < 0.5 else rnd.randrange(0, 20) for y in range(6)] for x in range(6)]
    inner = [[(y - 1) * 4 + x - 1 for y in range(5)] for x in range(5)]            # inner[x][y] x,y = 1..4
    if mode == 'random':
        t = list(range(16)); rnd.shuffle(t)
        for x in range(1, 5):
            for y in range(1, 5): bd[x][y] = t[(x - 1) * 4 + y - 1]
        return bd, None
    if mode == 'junk': return bd, None
    for x in range(1, 5):
        for y in range(1, 5): bd[x][y] = inner[x][y]
    sol = None
    if mode == 'one_slide':
        kind, idx, d = rnd.choice('rc'), rnd.randrange(1, 5), rnd.choice([-1, 1])      # scramble by sliding d, solve by sliding -d
        if kind == 'r':
            v = rot([bd[x][idx] for x in range(1, 5)], d)
            for x in range(1, 5): bd[x][idx] = v[x - 1]
        else:
            v = rot([bd[idx][y] for y in range(1, 5)], d)
            for y in range(1, 5): bd[idx][y] = v[y - 1]
        sol = (kind, idx, -d)
    return bd, sol


def arrow_id(sol):
    kind, idx, d = sol
    if kind == 'r': return 12 + idx - 1 if d < 0 else 4 + idx - 1
    return idx - 1 if d < 0 else 8 + idx - 1


def make_run(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000); w = lambda a, v: W16(d, a, v)
    mode = rnd.choice(['real', 'real', 'solved', 'one_slide', 'one_slide', 'one_slide', 'random', 'junk'])
    bd, sol = make_board(rnd, mode)
    if mode != 'real':
        for x in range(6):
            for y in range(6): w(M.INIT_BOARD + x * 12 + y * 2, bd[x][y])
    if rnd.random() < 0.2:                                        # random hot-spot table: reaches ids above 0x14, negative ids, overlapping boxes
        for i in range(21):
            a = M.RECTS + 10 * i
            x1, y1 = rnd.choice([rnd.randrange(0, 300), rnd.randrange(0xFF00, 0x10000)]), rnd.choice([rnd.randrange(0, 190), rnd.randrange(0xFF00, 0x10000)]); w(a, x1); w(a + 2, y1); w(a + 4, (x1 + rnd.randrange(0, 400)) & 0xFFFF); w(a + 6, (y1 + rnd.randrange(0, 300)) & 0xFFFF)
            w(a + 8, rnd.choice([rnd.randrange(0, 21), rnd.randrange(0, 40), 0xFFFF, rnd.randrange(65536)]))
    rects = [tuple(struct.unpack_from('<5H', d, M.RECTS + 10 * i)) for i in range(21)]
    w(M.SOUND_ON, rnd.choice([0, 1, 1, 7])); w(M.SND_OFF, rnd.randrange(65536)); w(M.SND_SEG, rnd.randrange(65536))
    for a in (M.BG_OFF, M.BG_SEG, M.WORK_OFF, M.WORK_SEG, M.PIC_OFF, M.PIC_SEG, 0x192, 0x194, 0x196, 0x198, M.CLX, M.CLY, M.SEL_X, M.SEL_Y, M.SOUND_ID): w(a, rnd.randrange(65536))
    w(M.BTN, rnd.choice([0, 0, 0, 1, 2, 3, 0x8000])); d[M.KEY] = rnd.choice([0, 0, 0, 1, 0x1C, 0x39]); d[M.DIRS] = rnd.choice([0, 0, 0, 1, 15])
    w(M.MX, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 320), 0x77, 0x67])); w(M.MY, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 200), 0x3C, 0xAB]))
    ev = []

    def cx(i): r = rects[i]; return (u(r[0] + r[2]) >> 1, u(r[1] + r[3]) >> 1)
    def u(v): return v & 0xFFFF
    def rpos():
        c = rnd.random()
        if c < 0.35 and rects: return cx(rnd.randrange(21))
        if c < 0.55: return (rnd.randrange(0x77, 0xD8), rnd.randrange(0x3C, 0x9D))        # inside the grid
        if c < 0.85: return (rnd.randrange(0, 320), rnd.randrange(0, 200))
        return (rnd.choice([0, 0xFFFF, 0xFF00, 0x8000, 0x7FFF, 400, 0x66, 0x67, 0x68, 0xE6, 0xE7, 0xE8]), rnd.choice([0, 0xFFFF, 0xFFF0, 0x8000, 0x7FFF, 300, 0x2B, 0x2C, 0x2D, 0xAA, 0xAB, 0xAC]))
    def noise():
        x, y = rpos(); c = rnd.random()
        if c < 0.25: return (0, 0, 0, x, y)                                                  # nothing pressed (the loop spins)
        if c < 0.45: return (rnd.choice([1, 2, 3, 0x10]), rnd.choice([0, 0, 0x1C, 0x39]), 0, x, y)
        if c < 0.65: return (0, rnd.choice([0, 0x4B, 0x4D, 0x48, 0x50]), rnd.choice([1, 2, 4, 8, 3, 5, 12, 15, rnd.randrange(256)]), x, y)
        if c < 0.8: return (0, 0x1C, rnd.choice([0, 0, 1, 2, 4, 8]), x, y)
        if c < 0.85: return (0, 1, rnd.choice([0, 4]), x, y)
        return (rnd.choice([0, 2]), rnd.choice([0, 0x1C, 1, rnd.randrange(256)]), rnd.choice([0, 0, rnd.randrange(256)]), x, y)
    if sol and rnd.random() < 0.8:                                  # directed win: hover the right arrow, Enter (or left click), then any key: solved is only seen at the next input
        for _ in range(rnd.randrange(0, 3)): ev.append((0, 0, 0, *rpos()))
        x, y = cx(arrow_id(sol)) if rects[arrow_id(sol)][4] == arrow_id(sol) else rpos()
        ev.append((0, 0, 0, x, y))
        ev.append(rnd.choice([(0, 0x1C, 0, x, y), (2, 0, 0, x, y)]))
        ev.append(rnd.choice([(0, 0x39, 0, x, y), (0, 0, 0, x, y), (0, 0x1C, 0, x, y), (1, 0, 0, x, y), (0, 1, 0, x, y), (0, 0, 4, x, y)]))
    else:
        for _ in range(rnd.randrange(1, 40)): ev.append(noise())
    if rnd.random() < 0.85: ev.append(rnd.choice([(0, 1, 0, *rpos()), (1, 0, 0, *rpos())]))   # Esc / right button ends it; otherwise the run ends by LIMIT
    return d, ev, (rnd.randrange(65536), rnd.randrange(65536))


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 600; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 36
    rig = Rig(); rig.unstub_all(); fails = []; cov = {}; kinds = {}; seen = {'slide_rets': set()}; rets = {}
    for n in range(rounds):
        rnd = rr(seed, n); d, ev, pak = make_run(rnd, rig)
        scr_real = M.Script(ev, LIMIT); install(rig, scr_real, pak, seen); rig.reset(d)
        end_r = None; ax = None
        try: ax = rig.call(0x14CE, 0x0524, (), max_ins=30_000_000); end_r = 'ret'
        except M.Limit: end_r = 'limit'
        except TimeoutError: end_r = 'timeout'
        m = bytearray(d); cv = {}
        sim = M.Sim(DSV(m), M.Script(ev, LIMIT), pak, cv); end_m = None; ax_m = None
        try: ax_m = M.puzzle_screen(sim); end_m = 'ret'
        except M.Limit: end_m = 'limit'
        e = None
        if end_r == 'timeout': e = 'real run did not terminate within the instruction budget (harness problem or a real hang)'
        elif end_r != end_m: e = f'ended differently: real {end_r} model {end_m}'
        elif end_r == 'ret' and ax != ax_m: e = f'return value: real {ax} model {ax_m}'
        elif rig.log != sim.log:
            i = next((i for i in range(min(len(rig.log), len(sim.log))) if rig.log[i] != sim.log[i]), min(len(rig.log), len(sim.log)))
            e = f'log differs at {i}: real {rig.log[i] if i < len(rig.log) else None} model {sim.log[i] if i < len(sim.log) else None} (lengths {len(rig.log)}/{len(sim.log)})'
        else:
            a = rig.ds()
            if a != bytearray(m[:0xF000]):
                i = next(i for i in range(0xF000) if a[i] != m[i]); e = f'data segment differs at {i:#06x}: real {a[i]:#04x} model {m[i]:#04x}'
        if e: fails.append((n, e))
        kinds[end_r] = kinds.get(end_r, 0) + 1
        if end_r == 'ret': rets[ax] = rets.get(ax, 0) + 1
        for k in cv: cov[k] = cov.get(k, 0) + 1
    print(f'puzzle screen 14ce:0524: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
    for n, e in fails[:3]: print(f'   run {n}: {e}')
    print('   how the runs ended:', dict(sorted(kinds.items())), ' return values (AX):', dict(sorted(rets.items())))
    print('   runs that took each branch:', dict(sorted(cov.items())))
    print('   present calls from inside the slides had these return addresses:', sorted(hex(x) for x in seen['slide_rets']))
    sys.exit(1 if fails else 0)


main()
