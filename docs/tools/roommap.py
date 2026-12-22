#!/usr/bin/env python3
"""Draw a room's script geometry (floor, blocking boxes, exits, script zones, actors) as SVG.

Usage: python3 -I roommap.py <R??.CC4> <scene> <out.svg>
Only the geometry the scripts declare is drawn; no game art is read.
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scriptdis as sd

S = 3  # pixels per game pixel


def walk(record):
    """Yield (script, offset, opcode) for every reachable instruction."""
    for n, start in enumerate(sd.scripts(record)):
        todo, seen = [start], set()
        while todo:
            p = todo.pop()
            while p not in seen and p < len(record):
                seen.add(p)
                end, _, _, jumps, falls = sd.decode(record, p)
                yield n, p, record[p]
                todo += jumps
                if not falls:
                    break
                p = end


def main(path, scene, out):
    rec = sd.rooms(path)[scene]
    floor, blocks, exits, zones, actors = [], set(), [], {}, []
    selected = {}
    for n, p, op in sorted(walk(rec)):
        a = rec[p + 1:]
        if op == 0x16 and not floor:
            floor = [(a[1 + 2 * i] * 2, a[2 + 2 * i]) for i in range(a[0])]
        elif op == 0x3C:
            blocks.add((a[0] * 2, a[1], a[2] * 2, a[3]))
        elif op == 0x17 and not exits:
            exits = [tuple(a[1 + 5 * i:6 + 5 * i]) for i in range(a[0])]
        elif op in (0x0E, 0x28, 0x3F, 0x42):
            kind = {0x0E: 'hero-in', 0x28: 'wait-enter', 0x3F: 'talk', 0x42: 'look'}[op]
            zones[(kind, a[0] * 2, a[1], a[2] * 2, a[3])] = n
        elif op in (0x15, 0x5A):
            selected[n] = a[0]
        elif op == 0x07 and n == 0:
            actors.append((selected.get(n, 0), a[0] * 2, a[1]))

    def y_at(x):
        for (x1, y1), (x2, y2) in zip(floor, floor[1:]):
            if x1 <= x <= x2:
                return y1 if x1 == x2 else y1 + (y2 - y1) * (x - x1) // (x2 - x1)
        return 199

    w, h = 320 * S, 200 * S
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + 64}" '
         'font-family="Helvetica,Arial,sans-serif" font-size="13">',
         f'<rect width="{w}" height="{h + 64}" fill="#ffffff"/>',
         f'<rect width="{w}" height="{h}" fill="#eef1f5"/>']
    if floor:
        pts = [(0, floor[0][1])] + floor + [(319, floor[-1][1]), (319, 199), (0, 199)]
        o.append('<polygon fill="#cfe8cf" stroke="#2f7d32" stroke-width="2" points="%s"/>'
                 % ' '.join(f'{x * S},{y * S}' for x, y in pts))

    def box(x1, y1, x2, y2, color, fill, label, dash=''):
        o.append(f'<rect x="{x1 * S}" y="{y1 * S}" width="{max(x2 - x1, 1) * S}" height="{max(y2 - y1, 1) * S}" '
                 f'fill="{fill}" fill-opacity="0.25" stroke="{color}" stroke-width="2" {dash}/>')
        if label:
            o.append(f'<text x="{x1 * S + 4}" y="{y1 * S + 14}" fill="{color}">{label}</text>')

    for b in sorted(blocks):
        box(*b, '#b3261e', '#b3261e', '')
    for (kind, x1, y1, x2, y2), n in zones.items():
        box(x1, y1, x2, y2, '#1a56b0', '#1a56b0', f'{kind} (script {n})', 'stroke-dasharray="6 4"')
    for d, m, s, x1, x2 in exits:
        x1, x2 = x1 * 2, x2 * 2
        y1, y2 = y_at(x1), 199 if x1 == x2 or d == 3 else y_at(x2)
        if d == 3:
            y1 = 199
        y1, y2 = sorted((y1, y2))
        xs, ys = min(x1, 313), min(y1, 195)
        box(xs, ys, max(x2, xs + 4), max(y2, ys + 4), '#a35200', '#ff9800', '')
        o.append(f'<text x="{max(xs * S - 60, 6)}" y="{ys * S - 6}" fill="#a35200">exit: room {s}</text>')
    for i, x, y in actors:
        o.append(f'<circle cx="{x * S}" cy="{y * S}" r="7" fill="#5b2a86"/>'
                 f'<text x="{x * S + 9}" y="{y * S + 4}" fill="#5b2a86">actor {i}</text>')
    legend = [('#2f7d32', 'floor (initSceneBounds)'), ('#b3261e', 'blocking box (addBlockingRect)'),
              ('#1a56b0', 'script zone'), ('#a35200', 'exit (initSceneExits)'), ('#5b2a86', 'placed by script 0')]
    for k, (c, t) in enumerate(legend):
        x, y = 8 + (k % 3) * 320, h + 24 + (k // 3) * 24
        o.append(f'<rect x="{x}" y="{y - 11}" width="12" height="12" fill="{c}"/><text x="{x + 18}" y="{y}" fill="#222">{t}</text>')
    o.append('</svg>')
    open(out, 'w').write('\n'.join(o))


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
