#!/usr/bin/env python3
"""Case generator for kind=text3 (harness H2, worklist row P079 / text): the engine's Screen::drawText3 against the ORIGINAL block routine
1b34:03c2 (draw up to 3 lines of a '*'-terminated text block, centred on x or left aligned; returns the next y), run in Unicorn
(tools/emu_text.py RealText: font from RES.PAK entry 0, SS == DS, line pitch DS:45FE = 8 as in the game's data).
Blocks: 1 to 4 lines of REAL game text (lines of the CD language files E, D, I, S, T that the font can draw), y -3..171, colours 1..255; x -5..330 when centred, anywhere the whole text fits when left aligned.
Groups: `zerowidth` (centred, real lines with one control code inserted: a glyph of width 0 advances 3 like a space; the real text has none, but the width code has the branch), `centre` (flag 0, the original's mode 0), `left_nonzero` (mode 1 with the stale stack word non-zero: the original draws), `left_zero` (mode 1
with the stale word 0: the original draws NOTHING, the engine always draws: a known difference of the engine's mode 1 'HACK').
Expected screen stored sparse (u32 = offset << 8 | value) plus the returned y.
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_text3.py <SHADOW.EXE> [cases]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_text as T
import text_cc4
from gen_font import strings

def sparse(scr):
    return b''.join(struct.pack('<I', (i << 8) | v) for i, v in enumerate(scr[:64000]) if v)

def main(exe, n):
    rnd = random.Random(2026); fd = T.load_font(); font = T.Font(fd)
    lines = strings(font); rnd.shuffle(lines)
    real = T.RealText(exe); real.load(fd); real.w16(0x45FE, 8)
    real.call(0x2529, 0x011F, (0, T.FONT_SEG, 7))                  # the game sets the font up at start-up (the routine patches its own code); do the same
    rowtab = [yy * 320 for yy in range(200)]; model_bad = 0
    w = CaseWriter('text3'); li = 0; made = 0
    groups = ('centre', 'centre', 'left_nonzero', 'left_zero', 'zerowidth')
    zero = [c for c in range(0x01, 0x20) if font.entry(c) is not None and (font.entry(c) >> 12) == 0]   # glyphs of width 0 (control codes) advance 3 like a space
    while made < n:
        nl = rnd.randrange(1, 5)
        blk_lines = [lines[(li + k) % len(lines)] for k in range(nl)]; li += nl
        g = groups[made % len(groups)]
        if g == 'zerowidth':                                             # real lines with a few zero-width glyphs (the real text has none: they are control codes)
            blk_lines = [bytes(l[:k] + bytes([rnd.choice(zero)]) + l[k:]) for l in blk_lines for k in [rnd.randrange(0, len(l) + 1)]]
        blk = b''.join(l + b'\0' for l in blk_lines) + b'*'
        mode = 0 if g in ('centre', 'zerowidth') else 1; stale = 0 if g == 'left_zero' else (0x1234 if g == 'left_nonzero' else 0)
        y = rnd.randrange(-3, 172); col = rnd.randrange(1, 256)
        maxw = max(T.Model(font).width(l) for l in blk_lines)
        if maxw > 300: continue
        # centred: any x (the routine clamps to 3..316); left aligned: the whole text must fit on the screen, because past the edge the original wraps
        # into the next row and the engine drops the pixels (the P004 decision), which is not what this test is about
        x = rnd.randrange(-5, 331) if mode == 0 else rnd.randrange(0, 320 - maxw)
        real.clear(); real.put(blk); real.fill_stale(stale)
        r = real.call(0x1B34, 0x03C2, (0, T.STR_SEG, x, y, col, mode)); r = r - 0x10000 if r >= 0x8000 else r
        scr = real.screen64()
        if any(scr[64000:]): continue                                   # spilled past the screen: not comparable
        if mode == 0 or stale:                                          # sanity: the original's result must equal the model proven in tools/emu_text.py
            mdl = T.Model(font); yy2 = mdl.block(blk, x, y, col, mode, rowtab, 8, stale)
            if bytes(mdl.scr) != scr or yy2 != r: model_bad += 1
        w.add(f'text3:{g}:{made}', 'text3', sparse(scr), group=g, x=x, y=y, colour=col, flag=mode, text=blk[:-1].hex() + '2a',
              dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', exp_y=r)
        made += 1
    p = w.close()
    if model_bad: sys.exit(f'{model_bad} cases where the original routine differs from the validated model: the set-up is wrong, the expectations cannot be trusted')
    print(f'{made} text3 cases written to {p} (the original routine equals the validated model on every centred / non-zero-stale case)')

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1200)
