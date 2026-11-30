#!/usr/bin/env python3
"""Case generator for kind=caption (harness H2, row P024 of re/PORT_WORKLIST.md, CD): the place / date caption 'ILLSMOUTH 1910' at the bottom of the screen.
Original: the REAL routine 112a:005a in Unicorn (tools/input_rig.py Rig over the real EXE; SHADOWCD/SHADOW.EXE) with only the language-file loader 168f:0a97 replaced by a stand-in that
writes the real decoded string (tools/text_cc4.py, written from the loader) into DS:5DB8; the width routine 2529:018e, the shadow text 112a:31be, the colour setter and the string
drawing 2529:0014 run for real with the real font CTU.PFN (RES.PAK entry 0) on an empty screen. Cases: the five languages of the CD, the story counter at 0 (first show: loads the
text) and at a later value (the string is already in the buffer; the engine always reads it again), the whole 320 x 200 screen hashed.
Engine: CometEngine::drawTextIllsmouth on the real font and the real language file.
Run with the project venv:  re/.venv/bin/python gen/gen_caption.py"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
from input_rig import Rig, DS
from emu_raster import SCR_SEG, W, H
import emu_text, text_cc4

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
S = 0x112A


def main():
    rig = Rig(); font = emu_text.load_font(); w = CaseWriter('caption'); n = 0
    cur = {'text': b''}
    rig.unstub_all()
    def load_text(r, a):
        table, ident, off, seg = a
        assert (table, ident) == (2, 0x24), (table, ident)
        r.uc.mem_write(seg * 16 + off, cur['text']); return 0
    rig.stub(0x168F, 0x0A97, 'load_text', 4, load_text)
    for lang in 'DEIST':
        lf = text_cc4.LangFile((CD / f'{lang}.CC4').read_bytes())
        cur['text'] = lf.tables[2][0x24] + b'\0'
        for counter in (0, 1, 50):
            d = bytearray(rig.dseg0)
            struct.pack_into('<H', d, 0x3B2A + 22, counter)       # story variable 11 (DS:4278 holds 11, DS:4276 holds 10), the one the caption counts in
            struct.pack_into('<HH', d, 0x5E6C, 0, emu_text.FONT_SEG)
            struct.pack_into('<HH', d, 0x59F0, 0, SCR_SEG)
            rig.reset(d); rig.uc.mem_write(emu_text.FONT_SEG * 16, font); rig.uc.mem_write(SCR_SEG * 16, bytes(W * H))
            rig.call(0x2529, 0x011F, (0, emu_text.FONT_SEG, 7))       # the game has set its font up long before the caption (the width routine reads what this patches into the code)
            if counter != 0:                                    # the string was loaded by the first show: it is in the buffer already
                rig.uc.mem_write(DS * 16 + 0x5DB8, cur['text'])
            rig.call(S, 0x005A, ())
            scr = bytes(rig.uc.mem_read(SCR_SEG * 16, W * H)); after = struct.unpack_from('<H', rig.ds(), 0x3B2A + 22)[0]
            first = next(i for i, v in enumerate(scr) if v); xs = [i % W for i, v in enumerate(scr) if v]
            w.add(f'caption:{n}', 'caption', None, group=lang, dir=str(CD), lang=lang, counter=counter, exp='%016x' % fnv1a64(scr), exp_counter=after, minx=min(xs), maxx=max(xs),
                  text=cur['text'][1:-3].decode('latin1')); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')
    for l in open(p): print(' ', l.strip()[:230])


if __name__ == '__main__':
    main()
