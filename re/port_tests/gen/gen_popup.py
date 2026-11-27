#!/usr/bin/env python3
"""Case generator for kind=popup (harness H2, row F019 of re/FLOPPY_WORKLIST.md, floppy): the verb popup's decisions in one frame.
Original: the REAL floppy popup 108b:1e74 in Unicorn (tools/floppy_rig.py), starting with verb v0 highlighted (DS:009A); at the first present the frame's input
arrives (arrow bits DS:41C4, key DS:41C8); later frames press Esc so the run always ends. Redraw, present, wait, screens (use item 19b6, inventory 1bb5,
journal 18b9, main menu 13f5) and the screen restore are stubs that log their calls. Observed: the highlighted verb afterwards (DS:009A) and the action taken in
that frame: 0 talk (flag DS:4C1E), 1 take (DS:4C14), 2 use item, 3 look (DS:4C1C), 4 inventory, 5 journal, 6 main menu, -2 leave, -1 nothing.
Engine: GuiCommandBar::moveSelection (right then left, as the original handles the bits) and GuiCommandBar::keyAction(floppy = true, key, selection).
Exhaustive over verb x arrow bits x key (7 x 4 x 20).
Run with the project venv:  re/.venv/bin/python gen/gen_popup.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig

KEYS = {'NONE': 0, 'ESC': 0x01, 'TAB': 0x0F, 't': 0x14, 'u': 0x16, 'i': 0x17, 'o': 0x18, 'p': 0x19, 'ENTER': 0x1C, 'a': 0x1E, 'd': 0x20, 'g': 0x22, 'l': 0x26, 'm': 0x27,
        'b': 0x30, 'n': 0x31, 'SPACE': 0x39, 'f1': 0x3B, 'x': 0x2D, 'y': 0x15}

def main():
    rig = FloppyRig(); w = CaseWriter('popup'); cov = {}
    state = {'n': 0, 'bits': 0, 'scan': 0}
    def present(r):
        state['n'] += 1
        if state['n'] == 1: r.setb(0x41C4, state['bits']); r.setb(0x41C8, state['scan'])
        else: r.setb(0x41C4, 0); r.setb(0x41C8, 1)
    for nm, seg, off, na, ret in (('wait', 0x108B, 0x0003, 0, None), ('copy', 0x1F93, 0x000A, 4, None), ('redraw', 0x108B, 0x0303, 2, None), ('use', 0x108B, 0x19B6, 0, 0),
                                  ('inv', 0x108B, 0x1BB5, 0, 0), ('journal', 0x108B, 0x18B9, 0, 0), ('menu', 0x108B, 0x13F5, 0, 0), ('restore', 0x1829, 0x1002, 0, None)):
        rig.stub(seg, off, nm, na, ret)
    rig.stub(0x2071, 0x0111, 'present', 0, None, present)
    for v0 in range(7):
        for bits in (0, 4, 8, 12):
            for name, scan in KEYS.items():
                rig.reset(); state.update(n=0, bits=bits, scan=scan); rig.setw(0x9A, v0)
                for a in (0x4C1E, 0x4C14, 0x4C1C, 0x493C): rig.setw(a, 0)
                rig.call(0x108B, 0x1E74)
                names = [e[0] for e in rig.log]
                if rig.w(0x4C1E): act = 0
                elif rig.w(0x4C14): act = 1
                elif rig.w(0x4C1C): act = 3
                elif 'use' in names: act = 2
                elif 'inv' in names: act = 4
                elif 'journal' in names: act = 5
                elif 'menu' in names: act = 6
                elif names.count('present') == 1: act = -2
                else: act = -1
                sel = rig.w(0x9A); cov[act] = cov.get(act, 0) + 1
                w.add(f'v{v0}_b{bits}_{name}', 'popup', None, group='act%d' % act, sel0=v0, bits=bits, key=name, exp_sel=sel, exp_act=act, dir='/Users/gabriel/Desktop/ags/SHADOW')
    p = w.close(); print(f'{w.n} popup cases written to {p}; actions seen {dict(sorted(cov.items()))}')

if __name__ == '__main__':
    main()
