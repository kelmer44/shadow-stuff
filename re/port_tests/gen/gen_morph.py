#!/usr/bin/env python3
"""Case generator for kind=morph (harness H2, row P015 of re/PORT_WORKLIST.md, CD): the animation record player for morph records (mode 1).
Original: the REAL record walker 1b34:0d75 in Unicorn (tools/emu_interp.py rig, SHADOWCD/SHADOW.EXE) on every real morph record of the CD's sprites (23 records)
and every counter 0..n-1 of each (224 draws), at a random base position: the whole screen (hashed) and the counter it returns (0 when the morph is finished).
Draws the model of tools/render_va2.py cannot render (a polygon row the original draws from stale tables) are not made, as in emu_interp.py.
Engine: Screen::drawAnimation (the record's frame, the next record's frame, the counter as interpolationStep).
Run with the project venv:  re/.venv/bin/python gen/gen_morph.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES, fnv1a64
import emu_interp as EI
import render_va2 as R, pakdec, va2anim
from emu_raster import Screen
from unicorn.x86_const import UC_X86_REG_AX

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'); EXE = ROOT.parent / 'SHADOW.EXE'


def main():
    R.EXE_PATH = EXE; env = EI.Env(str(EXE)); rnd = random.Random(23); (CASES / 'elem').mkdir(exist_ok=True)
    w = CaseWriter('morph'); n = 0; skipped = {}
    for f in sorted(ROOT.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            try: anims, _ = va2anim.parse_animations(data)
            except Exception: continue
            if not any(rec[1] == 1 for fl, recs, tail in anims for rec in recs): continue
            spr = R.Sprite(data); path = CASES / 'elem' / f'{f.stem}_{i}.bin'; path.write_bytes(data)
            s2 = struct.unpack_from('<I', data, 8)[0]
            for ai, (fl, recs, tail) in enumerate(anims):
                aoff = s2 + struct.unpack_from('<I', data, s2 + 4 * ai)[0]; table = aoff + 2
                for r, rec in enumerate(recs):
                    if rec[1] != 1: continue
                    frame = rec[0]; nxt = recs[r + 1][0] if r + 1 < len(recs) else frame; cnt = max(rec[2], 1)
                    for c in range(cnt):
                        x0, y0 = rnd.randrange(60, 260), rnd.randrange(60, 190); clip = (0, 0, 319, 199)
                        env.load(data); env.reset(clip)
                        m = Screen(); m.clip = clip; spr.unsupported = {}
                        px, py = x0 + sum(q[3] for q in recs[:r + 1]), y0 + sum(q[4] for q in recs[:r + 1])
                        fac = ((c << 8) & 0xFFFF) // cnt
                        try: ok = R.draw_interpolated(m, spr, frame, nxt, fac, EI.s16(px), EI.s16(py))
                        except KeyError: skipped['model: polygon row not covered'] = skipped.get('model: polygon row not covered', 0) + 1; continue
                        if not ok or spr.unsupported: skipped['model unsupported'] = skipped.get('model unsupported', 0) + 1; continue
                        if not env.run(0x1B34, 0x0D75, (0, EI.SPR_SEG, table, EI.SPR_SEG, r, c, x0, y0, len(recs))): skipped['real code raised'] = skipped.get('real code raised', 0) + 1; continue
                        ax = env.real.uc.reg_read(UC_X86_REG_AX); scr = env.real.screen()
                        w.add(f'morph:{n}', 'morph', None, group=name[2:12].split(b'\0')[0].decode(), sprite=str(path), anim=ai, record=r, counter=c, x=x0, y=y0, frames=len(recs),
                              exp='%016x' % fnv1a64(scr), exp_ret=ax & 0xFFFF); n += 1
    p = w.close(); print(f'{w.n} morph draws written to {p}; skipped: {skipped}')


if __name__ == '__main__':
    main()
