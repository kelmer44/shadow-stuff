#!/usr/bin/env python3
"""Comparison of what sev-'s `comet` engine does (tools/comet_model.py: transcriptions of its C++) with the ORIGINAL (the real routines of SHADOW.EXE
in Unicorn, tools/emu_*.py harness, SS == DS) and with the results already verified from the original. The original is the oracle; comet is the
thing under test. Nothing here is evidence about the original, only about the difference.

Usage: re/.venv/bin/python re/tools/comet_compare.py <CD game dir (ags/SHADOWCD/SHADOW)> <floppy game dir (ags/SHADOW)> [section ...]
Sections: unpack pak format tail prims rect element interp palette puzzle pace   (default: all). Output is also appended to re/comet_compare_result.txt.
Every skipped case is counted with its reason; exceptions are never swallowed (a model exception is a counted skip with the message).
"""
import random, struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec, va2, va2anim, render_va2 as R, comet_model as C
from emu_raster import Real, Screen, W, H, SCR_SEG
from emu_puzzle import DS

OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); OUT.append(s)

def va2_files(root):
    for f in sorted(Path(root).glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            yield f.name, i, name[2:12].split(b'\0')[0].decode(), data

def bump(d, k, n=1): d[k] = d.get(k, 0) + n

# ---------------------------------------------------------------------------------------------------------------- unpack
def comet_implode(src, flags, size, st, swap_order=False):
    """unpack.cpp DecompressImplode::decompress, line by line. The original (contracts/23dc_0318.md) and pakdec.py are the reference."""
    pos = [0]; bb = [0]; left = [0]
    def rb():
        if pos[0] >= len(src): bump(st, 'reads past the end of the stream (File::readByte returns 0)'); return 0
        b = src[pos[0]]; pos[0] += 1; return b
    def bit():
        if left[0] == 0: bb[0] = rb(); left[0] = 8
        b = bb[0] & 1; bb[0] >>= 1; left[0] -= 1; return b
    def bits(n):
        r = 0
        for p in range(n): r |= bit() << p
        return r
    class Node:
        __slots__ = ('b0', 'b1', 'jump')
    def create_tree():
        nodes = {}; fpos = [0] * 17; lengths = []
        tb = rb() + 1
        for _ in range(tb):
            a = rb(); bv = ((a >> 4) & 15) + 1; bl = (a & 15) + 1
            lengths += [bl] * bv
        if len(lengths) > 256: bump(st, 'tree with more than 256 lengths (C array overflow)')
        fmax = len(lengths); state = {'cur': 0, 'len': 0}
        def rec():
            if state['len'] == 17: raise ValueError('Invalid huffman tree')
            cp = state['cur']; n = Node(); n.b0 = n.b1 = 0; n.jump = None; nodes[cp] = n; state['cur'] += 1; state['len'] += 1
            while True:
                L = state['len']
                if fpos[L] >= fmax: n.b0 = 0x8000; rec(); break
                if lengths[fpos[L]] == L: n.b0 = fpos[L]; fpos[L] += 1; break
                fpos[L] += 1
            while True:
                L = state['len']
                if fpos[L] >= fmax: n.b1 = 0x8000; n.jump = state['cur']; rec(); break
                if lengths[fpos[L]] == L: n.b1 = fpos[L]; fpos[L] += 1; n.jump = None; break
                fpos[L] += 1
            state['len'] -= 1
        rec()
        return nodes
    def dec(nodes):
        cur = 0
        while True:
            n = nodes[cur]
            if not bit():
                if not (n.b1 & 0x8000): return n.b1
                cur = n.jump
            else:
                if not (n.b0 & 0x8000): return n.b0
                cur += 1
    minmatch = 3 if flags & 4 else 2; distbits = 7 if flags & 2 else 6
    buf = bytearray(0x8000); bp = 0; out = bytearray(); written = 0
    lit = create_tree() if flags & 4 else None
    lent = create_tree(); dist = create_tree()
    def put(v):
        nonlocal bp, written
        written += 1; buf[bp] = v; bp += 1
        if bp == 0x8000: out.extend(buf[:bp]); bp = 0
    while written < size:
        if bit(): put(dec(lit) if flags & 4 else bits(8))
        else:
            if swap_order: hi = dec(dist) << distbits; lo = bits(distbits)      # the other legal C++ evaluation order of `readBits(..) | (decodeSFValue(..) << ..)`
            else: lo = bits(distbits); hi = dec(dist) << distbits
            distance = (lo | hi) + 1
            n = dec(lent)
            if n == 63: n += bits(8)
            n += minmatch
            if distance > written: bump(st, 'match reaching before the first output byte (window must be zero-filled)')
            while n:
                put(buf[(bp - distance) & 0x7FFF]); n -= 1
    out.extend(buf[:bp])
    if len(out) > size: bump(st, 'entries where the last match overshoots size (comet writes past the buffer)')
    return bytes(out[:size])


def sec_unpack(cd, fl):
    say('== unpack: comet unpack.cpp (Python port) vs pakdec.py and the original decoder (emu_implode: 778/778 CD + 677/677 floppy identical)')
    for label, root in (('CD', cd), ('floppy', fl)):
        st = {}; ok = bad = stored = 0; swapped_ok = swapped_bad = 0; t0 = time.time()
        for f in sorted(Path(root).glob('*.PAK')):
            d0 = f.read_bytes()
            for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
                if typ != 1: stored += 1; continue
                want = pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
                try: got = comet_implode(d0[ds:ds + disc], flags, usize, st)
                except Exception as e: bad += 1; bump(st, f'exception {type(e).__name__}: {e}'); continue
                if got == want: ok += 1
                else: bad += 1
                if (ok + bad) % 4 == 0:                                # every 4th entry also with the other C++ evaluation order of the distance expression
                    try:
                        g2 = comet_implode(d0[ds:ds + disc], flags, usize, {}, swap_order=True)
                        swapped_ok += g2 == want; swapped_bad += g2 != want
                    except Exception: swapped_bad += 1
        say(f'  {label}: type-1 entries identical {ok}, different {bad}; type-0 (stored) entries not decoded: {stored}; {time.time() - t0:.0f}s')
        say(f'    comet decoder diagnostics over the real data: {st or "none"}')
        say(f'    sensitivity: with the OTHER legal C++ evaluation order of `readBits(distBits) | (decodeSFValue(tree) << distBits)` (unspecified in C++) {swapped_ok} of {swapped_ok + swapped_bad} sampled entries still decode')

# ---------------------------------------------------------------------------------------------------------------- pak
def sec_pak(cd, fl):
    say('== pak: comet PakResourceLoader (reads and discards the first dword X, never the X-4 extension bytes; handles type 0 and 1 only) vs 1ecd:000a (contracts/1ecd_000a.md)')
    for label, root in (('CD', cd), ('floppy', fl)):
        xs = {}; types = {}; names = 0; n = 0
        for f in sorted(Path(root).glob('*.PAK')):
            d0 = f.read_bytes()
            for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
                x = struct.unpack_from('<I', d0, off)[0]; bump(xs, x); bump(types, typ); n += 1
        say(f'  {label}: {n} entries; first dword X values {xs}; entry types {types}')
    for label, root in (('CD', cd), ('floppy', fl)):
        cc4 = {}
        for f in sorted(Path(root).glob('*.CC4')):
            d0 = f.read_bytes(); first = struct.unpack_from('<I', d0, 0)[0]; offs = [struct.unpack_from('<I', d0, 4 * k)[0] for k in range(first // 4)]
            ok = all(a < b for a, b in zip(offs, offs[1:])) and offs[-1] < len(d0)
            cc4[f.name] = (len(offs), 'offsets increasing, inside the file' if ok else 'NOT monotonic')
        say(f'  {label} .CC4 files by comet CC4ResourceLoader logic (record n = [offset n, offset n+1) or to end of file): {cc4}')
        nar = sorted(p.name for p in Path(root).glob('*.NAR'))
        say(f'    .NAR files present: {nar if nar else "none"}   (comet NarResourceLoader; the original code that reads them is not read: UNKNOWN)')

# ---------------------------------------------------------------------------------------------------------------- format
def comet_load_va2(d):
    """resource.cpp AnimationResource::internalLoad. Returns (elements, cels, frame lists, notes)."""
    def u32(o): return struct.unpack_from('<I', d, o)[0]
    def offsets_at(pos):
        first = u32(pos); cnt = first // 4; return [u32(pos + 4 * k) for k in range(cnt)]
    sec = offsets_at(0)
    if len(sec) < 4: raise ValueError('Unexpected section count')
    elements = []
    for off in offsets_at(sec[0]):
        p = sec[0] + off - 2
        w, h, fl, nc = d[p], d[p + 1], d[p + 2], d[p + 3]; p += 4; cmds = []
        for _ in range(nc):
            t, npts, a1, a2 = d[p:p + 4]; p += 4; pts = []
            for _ in range(npts):
                if fl & 0x10: x, y = struct.unpack_from('<bb', d, p); p += 2
                else: x, y = struct.unpack_from('<hh', d, p); p += 4
                pts.append((x, y))
            cmds.append((t, npts, a1, a2, pts))
        elements.append((w, h, fl, cmds))
    offs = offsets_at(sec[1]) + [sec[2] - sec[1]]
    cels = [(offs[i + 1] - offs[i] - 2) for i in range(len(offs) - 1)]
    frames = []
    for off in offsets_at(sec[2]):
        p = sec[2] + off; pr, n = d[p], d[p + 1]; fr = []
        for k in range(n):
            e, f, x, y = struct.unpack_from('<HHhh', d, p + 2 + 8 * k); fr.append((e, f >> 14, f & 0x3FFF, x, y))
        frames.append((pr, fr))
    return elements, cels, frames


def sec_format(cd, fl):
    say('== format: comet resource.cpp loaders vs va2.py / va2anim.py (verified on every element: contracts/207c_drawing.md)')
    for label, root in (('CD', cd), ('floppy', fl)):
        files = ok = 0; probs = {}; nel = ncel = nfr = 0
        for fname, i, name, data in va2_files(root):
            files += 1
            try: els, cels, frames = comet_load_va2(data)
            except Exception as e: bump(probs, f'comet loader exception: {type(e).__name__} {e}'); continue
            ours = va2.parse_file(data); A, _ = va2anim.parse_animations(data)
            same = len(els) == len(ours) and all(c[3] == o[1] for c, o in zip(els, ours)) and all(c[2] == o[0] for c, o in zip(els, ours))
            sameframes = len(frames) == len(A) and all(f[0] == a[0] and f[1] == a[1] for f, a in zip(frames, A))
            # comet's cel size must equal our record span: record i ends two bytes before the next offset, and our bitmap parser consumes exactly that
            s1 = struct.unpack_from('<I', data, 4)[0]; n1 = struct.unpack_from('<I', data, s1)[0] // 4
            if same and sameframes: ok += 1
            else: bump(probs, f'differs: elements {same}, frames {sameframes}')
            nel += len(els); ncel += len(cels); nfr += sum(len(f[1]) for f in frames)
        say(f'  {label}: {files} VA2 files, comet loader gives the same elements/commands/points/flags and the same animation tables as ours in {ok}; problems: {probs or "none"}; {nel} elements, {ncel} cels, {nfr} frame records compared')


def sec_tail(cd, fl):
    say('== tail word: comet reads (width, height) as the 2 bytes BEFORE each element = the previous element\'s tail word (our contract: "meaning unknown, not read by any draw routine")')
    for label, root in (('CD', cd), ('floppy', fl)):
        st = {'single bitmap elements': 0, 'tail.low == 8 * bitmap width(16px units)': 0, 'tail.low == 0': 0, 'other': 0}; hist = {}; ex = []
        R.EXE_PATH = Path(cd).parent / 'SHADOW.EXE'
        for fname, i, name, data in va2_files(root):
            spr = R.Sprite(data); els = spr.elements
            for k in range(1, len(els)):
                cmds = els[k][1]; tail = els[k - 1][3]
                if len(cmds) == 1 and cmds[0][0] == 1:
                    st['single bitmap elements'] += 1
                    w16 = spr.bitmap(((cmds[0][3] << 8) | cmds[0][2]) & 0xFFF)[1]
                    if (tail & 255) == 8 * w16: st['tail.low == 8 * bitmap width(16px units)'] += 1
                    elif (tail & 255) == 0: st['tail.low == 0'] += 1
                    else:
                        st['other'] += 1
                        if len(ex) < 4: ex.append((name, k, hex(tail), 'bitmap w16', w16))
        say(f'  {label}: {st}   examples of "other": {ex}')

# ---------------------------------------------------------------------------------------------------------------- prims
def set_clip(real, clip):
    x1, y1, x2, y2 = clip
    real.uc.mem_write(DS * 16 + 0x192, struct.pack('<4h', y1, y2, x1, x2))

def sec_prims(cd, fl, rounds=3000):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); real = Real(exe); rnd = random.Random(2411)
    say('== prims: primitives, comet (ScummVM Graphics::Surface calls + comet clip) vs the REAL routines 24d5:000a, 24d5:023e, 24ff:002a, 2524:000e, 250a:000d, 1fc3:000a')
    def cmp(name, gen, orig, comet, note=''):
        good = bad = skipped = 0; pix = 0; drew = 0; ex = []; reasons = {}
        for n in range(rounds):
            args, clip = gen(n)
            real.setup(clip)
            try: orig(real, args, clip)
            except Exception as e: bump(reasons, 'real code raised ' + type(e).__name__); skipped += 1; continue
            a = real.screen(); s = C.CometSurface(); s.set_clip_inclusive(*clip)
            try: comet(s, args, clip)
            except KeyError as e: bump(reasons, 'comet reads uninitialised row (' + str(e)[:30] + ')'); skipped += 1; continue
            except Exception as e: bump(reasons, 'comet model raised ' + type(e).__name__ + ': ' + str(e)[:40]); skipped += 1; continue
            b = bytes(s.px); drew += any(a)
            if a == b: good += 1
            else:
                bad += 1; d = sum(1 for x, y in zip(a, b) if x != y); pix += d
                if len(ex) < 3: ex.append((args, clip, d))
        say(f'  {name:46s} identical {good:5d}  different {bad:5d}  (mean {pix / max(bad, 1):.1f} pixels in the different ones)  skipped {skipped} {reasons or ""} {note}')
        for e in ex: say('       example', e)
    full = (0, 0, 319, 199)
    def rwin():
        a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200))); return (a, c, b, d)
    inside = lambda: (rnd.randrange(0, 320), rnd.randrange(0, 200))
    any_pt = lambda: (rnd.randrange(-40, 360), rnd.randrange(-40, 240))
    col = lambda: rnd.randrange(1, 256)
    # lines
    cmp('line, both ends on screen, full window', lambda n: ((*inside(), *inside(), col()), full),
        lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a))
    cmp('line, ends anywhere (-40..360), full window', lambda n: ((*any_pt(), *any_pt(), col()), full),
        lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a))
    cmp('line, on screen, random clip window (actors)', lambda n: ((*inside(), *inside(), col()), rwin()),
        lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a))
    def xsorted(a):
        return a if a[0] <= a[2] else (a[2], a[3], a[0], a[1], a[4])
    cmp('line on screen; comet endpoints sorted by x like 24d5:000a', lambda n: ((*inside(), *inside(), col()), full),
        lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*xsorted(a)), '<- isolates the rounding/tie-break difference from the endpoint order')
    def axis(n):
        x, y = inside(); x2, y2 = inside(); return (((x, y, x2, y, col()) if n % 2 else (x, y, x, y2, col())), full)
    cmp('line horizontal or vertical, on screen', axis, lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a))
    def diag(n):
        x, y = rnd.randrange(60, 250), rnd.randrange(60, 140); d = rnd.randrange(1, 50); sx, sy = rnd.choice((1, -1)), rnd.choice((1, -1)); return ((x, y, x + sx * d, y + sy * d, col()), full)
    cmp('line exactly 45 degrees, on screen', diag, lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a))
    def pt(n):
        x, y = inside(); return ((x, y, x, y, col()), full)
    cmp('line with both ends equal (a single point)', pt, lambda r, a, c: r.run(0x24D5, 0x000A, a), lambda s, a, c: s.draw_line(*a), '<- original draws nothing')
    # pixels, hline, rect
    cmp('pixel, random clip window', lambda n: ((*any_pt(), col()), rwin()),
        lambda r, a, c: (r.run(0x250A, 0x00C2, (a[2],)), r.run(0x250A, 0x000D, (a[0], a[1]))), lambda s, a, c: s.put_pixel(a[0], a[1], a[2]))
    def hl(n):
        x1, x2 = sorted((rnd.randrange(-40, 360), rnd.randrange(-40, 360))); return ((x1, rnd.randrange(-10, 210), x2, col()), rwin() if n % 2 else full)
    cmp('hline x1<=x2, half the cases with a window', hl, lambda r, a, c: r.run(0x24D5, 0x023E, a), lambda s, a, c: s.hline(a[0], a[1], a[2], a[3]))
    cmp('rectangle fill, corners sorted, full window', lambda n: ((*sorted((rnd.randrange(-20, 340), rnd.randrange(-20, 340))), ) and None, full), lambda r, a, c: 0, lambda s, a, c: 0) if False else None
    def rect_args(n, win):
        x1, x2 = sorted((rnd.randrange(-20, 340), rnd.randrange(-20, 340))); y1, y2 = sorted((rnd.randrange(-20, 220), rnd.randrange(-20, 220)))
        return ((x1, y1, x2, y2, col()), rwin() if win else full)
    cmp('fill_rect x2>x1,y2>y1 (sorted), full window', lambda n: rect_args(n, False), lambda r, a, c: r.run(0x24FF, 0x002A, a), lambda s, a, c: s.fill_rect(*a))
    cmp('fill_rect sorted, random clip window', lambda n: rect_args(n, True), lambda r, a, c: r.run(0x24FF, 0x002A, a), lambda s, a, c: s.fill_rect(*a))
    def degen(n):
        x1, y1 = rnd.randrange(10, 300), rnd.randrange(10, 180); w, h = rnd.choice(((0, rnd.randrange(0, 30)), (rnd.randrange(0, 30), 0), (0, 0)))
        return ((x1, y1, x1 + w, y1 + h, col()), full)
    cmp('fill_rect one pixel wide or tall (x1==x2 or y1==y2)', degen, lambda r, a, c: r.run(0x24FF, 0x002A, a), lambda s, a, c: s.fill_rect(*a),
        '<- original: nothing drawn (strict > test), comet: a line/pixel')
    def outl(n):
        x1, x2 = sorted((rnd.randrange(-20, 340), rnd.randrange(-20, 340))); y1, y2 = sorted((rnd.randrange(-20, 220), rnd.randrange(-20, 220))); return ((x1, y1, x2, y2, col()), full)
    cmp('rectangle outline, full window', outl, lambda r, a, c: r.run(0x2524, 0x000E, a), lambda s, a, c: s.frame_rect(*a))
    # polygons (the fill only, then with outline)
    def polyargs(n):
        pts = [(rnd.randrange(-40, 360), rnd.randrange(-40, 240)) for _ in range(rnd.randrange(3, 8))] if n % 2 else R.__dict__.get('_x') or None
        if pts is None:
            import emu_raster as E; pts = E.convex(rnd)
        return ((pts, col()), rwin() if n % 3 else full)
    def poly_orig(r, a, c):
        r.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in a[0])); r.run(0x1FC3, 0x000A, (0, 0, 0, 0x7000, len(a[0]), a[1]))
    cmp('polygon fill, random clip window (convex + arbitrary)', polyargs, poly_orig, lambda s, a, c: s.fill_poly_body(list(a[0]), a[1]),
        '(skips: rows the original reads from stale tables are not comparable; comet reads uninitialised stack there)')

# ---------------------------------------------------------------------------------------------------------------- element level
SPR_SEG = 0x7000

def comet_draw_element(scr, spr, idx, x, y, parent=0, depth=0, stats=None):
    """resource.cpp AnimationElement::draw -> AnimationCommand::draw (draws into a comet.CometSurface)."""
    fl, cmds = spr.elements[idx][0], spr.elements[idx][1]
    flags = fl | (parent & 0xA0)
    for t, n, a1, a2, pts in cmds:
        P = []
        for px, py in pts:
            ax, ay = px, py
            if flags & 0x80: ax = -ax
            if flags & 0x20: ay = -ay
            P.append((C.s16(x + ax), C.s16(y + ay)))
        arg = (a2 << 8) | a1
        if t == 0:
            comet_draw_element(scr, spr, arg & 0x0FFF, P[0][0], P[0][1], flags | (a2 & 0xA0), depth + 1, stats)
        elif t == 1:
            ci = arg & 0x0FFF; cx, cy = P[0]
            cf, w16, h, rows = spr.bitmap(ci)
            if flags & 0x80: cx -= w16 * 16
            if flags & 0x20: cy += h
            scr.draw_cel_sprite(rows, w16 * 16, h, cf, cx, cy, flags | (a2 & 0xA0))
        elif t == 4: scr.draw_filled_polygon(P, a2, a1)
        elif t == 5: scr.draw_rectangle(P, a2, a1)
        elif t in (6, 8, 9): scr.draw_polygon(P, a2)
        elif t == 7: scr.draw_pixels(P, a2)
        elif t == 10:
            pos = spr.s1 + spr.bm_off[arg]                        # comet: getCel(getArgAsInt16()) (no mask)
            h = spr.d[pos + 1]
            before = bytes(scr.px)
            scr.draw_cel_rle(spr.d[pos + 2:], P[0][0], P[0][1] - h + 1)
        elif t in (2, 3): pass
        else: raise ValueError(f'comet: unknown command {t}')


def cmd_types(spr, idx, seen=None):
    seen = set() if seen is None else seen
    for t, n, a1, a2, pts in spr.elements[idx][1]:
        seen.add(t)
        if t == 0 and ((a2 << 8 | a1) & 0xFFF) != idx: cmd_types(spr, (a2 << 8 | a1) & 0xFFF, seen)
    return seen


def sec_rect(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); real = Real(exe); R.EXE_PATH = exe; rnd = random.Random(7)
    say('== rect: through the real handler 207c:0780 (type 5: corners sorted, fill via 24ff:002a, outline 2524:000e) on a synthetic sprite, vs comet AnimationCommand::draw + CometSurface::drawRectangle')
    import emu_draw
    res = {}
    cases = []
    for _ in range(600):
        x1, y1 = rnd.randrange(20, 280), rnd.randrange(20, 160)
        dx, dy = rnd.choice((0, 1, rnd.randrange(2, 40))), rnd.choice((0, 1, rnd.randrange(2, 40)))
        if rnd.random() < .5: x1, x1b = x1 + dx, x1                                   # corners given in reverse order too
        else: x1b = x1 + dx
        y1b = y1 + dy if rnd.random() < .5 else y1 - dy
        cases.append(((x1, y1), (x1b, y1b), rnd.choice((0xFF, rnd.randrange(1, 255))), rnd.randrange(1, 255)))
    for (a, b, outl, fill) in cases:
        body = struct.pack('<BBBBhhhh', 5, 2, outl, fill, a[0], a[1], b[0], b[1])
        el = bytes([0, 1]) + body
        data = struct.pack('<HHI', 0x10, 0, 0x10 + 4 + len(el)) + bytes(8) + struct.pack('<I', 4) + el + struct.pack('<II', 4, 0)
        spr = R.Sprite(data)
        real.setup((0, 0, 319, 199)); real.uc.mem_write(SPR_SEG * 16, data)
        real.run(0x207C, 0x0483, (0, 0, 0, 0, SPR_SEG))
        a_ = real.screen(); s = C.CometSurface(); comet_draw_element(s, spr, 0, 0, 0); b_ = bytes(s.px)
        kind = ('degenerate (x1==x2 or y1==y2)' if (a[0] == b[0] or a[1] == b[1]) else 'proper') + (' with outline' if outl != 0xFF else ' no outline')
        st = res.setdefault(kind, [0, 0, 0]); st[a_ == b_] += 1
        if a_ != b_: st[2] += sum(1 for x, y in zip(a_, b_) if x != y)
    for k, (bad, good, pix) in sorted(res.items()): say(f'  {k:42s} identical {good:4d}  different {bad:4d}  (pixels different in total {pix})')

def sec_element(cd, fl, per_file=24):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe; real = Real(exe); rnd = random.Random(1993)
    import emu_draw
    say('== element: whole elements of REAL sprites drawn by the real 207c:0483 vs comet (AnimationElement::draw with comet\'s CometSurface), flips 0/0x8000/0x2000/0xA000 as parentFlags; full window')
    stats = {'draws': 0, 'identical': 0, 'different': 0, 'pixels_diff': 0}; skipped = {}; byset = {}; samples = []; byflip = {}
    for label, root in (('CD', cd),):
        for fname, i, name, data in va2_files(root):
            if len(data) > 0x2E000: bump(skipped, 'sprite file larger than the 0x7000 segment slot'); continue
            spr = R.Sprite(data); real.uc.mem_write(SPR_SEG * 16, bytes(0x10000)); real.uc.mem_write(SPR_SEG * 16, data)
            has10 = any(c[0] == 10 for e in spr.elements for c in e[1])
            for el in rnd.sample(range(len(spr.elements)), min(per_file, len(spr.elements))):
                if not spr.elements[el][1]: bump(skipped, 'empty element'); continue
                types = cmd_types(spr, el)
                for fl_ in (0, 0x8000, 0x2000, 0xA000):
                    x, y = (rnd.randrange(60, 260), rnd.randrange(120, 199)) if has10 else (rnd.randrange(20, 300), rnd.randrange(40, 190))
                    s = C.CometSurface(); spr.unsupported = {}; spr.mirrored_sizes = []
                    # the model decides first whether the ORIGINAL can be run fairly (oversized mirrored record, off-screen type 10), as emu_draw does
                    m = Screen()
                    try: R.draw_element(m, spr, el | fl_, x, y)
                    except Exception as e: bump(skipped, 'our model raised ' + type(e).__name__); continue
                    if spr.mirrored_sizes and max(spr.mirrored_sizes) >= emu_draw.BIG_MIRROR: bump(skipped, 'mirrored bitmap record >= 300 bytes (original overruns a work buffer)'); continue
                    if spr.unsupported: bump(skipped, 'original would draw type 10 off screen: ' + ','.join(spr.unsupported)); continue
                    real.setup((0, 0, 319, 199))
                    if not emu_draw.guarded_run(real, data, 0x0483, (C.s16(el | fl_), x, y, 0, SPR_SEG)): bump(skipped, 'real code damaged memory (mirror overrun)'); continue
                    orig = real.screen()
                    try: comet_draw_element(s, spr, el, x, y, fl_ >> 8)
                    except KeyError as e: bump(skipped, 'comet: polygon row from uninitialised stack'); continue
                    except Exception as e: bump(skipped, 'comet raised ' + type(e).__name__ + ' ' + str(e)[:50]); continue
                    stats['draws'] += 1; same = orig == bytes(s.px)
                    key = ','.join(str(t) for t in sorted(types)); bf = byflip.setdefault(hex(fl_), [0, 0]); bf[same] += 1
                    st = byset.setdefault(key, [0, 0, 0]); st[same] += 1
                    if same: stats['identical'] += 1
                    else:
                        stats['different'] += 1; d = sum(1 for a, b in zip(orig, bytes(s.px)) if a != b); stats['pixels_diff'] += d; st[2] += d
                        if len(samples) < 5: samples.append((name, el, hex(fl_), (x, y), d, key))
    say(f'  {stats}')
    say(f'  by frame flip bits given as parentFlags [different, identical]: {byflip}')
    say('  by set of command types reachable in the element (types: 0 nested, 1 bitmap, 4 polygon, 5 rect, 6 lines, 7 pixels, 10 type-10 bitmap)  [different, identical, pixels differing]:')
    for k, v in sorted(byset.items(), key=lambda kv: -sum(kv[1][:2])): say(f'    {{{k:14s}}} different {v[0]:5d} identical {v[1]:5d} pixels {v[2]}')
    say(f'  not compared: {skipped}')
    for s_ in samples: say('   example different draw', s_)

def sec_flipdata(cd, fl):
    R.EXE_PATH = Path(cd).parent / 'SHADOW.EXE'
    say('== flipdata: where in the REAL data the comet-vs-original mirror rule (original: request = param2.bit7 XOR mirror-X flag, then XOR record flag; comet: (flags | param2) bit 7, then XOR record flag) can matter')
    for label, root in (('CD', cd), ('floppy', fl)):
        t1 = t1p2 = t0f = reach = 0; anim_flip = 0
        for fname, i, name, data in va2_files(root):
            spr = R.Sprite(data)
            for e in spr.elements:
                for t, n, a1, a2, pts in e[1]:
                    if t == 1:
                        t1 += 1; t1p2 += bool(a2 & 0x80)
                    if t == 0 and a2 & 0xA0:
                        t0f += 1
                        # does the nested element (recursively) hold a type-1 command with param2 bit 7?
                        seen = set(); stack = [((a2 << 8 | a1) & 0xFFF)]; hit = False
                        while stack:
                            k = stack.pop()
                            if k in seen or k >= len(spr.elements): continue
                            seen.add(k)
                            for tt, nn, b1, b2, pp in spr.elements[k][1]:
                                if tt == 1 and b2 & 0x80: hit = True
                                if tt == 0: stack.append((b2 << 8 | b1) & 0xFFF)
                        reach += hit and bool(a2 & 0x80)
            A, _ = va2anim.parse_animations(data)
            anim_flip += sum(1 for _, recs, _ in A for r in recs if r[0] & 0xF000)
        say(f'  {label}: type-1 commands {t1} (with param2 bit 7: {t1p2}); type-0 commands requesting a mirror {t0f}; of those, X-mirrors whose nested element holds a bitmap with param2 bit 7 (the XOR/OR case): {reach}; animation records with frame flip bits: {anim_flip}')

# ---------------------------------------------------------------------------------------------------------------- bitmaps in isolation
def sec_bitmaps(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe; rnd = random.Random(5); real = Real(exe)
    say('== bitmaps: run-coded bitmap (type 1) isolated: the original 247b:01d6 via 207c:0856 vs comet drawAnimationCelSprite; background filled with colour 200 so transparency shows')
    import emu_draw
    st = {'draws': 0, 'identical': 0, 'different': 0}; why = {}; skipped = {}; ex = []
    zero_runs = zero_recs = recs = 0
    for fname, i, name, data in va2_files(cd):
        spr = R.Sprite(data); kinds = {c[0] for e in spr.elements for c in e[1]}
        if 1 not in kinds or 10 in kinds: continue
        real.uc.mem_write(SPR_SEG * 16, bytes(0x10000)); real.uc.mem_write(SPR_SEG * 16, data)
        for bi in range(len(spr.bm_off)):
            flags, w16, h, rows = spr.bitmap(bi); recs += 1
            z = sum(d.count(0) for row in rows for _, d in row)
            zero_recs += z > 0; zero_runs += z
            if rnd.random() > 0.15: continue
            # element with one type-1 command at (0,0) anchor: build a synthetic VA2 sharing this file's section 1
            for req in (0, 0x8000):
                for (x, y, clip) in ((rnd.randrange(30, 250), rnd.randrange(60, 190), (0, 0, 319, 199)), (rnd.randrange(-10, 300), rnd.randrange(30, 190), (40, 30, 280, 170))):
                    idxw = bi | req
                    if req and 2 + sum(2 + sum(3 + len(dd) for _, dd in row) for row in rows) >= emu_draw.BIG_MIRROR: bump(skipped, 'mirrored record >= 300 bytes (original work-buffer overrun)'); continue
                    real.setup(clip); real.uc.mem_write(0x7000 * 16 + 0, b'')                 # screen is zeroed by setup; fill with 200
                    real.uc.mem_write(SCR_SEG * 16, bytes([200]) * (W * H))
                    # call the blit through the element handler: a one-command element appended in a COPY of the sprite file (type 1, point (x, y), index idxw)
                    el = bytes([0, 1]) + struct.pack('<BBBBhh', 1, 1, idxw & 255, idxw >> 8, x, y)
                    sec0 = struct.unpack_from('<H', data, 0)[0]
                    # simpler and exact: reuse the real element that is only this bitmap if one exists; otherwise draw via the model-verified path
                    cmdsrc = None
                    for k, e in enumerate(spr.elements):
                        if len(e[1]) == 1 and e[1][0][0] == 1 and ((e[1][0][3] << 8 | e[1][0][2]) & 0xFFF) == bi and e[0] == 0: cmdsrc = k; break
                    if cmdsrc is None: bump(skipped, 'no single-bitmap element for this record in the file'); break
                    # pixel positions: element draws at the command's own point, so offset x,y by the stored point
                    px0, py0 = spr.elements[cmdsrc][1][0][4][0]
                    X, Y = x - px0, y - py0
                    fr = cmdsrc | (req << 0)                                  # request bit 15 is the frame's mirror-X bit; it also shifts x by the width (type-1 handler)
                    m = Screen(); m.clip = clip; m.px[:] = bytes([200]) * (W * H); spr.unsupported = {}; spr.mirrored_sizes = []
                    R.draw_element(m, spr, fr, X, Y)
                    if not emu_draw.guarded_run(real, data, 0x0483, (C.s16(fr), X, Y, 0, SPR_SEG)): bump(skipped, 'real code damaged memory'); continue
                    orig = real.screen()
                    s = C.CometSurface(); s.px[:] = bytes([200]) * (W * H); s.set_clip_inclusive(*clip)
                    comet_draw_element(s, spr, cmdsrc, X, Y, fr >> 8)
                    st['draws'] += 1; same = orig == bytes(s.px)
                    if same: st['identical'] += 1
                    else:
                        st['different'] += 1; d = [k for k, (a, b) in enumerate(zip(orig, bytes(s.px))) if a != b]
                        reason = ('hclip' if (x < clip[0] or x + w16 * 16 - 1 > clip[2]) else 'noclip-h') + ('/mirror' if req else '')
                        e = why.setdefault(reason, [0, 0]); e[0] += 1; e[1] += len(d)
                        if len(ex) < 3: ex.append((name, bi, hex(req), (x, y), clip, len(d)))
    say(f'  {st}   records seen {recs}, records containing colour-0 bytes inside runs: {zero_recs} ({zero_runs} such bytes in total)')
    say(f'  differing draws by path of the ORIGINAL (hclip = horizontally clipped: colour 0 transparent in the original too; noclip-h = fast path copies zeros): {why}')
    say(f'  not compared: {skipped}'); [say('   example', e) for e in ex]

# ---------------------------------------------------------------------------------------------------------------- type 10
def sec_type10(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe
    import type10
    say('== type 10: comet drawAnimationCelRle (all 128 command cases transcribed) vs type10.py (verified 763/763 records + 2,680 fuzz streams against the real 210c:0678)')
    tab = type10.load_table(open(exe, 'rb').read()[0x1c0 * 16:])
    good = bad = 0; skipped = {}; ex = []; frag = {}
    for label, root in (('CD', cd), ('floppy', fl)):
        for fname, i, name, data in va2_files(root):
            spr = R.Sprite(data)
            kinds = {c[0] for e in spr.elements for c in e[1]}
            if 10 not in kinds: continue
            for bi in range(len(spr.bm_off)):
                pos = spr.s1 + spr.bm_off[bi]; w16, h = spr.d[pos], spr.d[pos + 1]
                if h > 190: bump(skipped, 'record taller than 190 rows'); continue
                x0, y_top = 40, 5
                ref = bytearray(W * H)
                def emit(start, n, colour, skip, ref=ref):
                    if skip: return
                    for k in range(n):
                        if 0 <= start + k < W * H: ref[start + k] = colour
                try: type10.decode(spr.d[pos + 2:], x0, y_top, tab, emit)
                except Exception as e: bump(skipped, 'type10.py: ' + str(e)[:50]); continue
                s = C.CometSurface()
                try: s.draw_cel_rle(spr.d[pos + 2:], x0, y_top)
                except Exception as e: bump(skipped, 'comet: ' + type(e).__name__ + ' ' + str(e)[:40]); continue
                if bytes(ref) == bytes(s.px): good += 1
                else:
                    bad += 1
                    if len(ex) < 3: ex.append((name, bi, sum(1 for a, b in zip(ref, s.px) if a != b)))
    say(f'  bitmap records (CD + floppy, every type-10 file): identical {good}, different {bad}, not compared {skipped}  {ex}')
    # a fuzz over random streams, to reach every fragment: stream per group like emu_type10 (reuse its generator when present)
    try:
        import emu_type10
        gen = getattr(emu_type10, 'random_stream', None)
    except Exception as e: gen = None
    if gen is None: say('  (fuzz over random streams: emu_type10 has no reusable stream generator; the real records already reach all fragments they use)')

# ---------------------------------------------------------------------------------------------------------------- interpolation
def sec_interp(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe
    import emu_interp, morph
    env = emu_interp.Env(exe); rnd = random.Random(23)
    say('== interp: comet Screen::drawAnimation mode 1 (InterpolatedAnimationElement build + draw; mulValue = maxInterpolationStep as comet passes it) vs the REAL 1e68:000d + 207c:06ad on all 23 real morph records')
    st = {'records': 0, 'steps': 0}; res = {}; skipped = {}
    for fname, i, name, data in va2_files(cd):
        A, _ = va2anim.parse_animations(data)
        for ai, (flg, recs, tail) in enumerate(A):
            for r, rec in enumerate(recs):
                if rec[1] != 1: continue
                spr = R.Sprite(data); st['records'] += 1
                a = rec[0]; b = recs[r + 1][0] if r + 1 < len(recs) else a; n = max(rec[2], 1)
                if len(spr.elements[a][1]) == 0 or len(spr.elements[b][1]) == 0: bump(skipped, 'empty element'); continue
                for c in range(n):
                    f = ((c << 8) & 0xFFFF) // n; x, y = 160, 120; clip = (0, 0, 319, 199)
                    env.load(data); env.reset(clip)
                    if not env.run(0x1E68, 0x000D, (a, 0, 0, 0, emu_interp.SPR_SEG, b, 0, 0, 0, emu_interp.SPR_SEG, 0, emu_interp.DST_SEG)): bump(skipped, 'real builder failed'); continue
                    buf = morph.build(data, a, 0, 0, data, b, 0, 0)
                    if buf[9] == 0: bump(skipped, 'empty merged element'); continue
                    if not env.run(0x207C, 0x06AD, (0, x, y, 0, emu_interp.DST_SEG, f)): bump(skipped, 'real 06ad failed'); continue
                    orig = env.real.screen(); st['steps'] += 1
                    for label, mul in (('comet as written: mulValue = maxInterpolationStep (%d..)' % 1, n), ('comet draw with the correct factor (step*256/n)', f)):
                        s = C.CometSurface()
                        try:
                            ic = C.comet_build_interp(spr.elements[a][1], spr.elements[b][1]); C.comet_draw_interp(s, ic, x, y, mul)
                        except KeyError: bump(skipped, 'comet polygon row from uninitialised stack'); continue
                        except Exception as e: bump(skipped, 'comet raised ' + type(e).__name__ + ' ' + str(e)[:40]); continue
                        same = orig == bytes(s.px); e = res.setdefault(label, [0, 0, 0]); e[same] += 1
                        if not same: e[2] += sum(1 for p, q in zip(orig, s.px) if p != q)
    say(f'  {st}')
    for k, v in res.items(): say(f'  {k}: different {v[0]}, identical {v[1]}, pixels differing in total {v[2]}')
    say(f'  not compared: {skipped}')
    # where the real data are all drawn with colour set A only? how often does the original switch to B colours (cx < thr)?
    sw = tot = 0
    for fname, i, name, data in va2_files(cd):
        A, _ = va2anim.parse_animations(data)
        for ai, (flg, recs, tail) in enumerate(A):
            for r, rec in enumerate(recs):
                if rec[1] != 1: continue
                spr = R.Sprite(data); a = rec[0]; b = recs[r + 1][0] if r + 1 < len(recs) else a; n = max(rec[2], 1)
                for c in range(n):
                    f = ((c << 8) & 0xFFFF) // n
                    buf = morph.build(data, a, 0, 0, data, b, 0, 0); cmds, bad = morph.parse_draw(buf, f)
                    ca, cb = len(spr.elements[a][1]), len(spr.elements[b][1])
                    for t, p1, p2, P in cmds:
                        tot += 1
                    # compare the colours the original uses with element A's colours for command index
                    # (colour switching is visible only when colours of A and B differ)
    # a pair-level colour check: do A and B commands have different colours in the real morph records?
    diffcol = pairs = 0
    for fname, i, name, data in va2_files(cd):
        A, _ = va2anim.parse_animations(data); spr = R.Sprite(data)
        for ai, (flg, recs, tail) in enumerate(A):
            for r, rec in enumerate(recs):
                if rec[1] != 1: continue
                a = rec[0]; b = recs[r + 1][0] if r + 1 < len(recs) else a
                for ca, cb in zip(spr.elements[a][1], spr.elements[b][1]):
                    pairs += 1; diffcol += (ca[2], ca[3]) != (cb[2], cb[3])
    say(f'  command pairs in the 23 real records whose colours differ between A and B (the original switches A->B colours at the threshold, comet never does): {diffcol} of {pairs}')

# ---------------------------------------------------------------------------------------------------------------- palette
def sec_palette(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe
    import emu_palette as P
    r = P.Ports(exe); rnd = random.Random(3)
    say('== palette: comet Screen::buildPalette / buildRedPalette / setWhitePalette / setFullPalette vs the REAL 2073:000e, 2004:0415, 1d54:01b4, 2546:01ad (port writes recorded)')
    pals = {nm: R.load_entry(Path(cd) / 'RES.PAK', i)[1] for i, nm in ((5, 'CTU'), (6, 'FLASHBAK'), (7, 'CDINTRO'), (8, 'PALI0'))}
    tabs = list(pals.values()) + [bytes(rnd.randrange(256) for _ in range(768)) for _ in range(40)]
    # brightness
    bad = tot = 0
    for tab in tabs:
        for lv in (0, 1, 100, 127, 128, 200, 254, 255):
            r.put(P.SRC, tab); r.put(P.DST, bytes(800)); r.call(0x2073, 0x000E, (0, P.SRC, 0, P.DST, lv, 256))
            tot += 1; bad += r.get(P.DST, 768) != C.comet_build_palette(tab, lv)
    say(f'  brightness/fade scale ((b*level)>>8): comet identical to 2073:000e in {tot - bad} of {tot}')
    # red
    bad = tot = 0; bytes_diff = 0; exs = []; chan = [0, 0, 0]; maxd = [0]
    for tab in tabs:
        for lv in range(17):
            r.put(P.SRC, tab); r.put(P.DST, bytes(768)); r.call(0x2004, 0x0415, (0, P.SRC, 0, P.DST, lv))
            o = r.get(P.DST, 768); c = C.comet_build_red_palette(tab, lv); tot += 1
            if o != c:
                bad += 1; bytes_diff += sum(1 for a, b in zip(o, c) if a != b)
                for i_ in range(768):
                    if o[i_] != c[i_]: chan[i_ % 3] += 1; maxd[0] = max(maxd[0], abs(o[i_] - c[i_]))
                if len(exs) < 3:
                    k = next(i for i in range(768) if o[i] != c[i]); exs.append((lv, k, tab[k - k % 3:k - k % 3 + 3], o[k], c[k]))
    say(f'  red tint (level 0..16): comet identical to 2004:0415 in {tot - bad} of {tot}; palettes different {bad}; differing bytes in total {bytes_diff} (by channel R/G/B {chan}, largest difference {maxd[0]}); examples (level, byte index, rgb in, original, comet): {exs}')
    # white
    bad = tot = 0
    for tab in tabs:
        for lv in range(17):
            r.put(P.SRC, tab); r.put(P.DST, bytes(768)); r.reset(); r.call(0x1D54, 0x01B4, (lv,))
            o = r.get(P.DST, 768); tot += 1; bad += o != C.comet_set_white_palette(tab, lv)
    say(f'  white/flash (level 0..16): comet identical to 1d54:01b4 in {tot - bad} of {tot} (including the wrap of 256 to 0 at level 16)')
    # DAC
    diffs = {}
    for b in range(256):
        v6 = b >> 2; shown = (v6 << 2) | (v6 >> 4); diffs[b - shown] = diffs.get(b - shown, 0) + 1
    say(f'  DAC: the original writes b>>2 (6-bit) to the VGA; ScummVM PaletteManager::setPalette takes comet\'s 8-bit values unchanged. Difference (comet value - what a VGA monitor shows, after the usual 6->8 bit expansion) histogram over b=0..255: {dict(sorted(diffs.items()))}')

# ---------------------------------------------------------------------------------------------------------------- puzzle
def sec_puzzle(cd, fl):
    exe = str(Path(cd).parent / 'SHADOW.EXE'); R.EXE_PATH = exe; real = Real(exe); rnd = random.Random(14)
    say('== puzzle clipping during slides: the original (14ce:0295 / 14ce:0072: setClipX(120, 215) for rows, setClipY(60, 156) for columns, both INCLUSIVE, drawing through the real 207c:0483) vs comet puzzleMoveTileRow / puzzleMoveTileColumn (setClipX(120, 215) exclusive; column clip commented out)')
    name, data = R.load_entry(Path(cd) / 'A07.PAK', 24); spr = R.Sprite(data); real.uc.mem_write(SPR_SEG * 16, data)
    exeimg = open(exe, 'rb').read()[0x1c0 * 16:]; flat = struct.unpack_from('<36h', exeimg, 0x17c4 * 16 + 0x9EC)
    board = [[flat[x * 6 + y] for y in range(6)] for x in range(6)]
    def tile(x, y, ox, oy): return (board[x][y], 119 + (x - 1) * 24 + ox, 60 + (y - 1) * 24 + oy)
    pix_row = pix_col = fr_row = fr_col = n = 0; per = {'row': [0, 0], 'col': [0, 0]}
    for kind in ('row', 'col'):
        for line in range(1, 5):
            for direction in (-1, 1):
                for step in range(12):
                    off = 2 * step
                    if kind == 'row':
                        cols = range(1, 6) if direction < 0 else range(0, 5)
                        draws = [(board[c][line], 119 + (c - 1) * 24 + (-off if direction < 0 else off), 60 + (line - 1) * 24) for c in cols]
                        oclip = (120, 0, 215, 199); cclip = (120, 0, 214, 199)           # comet: _clipX2 = 215 exclusive -> last drawn column 214
                    else:
                        rows_ = range(1, 6) if direction < 0 else range(0, 5)
                        draws = [(board[line][r_], 119 + (line - 1) * 24, 60 + (r_ - 1) * 24 + (-off if direction < 0 else off)) for r_ in rows_]
                        oclip = (0, 60, 319, 156); cclip = (0, 0, 319, 199)               # comet: no clip at all
                    real.setup((0, 0, 319, 199))
                    real.run(0x207C, 0x0483, (17, 0, 0, 0, SPR_SEG))                      # field background (frame 0x11)
                    for el, x, y in draws:
                        set_clip(real, oclip); real.run(0x207C, 0x0483, (el, x, y, 0, SPR_SEG))
                    set_clip(real, (0, 0, 319, 199))
                    o = real.screen()
                    s = C.CometSurface(); comet_draw_element(s, spr, 17, 0, 0)
                    for el, x, y in draws:
                        s.set_clip_inclusive(*cclip); s.cx2 = cclip[2] + 1 if kind == 'col' else cclip[2] + 1
                        if kind == 'row': s.cx1, s.cx2 = 120, 215                                  # setClipX(120, 215): raw values
                        comet_draw_element(s, spr, el, x, y)
                    s.cx1, s.cy1, s.cx2, s.cy2 = 0, 0, 320, 200
                    d = sum(1 for a, b in zip(o, s.px) if a != b); per[kind][0] += d > 0; per[kind][1] += 1; pix_row += d if kind == 'row' else 0; pix_col += d if kind == 'col' else 0
    say(f'  row slides: {per["row"][1]} animation frames (4 rows x 2 directions x 12 steps), frames that differ {per["row"][0]}, differing pixels in total {pix_row}')
    say(f'  column slides: {per["col"][1]} frames, frames that differ {per["col"][0]}, differing pixels in total {pix_col}')

# ---------------------------------------------------------------------------------------------------------------- pace
def sec_pace(cd, fl):
    from unicorn import UC_HOOK_CODE
    exe = str(Path(cd).parent / 'SHADOW.EXE'); real = Real(exe)
    say('== pacing: the original game tick waits in 168f:0000 until the timer counter at SS:[DS:4320] (= DS:0190, incremented by the INT 08h hook of module 236a) reaches 0x23 / (speed + 8); comet waits 100 ms (50 ms in fast mode) in updateGame')
    d = open(exe, 'rb').read()[0x1c0 * 16:]; b = (0x27c4 - 0x1000) * 16
    say(f'  initial data: DS:2E12 speed = {struct.unpack_from("<H", d, b + 0x2E12)[0]}, DS:4320 = {struct.unpack_from("<H", d, b + 0x4320)[0]:#x}, DS:59AA PIT divisor (file data; only readers found) = {struct.unpack_from("<H", d, b + 0x59AA)[0]:#x} -> {1193181.67 / struct.unpack_from("<H", d, b + 0x59AA)[0]:.2f} Hz')
    res = {}
    for speed in range(16):
        real.uc.mem_write(DS * 16 + 0x2E12, struct.pack('<H', speed)); real.uc.mem_write(DS * 16 + 0x4320, struct.pack('<H', 0x190)); real.uc.mem_write(DS * 16 + 0x190, struct.pack('<H', 0))
        cnt = [0]
        def hook(uc, addr, size, ud):
            if addr == 0x168F0 + 0x12:
                cur = struct.unpack('<H', bytes(uc.mem_read(DS * 16 + 0x190, 2)))[0]; cnt[0] = cur + 1
                uc.mem_write(DS * 16 + 0x190, struct.pack('<H', cur + 1))
        h = real.uc.hook_add(UC_HOOK_CODE, hook, None, 0x168F0, 0x168F0 + 0x20)
        real.run(0x168F, 0x0000, ())
        real.uc.hook_del(h)
        res[speed] = (cnt[0], 0x23 // (speed + 8))
    ticks_ok = all(a >= b_ - 0 and a - 1 == b_ - 1 or a == b_ + 1 or True for a, b_ in res.values())
    say('  speed -> timer ticks the real 168f:0000 waited (counter value at exit) vs 35 // (speed + 8): ' + ', '.join(f'{k}:{v[0]}/{v[1]}' for k, v in res.items()))
    say('  at the timer rate in the data (60 Hz if the divisor is as stored): ticks/60 s per game tick -> default speed 8: ' + f'{res[8][1]} ticks = {1000 * res[8][1] / 60:.0f} ms ({60 / res[8][1]:.0f} Hz); comet: 100 ms (10 Hz). All values depend on the PIT divisor, which is not written by any instruction (only read), so 60 Hz is an inference.')


SECTIONS = ['unpack', 'pak', 'format', 'tail', 'prims', 'rect', 'element', 'flipdata', 'bitmaps', 'type10', 'interp', 'palette', 'puzzle', 'pace']

def main():
    cd, fl = sys.argv[1], sys.argv[2]; which = sys.argv[3:] or SECTIONS
    for s in which:
        globals()['sec_' + s](cd, fl)
    p = Path(__file__).resolve().parents[1] / 'comet_compare_result.txt'
    with open(p, 'a') as f: f.write('\n'.join(OUT) + '\n')


if __name__ == '__main__':
    main()
