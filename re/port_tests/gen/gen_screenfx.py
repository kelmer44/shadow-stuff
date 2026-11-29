#!/usr/bin/env python3
"""Case generator for kind=screenfx (harness H2, rows P020 / P021 of re/PORT_WORKLIST.md, CD): the zoom effects and the entry dissolve.
Original: the REAL routines in Unicorn (tools/emu_scenestart.py rig, SHADOWCD/SHADOW.EXE):
  zoom2 / zoom3 / zoom4   2004:0322 / 02a9 / 0236 with the centre (x, y): the whole 64,000-byte display after the call
  dissolve                2004:0190: the display after each of its 7 phases (hashed), read at the retrace waits between the phases
The work screen and the display start as pseudo-random buffers (xorshift32 of a seed; the same function in the kind).
Engine: Screen::screenZoomEffect2x / 3x / 4x and Screen::dissolvePhase.
Run with the project venv:  re/.venv/bin/python gen/gen_screenfx.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
import emu_scenestart as ES
from input_rig import Rig, W16

SCR, DST = ES.SCR, 0x8000


def buf(seed, n=0x10000):
    x = (seed * 2654435761 + 12345) & 0xFFFFFFFF or 1; out = bytearray(n)
    for i in range(n):
        x ^= (x << 13) & 0xFFFFFFFF; x ^= x >> 17; x ^= (x << 5) & 0xFFFFFFFF; out[i] = x & 0xFF
    return bytes(out)


def main():
    rig = Rig(); rig.unstub_all(); rnd = random.Random(20); w = CaseWriter('screenfx'); n = 0
    centres = [(0, 0), (319, 199), (160, 100), (0, 199), (319, 0), (-5, -5), (400, 300), (79, 49), (80, 80), (81, 81), (159, 99), (239, 149), (213, 133), (53, 50), (40, 44)]
    for _ in range(60): centres.append((rnd.randrange(-100, 450), rnd.randrange(-100, 300)))
    for kind, off, grp in (('0322', 0x0322, 'zoom2'), ('02a9', 0x02A9, 'zoom3'), ('0236', 0x0236, 'zoom4')):
        for (x, y) in centres:
            seed = rnd.randrange(1, 1 << 30); src = buf(seed); dst = buf(seed + 1)
            d = bytearray(rig.dseg0); W16(d, 0x59F0, 0); W16(d, 0x59F2, SCR); W16(d, 0x59F4, 0); W16(d, 0x59F6, DST)
            rig.reset(d); rig.uc.mem_write(SCR * 16, src); rig.uc.mem_write(DST * 16, dst)
            rig.call(0x2004, off, (x & 0xFFFF, y & 0xFFFF))
            out = bytes(rig.uc.mem_read(DST * 16, 64000))
            w.add(f'screenfx:{grp}:{n}', 'screenfx', None, group=grp, sub=grp, seed=seed, x=x, y=y, exp='%016x' % fnv1a64(out)); n += 1
    snaps = []
    def on_wait(r, a):
        snaps.append(bytes(r.uc.mem_read(DST * 16, 64000)))
        return 0
    rig.stub(0x2546, 0x00E0, 'wait_vretrace', 0, on_wait)
    for k in range(12):
        seed = rnd.randrange(1, 1 << 30); src = buf(seed); dst = buf(seed + 1)
        d = bytearray(rig.dseg0); W16(d, 0x59F2, SCR); W16(d, 0x59F6, DST); W16(d, 0x3D5C, 1)
        rig.reset(d); rig.uc.mem_write(SCR * 16, src); rig.uc.mem_write(DST * 16, dst); snaps.clear()
        rig.call(0x2004, 0x0190, ())
        final = bytes(rig.uc.mem_read(DST * 16, 64000))
        phases = [snaps[i] for i in range(2, 14, 2)] + [final]          # the display read at the first wait of phases 1..6 = after phases 0..5, then after phase 6
        assert len(snaps) == 14 and len(phases) == 7
        w.add(f'screenfx:dissolve:{n}', 'screenfx', None, group='dissolve', sub='dissolve', seed=seed, x=0, y=0, exp=','.join('%016x' % fnv1a64(p) for p in phases)); n += 1
    p = w.close(); print(f'{w.n} screenfx cases written to {p}')


if __name__ == '__main__':
    main()
