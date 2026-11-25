#!/usr/bin/env python3
"""Step 31: the software mouse pointer DRAWING of module 2282, REAL routines in Unicorn vs tools/cursor_draw_model.py.
  2282:06e7 timer hook   2282:0530 hook before the frame copy   2282:0543 hook after it   (0650 / 0689 / 0796 / 07e0 / 05b4 / 057f run inside them)
Compared: whole data segment, the code-segment state (cs:0..0x41B, incl. the save-under and clip buffers) and three whole 64 KB screens.
Shapes are synthetic but well-formed (rows of triples with total width <= 16) and also random bytes that stay in range; positions cover the whole clamp range and beyond the clip edges.
Usage: re/.venv/bin/python re/tools/emu_cursor_draw.py [rounds] [seed]      MUT=1..4 wrong models (the test must fail)"""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import cursor_draw_model as CM
from emu_scenestart import cs_get, cs_put, scr_read, CUR

MUT = int(os.environ.get('MUT', '0'))
SEGS = (0x6000, 0x8000, 0x9000)
SHAPE_OFF = 0x7100


def make_shape(rnd, rows=16):
    out = bytearray()
    for _ in range(rows):
        n = rnd.randrange(1, 4); room = 16; out.append(n)
        for _ in range(n):
            skip = rnd.randrange(0, min(room, 4) + 1); room -= skip
            words = rnd.randrange(0, room // 4 + 1) if room else 0; room -= 4 * words
            nb = rnd.randrange(0, min(room, 3) + 1); room -= nb
            out += bytes([skip, words, nb]) + bytes(rnd.randrange(0, 256) for _ in range(words * 4 + nb))
        out.append(max(room, 0))
    return bytes(out)


def case(rnd):
    d = bytearray(Rig_dseg0)
    for a, v in ((0x59F0, 0), (0x59F2, SEGS[0]), (0x59F4, rnd.choice([0, 0, 0, 0x140])), (0x59F6, rnd.choice([SEGS[1], SEGS[1], SEGS[1], SEGS[2], SEGS[0]]))):
        W16(d, a, v)
    mx = rnd.choice([rnd.randrange(0, 0x140), rnd.randrange(0x120, 0x140), 0, 0x13F, 0x130, rnd.randrange(0, 0x140)])
    my = rnd.choice([rnd.randrange(0, 200), rnd.randrange(180, 200), 0, 199, 0xB8, rnd.randrange(0, 200)])
    W16(d, 0x5A14, mx); W16(d, 0x5A16, my)
    cs = bytearray(rnd.randrange(256) for _ in range(0x41B))
    cs[0x1A] = rnd.choice([0xFF, 0xFF, 0xFF, 0])
    W16(cs, 0, rnd.choice([0, 0, 0, 0xFFFF])); W16(cs, 6, rnd.choice([16, 16, 5, 0])); W16(cs, 8, rnd.choice([16, 16, 7, 0]))
    W16(cs, 2, rnd.choice([mx, mx, rnd.randrange(0, 0x140)])); W16(cs, 4, rnd.choice([my, my, rnd.randrange(0, 200)]))
    W16(cs, 0x0E, rnd.choice([mx, rnd.randrange(0, 0x140)])); W16(cs, 0x10, rnd.choice([my, rnd.randrange(0, 200)]))
    W16(cs, 0x12, rnd.choice([U16(d, 0x59F4), rnd.randrange(65536)])); W16(cs, 0x14, rnd.choice([U16(d, 0x59F6), rnd.randrange(65536)]))
    W16(cs, 0x0A, rnd.randrange(0, 0x4000)); W16(cs, 0x0C, rnd.choice(SEGS))
    W16(cs, 0x16, SHAPE_OFF); W16(cs, 0x18, DS)
    shape = make_shape(rnd); d[SHAPE_OFF:SHAPE_OFF + len(shape)] = shape
    return d, cs


Rig_dseg0 = None


def main():
    global Rig_dseg0
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig(); Rig_dseg0 = rig.dseg0; rig.unstub_all()
    good = bad = 0; cov = {}; samples = []
    for n in range(rounds):
        d, cs = case(rnd); screens = {s: bytes(rnd.randrange(256) for _ in range(0x10000)) for s in SEGS}
        kind = rnd.choice(['timer', 'before', 'after', 'seq']); calls = {'timer': [0x6E7], 'before': [0x530], 'after': [0x543], 'seq': [0x530, 0x543, 0x6E7]}[kind]
        rig.reset(d); cs_put(rig, cs)
        for s, b in screens.items(): rig.uc.mem_write(s * 16, b)
        m = CM.Pointer(d, cs, {s: bytearray(b) for s, b in screens.items()}, DS, CUR, MUT)
        for c in calls:
            rig.call(CUR, c, ()); {0x6E7: m.timer, 0x530: m.hook_before, 0x543: m.hook_after}[c]()
        if MUT == 3: m.scw(0, 0)
        ok = rig.ds() == bytearray(m.m[:0xF000]) and cs_get(rig) == m.cs[:0x41B] and all(scr_read(rig, s) == m.segs[s] for s in SEGS)
        cov[kind] = cov.get(kind, 0) + 1
        if m.cs[0x1A] and m.cw(8) < 16 and m.cw(8) > 0: cov['clipped-width draws'] = cov.get('clipped-width draws', 0) + 1
        if m.cs[0x1A] and m.cw(6) < 16 and m.cw(6) > 0: cov['clipped-height draws'] = cov.get('clipped-height draws', 0) + 1
        if sum(1 for s in SEGS if m.segs[s] != bytearray(screens[s])): cov['screens changed'] = cov.get('screens changed', 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, kind, [(hex(i), cs_get(rig)[i], m.cs[i]) for i in range(0x41B) if cs_get(rig)[i] != m.cs[i]][:6], [(hex(s), sum(1 for i in range(0x10000) if scr_read(rig, s)[i] != m.segs[s][i])) for s in SEGS]))
    print(f'pointer drawing 2282:06e7 / 0530 / 0543: {good}/{rounds} identical, {bad} different, seed {seed}\n  coverage: {cov}')
    for s in samples: print('  DIFF', s)
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
