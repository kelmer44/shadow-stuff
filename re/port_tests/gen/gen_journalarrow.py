#!/usr/bin/env python3
"""Case generator for kind=journalarrow (harness H2, row P050 of re/PORT_WORKLIST.md, CD): where the pointer is after Left / Right is pressed in the journal.
Original: the REAL journal screen 112a:24bd in Unicorn (tools/emu_screens.py rig, SHADOWCD/SHADOW.EXE; the screen model of that rig is proven identical to it): the
arrow bit is held at entry, the pointer put at (x, y), the loop run until it has handled the key; the pointer word DS:5A14 afterwards is the expectation. A script presses
Enter later so the screen closes. Cases: pointer left of, inside both pages and right of them, above and below, on the page edges, both keys, journal with no page to turn to
and with pages.
Engine: GuiJournal::getPageTurnPointerShift (the shift applied to the pointer x).
Run with the project venv:  re/.venv/bin/python gen/gen_journalarrow.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
from input_rig import Rig, DS, W16

S = 0x112A
T1 = 800


def script(t):
    if t == T1: return {0x5A04: (0, 1)}
    if t == T1 + 3: return {0x5A06: (0x1C, 1)}
    if t >= T1 + 60: return {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
    return {}


def main():
    rig = Rig(); ES.install(rig); rnd = random.Random(1993); w = CaseWriter('journalarrow'); n = 0
    xs = [30, 53, 54, 60, 110, 166, 167, 170, 230, 279, 280, 300]
    ys = [20, 45, 46, 100, 189, 190]
    for bit, key in ((8, 'right'), (4, 'left')):
        for total in (0, 3):
            for x in xs:
                for y in ys:
                    d = ES.fill_common(rnd, bytearray(rig.dseg0))
                    W16(d, 0x4264, 0); W16(d, 0x3B2A, total); d[0x568] = 0
                    W16(d, 0x5A14, x); W16(d, 0x5A16, y); d[0x5A04] = bit
                    ES.STATE.update(t=0, script=script, rets={}); ES.add_poll_hooks(rig, ES.hooks_for(S * 16 + 0x25CB))
                    rig.reset(d); rig.call(S, 0x24BD, (), max_ins=60_000_000)
                    final = struct.unpack_from('<H', rig.ds(), 0x5A14)[0]
                    w.add(f'journalarrow:{n}', 'journalarrow', None, group=key, key=key, x=x, y=y, total=total, exp=final); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
