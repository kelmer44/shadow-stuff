#!/usr/bin/env python3
"""Case generator for kind=heroregen (harness H2, row P071 of re/PORT_WORKLIST.md, CD): the hero's slow life regeneration.
Original: the REAL routine 1d54:0614 in Unicorn (tools/input_rig.py Rig over SHADOWCD/SHADOW.EXE), called from the game tick: if the word DS:2E6E (the hero's record + 0x1A, the
engine's life) is below 1 (signed) it does nothing; else, when the tick counter DS:2E1A has its low 9 bits clear and DS:2E6E < 99 (signed), it adds 1. The original's counter is one word, the
engine's is 32 bits: the cases give the engine counters above 65,535 and the original gets the low word.
Each case: the life word (every value around 0, 1, 98, 99, 100 and the signed extremes, plus random) and the counter (multiples of 512, neighbours, random, above 16 bits).
Engine: CometEngine::updateHeroLife with Actor::updateHealth.
Run with the project venv:  re/.venv/bin/python gen/gen_heroregen.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from input_rig import Rig, DS

CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def main():
    rnd = random.Random(71); rig = Rig(); rig.unstub_all()
    lives = [-32768, -2, -1, 0, 1, 2, 50, 97, 98, 99, 100, 101, 255, 256, 32767, 0x8000, 0xFFFF]
    w = CaseWriter('heroregen'); n = 0
    for life in lives + [rnd.randrange(-32768, 32768) for _ in range(40)]:
        for kind, counters in (('on512', [0, 512, 1024, 65024, 65536, 65536 + 512, 0x7FFFFE00, 1000 * 512]),
                               ('off512', [1, 2, 511, 513, 1023, 65535, 65537, 65536 + 1, 65536 + 511, rnd.randrange(1, 100000), rnd.randrange(1, 2**31)])):
            for counter in counters:
                if kind == 'off512' and counter & 0x1FF == 0: continue
                d = bytearray(rig.dseg0)
                struct.pack_into('<h', d, 0x2E6E, life if life < 32768 else life - 65536); struct.pack_into('<H', d, 0x2E1A, counter & 0xFFFF)
                rig.reset(d); rig.call(0x1D54, 0x0614, ())
                after = struct.unpack_from('<h', rig.ds(), 0x2E6E)[0]
                lf = life if life < 32768 else life - 65536
                w.add(f'heroregen:{n}', 'heroregen', None, group=kind, dir=CD, life=lf, counter=counter, exp=after); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
