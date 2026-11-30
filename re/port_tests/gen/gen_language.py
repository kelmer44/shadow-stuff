#!/usr/bin/env python3
"""Case generator for kind=language (harness H2, row P054 (d) / decision D6 of re/PORT_WORKLIST.md, CD): the options screen's language row and the language letters.
Original: (row) the REAL options screen 112a:17d6 in Unicorn (tools/emu_menus.py rig; its model agrees on every run) with the language DS:564 at 0..4 (0 French, 1 English,
2 Spanish, 3 German, 4 Italian) and 24 sets of available languages (an unavailable one has a zero letter in the table at DS:6F3), changed by a click on the row, by Right and by Left with the row selected, then accepted (the pointer on the OK row and Enter, or Down and
Enter): DS:564 afterwards is the expectation (a cancel would leave it). (letter) the table at DS:6F3 of the real executable's data segment, one letter per language index.
Engine: GuiOptionsMenu::nextLanguage (with the availability), CometEngine::languageLetter (through GuiOptionsMenu::languageOfIndex).
Run with the project venv:  re/.venv/bin/python gen/gen_language.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_menus as EM
from emu_menus import Rig, install, base_ds, far_init, run_case, S

ZERO = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}


def script_for(kind):
    def script(t):
        if kind == 'click':
            if t == 10: return {0x5A0C: (2, 2)}
            if t == 12: return {0x5A0C: (0, 2)}
            if t == 13: return {0x5A14: (135, 2), 0x5A16: (170, 2)}             # the OK row
            if t == 18: return {0x5A06: (0x1C, 1)}
        else:
            if t == 10: return {0x5A04: (8 if kind == 'right' else 4, 1)}
            if t == 12: return {0x5A04: (0, 1)}
            if t == 14: return {0x5A04: (2, 1)}                                  # Down: row 4 -> the OK row
            if t == 16: return {0x5A04: (0, 1)}
            if t == 18: return {0x5A06: (0x1C, 1)}
        if t >= 26: return ZERO
        return {}
    return script


def main():
    rig = Rig(); install(rig); rnd = random.Random(5); w = CaseWriter('language'); n = 0
    masks = [(1, 1, 1, 1, 1)] + [tuple(rnd.choice([0, 1]) for _ in range(5)) for _ in range(23)]
    for kind in ('click', 'right', 'left'):
      for mask in masks:
        for lang in range(5):
            if not mask[lang]: continue                                   # the language in play always has its file
            d = base_ds(rnd, rig, 2)
            for k in range(5): d[0x6F3 + k] = d[0x6F3 + k] if mask[k] else 0     # an unavailable language has no letter
            struct.pack_into('<H', d, 0x564, lang)
            for a in (0x5A0C, 0x5A06, 0x5A04): d[a] = 0
            if kind == 'click': struct.pack_into('<H', d, 0x5A14, 135); struct.pack_into('<H', d, 0x5A16, 150)    # on the language row
            else: struct.pack_into('<H', d, 0x5A14, 10); struct.pack_into('<H', d, 0x5A16, 10); struct.pack_into('<H', d, 0x6FA, 4)
            r, info = run_case(rig, d, {}, far_init(rnd), (S, 0x17D6, ()), lambda m: m.options_screen(), script_for(kind), {}, EM.HOOKS)
            assert r == 'ok', (kind, lang, r, info)
            final = struct.unpack_from('<H', rig.ds(), 0x564)[0]
            w.add(f'language:{n}', 'language', None, group='row_' + kind, sub='row', action=kind, index=lang, avail=''.join(map(str, mask)), exp=final); n += 1
    for lang in range(5):
        w.add(f'language:{n}', 'language', None, group='letter', sub='letter', action='-', index=lang, avail='11111', exp=chr(rig.dseg0[0x6F3 + lang])); n += 1
    print(w.n, 'cases written to', w.close())


if __name__ == '__main__':
    main()
