#!/usr/bin/env python3
"""Co-run comparer: original snapshots (corun_orig.py) against engine snapshots (kind=corun), lined up by tick number (the last presented frame of each tick on either side).
Fields: chapter + scene, hero position, story variables (hash), picture (hash). Prints the first tick at which each field differs and how many ticks differ.
Usage: corun_compare.py original.txt engine.txt"""
import sys
FIELDS = ['module', 'scene', 'hero_x', 'hero_y', 'vars', 'pix', 'scripts', 'rgb']


def load(path):
    last = {}
    first = {}
    for l in open(path):
        p = l.strip().split(',')
        t = int(p[1]); rec = (int(p[2]), int(p[3]), int(p[4]), int(p[5]), p[6], p[7], p[8] if len(p) > 8 else '', p[10] if len(p) > 10 else '')
        last[t] = rec; first.setdefault(t, rec)
    return last, first


def norm(sc):
        # a halted script (status 32) keeps its ip one byte further in the engine: its ip is not compared
    parts = sc.split(';')
    for i, p in enumerate(parts):
        a = p.split(':')
        if len(a) == 4 and (a[2] == '32' or a[0] == '0'): parts[i] = ':'.join([a[0], '*'] + a[2:])
    return ';'.join(parts)


def main():
    o, of = load(sys.argv[1]); e, ef = load(sys.argv[2])
    ticks = sorted(set(o) & set(e))
    print(f'ticks in both: {len(ticks)} (original {min(o)}..{max(o)}, engine {min(e)}..{max(e)})')
    for t in list(o):
        o[t] = o[t][:6] + (norm(o[t][6]), o[t][7])
    for t in list(e):
        e[t] = e[t][:6] + (norm(e[t][6]), e[t][7])
    for i, f in enumerate(FIELDS):
        diff = [t for t in ticks if o[t][i] != e[t][i]]
        print(f'  {f:7s}: {len(diff):4d} ticks differ' + (f', first at tick {diff[0]} (original {o[diff[0]][i]} vs engine {e[diff[0]][i]})' if diff else ''))
    # the picture only matters while the rest agrees: first tick where everything but the picture differs
    alld = [t for t in ticks if o[t][:5] != e[t][:5]]
    print(f'state (all but picture) differs at {len(alld)} ticks' + (f', first at tick {alld[0]}' if alld else ''))


if __name__ == '__main__':
    main()
