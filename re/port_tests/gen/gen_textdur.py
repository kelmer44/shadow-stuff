#!/usr/bin/env python3
"""Case generator for kind=textdur (harness H2, row F039 of re/FLOPPY_WORKLIST.md, floppy): the display time of a text block.
Original: the REAL floppy routine 1829:023b (the text measuring routine; tools/floppy_rig.py) on a text of 1 to 4 lines whose widths are scripted (the width routine
2054:0196 is a stub returning the next width), with the stored text speed DS:23DC = 0, 1 or 2 (0 halves the time, 2 adds half). Observed: DS:4C22, the display time.
(The routine stops after three lines, the fourth only sets the 'more text' flag.) Engine: TalkText::textDuration(widths, count, speed, floppy).
Run with the project venv:  re/.venv/bin/python gen/gen_textdur.py [cases] [seed]"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig
from unicorn.x86_const import UC_X86_REG_AX


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 17
    rnd = random.Random(seed); rig = FloppyRig(); w = CaseWriter('textdur'); st = {}
    rig.stub(0x2054, 0x0196, 'width', 2, None, lambda r: r.uc.reg_write(UC_X86_REG_AX, st['w'].pop(0)))
    for i in range(n):
        lines = rnd.choice([1, 1, 2, 3, 3, 4]); widths = [rnd.choice([0, rnd.randrange(0, 60), rnd.randrange(0, 200), rnd.randrange(0, 316), rnd.randrange(150, 316)]) for _ in range(lines)]
        speed = rnd.randrange(3)
        rig.reset(); rig.setw(0x23DC, speed); st['w'] = list(widths)
        text = b''.join(b'x\0' for _ in range(lines)) + b'*'
        rig.uc.mem_write(0x7000 * 16, text)
        rig.call(0x1829, 0x023B, (0, 0x7000))
        got = rig.w(0x4C22)
        w.add(f't{i}', 'textdur', None, group='speed%d' % speed, widths=','.join(map(str, widths[:3])), speed=speed, floppy=1, exp_dur=got)
    p = w.close(); print(f'{w.n} textdur cases written to {p}')


if __name__ == '__main__':
    main()
