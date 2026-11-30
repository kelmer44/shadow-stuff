#!/usr/bin/env python3
"""Case generator for kind=blockhit (harness H2, row P094 of re/PORT_WORKLIST.md, CD): which blocking box of a scene an actor rectangle hits.
Original: the table the real loader routine 168f:077e builds from the overlay (`zone_table` of tools/emu_step34_loader.py, compared with the real loader on all 155 scenes) and the
hit test of the real routine 1cc6:04b7 as modelled in tools/actor_model.py `block_hit` (run against the real routine in Step 28): four bytes a box, x doubled, boxes with x1 == x2 skipped,
inclusive overlap with the actor rectangle, the first box that overlaps wins. Inputs: the overlay files written by gen_blockrects.py (155 real overlays and perturbed copies) and
for each 40 probe rectangles (around every box edge, near the left screen edge where boxes with a negative left edge sit, and anywhere). Engine: Scene::initBlockingRectsFromAnimation then
Scene::checkCollisionWithBlockingRects for each probe, reported as the index of the box hit or -1.
Run with the project venv (after gen_blockrects.py):  re/.venv/bin/python gen/gen_blockhit.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES
import emu_step34_loader as L


def main():
    rnd = random.Random(94); w = CaseWriter('blockhit'); n = 0; hits = 0; probes_total = 0
    for f in sorted((CASES / 'blk').glob('*.bin')):
        va = f.read_bytes(); cnt, tbl = L.zone_table(va)
        rows = [tuple(tbl[4 * i:4 * i + 4]) for i in range(cnt)]
        probes = []
        for k in range(40):
            if rows and k < 28:
                b = rnd.choice(rows); x1, y1, x2, y2 = b[0] * 2, b[1], b[2] * 2, b[3]
                if k % 4 == 0: x = rnd.randrange(0, 40)                                  # near the left screen edge
                else: x = rnd.randrange(min(x1, x2) - 14, max(x1, x2) + 15)
                y = rnd.randrange(min(y1, y2) - 10, max(y1, y2) + 11)
            else:
                x = rnd.randrange(0, 320); y = rnd.randrange(0, 200)
            pw, ph = rnd.randrange(0, 30), rnd.randrange(0, 14)
            probes.append((x, y, x + pw, y + ph))
        exp = []
        for (px1, py1, px2, py2) in probes:
            res = -1
            for i, (a, b, c, d) in enumerate(rows):
                bx1, by1, bx2, by2 = a * 2, b, c * 2, d
                if bx1 != bx2 and not (px1 > bx2 or py1 > by2 or px2 < bx1 or py2 < by1): res = i; break
            exp.append(res); hits += res >= 0
        probes_total += len(probes)
        w.add(f'blockhit:{n}', 'blockhit', None, group=f.stem.split('_')[-1], file=str(f), probes=';'.join('%d,%d,%d,%d' % p for p in probes), exp=','.join(map(str, exp))); n += 1
    p = w.close(); print(f'{w.n} cases written to {p} ({probes_total} probes, {hits} hits)')


if __name__ == '__main__':
    main()
