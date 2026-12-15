#!/usr/bin/env python3
"""Case generator for kind=map (harness H2, row F024 of re/FLOPPY_WORKLIST.md, floppy): the town map's rules.
Original: the REAL floppy map routine 108b:21a1 in Unicorn (tools/floppy_rig.py; screen, text, copy, present and wait callees stubbed): the scene number DS:23BC
(start place = scene mod 30), the story variables (DS:30EE + 2 n; random values in all 128, the five the map uses set on purpose) and a script of key states per frame (DS:41C4 direction bits, DS:41C8 last key: 0, Esc 1,
Enter 0x1C); after the script the player presses Esc. Observed: the cursor at the end (read from the routine's stack frame just before it returns) and the module and
scene it stores in DS:23B8 / DS:23BE when Enter is pressed over an unlocked place (a marker value otherwise).
Engine: GuiTownMap::startCursor, moveCursorFloppy, findUnlockedPlace and destination frame by frame.
Run with the project venv:  re/.venv/bin/python gen/gen_map.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig
from unicorn.x86_const import UC_X86_REG_BP, UC_X86_REG_SS, UC_X86_REG_AX

LAST = {'N': 0, 'E': 1, 'R': 0x1C}
SCENES = [0, 1, 2, 3, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 30, 31, 33, 36, 37, 42, 52, 53, 60, 66, 75, 82, 29, 23, 24, 25, 26, 27, 28]


def run_original(rig, scene, vars_, bits, keys):
    rig.reset()
    rig.setw(0x23BC, scene); rig.setw(0x23B8, 0x7777); rig.setw(0x23BE, 0x7777)
    for n, v in enumerate(vars_): rig.setw(0x30EE + 2 * n, v)       # all the story variables: the map must read only the right ones
    st = {'f': 0, 'xy': None}
    def top(r):
        f = st['f']; st['f'] += 1
        r.setb(0x41C4, bits[f] if f < len(bits) else 0); r.setb(0x41C8, LAST[keys[f]] if f < len(keys) else 1)
    def end(r):
        bp = r.uc.reg_read(UC_X86_REG_BP); ss = r.uc.reg_read(UC_X86_REG_SS)
        st['xy'] = struct.unpack('<HH', bytes(r.uc.mem_read(ss * 16 + bp - 0x1B8, 2)) + bytes(r.uc.mem_read(ss * 16 + bp - 0x1B6, 2)))
    rig.on(0x108B, 0x22B3, top); rig.on(0x108B, 0x2545, end)
    rig.call(0x108B, 0x21A1, max_ins=20000000)
    return st['xy'], rig.w(0x23B8), rig.w(0x23BE)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    rnd = random.Random(seed); rig = FloppyRig(); w = CaseWriter('map')
    for nm, a in (('copy', (0x1F93, 0x000A, 4)), ('text', (0x13F2, 0x09A6, 4)), ('elem', (0x1C3C, 0x0483, 5)), ('width', (0x2054, 0x0196, 2, 40)),
                  ('text2', (0x108B, 0x207D, 6)), ('present', (0x2071, 0x0111, 0)), ('wait', (0x108B, 0x0003, 0))):
        rig.stub(a[0], a[1], nm, a[2], a[3] if len(a) > 3 else None)
    ok = 0
    for i in range(n):
        scene = rnd.choice(SCENES)
        mask = rnd.choice([0x3FF, 0x3FF, rnd.randrange(1 << 10), 0x3FF ^ (1 << rnd.randrange(10)), 0])
        v3 = rnd.choice([0, 0, 1, 2]); v4 = rnd.choice([0, 1, 2, 3, 4]); v5 = rnd.choice([0, 2, 2, 1]); v6 = rnd.choice([0, 0, 1])
        L = rnd.randrange(1, 60)
        bits = [rnd.choice([0, 1, 2, 4, 8, 5, 9, 6, 10, 8, 8, 1]) if rnd.random() < 0.8 else 0 for _ in range(L)]
        keys = ''.join(rnd.choice('NNNNNNR') for _ in range(L))
        vars_ = [rnd.randrange(65536) if rnd.random() < 0.7 else rnd.randrange(4) for _ in range(128)]      # noise in every variable ...
        vars_[2], vars_[3], vars_[4], vars_[5], vars_[6] = mask, v3, v4, v5, v6                           # ... except the five the map uses
        xy, mod, sc = run_original(rig, scene, vars_, bits, keys)
        w.add(f'm{i}', 'map', None, group='frames', scene=scene, vars=','.join(map(str, vars_)), bits=','.join(map(str, bits)), keys=keys,
              exp_x=xy[0], exp_y=xy[1], exp_module=mod, exp_scene=sc)
        ok += mod != 0x7777
    p = w.close(); print(f'{w.n} map cases written to {p}; {ok} of them end by choosing a place')


if __name__ == '__main__':
    main()
