#!/usr/bin/env python3
"""Pixel analysis of a co-run (needs the frame dumps of both sides, see CORUN_DUMP): per tick, how many pixels differ between the original's screen and the engine's last frame of that tick,
with the bounding box; ticks are listed in runs."""
import sys, os
d = sys.argv[1]; o = [l.split(',') for l in open(sys.argv[2])]; e = [l.split(',') for l in open(sys.argv[3])]
def last_by_tick(rows):
    m = {}
    for i, r in enumerate(rows): m[int(r[1])] = i
    return m
mo, me = last_by_tick(o), last_by_tick(e)
res = []
for t in sorted(set(mo) & set(me)):
    fo, fe = os.path.join(d, 'o_%04d.bin' % mo[t]), os.path.join(d, 'e_%04d.bin' % me[t])
    if not (os.path.exists(fo) and os.path.exists(fe)): continue
    a, b = open(fo, 'rb').read(), open(fe, 'rb').read()
    diff = [k for k in range(64000) if a[k] != b[k]]
    res.append((t, len(diff), (min(k % 320 for k in diff), max(k % 320 for k in diff), min(k // 320 for k in diff), max(k // 320 for k in diff)) if diff else None))
tot = len(res); same = sum(1 for r in res if r[1] == 0)
print(f'{tot} ticks compared, {same} pixel-identical, {tot - same} differ')
runs = []
for r in res:
    if r[1]:
        if runs and runs[-1][1] == r[0] - 1: runs[-1][1] = r[0]; runs[-1][2].append(r[1])
        else: runs.append([r[0], r[0], [r[1]], r[2]])
print('runs of differing ticks (first tick, last tick, max pixels, first bbox):')
for a, b, ns, bb in runs[:40]: print(f'  ticks {a}-{b}: up to {max(ns)} px, bbox {bb}')
print('... total runs', len(runs))
