#!/usr/bin/env python3
"""Case generator for kind=hit (harness H2, row P038 of re/PORT_WORKLIST.md, CD): the pointer hit test over a table of rectangles.
Original: the REAL routine 1f95:000f in Unicorn (tools/input_rig.py rig): hit_test(x, y, table far, count, default), a table entry = x1, y1, x2, y2, id (5 words);
the answer is the id of the first rectangle that holds the point, edges included, signed 16-bit compares, or the default.
Cases: the real rectangle tables of the game (verb bar, popup, inventory rows, menus: read from the loaded data segment: every table the screens pass), and random
tables (1..10 entries, small and negative coordinates too, overlapping rectangles), each probed with the points on and around every edge and corner and random points.
Engine: CometEngine::findRect.
Run with the project venv:  re/.venv/bin/python gen/gen_hit.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from input_rig import Rig, DS, W16, U16

TABLE = 0x7000          # a free spot of the data segment image the test writes its rectangles to (above the game's data, below the stack)


def s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


def main():
    rig = Rig(); rnd = random.Random(38); w = CaseWriter('hit'); n = 0; stats = {'hit': 0, 'miss': 0}
    def real(rects, x, y, default):
        d = bytearray(rig.dseg0)
        for i, (a, b, c, e, ident) in enumerate(rects):
            for k, v in enumerate((a, b, c, e, ident)): W16(d, TABLE + 10 * i + 2 * k, v & 0xFFFF)
        rig.reset(d)
        ax = rig.call(0x1F95, 0x000F, (x & 0xFFFF, y & 0xFFFF, TABLE, DS, len(rects), default & 0xFFFF))
        return s16(ax)
    # real tables: the verb bar (7 rectangles), the quit question (2), inventory rows (12), one text menu
    real_tables = {'verbbar': [(6, 4, 41, 34, 0), (51, 4, 86, 34, 1), (96, 4, 131, 34, 2), (141, 4, 176, 34, 3), (186, 4, 221, 34, 4), (231, 4, 266, 34, 5), (276, 4, 311, 34, 6)],
                   'quit': [(68, 132, 114, 145, 0), (201, 63, 247, 76, 1)],
                   'inventory': [(160, 182, 170, 190, -3), (160, 53, 170, 61, -2)] + [(74, 62 + 12 * i, 253, 73 + 12 * i, i) for i in range(10)],
                   'journal': [(54, 46, 166, 189, 0), (167, 46, 279, 189, 1)]}
    tables = [(nm, t) for nm, t in real_tables.items()]
    for k in range(120):
        cnt = rnd.randrange(1, 11); t = []
        for i in range(cnt):
            x1 = rnd.choice([rnd.randrange(-20, 300), rnd.randrange(0, 40)]); y1 = rnd.choice([rnd.randrange(-20, 180), rnd.randrange(0, 40)])
            t.append((x1, y1, x1 + rnd.randrange(0, 90), y1 + rnd.randrange(0, 60), rnd.randrange(-3, 12)))
        tables.append((f'random{k}', t))
    for nm, t in tables:
        pts = set()
        for (x1, y1, x2, y2, ident) in t:
            for x in (x1 - 1, x1, x1 + 1, x2 - 1, x2, x2 + 1):
                for y in (y1 - 1, y1, y1 + 1, y2 - 1, y2, y2 + 1): pts.add((x, y))
        for _ in range(10): pts.add((rnd.randrange(-10, 330), rnd.randrange(-10, 210)))
        for (x, y) in sorted(pts):
            default = rnd.choice([-1, 99, -7])
            exp = real(t, x, y, default); stats['hit' if exp != default else 'miss'] += 1
            w.add(f'hit:{n}', 'hit', None, group='real' if not nm.startswith('random') else 'random', x=x, y=y, default=default, count=len(t),
                  rects=';'.join(','.join(str(v) for v in r) for r in t), exp=exp); n += 1
    p = w.close(); print(f'{w.n} hit cases written to {p}; {stats}')


if __name__ == '__main__':
    main()
