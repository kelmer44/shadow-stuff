#!/usr/bin/env python3
"""Scene-start helpers and the cursor module (Step 30): REAL routines in Unicorn against tools/input_model.py, whole data segment + screen segments + code-segment state compared.
  2004:001b / 0059 / 0096 / 00dd  screen slide primitives   1b34:0ccd (+0d47, 0d52)  scrolling transition (the 2004 routines run for real; copy_screen, present, 168f:05d4 stubbed)
  168f:1f2e  actors into the depth list (168f:08c6 and the memmove run for real)   1b34:1547  background reload wrapper (2436:000c stubbed: its arguments are compared)
  2282:041b set shape, 0485 show/hide (+0650 restore), 04ed install, 1062:01a1 wrapper
Usage: re/.venv/bin/python re/tools/emu_scenestart.py [rounds] [seed]     MUT=1..4 wrong models (must be detected)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import input_model as IM
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
SCR, BG = 0x6000, 0x7000
CUR = 0x2282


def scr_read(rig, seg): return bytearray(rig.uc.mem_read(seg * 16, 0x10000))


def fuzz_screens(rnd, rig, d, offs=False):
    W16(d, 0x59F0, 0); W16(d, 0x59F2, SCR); W16(d, 0x5E82, 0); W16(d, 0x5E84, BG)
    if offs and rnd.random() < .3: W16(d, 0x59F0, rnd.choice([0, 2, 0x100, 0x500])); W16(d, 0x5E82, rnd.choice([0, 2, 0x300]))
    W16(d, 0x59F4, rnd.randrange(65536)); W16(d, 0x59F6, rnd.randrange(65536))
    W16(d, 0, rnd.choice([0, 0, 0, 320, 640, 2, 1])) if rnd.random() < .3 else None
    scr = bytes(rnd.randrange(256) for _ in range(0x10000)); bg = bytes(rnd.randrange(256) for _ in range(0x10000))
    return scr, bg


def load_screens(rig, scr, bg): rig.uc.mem_write(SCR * 16, scr); rig.uc.mem_write(BG * 16, bg)


def t_slide(rig, rnd, rounds):
    """the four primitives with random widths/offsets (the game uses width 0x28 and offsets 0..0x118 only)"""
    rig.unstub_all(); good = bad = 0; samples = []; cov = {}
    for n in range(rounds):
        d = bytearray(rig.dseg0); scr, bg = fuzz_screens(rnd, rig, d, True)
        kind = rnd.choice(['001b', '0059', '0096', '00dd']); width = rnd.choice([0x28, 0x28, rnd.randrange(0, 320), rnd.randrange(1, 160) * 2]); off = rnd.choice([0, 0x28, 0x118, rnd.randrange(0, 321)])
        if off + width > 320: off = 320 - width                  # beyond that the source pointer wraps the 64 KB segment (a word read at offset FFFF): never happens in the game (0x118 + 0x28 = 0x140)
        rig.reset(d); load_screens(rig, scr, bg)
        args = (width,) if kind in ('001b', '0059') else (width, off)
        rig.call(0x2004, int(kind, 16), args)
        m = IM.Screens(d, scr, bg)
        {'001b': lambda: m.shift_left(width, MUT), '0059': lambda: m.shift_right(width, MUT), '0096': lambda: m.edge_right(width, off, MUT), '00dd': lambda: m.edge_left(width, off, MUT)}[kind]()
        ok = scr_read(rig, SCR) == m.scr and scr_read(rig, BG) == m.bg and rig.ds() == bytearray(m.m[:0xF000])
        cov[kind] = cov.get(kind, 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, kind, width, off))
    return good, bad, cov, samples


def t_transition(rig, rnd, rounds):
    rig.unstub_all(); good = bad = 0; samples = []; cov = {}
    rig.stub(0x24CB, 0x000E, 'copy_screen', 4); rig.stub(0x2546, 0x0109, 'present', 0); rig.stub(0x168F, 0x05D4, 'f168f_05d4', 0)
    for n in range(max(rounds // 20, 20)):                 # each run moves 8 x 64000 bytes in Python: fewer rounds
        d = bytearray(rig.dseg0); scr, bg = fuzz_screens(rnd, rig, d)
        which = rnd.choice(['0d47', '0d52', 'ccd-1', 'ccd0', 'ccd5'])
        rig.reset(d); load_screens(rig, scr, bg)
        if which == '0d47': rig.call(0x1B34, 0x0D47, ()); direction = 0xFFFF
        elif which == '0d52': rig.call(0x1B34, 0x0D52, ()); direction = 0
        else: direction = {'ccd-1': 0xFFFF, 'ccd0': 0, 'ccd5': 5}[which]; rig.call(0x1B34, 0x0CCD, (direction,))
        m = IM.Screens(d, scr, bg); m.slide(direction, MUT)
        ok = scr_read(rig, SCR) == m.scr and scr_read(rig, BG) == m.bg and rig.ds() == bytearray(m.m[:0xF000]) and rig.log == m.log
        cov[which] = cov.get(which, 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, which, rig.log[:3], m.log[:3]))
    return good, bad, cov, samples


def t_depth(rig, rnd, rounds):
    rig.unstub_all(); good = bad = 0; samples = []; cov = {'inserted': 0}
    for n in range(rounds):
        d = bytearray(rig.dseg0); cnt = rnd.choice([0, 1, 2, 5, 20, 60, 120]); d[0x34DE] = cnt
        keys = sorted(rnd.randrange(256) for _ in range(cnt)) if rnd.random() < .7 else [rnd.randrange(256) for _ in range(cnt)]
        for i in range(cnt): d[0x34E0 + 2 * i] = keys[i]; d[0x34E1 + 2 * i] = rnd.choice([0x10, 0x10, rnd.randrange(256)])
        for k in range(11):
            rec = 0x2E54 + 0x34 * k
            W16(d, rec + 0x1A, rnd.choice([0, 0xA, 0xA, rnd.randrange(65536)])); d[rec + 0x32] = rnd.choice([0, 1, 1, rnd.randrange(256)])
            W16(d, rec + 2, rnd.choice([rnd.randrange(0, 200), rnd.randrange(65536), 0xFF, 0x100, 0x1FF]))
        rig.reset(d); rig.call(0x168F, 0x1F2E, ())
        m = bytearray(d); IM.model_depth_insert_actors(m, MUT)
        if MUT == 3: m[0x34DE] = (m[0x34DE] + 1) & 0xFF
        ok = rig.ds() == bytearray(m[:0xF000])
        cov['inserted'] += m[0x34DE] - d[0x34DE] & 0xFF
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, cnt, [(hex(i), rig.ds()[i], m[i]) for i in range(0x34DE, 0x36E0) if rig.ds()[i] != m[i]][:6]))
    return good, bad, cov, samples


def t_reload(rig, rnd, rounds):
    rig.unstub_all(); rig.stub(0x2436, 0x000C, 'pak_load_entry_into', 5); good = bad = 0; samples = []
    for n in range(rounds):
        d = bytearray(rig.dseg0)
        for a in (0x5E84, 0x5E82, 0x2E14, 0x4234, 0x4232): W16(d, a, rnd.randrange(65536))
        rig.reset(d); rig.call(0x1B34, 0x1547, ())
        exp = [('pak_load_entry_into', U16(d, 0x4232), U16(d, 0x4234), U16(d, 0x2E14), U16(d, 0x5E82), U16(d, 0x5E84))]
        ok = rig.log == exp and rig.ds() == bytearray(d[:0xF000])
        if ok: good += 1
        else:
            bad += 1; samples.append((n, rig.log, exp)) if len(samples) < 3 else None
    return good, bad, {}, samples


# ---------------------------------------------------------------- cursor module
def cs_get(rig): return bytearray(rig.uc.mem_read(CUR * 16, 0x41B))
def cs_put(rig, b): rig.uc.mem_write(CUR * 16, bytes(b))


def fuzz_cursor(rnd, rig):
    d = bytearray(rig.dseg0)
    for a in (0x5A14, 0x5A16, 0x5DA6, 0x59F6, 0x59F4):
        W16(d, a, rnd.choice([0, 1, 3, rnd.randrange(65536), rnd.randrange(65536)]))
    d[0x5DA8] = rnd.choice([1, 1, 0, 2])
    for i in range(0, 0x80, 2): W16(d, 0x5978 + i, rnd.randrange(65536))
    cs = bytearray(rnd.randrange(256) for _ in range(0x41B))
    cs[0x1A] = rnd.choice([0, 0xFF, 0xFF, 1, rnd.randrange(256)])
    W16(cs, 6, rnd.choice([0, 1, 16, 16, 16, 5])); W16(cs, 8, rnd.choice([0, 16, 16, 12, 5, 0xFFFE, 1]))
    W16(cs, 0x0A, rnd.randrange(0, 0xE000)); W16(cs, 0x0C, SCR)
    W16(cs, 0x14, rnd.choice([U16(d, 0x59F6), U16(d, 0x59F6), rnd.randrange(65536)]))
    return d, cs


def t_cursor(rig, rnd, rounds):
    good = bad = 0; samples = []; cov = {}
    for n in range(rounds):
        d, cs = fuzz_cursor(rnd, rig); scr = bytes(rnd.randrange(256) for _ in range(0x10000))
        kind = rnd.choice(['shape', 'shape0', 'show', 'hide', 'hide', 'wrapper', 'install', 'ff'])
        rig.unstub_all(); rig.stub(0x236A, 0x0158, 'timer_hook_add', 2)
        W16(d, 0x7000, 0)
        shape_src = bytes(rnd.randrange(256) for _ in range(512)); d[0x7100:0x7300] = shape_src
        rig.reset(d); cs_put(rig, cs); rig.uc.mem_write(SCR * 16, scr)
        c = IM.Cursor(d, cs, bytearray(scr)); c.shape_src = shape_src
        if kind in ('shape', 'shape0', 'ff'):
            idx = {'shape': rnd.randrange(1, 12), 'shape0': 0, 'ff': rnd.choice([0xFF, 0x1FF, 0xFFFF])}[kind]
            ret = rig.call(CUR, 0x041B, (idx, 0x7100, DS)); dx = rig.uc.reg_read(UC_X86_REG_DX)
            c.set_shape(idx, 0x7100, DS, MUT); ok = (ret, dx) == (c.ax, c.dx)
        elif kind == 'show': rig.call(CUR, 0x0485, (rnd.randrange(65536), 0)); c.show_hide(0, 0, MUT); ok = True
        elif kind == 'hide': a = rnd.randrange(65536); b = rnd.randrange(1, 65536); rig.call(CUR, 0x0485, (a, b)); c.show_hide(a, b, MUT); ok = True
        elif kind == 'wrapper':
            a = rnd.randrange(65536); b = rnd.choice([0, 0x40, rnd.randrange(65536)]); rig.call(0x1062, 0x01A1, (a, b)); c.wrapper(a, b); ok = True
        else: rig.call(CUR, 0x04ED, ()); c.install(); ok = rig.log == c.log
        if MUT == 2 and kind == 'hide': c.cs[0x1A] = 0xFF
        ok = ok and cs_get(rig) == c.cs and scr_read(rig, SCR) == c.scr and rig.ds() == bytearray(c.m[:0xF000])
        cov[kind] = cov.get(kind, 0) + 1
        if kind == 'hide' and U16(cs, 0x14) == U16(d, 0x59F6) and cs[0x1A]: cov['pixels restored'] = cov.get('pixels restored', 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, kind, [(hex(i), cs_get(rig)[i], c.cs[i]) for i in range(0x41B) if cs_get(rig)[i] != c.cs[i]][:6]))
    return good, bad, cov, samples


def t_zoom(rig, rnd, rounds):
    rig.unstub_all(); good = bad = 0; samples = []; cov = {}
    DST = 0x8000
    for n in range(max(rounds // 10, 30)):
        d = bytearray(rig.dseg0); W16(d, 0x59F0, 0); W16(d, 0x59F2, SCR); W16(d, 0x59F4, 0); W16(d, 0x59F6, DST)
        if rnd.random() < .2: W16(d, 0x59F4, rnd.choice([0, 0x40, 0x500]))
        if rnd.random() < .1: W16(d, 0, rnd.choice([0, 320, 2]))
        src = bytes(rnd.randrange(256) for _ in range(0x10000)); dst = bytes(rnd.randrange(256) for _ in range(0x10000))
        kind = rnd.choice(['0322', '02a9', '0236']); x = rnd.choice([rnd.randrange(0, 320), rnd.randrange(0, 320), 0, 319, 0xFFF0, rnd.randrange(65536)]); y = rnd.choice([rnd.randrange(0, 200), rnd.randrange(0, 200), 0, 199, 0xFFF0, rnd.randrange(65536)])
        rig.reset(d); rig.uc.mem_write(SCR * 16, src); rig.uc.mem_write(DST * 16, dst)
        rig.call(0x2004, int(kind, 16), (x, y))
        m = IM.Zoom(d, src, dst); {'0322': m.zoom2, '02a9': m.zoom3, '0236': m.zoom4}[kind](x, y, MUT)
        ok = scr_read(rig, DST) == m.dst and scr_read(rig, SCR) == bytearray(src) and rig.ds() == bytearray(m.m[:0xF000])
        cov[kind] = cov.get(kind, 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, kind, x, y, sum(1 for i in range(0x10000) if scr_read(rig, DST)[i] != m.dst[i])))
    return good, bad, cov, samples


def t_dissolve(rig, rnd, rounds):
    rig.unstub_all(); rig.stub(0x2546, 0x00E0, 'wait_vretrace', 0); good = bad = 0; samples = []; cov = {'bytes changed': 0}
    DST = 0x8000
    for n in range(max(rounds // 20, 20)):
        d = bytearray(rig.dseg0); W16(d, 0x59F2, SCR); W16(d, 0x59F6, DST); W16(d, 0x3D5C, rnd.choice([0, 1, 2, 0x1234]))
        src = bytes(rnd.randrange(256) for _ in range(0x10000)); dst = bytes(rnd.randrange(256) for _ in range(0x10000))
        rig.reset(d); rig.uc.mem_write(SCR * 16, src); rig.uc.mem_write(DST * 16, dst)
        rig.call(0x2004, 0x0190, ())
        m = IM.Dissolve(d, src, dst); m.run(MUT)
        ok = scr_read(rig, DST) == m.dst and scr_read(rig, SCR) == bytearray(src) and rig.ds() == bytearray(m.m[:0xF000]) and rig.log == m.log
        cov['bytes changed'] += sum(1 for i in range(64000) if m.dst[i] != dst[i])
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, rig.log[:2], sum(1 for i in range(0x10000) if scr_read(rig, DST)[i] != m.dst[i])))
    return good, bad, cov, samples


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig(); fails = 0
    for name, fn, cnt in (('screen slide primitives 2004:001b/0059/0096/00dd', t_slide, rounds // 5), ('scroll transition 1b34:0ccd/0d47/0d52', t_transition, rounds),
                          ('depth list insert actors 168f:1f2e', t_depth, rounds), ('background reload 1b34:1547', t_reload, rounds), ('cursor 2282:041b/0485/0650/04ed + 1062:01a1', t_cursor, rounds), ('zoom effect 2004:0322/02a9/0236', t_zoom, rounds), ('dissolve transition 2004:0190 (consumer of DS:3D5C)', t_dissolve, rounds)):
        good, bad, cov, samples = fn(rig, rnd, cnt); fails += bad
        print(f'{name}: {good}/{good + bad} identical, {bad} different, seed {seed}\n  coverage: {cov}')
        for s in samples: print('  DIFF', s)
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)
