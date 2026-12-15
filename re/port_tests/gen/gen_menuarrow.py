#!/usr/bin/env python3
"""Case generator for kind=menuarrow (harness H2, row P039 of re/PORT_WORKLIST.md, CD): where the mouse pointer is after an arrow key moves the selection of the
verb bar, the main menu or the inventory.
Original: the REAL routines in Unicorn (SHADOWCD/SHADOW.EXE): the verb popup 112a:2e01 (tools/emu_verbs.py rig), the main menu 112a:1e9e and the inventory 112a:2998
(tools/emu_screens.py rig; the screen models of both rigs are proven identical to them). The arrow bit is held for one input poll with the pointer put at (x, y), the
screen is then closed (right button / Esc); the pointer words DS:5A14 / 5A16 afterwards are the expectation. Pointers on the selected row, on its edges, on other rows,
outside every row; every selection; both directions; inventories of 1 to 60 items (the selection and the first row of the page are those the screen derives itself).
Engine: GuiCommandBar::getPointerFollowingSelection, GuiMainMenu::getPointerFollowingSelection, GuiInventory::getPointerFollowingSelection (a call that returns false leaves the pointer where it is).
Run with the project venv:  re/.venv/bin/python gen/gen_menuarrow.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
import emu_verbs as EV
from input_rig import Rig, DS, W16

S = 0x112A
T1 = 800


def screen_script(bit):
    def f(t):
        if t == T1: return {0x5A04: (bit, 1)}
        if t == T1 + 1: return {0x5A04: (0, 1)}
        if t == T1 + 3: return {0x5A06: (1, 1)}
        if t >= T1 + 60: return {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
        return {}
    return f


def pointer(rig):
    return struct.unpack_from('<HH', rig.ds(), 0x5A14)


def main():
    rnd = random.Random(1993); w = CaseWriter('menuarrow'); n = 0
    # ---- verb popup
    rig = Rig(); st = {}; EV.setup(rig, 'popup', script_state=st)
    x1 = [6, 51, 96, 141, 186, 231, 276]
    for sel in range(7):
        for key, bit in (('right', 8), ('left', 4)):
            xs = [x1[sel] - 2, x1[sel] - 1, x1[sel], x1[sel] + 7, x1[sel] + 34, x1[sel] + 35, x1[sel] + 36, x1[(sel + 1) % 7] + 5, 160, 3]
            ys = [2, 3, 4, 12, 33, 34, 35, 60]
            for x in xs:
                for y in ys:
                    d = EV.base_ds(rnd, rig)
                    for a in (0x5DAE, 0x5DB4, 0x5DB6, 0x5DAA, 0x5DAC, 0x59F4, 0x59F6, 0x59F0, 0x59F2, 0x5E82, 0x5E84, 0x60E4, 0x60DA, 0x60E2): W16(d, a, rnd.randrange(65536))
                    for i in range(0, 512, 2): W16(d, 0x392A + i, 1)
                    W16(d, 0x55E, 0); W16(d, 0x562, sel); W16(d, 0x5A14, x); W16(d, 0x5A16, y)
                    def script(t, bit=bit):
                        return {0: {0x5A04: (bit, 1)}, 1: {0x5A04: (0, 1)}, 3: {0x5A0C: (1, 2)}}.get(t, {})
                    st['script'] = script; st['t'] = 0; st['rets'] = {k: [0] * 30 for k in ('f2788', 'f2998', 'f37bf', 'f1e9e')}
                    rig.reset(d); rig.call(S, 0x2E01, (), max_ins=400000)
                    px, py = pointer(rig)
                    hit = next((v for v in range(7) if x1[v] <= x <= x1[v] + 35 and 4 <= y <= 34), None)      # the screen takes the verb under the pointer as the selection
                    w.add(f'menuarrow:{n}', 'menuarrow', None, group=f'verb_{key}', menu='verb', key=key, sel=hit if hit is not None else sel, first=0, count=0, x=x, y=y, exp=f'{px},{py}'); n += 1
    # ---- main menu and inventory
    rig = Rig(); ES.install(rig)
    y1 = [64, 87, 110, 133]
    for sel in range(4):
        for key, bit in (('down', 2), ('up', 1)):
            for x in (135, 136, 140, 184, 185, 100):
                for y in (y1[sel] - 1, y1[sel], y1[sel] + 8, y1[sel] + 16, y1[sel] + 17, y1[(sel + 1) % 4] + 3, 30):
                    d = ES.fill_common(rnd, bytearray(rig.dseg0)); W16(d, 0x6FC, sel); W16(d, 0x5A14, x); W16(d, 0x5A16, y)
                    ES.STATE.update(t=0, script=screen_script(bit), rets={}); ES.add_poll_hooks(rig, ES.hooks_for())
                    rig.reset(d); rig.call(S, 0x1E9E, (), max_ins=60_000_000)
                    px, py = pointer(rig)
                    hit = next((m for m in range(4) if 136 <= x <= 184 and y1[m] <= y <= y1[m] + 16), None)
                    w.add(f'menuarrow:{n}', 'menuarrow', None, group=f'menu_{key}', menu='menu', key=key, sel=hit if hit is not None else sel, first=0, count=0, x=x, y=y, exp=f'{px},{py}'); n += 1
    rows = [(74, 62), (74, 74), (74, 86)]
    for count in (1, 2, 3, 6, 10, 11, 12, 15, 30, 60):
        have = sorted(rnd.sample(range(1, 255), count))
        for selidx in sorted(s for s in {0, 1, count // 2, max(count - 2, 0), count - 1, min(5, count - 1), min(6, count - 1), min(9, count - 1)} if s < count):
            first = 0 if selidx < 5 else selidx - 5
            for key, bit in (('down', 2), ('up', 1)):
                ys = [62, 67, 73, 74, 98, 110, 121, 122, 134, 158, 170, 181, 182, 190, 53, 61, 40]
                for y in ys:
                    for x in (73, 74, 100, 253, 254):
                        if rnd.random() < .55: continue
                        d = ES.fill_common(rnd, bytearray(rig.dseg0))
                        for i in range(0xFF): W16(d, 0x392A + 2 * i, 0)
                        for i in have: W16(d, 0x392A + 2 * i, 1)
                        W16(d, 0x55E, have[selidx]); W16(d, 0x4210, 0); W16(d, 0x5A14, x); W16(d, 0x5A16, y)
                        ES.STATE.update(t=0, script=screen_script(bit), rets={}); ES.add_poll_hooks(rig, ES.hooks_for(S * 16 + 0x2ACE))
                        rig.reset(d)
                        try: rig.call(S, 0x2998, (), max_ins=60_000_000)
                        except TimeoutError: continue
                        px, py = pointer(rig)
                        # the selection the screen works with when the key arrives: the pointer's row, if it is on one
                        hit = next((r for r, (rx, ry) in enumerate([(74, 62 + 12 * k) for k in range(min(count - first, 10))]) if 74 <= x <= 253 and ry <= y <= ry + 11), None)
                        sel = first + hit if hit is not None else selidx
                        w.add(f'menuarrow:{n}', 'menuarrow', None, group=f'inv_{key}', menu='inventory', key=key, sel=sel, first=first, count=count, x=x, y=y, exp=f'{px},{py}'); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
