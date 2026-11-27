#!/usr/bin/env python3
"""Compares the scene GEOMETRY of the CD and floppy installs (walk areas, exit tables, zone rectangles, blocking rectangles, hot spots) scene by scene, from
the static script scan of tools/scene_geom.py (no execution: every conditional branch counts). Script position and index are ignored.
Output: re/floppy_compare_scenes.txt.   Usage: re/.venv/bin/python re/tools/floppy_compare_scenes.py"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene_geom as G
RE = Path(__file__).resolve().parents[1]
CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'; FL = '/Users/gabriel/Desktop/ags/SHADOW'
def norm(sc):
    return dict(walk=sorted(tuple(pts) for s, p, pts in sc['walk']), exits=sorted(tuple(rows) for s, p, rows in sc['exits']),
                rects=sorted((op, r) for s, p, op, r in sc['rects']), blocks=sorted(a for s, p, a in sc['blocks']), hot=sorted((op, a) for s, p, op, a in sc['hot']))
c = {(s['chapter'], s['scene']): norm(s) for s in G.all_scenes(CD)}; f = {(s['chapter'], s['scene']): norm(s) for s in G.all_scenes(FL)}
shared = sorted(set(c) & set(f)); out = []; cat = collections.Counter(); per_ch = collections.defaultdict(lambda: [0, 0]); ex = collections.defaultdict(list)
for k in shared:
    d = [n for n in ('walk', 'exits', 'rects', 'blocks', 'hot') if c[k][n] != f[k][n]]
    per_ch[k[0]][0] += 1; per_ch[k[0]][1] += (not d)
    for n in d: cat[n] += 1; ex[n].append(k)
out.append('Scenes: CD %d, floppy %d, shared %d. Geometry identical in %d of the shared scenes.' % (len(c), len(f), len(shared), sum(v[1] for v in per_ch.values())))
out.append('Scenes that differ, by kind of geometry: ' + ', '.join('%s %d' % kv for kv in cat.items()))
out.append('Per chapter (shared scenes, identical): ' + ', '.join('%d: %d of %d' % (ch, v[1], v[0]) for ch, v in sorted(per_ch.items())))
out.append('CD-only scenes: %s' % sorted(set(c) - set(f))); out.append('Floppy-only scenes: %s' % sorted(set(f) - set(c))); out.append('')
for n in ('walk', 'exits', 'rects', 'blocks', 'hot'):
    out.append('== %s differs in %d scenes: %s' % (n, len(ex[n]), ex[n][:40]))
    for k in ex[n][:6]:
        a, b = c[k][n], f[k][n]
        out.append('   scene %s  CD: %s' % (k, str(a)[:230])); out.append('   %s  floppy: %s' % (' ' * len('scene %s' % (k,)), str(b)[:230]))
(RE / 'floppy_compare_scenes.txt').write_text('\n'.join(out) + '\n'); print('\n'.join(out[:5]))


# ---- script logic: command sequences per scene, with sound / flow / timing commands removed (Step 66)
import os, difflib, script_parse as P
REM = {0x63, 0x64, 0x4d, 0x4e, 0x2e, 0x4f, 0x09, 0x0a, 0x03, 0x02, 0x1b, 0x1c, 0x1d, 0x15}
def seqs(base):
    r = {}
    for n in range(9):
        d, o = P.records(os.path.join(base, 'R0%d.CC4' % n))
        for e in range(len(o) - 1):
            rec = d[o[e]:o[e + 1]]
            if len(rec) < 2: continue
            so = P.scripts_of(rec); r[(n, e)] = [o2 for s in range(len(so) - 1) for p, o2, a, q in P.disasm(rec, so[s], so[s + 1]) if o2 not in REM]
    return r
cs, fs = seqs(CD), seqs(FL)
diff = [k for k in sorted(set(cs) & set(fs)) if cs[k] != fs[k]]
lines = ['Scene scripts, command sequences with sound (63 64 4D 4E 2E), random, sleep, if, jump, end, start / stop script and set owner removed.',
         'Shared scenes %d; identical %d; different %d:' % (len(set(cs) & set(fs)), len(set(cs) & set(fs)) - len(diff), len(diff)), '']
for k in diff:
    a, b = cs[k], fs[k]; sm = difflib.SequenceMatcher(None, a, b, autojunk=False); ch = collections.Counter()
    for t, i1, i2, j1, j2 in sm.get_opcodes():
        for x in a[i1:i2]: ch['CD-only %02x' % x] += 1
        for x in b[j1:j2]: ch['floppy-only %02x' % x] += 1
    lines.append('scene %s: %s' % (k, ', '.join('%s x%d' % kv for kv in sorted(ch.items()))))
(RE / 'floppy_scene_logic_diff.txt').write_text('\n'.join(lines) + '\n'); print(lines[1])
