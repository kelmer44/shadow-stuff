#!/usr/bin/env python3
"""Replay of the polygon fill calls that the original made in the co-run (re/corun/corun_polycalls.py -> JSON) as kind=draw cases: expected = the REAL routine 1fc3:000a in Unicorn on a clean
screen and tables (tools/emu_raster.py Real), engine = CometSurface::drawFilledPolygonBody. Used to see whether the engine's fill differs from the original's on the very polygons of the co-run.
Usage: re/.venv/bin/python gen/gen_polyreplay.py calls.json"""
import json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from emu_raster import Real
calls = json.load(open(sys.argv[1]))
real = Real('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE')
def sparse(scr): return b''.join(struct.pack('<I', (i << 8) | v) for i, v in enumerate(scr[:64000]) if v)
w = CaseWriter('polyreplay')
for n, k in enumerate(calls):
    P = [tuple(p) for p in k['points']]
    clip = k['clip']                        # (y1, y2, x1, x2) as the window words are stored
    cx1, cy1, cx2, cy2 = clip[2], clip[0], clip[3], clip[1]
    real.setup((cx1, cy1, cx2, cy2)); real.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in P))
    real.run(0x1FC3, 0x000A, (k['xoff'] & 0xFFFF, k['yoff'] & 0xFFFF, 0, 0x7000, len(P), k['colour']))
    w.add(f'polyreplay:{n}:t{k["tick"]}', 'draw', sparse(real.screen()), prim='poly_any', group='t%d' % k['tick'], cx1=cx1, cy1=cy1, cx2=cx2, cy2=cy2, x1=0, y1=0, x2=0, y2=0, colour=k['colour'],
          pts=';'.join(f'{x + k["xoff"]}:{y + k["yoff"]}' for x, y in P))
w.close(); print(len(calls), 'cases')
