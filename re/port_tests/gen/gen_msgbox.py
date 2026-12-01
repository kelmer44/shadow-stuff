#!/usr/bin/env python3
"""Case generator for kind=msgbox (P058, Step 161): the message box of the save and load screens. Original: the REAL routine 112a:01f5 (the 'Game saved' variant: the same drawing as the box that waits
for a key, 112a:00c0) in Unicorn on the real font CTU.PFN with the decoded strings of table 0 of the language file (ids 1 'FILE ERROR', 7 'No files available!', 8 'Error while saving',
19 'Game saved') on a screen filled with noise; the whole screen hashed. Engine: GuiSaveLoadMenu::drawMessageBox on the real font and language file.
Run with the project venv:  re/.venv/bin/python gen/gen_msgbox.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
from input_rig import Rig, DS
from emu_raster import SCR_SEG, W, H
import emu_text, text_cc4

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
S = 0x112A
STR_OFF = 0x7000


def fill(seed):
    px = bytearray(64000); s = seed
    for i in range(64000):
        s = (s * 1103515245 + 12345) & 0xFFFFFFFF; px[i] = (s >> 16) & 255
    return bytes(px)


def main():
    rig = Rig(); font = emu_text.load_font(); w = CaseWriter('msgbox'); n = 0; rnd = random.Random(161)
    rig.unstub_all()
    rig.stub(0x2546, 0x0109, 'present', 0, lambda r, a: 0)        # the present waits for the retrace and copies to the display: not part of the drawing
    for lang in 'DEIST':
        lf = text_cc4.LangFile((CD / f'{lang}.CC4').read_bytes())
        for ident in (1, 7, 8, 19):
            text = lf.tables[0][ident] + b'\0'
            fs = rnd.randrange(1 << 32)
            d = bytearray(rig.dseg0)
            struct.pack_into('<HH', d, 0x5E6C, 0, emu_text.FONT_SEG)
            struct.pack_into('<HH', d, 0x59F0, 0, SCR_SEG)
            struct.pack_into('<200H', d, 0, *[y * 320 for y in range(200)])    # the row-start table the line and rectangle routines read
            struct.pack_into('<4h', d, 0x192, 0, 199, 0, 319)                  # clip window y1, y2, x1, x2: the whole screen
            rig.reset(d); rig.uc.mem_write(emu_text.FONT_SEG * 16, font); rig.uc.mem_write(SCR_SEG * 16, fill(fs))
            rig.uc.mem_write(DS * 16 + STR_OFF, text)
            rig.call(0x2529, 0x011F, (0, emu_text.FONT_SEG, 7))
            rig.call(S, 0x01F5, (STR_OFF + 1, DS))        # the callers pass the string after its leading star
            scr = bytes(rig.uc.mem_read(SCR_SEG * 16, W * H))
            w.add(f'msgbox:{n}', 'msgbox', None, group=lang, dir=str(CD), lang=lang, line=ident, fill=fs, exp='%016x' % fnv1a64(scr), text=text[1:-2].decode('latin1')); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
