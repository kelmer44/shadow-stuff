#!/usr/bin/env python3
"""A picture of what the line fix changes: pick the real sprite element (of the CD's .VA2 files) whose lines differ most between the committed engine and the original
(from the real-data measurement build/results/realline_old.res), draw its lines three ways and write build/linepic/{orig,old,new}.raw (320x200):
original = the real routine 24d5:000a in Unicorn, old / new = the engines through kind=draw with PORT_DUMP (see compose_linepic.py). Needs the project venv.
  re/.venv/bin/python gen/gen_linepic.py <SHADOWCD/SHADOW dir>"""
import json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec, va2
from portlib import CaseWriter, BUILD, read_lines, CASES
from emu_raster import Real


def main(root):
    root = Path(root); exe = root.parent / 'SHADOW.EXE'
    cases = read_lines(CASES / 'realline.cases'); old = {r['id']: r for r in read_lines(BUILD / 'results' / 'realline_old.res')}
    differs = {(int(c['x2']) - int(c['x1']), int(c['y2']) - int(c['y1'])): int(old[c['id']]['ndiff']) != 0 for c in cases}
    best = None
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            try: elems = va2.parse_file(data)
            except Exception: continue
            for ei, (fl, cmds, _, _) in enumerate(elems):
                segs = []
                for t, n, p1, p2, pts in cmds:
                    if t in (6, 8, 9): segs += list(zip(pts, pts[1:]))
                    elif t == 4 and p1 != 0xFF and len(pts) >= 2: segs += list(zip(pts + [pts[0]], pts[1:] + [pts[0]]))[:len(pts)]
                segs = [s for s in segs if s[0] != s[1]]
                if len(segs) < 25: continue
                xs = [p[0] for s in segs for p in s]; ys = [p[1] for s in segs for p in s]
                if max(xs) - min(xs) > 150 or max(ys) - min(ys) > 130: continue
                nd = sum(differs.get((b[0] - a[0], b[1] - a[1]), False) for a, b in segs)
                score = (nd / len(segs)) * min(len(segs), 120)       # many lines AND many of them different
                if best is None or score > best[0]: best = (score, f.name, name[2:12].split(b'\0')[0].decode(), ei, segs, nd, (min(xs), max(xs), min(ys), max(ys)))
    score, pak, ename, ei, segs, nd, (x0, x1, y0, y1) = best
    ox = 160 - (x0 + x1) // 2; oy = 100 - (y0 + y1) // 2
    real = Real(str(exe)); w = CaseWriter('linepic'); orig = bytearray(320 * 200)
    for k, ((ax, ay), (bx, by)) in enumerate(segs):
        X1, Y1, X2, Y2 = ax + ox, ay + oy, bx + ox, by + oy
        real.setup((0, 0, 319, 199)); real.run(0x24D5, 0x000A, (X1, Y1, X2, Y2, 5))
        for j, v in enumerate(real.screen()):
            if v: orig[j] = v
        w.add(f'linepic:{k}', 'draw', b'', prim='line', group='pic', cx1=0, cy1=0, cx2=319, cy2=199, x1=X1, y1=Y1, x2=X2, y2=Y2, colour=5, pts='-')
    w.close()
    (BUILD / 'linepic').mkdir(parents=True, exist_ok=True); (BUILD / 'linepic' / 'orig.raw').write_bytes(bytes(orig))
    (BUILD / 'linepic' / 'info.json').write_text(json.dumps(dict(pak=pak, element=ename, index=ei, segments=len(segs), differing=nd, bbox=[x0 + ox, x1 + ox, y0 + oy, y1 + oy])))
    print(f'{pak} {ename} element {ei}: {len(segs)} line segments, {nd} drawn differently by the committed engine; bbox {x0 + ox}..{x1 + ox} x {y0 + oy}..{y1 + oy}')

if __name__ == '__main__':
    main(sys.argv[1])
