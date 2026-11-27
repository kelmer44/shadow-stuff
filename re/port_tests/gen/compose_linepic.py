#!/usr/bin/env python3
"""Compose the picture of the line fix from build/linepic/{orig.raw, old/*.raw, new/*.raw} (see gen_linepic.py): three panels, left to right:
ORIGINAL (the game's own line routine), the COMMITTED ENGINE (before the fix), and where the committed engine differs from the original
(red = a pixel the old engine draws and the original does not, blue = a pixel the original draws and the old engine misses, grey = the same).
Writes re/renders/line_fix.ppm; convert with ffmpeg."""
import json, sys
from pathlib import Path
B = Path(__file__).resolve().parents[1] / 'build' / 'linepic'
info = json.loads((B / 'info.json').read_text())
def union(d):
    out = bytearray(320 * 200)
    for f in sorted(d.glob('*.raw')):
        for j, v in enumerate(f.read_bytes()):
            if v: out[j] = v
    return out
orig = (B / 'orig.raw').read_bytes(); old = union(B / 'old'); new = union(B / 'new')
assert bytes(new) == orig, 'the changed engine does not equal the original on this sprite'
x0, x1, y0, y1 = info['bbox']; m = 6; x0 -= m; x1 += m; y0 -= m; y1 += m; S = 4
W, H = (x1 - x0 + 1), (y1 - y0 + 1); gap = 12
BG, FG, GREY, RED, BLUE = (18, 20, 30), (235, 235, 235), (90, 90, 100), (255, 70, 70), (90, 150, 255)
def panel(f):
    rows = []
    for y in range(y0, y1 + 1):
        row = bytearray()
        for x in range(x0, x1 + 1):
            px = f(y * 320 + x)
            row += bytes(px) * S
        rows += [bytes(row)] * S
    return rows
p1 = panel(lambda i: FG if orig[i] else BG)
p2 = panel(lambda i: FG if old[i] else BG)
p3 = panel(lambda i: (GREY if orig[i] and old[i] else RED if old[i] else BLUE if orig[i] else BG))
sep = bytes(BG) * gap
out = bytearray(b'P6\n%d %d\n255\n' % (3 * W * S + 2 * gap, H * S))
for a, b, c in zip(p1, p2, p3): out += a + sep + b + sep + c
dest = Path(__file__).resolve().parents[2] / 'renders'; dest.mkdir(exist_ok=True)
(dest / 'line_fix.ppm').write_bytes(bytes(out))
ndiff = sum(1 for i in range(64000) if bool(orig[i]) != bool(old[i]))
print(f"{info['pak']} {info['element']} element {info['index']}: {info['segments']} lines, {info['differing']} of them differ; {ndiff} pixels differ between the old engine and the original; the new engine: 0")
