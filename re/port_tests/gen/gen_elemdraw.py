#!/usr/bin/env python3
"""Case generator for kind=elemdraw (harness H2, rows P017 / P016 / P005 of re/PORT_WORKLIST.md, CD): drawing one element of a real vector sprite.
Original: the REAL routines in Unicorn (tools/emu_draw.py rig, SHADOWCD/SHADOW.EXE): 207c:0483 (plain), 207c:050b (scaled), with the frame flip bits
(0, 0x8000 mirror X, 0x2000 mirror Y, both) at a position and inside a clip window, on every vector sprite (.VA2) of the CD's A0n / RES / other PAKs. The whole
320 x 200 screen is hashed. Draws that Python model of tools/render_va2.py cannot render, and mirrored bitmaps over the original's work buffer (it overruns it,
see tools/emu_draw.py), are not made, exactly as tools/emu_draw.py skips them.
Engine: AnimationResource::drawElement (plain) with the frame flips as the parent flags.
The sprite files are written to build/cases/elem/ for the engine side.
Run with the project venv:  re/.venv/bin/python gen/gen_elemdraw.py [scaled]"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES
import emu_draw as ED
import render_va2 as R
import pakdec
from emu_raster import Real, Screen

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
EXE = ROOT.parent / 'SHADOW.EXE'


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'plain'
    real = Real(str(EXE)); R.EXE_PATH = EXE; rnd = random.Random(1993 if mode == 'plain' else 2026); (CASES / 'elem').mkdir(exist_ok=True)
    w = CaseWriter('elemdraw' if mode == 'plain' else 'elemscaled'); n = 0; skipped = {}
    s16 = lambda v: (v + 0x8000) % 0x10000 - 0x8000
    for f in sorted(ROOT.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2') or usize > 0x2E000: continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            spr = R.Sprite(data); real.uc.mem_write(ED.SPR_SEG * 16, data)
            kinds = {cm[0] for fl, cmds, dd, tl in spr.elements for cm in cmds}; has10 = 10 in kinds
            path = CASES / 'elem' / f'{f.stem}_{i}.bin'; path.write_bytes(data)
            for el in rnd.sample(range(len(spr.elements)), min((8 if mode == 'plain' else 4) if True else 0, len(spr.elements))):
                if mode != 'plain' and (not spr.elements[el][1] or not any(e[1] and e[0] == 0 for e in spr.elements)):
                    skipped['empty element (the scaled routine has no zero-count test)'] = skipped.get('empty element (the scaled routine has no zero-count test)', 0) + 1; continue
                for fl in (0, 0x8000, 0x2000, 0xA000):
                    x, y = (rnd.randrange(60, 260), rnd.randrange(120, 199)) if has10 else (rnd.randrange(-30, 330), rnd.randrange(-30, 230))
                    clip = (0, 0, 319, 199) if rnd.random() < .6 else (40, 30, 280, 170)
                    param = rnd.randrange(-600, 600)
                    m = Screen(); m.clip = clip; spr.unsupported = {}; spr.mirrored_sizes = []
                    try:
                        if mode == 'plain': R.draw_element(m, spr, el | fl, x, y)
                        else: R.draw_element(m, spr, el | fl, x, y, mode='scaled', param=param, c12=0)
                    except Exception as ex:
                        skipped['model exception'] = skipped.get('model exception', 0) + 1; continue
                    if spr.unsupported or (spr.mirrored_sizes and max(spr.mirrored_sizes) >= ED.BIG_MIRROR):
                        skipped['not renderable by the model / oversized mirrored bitmap'] = skipped.get('not renderable by the model / oversized mirrored bitmap', 0) + 1; continue
                    real.setup(clip)
                    if mode != 'plain':
                        # the scaled routine hands its handlers the flags the last PLAIN draw left in the code segment: leave none (a plain draw of a non-empty
                        # element with no flips, the elements of the data have no flags of their own), then clear the screen again
                        pre = next(k for k, e in enumerate(spr.elements) if e[1] and e[0] == 0)
                        if not ED.guarded_run(real, data, 0x0483, (pre, 0, 0, 0, ED.SPR_SEG)):
                            skipped['prelude overran'] = skipped.get('prelude overran', 0) + 1; continue
                        real.uc.mem_write(ED.SCR_SEG * 16 if hasattr(ED, 'SCR_SEG') else 0, b'') if False else None
                        from emu_raster import SCR_SEG, W, H
                        real.uc.mem_write(SCR_SEG * 16, bytes(W * H))
                    ok = ED.guarded_run(real, data, 0x0483 if mode == 'plain' else 0x050B, (s16(el | fl), x, y, 0, ED.SPR_SEG) + (() if mode == 'plain' else (param,)))
                    if not ok:
                        skipped['original overran its work buffer'] = skipped.get('original overran its work buffer', 0) + 1; continue
                    scr = real.screen()
                    from portlib import fnv1a64
                    w.add(f'elem:{mode}:{n}', 'elemdraw', None, group=f'{mode}_fl{fl:#x}', sprite=str(path), element=el, flips=fl, x=x, y=y, clip=','.join(map(str, clip)),
                          scale=param, mode=mode, exp='%016x' % fnv1a64(scr), nonzero=int(any(scr))); n += 1
    p = w.close(); print(f'{w.n} {mode} element draws written to {p}; skipped: {skipped}')


if __name__ == '__main__':
    main()
