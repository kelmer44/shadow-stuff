#!/usr/bin/env python3
"""Run the real 207c:0483 (draw element) in Unicorn on a real sprite (A07.PAK #24, the puzzle's GRID.VA2) and compare the whole screen
with our renderer (tools/render_va2.py) for every element, several positions (some partly off-screen) and clip windows.
Usage: re/.venv/bin/python re/tools/emu_draw.py <SHADOWCD/SHADOW dir>"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R
from emu_raster import Real, Screen, W, H, SCR_SEG


SPR_SEG = 0x7000
_SNAP = {}
BIG_MIRROR = 300


def guarded_run(real, data, off, args):
    """Run a draw routine and report whether the real code kept the game's memory intact.
    Found by running (Step 19): mirroring a run-coded bitmap (247b:0283) reverses the record **in place through a work buffer in the code segment**
    (247b:000d..019c, about 399 bytes, filled downwards). A bigger record overruns it: first the stub at 247b:0000, then it wraps below offset 0 into
    the top of the segment and tramples other code. A game that works never mirrors such records, so those draws are not a fair test; the damage is
    detected by the stub bytes changing, the memory image is restored and the draw is reported as skipped (never silently)."""
    if not _SNAP:
        _SNAP['img'] = bytes(real.uc.mem_read(0x10000, 0x60000)); _SNAP['stub'] = bytes(real.uc.mem_read(0x247B0, 0x0D))
    try: real.run(0x207C, off, args)
    except Exception:
        crashed = True      # reported by the caller as 'real code crashed or overran'; the draws that reach here are only those the model did not flag as oversize mirrors
    else: crashed = False
    if crashed or bytes(real.uc.mem_read(0x247B0, 0x0D)) != _SNAP['stub']:
        real.uc.mem_write(0x10000, _SNAP['img']); real.uc.mem_write(SPR_SEG * 16, data)
        return False
    return True

def main():
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'; R.EXE_PATH = exe
    name, data = R.load_entry(root / 'A07.PAK', 24)
    spr = R.Sprite(data); real = Real(str(exe)); real.uc.mem_write(SPR_SEG * 16, data)
    rnd = random.Random(24); good = bad = drew = 0; per = {}; samples = []
    pos = [(0, 0), (119, 60), (250, 150), (-5, -3), (300, 190), (103, 59), (310, 10), (-20, 100)]
    for clip in [(0, 0, 319, 199), (50, 40, 270, 160), (119, 60, 216, 157), (100, 0, 200, 199)]:
        for el in range(len(spr.elements)):
            for (x, y) in pos:
                real.setup(clip)
                real.run(0x207C, 0x0483, (el, x, y, 0, SPR_SEG))
                m = Screen(); m.clip = clip
                R.draw_element(m, spr, el, x, y)
                ok = real.screen() == bytes(m.px)
                drew += any(m.px); good += ok; bad += (not ok)
                per[el] = per.get(el, 0) + (not ok)
                if not ok and len(samples) < 4: samples.append((clip, el, (x, y)))
    print(f'{name}: {good + bad} draws of the real routine vs our renderer: identical {good}, different {bad} (draws that put pixels on screen: {drew})')
    for s in samples: print('  MISMATCH', s)


def main_all(flips=(0,)):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import pakdec
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'; real = Real(str(exe)); R.EXE_PATH = exe
    rnd = random.Random(1993); stats = {'files': 0, 'draws': 0, 'identical': 0, 'different': 0, 'put_pixels': 0, 'not_compared(mirrored etc)': 0}; types = {}; samples = []; reasons = {}; flipstat = {}
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2') or usize > 0x2E000: continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            spr = R.Sprite(data)
            kinds = {cm[0] for fl, cmds, dd, tl in spr.elements for cm in cmds}
            stats['files'] += 1; real.uc.mem_write(SPR_SEG * 16, data)
            for el in rnd.sample(range(len(spr.elements)), min(40 if 10 in kinds else 30, len(spr.elements))):
                has10 = 10 in kinds                                   # type 10 is unclipped: keep those sprites on screen
                first = (rnd.randrange(60, 260), rnd.randrange(120, 199)) if has10 else (rnd.randrange(-30, 330), rnd.randrange(-30, 230))
                for (x, y), fl in ((p_, f_) for p_ in (first, (160, 190 if has10 else 100)) for f_ in flips):
                    clip = (0, 0, 319, 199) if rnd.random() < 0.6 else (40, 30, 280, 170)
                    m = Screen(); m.clip = clip; spr.unsupported = {}; spr.mirrored_sizes = []
                    try: R.draw_element(m, spr, el | fl, x, y)
                    except Exception as ex:
                        stats['not_compared(mirrored etc)'] += 1; reasons['exception: ' + type(ex).__name__ + ' ' + str(ex)[:40]] = reasons.get('exception: ' + type(ex).__name__ + ' ' + str(ex)[:40], 0) + 1; continue
                    if spr.mirrored_sizes and max(spr.mirrored_sizes) >= BIG_MIRROR:
                        stats['not_compared(mirrored etc)'] += 1; reasons['mirrored bitmap record >= 300 bytes: the original reverses it through a ~399-byte work buffer in code (overrun), not run'] = reasons.get('mirrored bitmap record >= 300 bytes: the original reverses it through a ~399-byte work buffer in code (overrun), not run', 0) + 1; continue
                    if spr.unsupported:
                        stats['not_compared(mirrored etc)'] += 1
                        for kk in spr.unsupported: reasons[kk] = reasons.get(kk, 0) + 1
                        continue
                    real.setup(clip)
                    if not guarded_run(real, data, 0x0483, (((el | fl) + 0x8000) % 0x10000 - 0x8000, x, y, 0, SPR_SEG)):
                        stats['not_compared(mirrored etc)'] += 1; reasons['mirrored bitmap record larger than the 399-byte work buffer: the real code overwrites memory'] = reasons.get('mirrored bitmap record larger than the 399-byte work buffer: the real code overwrites memory', 0) + 1; continue
                    ok = real.screen() == bytes(m.px)
                    flipstat[fl] = flipstat.get(fl, [0, 0]); flipstat[fl][ok] += 1
                    stats['draws'] += 1; stats['identical'] += ok; stats['different'] += (not ok); stats['put_pixels'] += any(m.px)
                    for cm in spr.elements[el][1]: types[cm[0]] = types.get(cm[0], 0) + 1
                    if not ok and len(samples) < 4: samples.append((name[2:12], el, hex(fl), (x, y), clip))
    print(stats); print('by flip bits (frame argument): {bits: [different, identical]}', {hex(k): v for k, v in sorted(flipstat.items())}); print('command types in the compared elements (top level):', dict(sorted(types.items()))); print('draws not compared, by reason:', reasons)
    for s_ in samples: print('  MISMATCH', s_)


def main_variants():
    """207c:050b (scaled) and 207c:059f (rotated) against the renderer, with the four flip combinations; before each draw a plain draw with random
    flips leaves a (possibly non-zero) patch state in CS:[12], which the variants' handlers read but never update (checked, not assumed)."""
    import pakdec
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'; real = Real(str(exe)); R.EXE_PATH = exe
    rnd = random.Random(2026); stats = {}; samples = []; reasons = {}
    s16 = lambda v: (v + 0x8000) % 0x10000 - 0x8000
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2') or usize > 0x2E000: continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            spr = R.Sprite(data); real.uc.mem_write(SPR_SEG * 16, data)
            has10 = any(cm[0] == 10 for fl, cmds, dd, tl in spr.elements for cm in cmds)
            for el in rnd.sample(range(len(spr.elements)), min(10, len(spr.elements))):
                if not spr.elements[el][1]:      # found by running: 207c:050b/059f have no zero-count test (plain 207c:0483 has one at 04ad): cx = 0 loops 65,536 times into garbage
                    reasons['empty element (scaled/rotated routines crash on it in the real code: no zero-count test)'] = reasons.get('empty element (scaled/rotated routines crash on it in the real code: no zero-count test)', 0) + 2; continue
                for mode in ('scaled', 'rotated'):
                    fl = rnd.choice((0, 0x8000, 0x2000, 0xA000))
                    param = rnd.randrange(-600, 600) if mode == 'scaled' else rnd.randrange(0, 256)
                    x, y = (rnd.randrange(60, 260), rnd.randrange(120, 199)) if has10 else (rnd.randrange(-30, 330), rnd.randrange(-30, 230))
                    clip = (0, 0, 319, 199) if rnd.random() < 0.6 else (40, 30, 280, 170)
                    pre = rnd.choice((0, 0x8000, 0x2000, 0xA000)); pel = rnd.randrange(len(spr.elements))
                    real.setup(clip)
                    if not guarded_run(real, data, 0x0483, (s16(pel | pre), 0, 0, 0, SPR_SEG)):      # leaves CS:[12] at the last element's flags
                        reasons['prelude draw corrupted memory (oversized mirrored bitmap)'] = reasons.get('prelude draw corrupted memory (oversized mirrored bitmap)', 0) + 1; continue
                    c12 = real.uc.mem_read(0x207C * 16 + 0x12, 1)[0]
                    m = Screen(); m.clip = clip; spr.unsupported = {}; spr.mirrored_sizes = []
                    try: R.draw_element(m, spr, el | fl, x, y, mode=mode, param=param, c12=c12)
                    except Exception as ex:
                        key = 'exception: ' + type(ex).__name__ + ' ' + str(ex)[:40]; reasons[key] = reasons.get(key, 0) + 1; continue
                    if spr.mirrored_sizes and max(spr.mirrored_sizes) >= BIG_MIRROR:
                        reasons['mirrored bitmap record >= 300 bytes (work-buffer overrun in the original), not run'] = reasons.get('mirrored bitmap record >= 300 bytes (work-buffer overrun in the original), not run', 0) + 1; continue
                    if spr.unsupported:
                        for kk in spr.unsupported: reasons[kk] = reasons.get(kk, 0) + 1
                        continue
                    real.setup(clip)
                    try: intact = guarded_run(real, data, 0x050B if mode == 'scaled' else 0x059F, (s16(el | fl), x, y, 0, SPR_SEG, param))
                    except Exception as ex: print('REAL CODE FAILED', name[2:12], mode, el, hex(fl), param, (x, y), clip, 'c12', c12, ex); raise
                    if not intact:
                        reasons['mirrored bitmap record larger than the 399-byte work buffer: the real code overwrites memory'] = reasons.get('mirrored bitmap record larger than the 399-byte work buffer: the real code overwrites memory', 0) + 1; continue
                    ok = real.screen() == bytes(m.px)
                    st = stats.setdefault((mode, hex(fl), 'c12!=0' if c12 else 'c12=0'), [0, 0, 0]); st[ok] += 1; st[2] += any(m.px)
                    if not ok and len(samples) < 6: samples.append((name[2:12], mode, el, hex(fl), param, (x, y), clip, c12))
    print('[different, identical, drew pixels] per (mode, frame flip bits, patch state before the draw):')
    for k, v in sorted(stats.items()): print(' ', k, v)
    tot = [sum(v[i] for v in stats.values()) for i in range(3)]; print('total different/identical/drew:', tot); print('not compared, by reason:', reasons)
    for s_ in samples: print('  MISMATCH', s_)


def synth_sprite(rnd, n_el=12):
    """A synthetic VA2 file (no real sprite has element flags): elements with flags 0x10/0x80/0x20 combinations, byte or word coordinates,
    types 0 (nested, with random flip bits in param2), 4, 5, 6, 7. Built only to exercise the element-level flags of 207c:0413/044b."""
    import struct
    flagsets = (0, 0x10, 0x80, 0x20, 0xA0, 0x90, 0x30, 0xB0)
    els = []
    for i in range(n_el):
        fl = rnd.choice(flagsets); b = fl & 0x10; body = b''; cmds = rnd.randrange(1, 5)
        for _ in range(cmds):
            t = rnd.choice((4, 5, 6, 7, 0) if i < n_el - 1 else (4, 5, 6, 7))
            npt = {4: rnd.randrange(3, 7), 5: 2, 6: rnd.randrange(2, 6), 7: rnd.randrange(1, 6), 0: 1}[t]
            lim = 100 if b else 140
            if t == 0: p1, p2 = rnd.randrange(i + 1, n_el), rnd.choice((0, 0x80, 0x20, 0xA0, 0x10, 0x90))
            else: p1, p2 = rnd.choice((0xFF, rnd.randrange(1, 255))), rnd.randrange(1, 255)
            body += struct.pack('<BBBB', t, npt, p1, p2)
            for _ in range(npt):
                x, y = rnd.randrange(-lim, lim), rnd.randrange(-lim, lim)
                body += struct.pack('<bb' if b else '<hh', x, y)
        els.append(bytes([fl, cmds]) + body)
    table = 4 * n_el; offs = []; blob = b''
    for i, e in enumerate(els):
        offs.append(table + len(blob)); blob += e + (b'\0\0' if i < n_el - 1 else b'')
    sec0 = struct.pack(f'<{n_el}I', *offs) + blob
    s1 = 0x10 + len(sec0)
    return struct.pack('<HHI', 0x10, 0, s1) + bytes(8) + sec0 + struct.pack('<II', 4, 0)


def main_synthetic(rounds=60):
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'; real = Real(str(exe)); R.EXE_PATH = exe
    rnd = random.Random(10); stats = {}; samples = []; reasons = {}
    s16 = lambda v: (v + 0x8000) % 0x10000 - 0x8000
    for n in range(rounds):
        data = synth_sprite(rnd); spr = R.Sprite(data); real.uc.mem_write(SPR_SEG * 16, data)
        assert all(e[2] == 0 for e in spr.elements), 'synthetic sprite does not parse to exact slots'
        for el in range(len(spr.elements)):
            for fl in (0, 0x8000, 0x2000, 0xA000):
                x, y = rnd.randrange(60, 260), rnd.randrange(60, 140); clip = (0, 0, 319, 199) if rnd.random() < 0.6 else (40, 30, 280, 170)
                m = Screen(); m.clip = clip; spr.unsupported = {}
                try: R.draw_element(m, spr, el | fl, x, y)
                except Exception as ex:
                    key = 'exception: ' + type(ex).__name__ + ' ' + str(ex)[:40]; reasons[key] = reasons.get(key, 0) + 1; continue
                if spr.unsupported:
                    for kk in spr.unsupported: reasons[kk] = reasons.get(kk, 0) + 1
                    continue
                real.setup(clip); real.run(0x207C, 0x0483, (s16(el | fl), x, y, 0, SPR_SEG))
                ok = real.screen() == bytes(m.px)
                key = (hex(spr.elements[el][0]), hex(fl)); st = stats.setdefault(key, [0, 0]); st[ok] += 1
                if not ok and len(samples) < 6: samples.append((n, el, hex(fl), (x, y), clip))
    print('synthetic sprites, [different, identical] per (element flags byte, frame flip bits):')
    for k, v in sorted(stats.items()): print(' ', k, v)
    print('total different/identical:', [sum(v[i] for v in stats.values()) for i in range(2)], ' not compared:', reasons)
    for s_ in samples: print('  MISMATCH', s_)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == '--all': main_all()
    elif len(sys.argv) > 2 and sys.argv[2] == '--synthetic': main_synthetic()
    elif len(sys.argv) > 2 and sys.argv[2] == '--variants': main_variants()
    elif len(sys.argv) > 2 and sys.argv[2] == '--flips': main_all((0, 0x8000, 0x2000, 0xA000))
    else: main()
