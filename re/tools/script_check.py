#!/usr/bin/env python3
"""Whole-corpus check of tools/script_parse.py on the CD R00..R09.CC4 files (and MUSEE/R00.CC4):
every script parses exactly to its slot, ends with op 0x02, every jump/menu target is the start of an instruction of the same script.
Usage: python3 -I re/tools/script_check.py"""
import sys, glob, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_parse import *
roots = ['/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R0?.CC4', '/Users/gabriel/Desktop/ags/SHADOWCD/MUSEE/R0?.CC4']
for pat in roots:
    jumps = 0; bad = []; last = collections.Counter(); nscr = 0; fails = []
    for f in sorted(glob.glob(pat)):
        d, offs = records(f)
        for e in range(len(offs) - 1):
            rec = d[offs[e]:offs[e + 1]]; so = scripts_of(rec)
            for s in range(len(so) - 1):
                nscr += 1
                try:
                    lst = disasm(rec, so[s], so[s + 1])
                except Bad as ex:
                    fails.append((f, e, s, str(ex))); continue
                starts = {p for p, _, _, _ in lst}
                last[OPS[lst[-1][1]][0]] += 1
                for p, op, args, q in lst:
                    tg = [a[2] for a in args if isinstance(a, tuple) and a[0] == 'rel']
                    if op == 0x35: tg += [t for _, t in args[-1]]
                    for t in tg:
                        jumps += 1
                        if t not in starts and t != so[s + 1]: bad.append((os.path.basename(f), e, s, p, t))
    print(pat, 'scripts', nscr, 'parse failures', len(fails), 'jumps', jumps, 'targets not at an instruction start', len(bad), bad[:6], 'last ops', dict(last))
