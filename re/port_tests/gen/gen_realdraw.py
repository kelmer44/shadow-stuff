#!/usr/bin/env python3
"""How much of the REAL game data does the drawing fix (P012 / P014) touch? Walks every vector sprite (.VA2) of the CD, collects
  - every line segment the draw commands ask for: polylines (types 6, 8, 9: one line per consecutive pair of points) and the outlines of filled
    polygons (type 4 with colour param1 != 0xFF: the polygon closed),
  - every rectangle (type 5), corners sorted as the handler 207c:0780 does.
A line is drawn the same way wherever it sits (the rounding depends on the vector from one end to the other), so each distinct vector is one case, drawn from
the screen centre, with the ORIGINAL routine 24d5:000a (Unicorn) as the expected result; the case weight is how often the vector occurs in the data.
Rectangles: the original draws nothing when a corner pair gives zero width or height (the primitive's strict rule); counted here, not drawn.
Writes build/cases/realline.cases; prints the counts.  Needs the project venv (unicorn):  re/.venv/bin/python gen/gen_realdraw.py <SHADOWCD/SHADOW dir>
"""
import struct, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec, va2
from portlib import CaseWriter
from emu_raster import Real

CX, CY = 160, 100


def main(root):
    root = Path(root); exe = root.parent / 'SHADOW.EXE'
    vec = Counter(); stats = Counter(); rect_deg = Counter(); files = 0
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            try: elems = va2.parse_file(data)
            except Exception: continue
            files += 1
            for fl, cmds, _, _ in elems:
                for t, n, p1, p2, pts in cmds:
                    segs = []
                    if t in (6, 8, 9): segs = list(zip(pts, pts[1:]))
                    elif t == 4 and p1 != 0xFF and len(pts) >= 2: segs = list(zip(pts + [pts[0]], pts[1:] + [pts[0]]))[:len(pts)]
                    for (ax, ay), (bx, by) in segs:
                        stats['line segments'] += 1
                        if (ax, ay) == (bx, by): stats['zero-length (one point)'] += 1; continue
                        dx, dy = bx - ax, by - ay
                        if abs(dx) > 150 or abs(dy) > 90: stats['too long to draw from the centre'] += 1; continue
                        vec[(dx, dy)] += 1
                    if t == 5 and len(pts) >= 2:
                        (ax, ay), (bx, by) = pts[0], pts[1]
                        w, h = abs(bx - ax), abs(by - ay)
                        stats['rectangles'] += 1
                        if w == 0 or h == 0: stats['rectangles of zero width or height (the original draws nothing)'] += 1
                        if w == 0 and h == 0: stats['  of them a single point'] += 1
    real = Real(str(exe)); w = CaseWriter('realline'); sparse = lambda scr: b''.join(struct.pack('<I', (o << 8) | v) for o, v in enumerate(scr) if v)
    for k, ((dx, dy), cnt) in enumerate(sorted(vec.items())):
        x1, y1, x2, y2 = CX, CY, CX + dx, CY + dy
        real.setup((0, 0, 319, 199)); real.run(0x24D5, 0x000A, (x1, y1, x2, y2, 5))
        w.add(f'realline:{k}', 'draw', sparse(real.screen()), prim='line', group='real', cx1=0, cy1=0, cx2=319, cy2=199, x1=x1, y1=y1, x2=x2, y2=y2, colour=5, pts='-', weight=cnt)
    w.close()
    print(f'{files} sprite files of the CD')
    for k, v in stats.items(): print(f'  {k}: {v:,}')
    print(f'  distinct line vectors drawn from the centre: {len(vec):,} (occurrences {sum(vec.values()):,})')

if __name__ == '__main__':
    main(sys.argv[1])
