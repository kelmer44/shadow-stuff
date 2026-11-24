#!/usr/bin/env python3
"""Our own renderer for .VA2 vector sprites, built only from what was read and verified (contracts/207c_drawing.md, rasterisers.md).

Drawing primitives are the Python models that matched the real code in Unicorn (tools/emu_raster.py: pixel, line, rectangle, polygon);
bitmaps use the run-coded format verified on 406 files (tools/va2bitmaps.py). Command semantics are from the shape handlers (207c:0740..08f2):
  type 0 nested element, 1 run-coded bitmap, 4 filled polygon (+outline if param1 != 0xFF), 5 rectangle (+outline), 6/8/9 polyline, 7 pixels;
  type 10 = delta-coded scanline bitmaps (tools/type10.py, verified); sprite-level flip flags (frame 0x8000/0x2000, element flags 0x80/0x20/0x10) follow 207c:0413/044b/0483/0819/0856.
Usage: re/.venv/bin/python re/tools/render_va2.py <SHADOWCD/SHADOW dir> <out dir>      (renders the puzzle sprite A07.PAK #24)
"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec, va2, type10
from emu_raster import Screen, W, H


def load_entry(pak, index):
    d = Path(pak).read_bytes()
    for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
        if i == index:
            data = d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            return name[2:12].split(b'\0')[0].decode(), data
    raise KeyError(index)


class Sprite:
    def __init__(self, data):
        self.d = data
        self.elements = va2.parse_file(data)
        self.s1 = struct.unpack_from('<I', data, 4)[0]
        n = struct.unpack_from('<I', data, self.s1)[0] // 4
        self.bm_off = [struct.unpack_from('<I', data, self.s1 + 4 * k)[0] for k in range(n)]
        self.unsupported = {}
        self.mirrored_sizes = []     # byte sizes of the records the original would reverse in place (see emu_draw.guarded_run for why that matters)

    def bitmap(self, idx):
        d = self.d; pos = self.s1 + self.bm_off[idx]
        flags = struct.unpack_from('<H', d, pos - 2)[0]
        w, h = d[pos], d[pos + 1]; pos += 2; rows = []
        for _ in range(h):
            n = d[pos]; pos += 1; row = []; col = 0
            for _ in range(n):
                skip, quads, rem = d[pos:pos + 3]; pos += 3; ln = 4 * quads + rem
                col += skip; row.append((col, d[pos:pos + ln])); col += ln; pos += ln
            pos += 1                                                  # trailing skip
            rows.append(row)
        return flags, w, h, rows


def draw_bitmap(scr, spr, idx, x, y):
    flags, w, h, rows = spr.bitmap(idx & 0xFFF)
    # 247b:0283: the request (bit 15 of the index word) is XORed with the record's flag word; if they differ the original reverses the record
    # in place (and toggles the flag), then draws it normally. So: drawn image = stored data when request == flag, its horizontal mirror otherwise.
    mirror = bool((idx ^ flags) & 0x8000)
    if mirror: spr.mirrored_sizes.append(2 + sum(2 + sum(3 + len(dd) for _, dd in row) for row in rows))
    if mirror: rows = [[(16 * w - col - len(data), data[::-1]) for col, data in row] for row in rows]
    x1, y1, x2, y2 = scr.clip
    top = y - h + 1                                                    # anchored at the bottom-left
    hclip = x < x1 or x + w * 16 - 1 > x2                              # only horizontal clipping selects the pixel-by-pixel path (247b:0355..)
    for r, row in enumerate(rows):
        sy = top + r
        if not (y1 <= sy <= y2): continue
        for col, data in row:
            for k, v in enumerate(data):
                sx = x + col + k
                if not (x1 <= sx <= x2): continue
                if v == 0 and hclip: continue                          # the horizontally clipped path treats colour 0 as transparent; the fast path copies it
                scr.px[sy * W + sx] = v


_TABLE10 = []
EXE_PATH = None          # set by the caller: the path of SHADOW.EXE (the type-10 dispatch table is read from it)


def draw_type10(scr, spr, idx, x, y):
    # 207c:08b4 -> 210c:0678. Index bits 14-15 vanish (16-bit shift); the record is [w][h] + data; anchored at the bottom-left; NO clipping.
    if not _TABLE10:
        _TABLE10.append(type10.load_table(open(EXE_PATH, 'rb').read()[0x1c0 * 16:]))
    pos = spr.s1 + spr.bm_off[idx & 0x3FFF]
    h = spr.d[pos + 1]; ytop = y - (h - 1)
    if not (0 <= ytop <= 199):
        spr.unsupported['type 10 with the first row off screen'] = spr.unsupported.get('type 10 with the first row off screen', 0) + 1; return
    outside = []
    def emit(start, n, colour, skip):
        if skip: return
        for k in range(n):
            o = start + k
            if 0 <= o < W * H: scr.px[o] = colour
            else: outside.append(o)
    type10.decode(spr.d[pos + 2:], x, ytop, _TABLE10[0], emit)
    if outside: spr.unsupported['type 10 writing outside the 320x200 screen'] = spr.unsupported.get('type 10 writing outside the 320x200 screen', 0) + 1


def _s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


_SIN = []


def _sin_table():
    if not _SIN:
        exe = open(EXE_PATH, 'rb').read()[0x1c0 * 16:]
        _SIN.extend(struct.unpack_from('<256h', exe, 0x17c4 * 16 + 0x4B34))      # DS:4B34, 16384 = 1.0
    return _SIN


def draw_element(scr, spr, frame, x, y, depth=0, mode=None, param=0, c12=0):
    """207c:0483. dh = (frame high byte & 0xA0) | the element's flags byte (the code keeps it in DH and in CS:[0012] after patching the point loop):
    0x10 = coordinates are signed bytes, 0x80 = X negated, 0x20 = Y negated (before the position is added: x' = -px + X, 16-bit wrap)."""
    idx = frame & 0xFFF
    flags, cmds, _, _ = spr.elements[idx]
    dh = ((frame >> 8) & 0xA0) | flags
    if not cmds: return
    # mode None = 207c:0483 (the patch state CS:[12] equals dh while the commands run); 'scaled' = 207c:050b (patch state CS:[13] = dh for the
    # points, but the handlers still read CS:[12], which this routine never updates: `c12`, the value left by earlier plain draws);
    # 'rotated' = 207c:059f (its patcher call edits the scaled routine's code, so flips never reach its own loops; handlers read CS:[12] too)
    hf = dh if mode is None else c12
    sin = _sin_table() if mode == 'rotated' else None
    for t, n, p1, p2, pts in cmds:
        if mode is None:
            P = [(_s16((-px if dh & 0x80 else px) + x), _s16((-py if dh & 0x20 else py) + y)) for px, py in pts]
        elif mode == 'scaled':        # imul by the signed 8.8 factor, keep bits 8..23 of the 32-bit product (mov al,ah / mov ah,dl)
            sc = lambda v: _s16(((v * param) >> 8))
            P = [(_s16(sc(_s16(-px if dh & 0x80 else px)) + x), _s16(sc(_s16(-py if dh & 0x20 else py)) + y)) for px, py in pts]
        else:                         # rotated: bits 14..29 of px*cos -/+ py*sin, cos = table[a+64], sin = table[a]
            a = param & 0xFF; sn = sin[a]; cs = sin[(a + 0x40) & 0xFF]
            P = [(_s16(_s16((px * cs - py * sn) >> 14) + x), _s16(_s16((py * cs + px * sn) >> 14) + y)) for px, py in pts]
        exec_cmd(scr, spr, t, p1, p2, P, hf, depth)


def exec_cmd(scr, spr, t, p1, p2, P, hf, depth=0):
    if t == 0:
        # 207c:0819: nested index = param2 | dh in the high byte (then masked by 0A0/0F in the callee), param1 low; restored afterwards
        draw_element(scr, spr, (((p2 | hf) & 0xFF) << 8) | p1, P[0][0], P[0][1], depth + 1)
    elif t == 1:
        # 207c:0856: the index word is XORed with dh<<8 (bit 15 = mirror request toggled by flag 0x80); mirror X: x -= width*16 (2516:000e),
        # mirror Y: y += height (2516:0056). The bitmap pixels themselves are never flipped vertically.
        ix = (p1 | (((p2 ^ hf) & 0xFF) << 8))
        bx, by = P[0]
        if hf & 0x80: bx = _s16(bx - spr.bitmap(ix & 0xFFF)[1] * 16)
        if hf & 0x20: by = _s16(by + spr.bitmap(ix & 0xFFF)[2])
        draw_bitmap(scr, spr, ix, bx, by)
    elif t == 4:
        scr.poly(P, 0, 0, p2)
        if p1 != 0xFF:
            Q = P + [P[0]]
            for a, b in zip(Q, Q[1:]): scr.line(a[0], a[1], b[0], b[1], p1)
    elif t == 5:
        (xa, ya), (xb, yb) = P[0], P[1]
        xa, xb = sorted((xa, xb)); ya, yb = sorted((ya, yb))
        scr.fill_rect(xa, ya, xb, yb, p2)
        if p1 != 0xFF: scr.outline(xa, ya, xb, yb, p1)
    elif t in (6, 8, 9):
        for a, b in zip(P, P[1:]): scr.line(a[0], a[1], b[0], b[1], p2)
    elif t == 7:
        for px, py in P: scr.plot(px, py, p2)
    elif t == 10:
        draw_type10(scr, spr, (p2 << 8) | p1, P[0][0], P[0][1])
    elif t in (2, 3): pass
    else: spr.unsupported[f'type {t}'] = spr.unsupported.get(f'type {t}', 0) + 1


def draw_interpolated(scr, spr, frame_a, frame_b, factor, x, y, c12=0, xa=0, ya=0, xb=0, yb=0):
    """1e68:000d builds the merged element, 207c:06ad draws it (factor 8.8, signed 16-bit). Returns False if it hit an unsupported command."""
    import morph
    buf = morph.build(spr.d, frame_a, xa, ya, spr.d, frame_b, xb, yb)
    cmds, bad = morph.parse_draw(buf, factor)
    if bad: spr.unsupported['type 2/3 in an interpolated element'] = 1; return False
    # types 0/1/10 look up the element table / section 1 relative to the pointer 06ad was given = the MERGED BUFFER, not the sprite (found by running):
    # the original reads garbage there, no real morph pair contains them (all 23 are polygons/pixels), so they are not modelled
    if any(c[0] in (0, 1, 10) for c in cmds): spr.unsupported['type 0/1/10 in an interpolated element (handler reads the merged buffer as a sprite)'] = 1; return False
    for t, p1, p2, P in cmds:
        exec_cmd(scr, spr, t, p1, p2, [(_s16(px + x), _s16(py + y)) for px, py in P], c12)
    return True


def save_png(px, palette, path, scale=3, region=None):
    from PIL import Image
    rgb = bytearray()
    for v in px: rgb += bytes(palette[3 * v:3 * v + 3])
    im = Image.frombytes('RGB', (W, H), bytes(rgb))
    if region: im = im.crop(region)
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(path)


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    global EXE_PATH; EXE_PATH = root.parent / 'SHADOW.EXE'
    name, data = load_entry(root / 'A07.PAK', 24)
    spr = Sprite(data)
    _, pal = None, None
    r = (root / 'RES.PAK').read_bytes()
    for i, off, disc, usize, typ, flags, nm, ds in pakdec.entries(r):
        if i == 5: pal = r[ds:ds + disc]                                  # CTU.PAL, 768 bytes, 8-bit RGB
    # the initial board stored in the executable at DS:09EC (6x6 words, element (x, y) at x*12 + y*2); solved rule from 14ce:044a
    exe = open(root.parent / 'SHADOW.EXE', 'rb').read()[0x1c0 * 16:]
    base = (0x17c4) * 16 + 0x9EC
    flat = struct.unpack_from('<36h', exe, base)
    initial = [[flat[x * 6 + y] for y in range(6)] for x in range(6)]
    solved = [[(y - 1) * 4 + (x - 1) if 1 <= x <= 4 and 1 <= y <= 4 else 0 for y in range(6)] for x in range(6)]

    def frame(board, finger):
        s = Screen()
        draw_element(s, spr, 17, 0, 0)                                   # 14ce:04b5: frame 0x11 at (0, 0)
        for a in range(1, 5):                                            # then each tile: draw_element(board[a][b], (a-1)*24+119, (b-1)*24+60)
            for b in range(1, 5):
                draw_element(s, spr, board[a][b], (a - 1) * 24 + 119, (b - 1) * 24 + 60)
        if finger: draw_element(s, spr, 18, *finger)                     # 14ce:0055: frame 0x12 at the pointer
        return s
    crop = (95, 38, 240, 178)
    save_png(frame(initial, (205, 51)).px, pal, out / 'puzzle_initial.png', 4, crop)
    save_png(frame(solved, None).px, pal, out / 'puzzle_solved.png', 4, crop)
    # contact sheet: each element alone, 5 per row, on a mid-grey so transparent areas are visible
    sheet = Screen(); sheet.px[:] = bytes([1]) * (W * H)
    for k in range(len(spr.elements)):
        draw_element(sheet, spr, k, 8 + (k % 10) * 31, 28 + (k // 10) * 40) if k < 16 else None
    save_png(sheet.px, pal, out / 'puzzle_tiles.png', 3, (0, 0, 320, 90))
    print(f'{name}: {len(spr.elements)} elements, {len(spr.bm_off)} bitmaps; unsupported features hit: {spr.unsupported or "none"}')
    print('wrote', ', '.join(sorted(p.name for p in out.glob('puzzle_*.png'))))


if __name__ == '__main__':
    main()
