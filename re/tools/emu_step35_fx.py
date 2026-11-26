#!/usr/bin/env python3
"""Step 35 part 3: the REAL per-frame effect routines (spark rain 1d54:02f1 + respawn 0243, lightning 03ee / 04a4 with its random generator 238d:0004, noise rectangle 050d / 05e6,
energy counter 0614, clamped subtract 0645, hint text 112a:005a) in Unicorn (rig = tools/input_rig.py) against tools/step35_fx_model.py.
Real inside the runs: the routine, 0243 / 238d:0004 / 03ee / 050d where the routine calls them.  Stand-ins (arguments logged in order, results from a script shared with the model):
random 168f:0762, set colour 250a:00c2, plot 250a:000d, line 24d5:000a (all verified in earlier steps), empty function 18dd:1568, text load 168f:0a97, string width 2529:018e, shadow text 112a:31be.
Compared: whole data segment (0xF000 bytes) and the ordered log of outside calls (every argument).
Usage: re/.venv/bin/python re/tools/emu_step35_fx.py [rounds] [seed]      MUT=1..19 deliberately wrong models (the test must fail)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import step35_fx_model as M
from unicorn.x86_const import *

MUT = M.MUT
STUBS = {(0x168F, 0x0762): ('random', 1), (0x250A, 0x00C2): ('colour', 1), (0x250A, 0x000D): ('plot', 2), (0x24D5, 0x000A): ('line', 5), (0x18DD, 0x1568): ('empty', 1),
         (0x168F, 0x0A97): ('load_text', 4), (0x2529, 0x018E): ('width', 2), (0x112A, 0x31BE): ('shadow_text', 6), (0x168F, 0x055D): ('section', 4), (0x207C, 0x0483): ('draw_element', 5), (0x24CB, 0x000E): ('copy_screen', 4)}
K = 2654435761


def rand_fn(seed):
    return lambda n, i: (((i + 1) * K + seed * 7919) >> 5) % n if n else 0


def width_fn(seed):
    return lambda i: (((i + 1) * 40503 + seed) >> 3) % 330


def make_rig(seed):
    rig = Rig(); rig.unstub_all(); st = {'nr': 0, 'nw': 0, 'seed': seed}
    def rret(r, a):
        v = rand_fn(st['seed'])(a[0], st['nr']); st['nr'] += 1; return v
    def wret(r, a):
        v = width_fn(st['seed'])(st['nw']); st['nw'] += 1; return v
    def sret(r, a):
        v = M.SEC_FN(st['ns']); st['ns'] += 1; return (v, DS)
    st['ns'] = 0
    for (sg, of), (nm, n) in STUBS.items():
        rig.stub(sg, of, nm, n, rret if nm == 'random' else wret if nm == 'width' else sret if nm == 'section' else None)
    rig.st = st
    return rig


def rds(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    w = lambda a, v: W16(d, a, v)
    w(0x5E68, rnd.choice([0, 1, 2, 3, 5, 8, 8, 0xFFFF, rnd.randrange(0, 9)]))
    for i in range(10): 
        for k in range(4): w(0x5EF2 + 8 * i + 2 * k, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 330), rnd.randrange(0, 330), rnd.randrange(0xFFF0, 0x10000)]))
    for a in (0x5E62, 0x5E64, 0x5E82, 0x5E84, 0x59F0, 0x59F2): w(a, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 320)]))
    w(0x3D42, rnd.choice([0, 1, 2, 3, 6, 0xFFFF, rnd.randrange(0, 7)]))
    w(0x3D3A, rnd.choice([0x6E, 0x6F, 0x70, 0x76, 0x77, 0x78, rnd.randrange(65536)])); w(0x3D3C, rnd.choice([1, 0xFFFF, 1, 0xFFFF, 0, rnd.randrange(65536)]))
    w(0x59B0, rnd.choice([rnd.randrange(65536), 0, 1, 0xFFFF])); w(0x59B2, rnd.choice([rnd.randrange(65536), 0, 1, 0x8000]))
    ok = rnd.random() < 0.75
    x1, y1 = rnd.randrange(-20, 300), rnd.randrange(-20, 190)
    x2, y2 = (x1 + rnd.randrange(1, 120), y1 + rnd.randrange(1, 60)) if ok else (rnd.randrange(-20, 300), rnd.randrange(-20, 190))
    for a, v in zip((0x5E4C, 0x5E4E, 0x5E50, 0x5E52), (x1, y1, x2, y2)): w(a, v)
    w(0x60D8, rnd.randrange(65536))
    w(0x2E6E, rnd.choice([0, 1, 50, 98, 99, 100, 0xFFFF, rnd.randrange(65536)]))
    w(0x2E1A, rnd.choice([0, 0x200, 0x400, 0x1FF, 0x201, rnd.randrange(65536)])); w(0x2E1C, rnd.choice([0, 0, 1, rnd.randrange(65536)]))
    w(0x4278, rnd.choice([0, 1, 5, 20, rnd.randrange(0, 40)]))
    for i in range(0, 50): w(0x3B2A + 2 * i, rnd.choice([0, 0, 1, rnd.randrange(65536)]))
    for a in range(0x7000, 0x7000 + 0x900, 2): w(a, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 40), rnd.randrange(0xFFD0, 0x10000)]))
    for k in range(64): d[0x7000 + 8 * k + 1] = rnd.choice([0, 1, 2, 3, 5, 9, 20, rnd.randrange(256)]) if k % 2 == 0 else rnd.randrange(256)   # section entries: byte +1 = record count (bytes +0 / the rest random)
    w(0x5000 + 0x1A, rnd.randrange(65536)); w(0x5100 + 0x1A, rnd.choice([0, 5, 100, 0x7FFF, 0x8000]))
    return d


def run(rig, entry, args, ds, seed):
    rig.reset(ds); rig.st['nr'] = 0; rig.st['nw'] = 0; rig.st['ns'] = 0; rig.st['seed'] = seed
    rig.call(entry[0], entry[1], args, max_ins=3_000_000)


def check(name, rig, ds_model, c, ax=None):
    if rig.log != c.log:
        i = next((i for i in range(min(len(rig.log), len(c.log))) if rig.log[i] != c.log[i]), min(len(rig.log), len(c.log)))
        return f'{name}: log differs at {i}: real {rig.log[i] if i < len(rig.log) else None} model {c.log[i] if i < len(c.log) else None} (lengths {len(rig.log)}/{len(c.log)})'
    a = rig.ds()
    if a != bytearray(ds_model.b[:0xF000]):
        i = next(i for i in range(0xF000) if a[i] != ds_model.b[i]); return f'{name}: data segment differs at {i:#06x}: real {a[i]:#04x} model {ds_model.b[i]:#04x}'
    regs = rig.regs(('DS', 'SS', 'SP'))
    return None


CASES = {}


def case(name):
    def deco(f): CASES[name] = f; return f
    return deco


def mk(rnd, rig, seed):
    d = rds(rnd, rig); m = bytearray(d)
    c = M.Ctx(M.DS(m), rand_fn(seed), width_fn(seed))
    return d, m, c


@case('rng 238d:0004')
def t_rng(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x238D, 4), (), d, seed)
    ax = M.rng(c)
    e = check('rng', rig, c.ds, c)
    if e: return e
    got = rig.regs(('AX',))['AX']
    cov['rng zero state'] = cov.get('rng zero state', 0) + (c.ds.w(0x59B0) == 0)
    return None if got == ax else f'rng AX real {got:#06x} model {ax:#06x}'


@case('spark respawn 1d54:0243')
def t_resp(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); row = 0x5EF2 + 8 * rnd.randrange(0, 6); run(rig, (0x1D54, 0x0243), (row, DS), d, seed)
    M.spark_respawn(c, row); return check('respawn', rig, c.ds, c)


@case('sparks 1d54:02f1')
def t_sp(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x1D54, 0x02F1), (), d, seed)
    M.sparks_tick(c); cov['respawns'] = cov.get('respawns', 0) + sum(1 for x in c.log if x[0] == 'plot' and False)
    cov['lines'] = cov.get('lines', 0) + sum(1 for x in c.log if x[0] == 'line'); cov['spark plots'] = cov.get('spark plots', 0) + sum(1 for x in c.log if x[0] == 'plot')
    cov['respawn calls (4 randoms)'] = cov.get('respawn calls (4 randoms)', 0) + sum(1 for x in c.log if x == ('random', 11))
    return check('sparks', rig, c.ds, c)


@case('lightning 1d54:03ee')
def t_lt(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); a = [rnd.choice([rnd.randrange(65536), rnd.randrange(0, 330), rnd.randrange(0, 200)]) for _ in range(4)]
    run(rig, (0x1D54, 0x03EE), a, d, seed); M.lightning(c, *a); return check('lightning', rig, c.ds, c)


@case('lightning tick 1d54:04a4')
def t_lt4(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x1D54, 0x04A4), (), d, seed); M.lightning_tick(c)
    cov['rows'] = cov.get('rows', 0) + (c.ds.w(0x3D42) == 0 and sum(1 for x in c.log if x[0] == 'line') // 10)
    return check('lightning tick', rig, c.ds, c)


@case('noise rect 1d54:050d')
def t_nr(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); ok = rnd.random() < 0.75
    x1, y1 = rnd.randrange(-20, 300), rnd.randrange(-20, 190)
    a = [x1, y1, x1 + rnd.randrange(1, 90), y1 + rnd.randrange(1, 40)] if ok else [rnd.randrange(-20, 300) for _ in range(4)]
    run(rig, (0x1D54, 0x050D), a, d, seed); M.noise_rect(c, *a); cov['drawn' if len(c.log) > 1 else 'refused'] = cov.get('drawn' if len(c.log) > 1 else 'refused', 0) + 1
    return check('noise rect', rig, c.ds, c)


@case('noise rect vars 1d54:05e6')
def t_nv(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x1D54, 0x05E6), (), d, seed); M.noise_rect_vars(c); return check('noise rect vars', rig, c.ds, c)


@case('energy 1d54:0614')
def t_en(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); before = c.ds.w(0x2E6E); run(rig, (0x1D54, 0x0614), (), d, seed); M.energy_tick(c)
    cov['incremented'] = cov.get('incremented', 0) + (c.ds.w(0x2E6E) != before); cov['empty-call'] = cov.get('empty-call', 0) + (len(c.log) > 0)
    return check('energy', rig, c.ds, c)


@case('clamped sub 1d54:0645')
def t_sub(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); off = rnd.choice([0x5000, 0x5100]); n = rnd.choice([0, 1, 5, 100, 0x7FFF, 0x8000, 0xFFFF, rnd.randrange(65536)])
    run(rig, (0x1D54, 0x0645), (off, DS, n), d, seed); M.sub_clamped(c, off, DS, n); cov['floored'] = cov.get('floored', 0) + (c.ds.w(off + 0x1A) == 0)
    return check('clamped sub', rig, c.ds, c)


@case('hint text 112a:005a')
def t_hint(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x112A, 0x005A), (), d, seed); M.hint_text(c)
    cov['text loaded'] = cov.get('text loaded', 0) + (len(c.log) == 3 and c.log[0][0] == 'load_text')
    return check('hint text', rig, c.ds, c)


@case('sparks start 1d54:02a1')
def t_ss(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); a = (rnd.randrange(65536), rnd.randrange(65536), rnd.choice([0, 1, 3, 6, 10, 0xFFFF]), rnd.randrange(65536))
    run(rig, (0x1D54, 0x02A1), a, d, seed); M.sparks_start(c, *a); return check('sparks start', rig, c.ds, c)


@case('animation frame 112a:03a1')
def t_af(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); a = (rnd.randrange(65536), rnd.randrange(65536), rnd.randrange(65536), rnd.choice([0, 1, 5, 255, rnd.randrange(65536)]), rnd.randrange(65536), rnd.randrange(65536))
    run(rig, (0x112A, 0x03A1), a, d, seed); M.anim_frame(c, *a); return check('animation frame', rig, c.ds, c)


@case('puzzle draw tile 14ce:0005')
def t_pt(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); a = (rnd.choice([1, 2, 3, 4, 0, 5, rnd.randrange(65536)]), rnd.choice([1, 2, 3, 4, 0, 5, rnd.randrange(65536)]), rnd.choice([0, 3, -3 & 0xFFFF, rnd.randrange(65536)]), rnd.choice([0, 5, rnd.randrange(65536)]))
    for k in range(40): W16(d, 0xA34 + 2 * k, rnd.randrange(65536))
    m = bytearray(d); c = M.Ctx(M.DS(m), rand_fn(seed), width_fn(seed))
    run(rig, (0x14CE, 0x0005), a, d, seed); M.puzzle_draw_tile(c, *a); return check('puzzle draw tile', rig, c.ds, c)


@case('puzzle finger 14ce:0055')
def t_pf(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed); run(rig, (0x14CE, 0x0055), (), d, seed); M.puzzle_draw_finger(c); return check('puzzle finger', rig, c.ds, c)


@case('puzzle field 14ce:04b5')
def t_pfi(rnd, rig, seed, cov):
    d, m, c = mk(rnd, rig, seed)
    for k in range(40): W16(d, 0xA34 + 2 * k, rnd.randrange(65536))
    m = bytearray(d); c = M.Ctx(M.DS(m), rand_fn(seed), width_fn(seed))
    run(rig, (0x14CE, 0x04B5), (), d, seed); M.puzzle_draw_field(c); return check('puzzle field', rig, c.ds, c)


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 35
    bad = 0
    for name, fn in CASES.items():
        rnd = random.Random(seed); fails = []; cov = {}
        for n in range(rounds):
            rig = make_rig(seed + n)
            e = fn(rnd, rig, seed + n, cov)
            if e: fails.append((n, e))
        print(f'{name}: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
        for n, e in fails[:2]: print(f'   run {n}: {e}')
        if cov: print('   coverage:', cov)
        bad += len(fails)
    sys.exit(1 if bad else 0)


main()
