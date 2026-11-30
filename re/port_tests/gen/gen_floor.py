#!/usr/bin/env python3
"""Case generator for kind=floor (harness H2, row P026 of re/PORT_WORKLIST.md, CD): the floor table built from a scene's walk-area polyline.
Original: the REAL routine 2004:047e (through 168f:0f3a) in Unicorn (tools/emu_actor.py rig, SHADOWCD/SHADOW.EXE) on every real walk area of the CD (257) and 300
random polylines, the table at DS:339E pre-filled with random stale bytes (bytes the routine does not write must stay). The 320 table bytes are the expectation.
Engine: Scene::initBounds (which calls initBoundsMap) on the same points (x stored as x / 2 in a byte), the table pre-filled the same way.
Run with the project venv:  re/.venv/bin/python gen/gen_floor.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_actor as EA
import scene_geom


def main():
    rnd = random.Random(1993); rig = EA.Rig(); w = CaseWriter('floor'); n = 0
    cases = []
    for sc in scene_geom.all_scenes():
        for _, _, pts in sc['walk']: cases.append(('real', pts))
    for _ in range(300):
        k = rnd.randrange(2, 12); xs = sorted(rnd.sample(range(1, 159), k - 2)); xs = [0] + [x * 2 for x in xs] + [318]
        cases.append(('random', [(x, rnd.randrange(0, 200)) for x in xs]))
    for kind, pts in cases:
        assert all(x % 2 == 0 and 0 <= x < 512 and 0 <= y < 256 for x, y in pts), pts
        d = bytearray(rig.dseg0)
        EA.w16(d, 0x41A8, len(pts))
        for i, (x, y) in enumerate(pts): EA.w16(d, 0x41AA + 4 * i, x); EA.w16(d, 0x41AC + 4 * i, y)
        stale = bytes(rnd.randrange(256) for _ in range(0x142))
        d[0x339E:0x339E + 0x142] = stale
        got = EA.real_floor(rig, d)
        exp = bytes(got[0x339E:0x339E + 320])
        vertical_end = pts[-1][0] == pts[-2][0]
        w.add(f'floor:{n}', 'floor', None, group=f'{kind}_{"vertical" if vertical_end else "slanted"}_end', pts=';'.join(f'{x},{y}' for x, y in pts), stale=stale[:320].hex(), exp=exp.hex()); n += 1
    p = w.close(); print(f'{w.n} floor cases written to {p}; {sum(1 for _, p in cases if p[-1][0] == p[-2][0])} end with a vertical segment')


if __name__ == '__main__':
    main()
