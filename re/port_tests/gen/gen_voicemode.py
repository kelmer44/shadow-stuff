#!/usr/bin/env python3
"""Case generator for kind=voicemode (harness H2, row P054 (a) of re/PORT_WORKLIST.md, CD): the options screen's voice-mode row.
Original: the REAL options screen 112a:17d6 in Unicorn (tools/emu_menus.py rig; its model agrees on every run) with the voice mode byte DS:568 at 0, 1 and 2, activated by a
click on the row, by Right and by Left with the row selected; then Esc. The byte afterwards is the expectation (it is not undone by the cancel).
Engine: GuiOptionsMenu::nextVoiceMode.
Run with the project venv:  re/.venv/bin/python gen/gen_voicemode.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_menus as EM
from emu_menus import Rig, install, base_ds, far_init, run_case, S


def script_for(kind):
    def script(t):
        if t == 10: return {0x5A0C: (2, 2)} if kind == 'click' else {0x5A04: (8 if kind == 'right' else 4, 1)}
        if t == 12: return {0x5A0C: (0, 2), 0x5A04: (0, 1)}
        if t == 16: return {0x5A06: (1, 1)}
        if t >= 22: return {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
        return {}
    return script


def main():
    rig = Rig(); install(rig); rnd = random.Random(5); w = CaseWriter('voicemode'); n = 0
    for kind in ('click', 'right', 'left'):
        for mode in (0, 1, 2):
            d = base_ds(rnd, rig, 2); d[0x568] = mode
            for a in (0x5A0C, 0x5A06, 0x5A04): d[a] = 0
            if kind == 'click': struct.pack_into('<H', d, 0x5A14, 140); struct.pack_into('<H', d, 0x5A16, 110)     # on the voice row
            else: struct.pack_into('<H', d, 0x5A14, 10); struct.pack_into('<H', d, 0x5A16, 10); struct.pack_into('<H', d, 0x6FA, 2)   # off the screen's rows, row 2 selected
            r, info = run_case(rig, d, {}, far_init(rnd), (S, 0x17D6, ()), lambda m: m.options_screen(), script_for(kind), {}, EM.HOOKS)
            assert r == 'ok', (kind, mode, r, info)
            w.add(f'voicemode:{n}', 'voicemode', None, group=kind, mode=mode, exp=rig.ds()[0x568]); n += 1
    print(w.n, 'cases written to', w.close())


if __name__ == '__main__':
    main()
