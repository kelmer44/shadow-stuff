#!/usr/bin/env python3
"""Case generator for kind=bubble (harness H2, row P045 of re/PORT_WORKLIST.md, CD): the speech / menu frame.
Original: the REAL frame routine 1b34:0563 in Unicorn (tools/emu_text.py RealText over SHADOWCD/SHADOW.EXE), its element draw 207c:0483 hooked to record the calls (element, x, y).
Each case is one box (x1, y1, x2, y2): the engine draws it with CometEngine::drawBubble on the real bubble sprite (RES.PAK entry 1) and the kind draws the recorded calls
in the same order with the engine's own element drawing; the two screens must be identical. Boxes: random (partly off the screen on every side), sizes from 0 to
larger than the screen, sizes that are already multiples of 8, and boxes at every screen edge.
Run with the project venv:  re/.venv/bin/python gen/gen_bubble.py [rounds] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_text

CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 45
    from unicorn import UC_HOOK_CODE
    from unicorn.x86_const import UC_X86_REG_SS, UC_X86_REG_SP, UC_X86_REG_CS, UC_X86_REG_IP
    rnd = random.Random(seed)
    real = emu_text.RealText('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'); log = []
    def hook(uc, addr, size, ud):
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        ip, cs, e, x, y = struct.unpack('<HHhhh', bytes(uc.mem_read(ss * 16 + sp, 10)))
        log.append((e, x, y)); uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)
    a = 0x207C * 16 + 0x0483
    real.uc.hook_add(UC_HOOK_CODE, hook, begin=a, end=a)
    w = CaseWriter('bubble'); n = 0
    boxes = []
    for _ in range(rounds):
        x1 = rnd.randrange(-20, 330); y1 = rnd.randrange(-20, 210)
        boxes.append(('random', x1, y1, x1 + rnd.randrange(0, 200), y1 + rnd.randrange(0, 120)))
    for _ in range(300):
        x1 = rnd.randrange(-40, 340); y1 = rnd.randrange(-30, 220)
        boxes.append(('size', x1, y1, x1 + rnd.choice([0, 1, 7, 8, 9, 15, 16, 24, 40, 64, 160, 250, 319, 400]), y1 + rnd.choice([0, 1, 7, 8, 9, 15, 16, 24, 40, 100, 199, 250])))
    for _ in range(300):
        x1 = rnd.choice([-30, -9, -8, -1, 0, 1, 7, 8, 300, 311, 312, 319, 320]); y1 = rnd.choice([-30, -9, -8, -1, 0, 1, 7, 8, 180, 190, 191, 199, 200])
        boxes.append(('edge', x1, y1, x1 + rnd.randrange(0, 90), y1 + rnd.randrange(0, 60)))
    for grp, x1, y1, x2, y2 in boxes:
        log.clear(); real.call(0x1B34, 0x0563, (x1, y1, x2, y2))
        w.add(f'bubble:{n}', 'bubble', None, group=grp, dir=CD, x1=x1, y1=y1, x2=x2, y2=y2, calls=';'.join('%d:%d:%d' % t for t in log) or '-'); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
