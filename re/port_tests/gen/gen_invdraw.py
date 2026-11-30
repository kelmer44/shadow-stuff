#!/usr/bin/env python3
"""Case generator for kind=invdraw (harness H2, row P049 of re/PORT_WORKLIST.md, CD): one page of the inventory list.
Original: the REAL routine 112a:27da in Unicorn (tools/input_rig.py Rig over the real EXE, SHADOWCD/SHADOW.EXE) with REAL drawing: the element draw 207c:0483 with the real icon
sprite (RES.PAK entry 3), the text drawing 2529:0014 with the real font (primed by 2529:011f), the outline 2524:000e. Only two callees are stand-ins: the item picture `112a:03a1`
(draws nothing) and the menu text pointer `18dd:1d03` (returns the real name of the item from table 1 of the language file, the string after its '*'). The screen is hashed
with the columns x < 92 cleared (the item pictures live there: the engine draws them, the stand-in does not). Cases: 0..14 items, first row, selected row, frame colour.
Engine: GuiInventory::drawInventory on the real font, icon sprite, item sprites and item names.
Run with the project venv:  re/.venv/bin/python gen/gen_invdraw.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
from input_rig import Rig, DS
from emu_raster import SCR_SEG, W, H
import emu_text, text_cc4, pakdec

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
S = 0x112A
ICON_SEG = 0x7300


def icon_sprite():
    d = (CD / 'RES.PAK').read_bytes()
    for i, off, disc, us, typ, fl, name, ds in pakdec.entries(d):
        if i == 3:
            return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], us, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]


def main():
    rnd = random.Random(49); rig = Rig(); font = emu_text.load_font(); icons = icon_sprite(); w = CaseWriter('invdraw'); n = 0
    lf = text_cc4.LangFile((CD / 'E.CC4').read_bytes()); names = lf.tables[1]
    cur = {}
    rig.unstub_all()
    rig.stub(S, 0x03A1, 'verb_item', 6)
    def menu_text(r, a):
        ident = a[0]; s = cur['names'][ident]; text = s[1:s.index(b'\0')] if b'\0' in s[1:] else s[1:]
        off = 0x8E00 + (cur['slot'] % 40) * 0x60; cur['slot'] += 1
        r.uc.mem_write(DS * 16 + off, text + b'\0'); return (off, DS)
    rig.stub(0x18DD, 0x1D03, 'menu_text', 3, menu_text)
    for case in range(300):
        count = rnd.choice([0, 1, 2, 5, 9, 10, 11, 12, 14, 20])
        first = rnd.choice([0, 0, 0, max(0, count - 10), rnd.randrange(0, count + 1)]) if count else 0
        first = min(first, count)
        lo, hi = first, max(first, min(count - 1, first + 9))
        sel = rnd.choice([rnd.randrange(lo, hi + 1), rnd.randrange(lo, hi + 1), first + 10, max(first - 1, 0)]) if count else 0
        colour = rnd.randrange(0x50, 0x60)
        idents = [rnd.randrange(0, len(names)) for _ in range(count)]
        cur['names'] = names; cur['slot'] = 0
        d = bytearray(rig.dseg0)
        struct.pack_into('<HH', d, 0x5E6C, 0, emu_text.FONT_SEG); struct.pack_into('<HH', d, 0x59F0, 0, SCR_SEG); struct.pack_into('<HH', d, 0x5DB4, 0, ICON_SEG)
        d[0x6F2] = colour
        for i, ident in enumerate(idents): struct.pack_into('<HH', d, 0x7E00 + 4 * i, rnd.choice([1, 2]), ident)
        arg = rnd.randrange(256)
        def run(swap):
            rig.reset(d); rig.uc.mem_write(emu_text.FONT_SEG * 16, font); rig.uc.mem_write(ICON_SEG * 16, icons); rig.uc.mem_write(SCR_SEG * 16, bytes(W * H))
            rig.uc.mem_write(DS * 16 + 0x192, struct.pack('<4h', 0, 199, 0, 319))
            if swap:                                    # the original with its two arrow elements exchanged (0x34 <-> 0x35): the option 'Intuitive inventory arrows'
                base = 0x1000 * 16 + (S - 0x1000) * 16 + 0x27DA
                code = bytes(rig.uc.mem_read(base, 0xC0)); a, b = code.find(b'\xb8\x34\x00'), code.find(b'\xb8\x35\x00')
                assert a > 0 and b > 0, 'arrow elements not found in the routine'
                rig.uc.mem_write(base + a + 1, b'\x35'); rig.uc.mem_write(base + b + 1, b'\x34')
            rig.call(0x2529, 0x011F, (0, emu_text.FONT_SEG, 7))
            rig.call(S, 0x27DA, (count, 0x7E00, DS, first, sel, arg))
            scr = bytearray(rig.uc.mem_read(SCR_SEG * 16, W * H))
            for y in range(H):
                for x in range(92): scr[y * W + x] = 0
            return bytes(scr), rig.ds()[0x6F2]
        scr, after = run(False)
        w.add(f'invdraw:{n}', 'invdraw', None, group='page', dir=str(CD), idents=','.join(map(str, idents)) or '-', first=first, sel=sel, colour=colour,
              exp='%016x' % fnv1a64(scr), exp_colour=after); n += 1
        scr, after = run(True)
        w.add(f'invdraw:{n}', 'invdraw', None, group='intuitive', dir=str(CD), idents=','.join(map(str, idents)) or '-', first=first, sel=sel, colour=colour, invert=1,
              exp='%016x' % fnv1a64(scr), exp_colour=after); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()
