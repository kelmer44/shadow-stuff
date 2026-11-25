#!/usr/bin/env python3
"""Extract the scene geometry from the R0n.CC4 scripts: walk areas (op 0x16), exit tables (op 0x17), zone rects (ops 0x0e/0x28/0x3f/0x42),
blocking rectangles (op 0x3c), hot spots (op 0x19/0x54). Static text scan of the script parse: no execution, so conditional ones all show.
Usage: python3 -I re/tools/scene_geom.py   -> prints a summary; import `all_scenes()` from other tools."""
import glob, os, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import script_parse as P
BASE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def all_scenes(base=BASE):
    """yield dict per (chapter file, scene): walk areas [(n, [(x,y)...])], exits [(rows...)], rects ..."""
    for f in sorted(glob.glob(base + '/R0?.CC4')):
        d, offs = P.records(f)
        chap = int(os.path.basename(f)[2])
        for e in range(len(offs) - 1):
            rec = d[offs[e]:offs[e + 1]]
            if len(rec) < 2: continue
            so = P.scripts_of(rec)
            sc = dict(chapter=chap, scene=e, walk=[], exits=[], rects=[], blocks=[], hot=[], scripts=[])
            for s in range(len(so) - 1):
                lst = P.disasm(rec, so[s], so[s + 1])
                sc['scripts'].append(lst)
                for p, op, args, q in lst:
                    if op == 0x16:
                        n, raw = args[0], args[1]
                        sc['walk'].append((s, p, [(raw[2 * i] * 2, raw[2 * i + 1]) for i in range(n)]))
                    elif op == 0x17:
                        n, raw = args[0], args[1]
                        sc['exits'].append((s, p, [tuple(raw[5 * i:5 * i + 5]) for i in range(n)]))
                    elif op in (0x0e, 0x3f, 0x42, 0x28):
                        sc['rects'].append((s, p, op, tuple(args[:4])))
                    elif op == 0x3c:
                        sc['blocks'].append((s, p, tuple(args)))
                    elif op in (0x19, 0x54):
                        sc['hot'].append((s, p, op, tuple(args)))
            yield sc


if __name__ == '__main__':
    nsc = nw = ne = 0; xs = []
    for sc in all_scenes():
        nsc += 1; nw += len(sc['walk']); ne += len(sc['exits'])
        for _, _, pts in sc['walk']: xs.append((pts[0][0], pts[-1][0], len(pts)))
    print('scenes', nsc, 'walk-area ops', nw, 'exit ops', ne)
    from collections import Counter
    print('first x / last x / n points:', Counter((a, b) for a, b, c in xs).most_common(8))
