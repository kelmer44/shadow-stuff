#!/usr/bin/env python3
"""Case generator for kind=dismiss (harness H2, row F027 of re/FLOPPY_WORKLIST.md, floppy): what Enter does to the text on screen and to a choice menu.
Original: the REAL floppy routine 13f2:1de3 in Unicorn (tools/floppy_rig.py): text duration DS:4BFE, total duration DS:4C22, choice menu flag DS:3316,
last key DS:41C8 = 0 (no key held, so the release wait returns). Observed: the duration and the menu flag afterwards.
Engine: TalkText::stopText() of the floppy engine with _textDuration, _textOriginalDuration and Dialog::_isRunning set the same.
Run with the project venv:  re/.venv/bin/python gen/gen_dismiss.py [cases]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig

def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v

def main(n):
    rnd = random.Random(27); rig = FloppyRig(); w = CaseWriter('dismiss'); cov = {}
    for i in range(n):
        total = rnd.choice([rnd.randrange(0, 300), rnd.randrange(0, 300), 100, 150, rnd.randrange(-3, 6)])
        dur = rnd.choice([total - rnd.randrange(0, 8), total - 3, total - 4, total - 2, rnd.randrange(-3, 300), 0, 1, 2, total])
        menu = rnd.choice([0, 0, 1])
        rig.reset(); rig.setw(0x4BFE, dur); rig.setw(0x4C22, total); rig.setw(0x3316, menu); rig.setb(0x41C8, 0)
        rig.call(0x13F2, 0x1DE3)
        e_dur, e_menu = s16(rig.w(0x4BFE)), rig.w(0x3316)
        k = 'cut' if e_dur != dur else 'kept'; cov[k] = cov.get(k, 0) + 1; cov['menu%d' % menu] = cov.get('menu%d' % menu, 0) + 1
        w.add(f'd{i}', 'dismiss', None, group=k, dur=dur, total=total, menu=menu, exp_dur=e_dur, exp_menu=e_menu, dir='/Users/gabriel/Desktop/ags/SHADOW')
    p = w.close(); print(f'{w.n} dismiss cases written to {p}; coverage {cov}')

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
