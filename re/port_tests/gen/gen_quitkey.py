#!/usr/bin/env python3
"""Case generator for kind=quitkey (harness H2, row F022 of re/FLOPPY_WORKLIST.md, floppy): which key answers "yes" to the quit question, per language.
Original: the REAL floppy routine 1a52:015e in Unicorn (tools/floppy_rig.py; drawing and text callees stubbed): language DS:009C = 0..4 (French, English,
Spanish, German, Italian), the key the player presses arrives as DS:41C8 when the routine waits for it; observed: whether the exit routine 13f2:0240 is called.
Exhaustive: 5 languages x 44 keys (letters, digits, Enter, Esc, space, Tab; QWERTY scan codes, none of which the keyboard translation changes for the yes keys).
Engine: GuiMainMenu::isQuitYesKey(language, key).
Run with the project venv:  re/.venv/bin/python gen/gen_quitkey.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig

KEYS = {'ESC': 0x01, 'TAB': 0x0F, 'ENTER': 0x1C, 'SPACE': 0x39}
for i, c in enumerate('1234567890'): KEYS[c] = 0x02 + i
for row, base in (('qwertyuiop', 0x10), ('asdfghjkl', 0x1E), ('zxcvbnm', 0x2C)):
    for i, c in enumerate(row): KEYS[c] = base + i

def main():
    rig = FloppyRig(); w = CaseWriter('quitkey'); yes = {}
    for nm, args in (('box', (0x1A52, 0x0008, 5)), ('color', (0x1829, 0x00E2, 1)), ('text', (0x15FE, 0x1BD0, 3)), ('width', (0x2054, 0x0196, 2)), ('draw', (0x2054, 0x001C, 6)), ('exit', (0x13F2, 0x0240, 0))):
        rig.stub(*args[:2], nm, args[2])
    for lang in range(5):
        for name, scan in KEYS.items():
            rig.reset(); rig.setw(0x9C, lang); rig.setb(0x41C8, 0)
            rig.on(0x1A52, 0x021A, lambda r, sc=scan: r.setb(0x41C8, sc))        # the player presses the key while the routine waits for one
            rig.on(0x1A52, 0x026C, lambda r: r.setb(0x41C8, 0))                  # and lets go again
            rig.call(0x1A52, 0x015E)
            exp = int(any(e[0] == 'exit' for e in rig.log))
            if exp: yes.setdefault(lang, []).append(name)
            w.add(f'q{lang}_{name}', 'quitkey', None, group='lang%d' % lang, lang=lang, key=name, exp_yes=exp, dir='/Users/gabriel/Desktop/ags/SHADOW')
    p = w.close(); print(f'{w.n} quitkey cases written to {p}; keys that answer yes, by language: {yes}')

if __name__ == '__main__':
    main()
