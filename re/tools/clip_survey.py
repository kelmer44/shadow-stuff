#!/usr/bin/env python3
"""Step 34: survey of every effect-clip command (script op 0x1E) in the CD scene scripts: which A0n.PAK entry, animation, background word, repeats, records.
Usage: python3 -I re/tools/clip_survey.py"""
import sys, glob, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_parse import *

def uses(roots=('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R0?.CC4', '/Users/gabriel/Desktop/ags/SHADOWCD/MUSEE/R0?.CC4')):
    out = []
    for pat in roots:
        for f in sorted(glob.glob(pat)):
            ch = int(os.path.basename(f)[2]); d, offs = records(f)
            for e in range(len(offs) - 1):
                rec = d[offs[e]:offs[e + 1]]; so = scripts_of(rec)
                for s in range(len(so) - 1):
                    for p, op, args, q in disasm(rec, so[s], so[s + 1]):
                        if op == 0x1E:
                            b1, b2, w, b4, b5, recs = args
                            out.append(dict(file=os.path.basename(os.path.dirname(f)) + '/' + os.path.basename(f), chapter=ch, scene=e, script=s, pos=p, entry=b1, anim=b2, w=w, reps=b4, nrec=b5,
                                            recs=[tuple(recs[3 * i:3 * i + 3]) for i in range(b5)]))
    return out

if __name__ == '__main__':
    u = uses(); print(len(u), 'uses')
    for x in u: print(x)
    print('distinct (file, entry):', len({(x['file'], x['entry']) for x in u}))
    print('w values:', collections.Counter(('0' if x['w'] == 0 else 'keep' if x['w'] == 0x7D00 else 'neg' if x['w'] >= 0x8000 else 'pos') for x in u))
    print('nrec:', collections.Counter(x['nrec'] for x in u), 'reps:', collections.Counter(x['reps'] for x in u))
    print('records with byte0 != first record byte0:', sum(1 for x in u if any(r[0] != x['recs'][0][0] for r in x['recs'])), ' byte2 != 0:', sum(1 for x in u if any(r[2] != 0 for r in x['recs'])))
