#!/usr/bin/env python3
"""Case generator for kind=choicemenu (harness H2, row P046 of re/PORT_WORKLIST.md, CD): the choice menu (script command 0x35) as it is drawn and as its rows are boxed.
Original: the REAL menu drawing 1b34:078e in Unicorn (tools/input_rig.py Rig over SHADOWCD/SHADOW.EXE) with the REAL text chain (measure 1b34:0483, text block 1b34:03c2, frame
1b34:0563) and the REAL element draw 207c:0483 on the real font (RES.PAK entry 0) and bubble sprite (entry 1); nothing is a stand-in. The rows are real strings of the language
files (table >= 3, as the menu uses table + 3). Each case: a position, 1..5 rows, the voice mode (0 text only, 1 text and voice: the same drawing), the colour of the hero's
text (25 = animated) and the text colour flag, and a sequence of drawings with optional selection changes in between (a changed selection restarts the colour animation at 0x4F as
the menu update does). Observed: the whole screen, the hit boxes the original stores (DS:4368, 10 bytes a row) and the colour animation word and step (DS:3D4C / 3D4E).
Positions are limited to where all the text fits on the screen (the original has no clipping: past the right edge it wraps into the next row, which is P004's decision).
Engine: Dialog::start + Dialog::drawTextBubbles.
Run with the project venv:  re/.venv/bin/python gen/gen_choicemenu.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
from input_rig import Rig, DS
from emu_raster import SCR_SEG, W, H
import emu_text, text_cc4, pakdec

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
BUBBLE_SEG = 0x7300
STR0 = 0x9000


def pak_entry(n):
    d = (CD / 'RES.PAK').read_bytes()
    for i, off, disc, us, typ, fl, name, ds in pakdec.entries(d):
        if i == n:
            return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], us, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]


def lines_of(s):
    out = []; cur = b''
    for b in s[1:]:
        if b == 0: out.append(cur); cur = b''
        elif b == 0x2A and not cur: break
        else: cur += bytes([b])
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 46
    rnd = random.Random(seed); rig = Rig(); font = emu_text.load_font(); fm = emu_text.Model(emu_text.Font(font)); bubble = pak_entry(1)
    rig.unstub_all()
    langs = {l: text_cc4.LangFile((CD / (l + '.CC4')).read_bytes()) for l in 'EDIST'}
    w = CaseWriter('choicemenu'); made = 0; tries = 0
    while made < n:
        tries += 1
        lang = rnd.choice('EDIST'); lf = langs[lang]
        T = rnd.randrange(3, len(lf.tables)); tab = lf.tables[T]
        cnt = rnd.choice([1, 1, 2, 2, 3, 4, 5]); voice = rnd.choice([0, 1])
        ids = [rnd.randrange(0, len(tab)) for _ in range(cnt)]
        blocks = [tab[i] for i in ids]
        if any(len(lines_of(b)) == 0 for b in blocks): continue
        maxw = 0; hgt = 0
        for b in blocks:
            ls = lines_of(b)[:3]
            ws = [fm.width(l) for l in ls]; maxw = max(maxw, max(ws) if ws else 0); hgt += 8 * len(ls) + 8
        x2 = rnd.randrange(0, max(1, (316 - maxw - 12) // 2)); y = rnd.choice([rnd.randrange(0, 8), rnd.randrange(0, max(1, 190 - hgt))])
        if x2 * 2 + maxw + 8 > 316 or y + hgt > 190: continue
        draws = rnd.choice([1, 2, 3, 5, 8]); sels = []
        for k in range(draws - 1):
            sels.append(rnd.choice([-1, -1, rnd.randrange(0, cnt), rnd.randrange(0, cnt)]))
        tcol = rnd.choice([25, 25, 25, 0x16, 0x50, 0x6B, rnd.randrange(1, 256)]); tflag = rnd.choice([0, 1, 2, 3])
        d = bytearray(rig.dseg0)
        struct.pack_into('<HH', d, 0x5E6C, 0, emu_text.FONT_SEG); struct.pack_into('<HH', d, 0x59F0, 0, SCR_SEG); struct.pack_into('<HH', d, 0x5E96, 0, BUBBLE_SEG)
        d[0x568] = voice; d[0x2E70] = tcol
        struct.pack_into('<H', d, 0x3D48, tflag); struct.pack_into('<H', d, 0x3D56, 0); struct.pack_into('<H', d, 0x3D4C, 0x4F); struct.pack_into('<H', d, 0x3D4E, 0xFFFF)
        struct.pack_into('<H', d, 0x4600, 4); struct.pack_into('<H', d, 0x45FE, 8)
        struct.pack_into('<H', d, 0x5E58, x2 * 2); struct.pack_into('<H', d, 0x5E5A, y); struct.pack_into('<H', d, 0x5E66, cnt)
        off = STR0; strs = bytearray(); ptrs = []
        for b in blocks:
            body = bytes(b[1:]) + (b'' if b.endswith(b'*') else b'*')
            ptrs.append(off + len(strs)); strs += body + b'\0' * 4
        for i, (ident, p) in enumerate(zip(ids, ptrs)): struct.pack_into('<HHH', d, 0x5E9A + 10 * i, ident, p, DS)
        d[STR0:STR0 + len(strs)] = strs
        rig.reset(d); rig.uc.mem_write(emu_text.FONT_SEG * 16, font); rig.uc.mem_write(BUBBLE_SEG * 16, bubble); rig.uc.mem_write(SCR_SEG * 16, bytes(W * H))
        rig.uc.mem_write(DS * 16 + 0x192, struct.pack('<4h', 0, 199, 0, 319))
        rig.call(0x2529, 0x011F, (0, emu_text.FONT_SEG, 7))
        rig.call(0x1B34, 0x078E, ())
        sel = 0
        for s in sels:
            if s >= 0 and s != sel:
                sel = s; dd = rig.ds(); rig.uc.mem_write(DS * 16 + 0x3D56, struct.pack('<H', s)); rig.uc.mem_write(DS * 16 + 0x3D4C, struct.pack('<H', 0x4F))
            rig.call(0x1B34, 0x078E, ())
        scr = bytes(rig.uc.mem_read(SCR_SEG * 16, 65536))
        if any(scr[64000:]): continue
        ds = rig.ds()
        boxes = ';'.join(','.join(str(v) for v in struct.unpack_from('<5h', ds, 0x4368 + 10 * i)) for i in range(cnt))
        anim, step = struct.unpack_from('<hh', ds, 0x3D4C)
        w.add(f'choicemenu:{made}', 'choicemenu', None, group='v%d' % voice, dir=str(CD.parent / 'SHADOW'), lang=lang, table=T, voice=voice, ids=','.join(map(str, ids)), x2=x2, y=y,
              sels=','.join(map(str, sels)) or '-', tcolour=tcol, tflag=tflag, exp_out='%016x' % fnv1a64(scr[:64000]), exp_boxes=boxes, exp_anim=anim, exp_step=step); made += 1
    p = w.close(); print(f'{w.n} cases written to {p} ({tries} drawn up)')


if __name__ == '__main__':
    main()
