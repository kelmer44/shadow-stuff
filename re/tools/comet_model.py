#!/usr/bin/env python3
"""Python transcriptions of what sev-'s `comet` engine does (reference/comet-sev, branch `comet`, fetched 24 Nov 2026), written so that
re/tools/comet_compare.py can run them side by side with the ORIGINAL routines (Unicorn harness) and with our verified models.

THIS FILE IS A TEST FIXTURE, NOT EVIDENCE about the original. Every function says which comet function it transcribes. Where comet calls a
ScummVM library routine (Graphics::Surface::drawLine / hLine / fillRect / frameRect) the transcription is of the library version fetched from
github.com/scummvm/scummvm master on the same day (the version the port will link against), not of the 2017 library comet was written against.
Nothing is swallowed: functions raise on anything the C code would treat as an error, the callers count those.
"""
W, H = 320, 200


def cdiv(a, b):                                    # C integer division: truncates toward zero
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


class CometSurface:
    """graphics.cpp CometSurface (a 320x200 CLIT8 Graphics::Surface) with the clip rectangle comet keeps: x2/y2 are EXCLUSIVE limits."""
    def __init__(self):
        self.px = bytearray(W * H)
        self.cx1, self.cy1, self.cx2, self.cy2 = 0, 0, W, H

    def set_clip_inclusive(self, x1, y1, x2, y2):  # what Actor::draw does: setClipRect(_clipX1, _clipY1, _clipX2 + 1, _clipY2 + 1)
        self.cx1, self.cy1, self.cx2, self.cy2 = x1, y1, x2 + 1, y2 + 1

    # ---- ScummVM Graphics::Surface (no clip window, only the 320x200 surface bounds) ----
    def _plot(self, x, y, c):
        if 0 <= x < W and 0 <= y < H: self.px[y * W + x] = c & 255

    def put_pixel(self, x, y, c):                  # CometSurface::putPixel
        if 0 <= x < 320 and 0 <= y < 200: self.px[y * W + x] = c & 255

    def sv_hline(self, x, y, x2, c):               # Graphics::Surface::hLine
        if y < 0 or y >= H: return
        if x2 < x: x, x2 = x2, x
        if x < 0: x = 0
        if x2 >= W: x2 = W - 1
        if x2 < x: return
        for xx in range(x, x2 + 1): self.px[y * W + xx] = c & 255

    def sv_vline(self, x, y, y2, c):               # Graphics::Surface::vLine
        if x < 0 or x >= W: return
        if y2 < y: y, y2 = y2, y
        if y < 0: y = 0
        if y2 >= H: y2 = H - 1
        for yy in range(y, y2 + 1): self.px[yy * W + x] = c & 255

    def hline(self, x, y, x2, c):                  # CometSurface::hLine -> Surface::hLine
        self.sv_hline(x, y, x2, c)

    def draw_line(self, x0, y0, x1, y1, c):        # CometSurface::drawLine -> Surface::drawLine -> Primitives::drawLine (modern ScummVM)
        steep = abs(y1 - y0) > abs(x1 - x0)
        if steep: x0, y0 = y0, x0; x1, y1 = y1, x1
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        x, y, err = x0, y0, 0
        xs = 1 if x0 < x1 else -1; ys = 1 if y0 < y1 else -1
        self._plot(y, x, c) if steep else self._plot(x, y, c)
        while x != x1:
            x += xs; err += dy
            if 2 * err > dx: y += ys; err -= dx
            self._plot(y, x, c) if steep else self._plot(x, y, c)

    def fill_rect(self, x1, y1, x2, y2, c):        # CometSurface::fillRect: swap if x1 >= x2, then Surface::fillRect(Rect(x1, y1, x2+1, y2+1))
        if x1 >= x2: x1, x2 = x2, x1
        if y1 >= y2: y1, y2 = y2, y1
        l, t, r, b = x1, y1, x2 + 1, y2 + 1        # Rect::clip(w, h)
        l = max(l, 0); t = max(t, 0); r = min(r, W); b = min(b, H)
        if r <= l or b <= t: return                # !isValidRect()
        for yy in range(t, b):
            for xx in range(l, r): self.px[yy * W + xx] = c & 255

    def frame_rect(self, x1, y1, x2, y2, c):       # CometSurface::frameRect -> Surface::frameRect(Rect(x1, y1, x2+1, y2+1))
        l, t, r, b = x1, y1, x2 + 1, y2 + 1
        self.sv_hline(l, t, r - 1, c); self.sv_hline(l, b - 1, r - 1, c)
        self.sv_vline(l, t, b - 1, c); self.sv_vline(r - 1, t, b - 1, c)

    # ---- command-level helpers (CometSurface::drawRectangle / drawPixels / drawPolygon / drawFilledPolygon) ----
    def draw_rectangle(self, pts, fill, outline):
        self.fill_rect(pts[0][0], pts[0][1], pts[1][0], pts[1][1], fill)
        if outline != 0xFF: self.frame_rect(pts[0][0], pts[0][1], pts[1][0], pts[1][1], outline)

    def draw_pixels(self, pts, c):
        for x, y in pts: self.put_pixel(x, y, c)

    def draw_polygon(self, pts, c):                # polyline over the points as given
        for i in range(len(pts) - 1): self.draw_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], c)

    def draw_filled_polygon(self, pts, fill, outline):
        pts = list(pts)
        self.fill_poly_body(pts, fill)
        if outline != 0xFF:
            pts.append(pts[0]); self.draw_polygon(pts, outline)

    # ---- polygon fill: CometSurface::drawFilledPolygonBody + the four clipPolygon* functions ----
    def _clip(self, pts, axis, clip, keep_ge, swap_by_x):
        out = []; cur = pts[0]
        for i in range(1, len(pts)):
            new = pts[i]; cv, nv = cur[axis], new[axis]
            if (cv < clip) if keep_ge else (cv > clip):
                do = (nv >= clip) if keep_ge else (nv <= clip)
            else:
                out.append(cur); do = (nv < clip) if keep_ge else (nv > clip)
            if do:
                a, b = cur, new
                if axis == 0:
                    if b[0] <= a[0]: a, b = b, a
                    out.append((clip, cdiv(-(a[0] - clip) * (b[1] - a[1]), (b[0] - a[0])) + a[1]))
                else:
                    out.append((cdiv(-(cur[1] - clip) * (new[0] - cur[0]), (new[1] - cur[1])) + cur[0], clip))
            cur = new
        if out: out.append(out[0])
        return out

    def fill_poly_body(self, poly, color):
        work = list(poly)
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
        work.append(work[0])
        if miny == maxy: return
        clipped = False
        if minx < self.cx1 and len(work) > 2: work = self._clip(work, 0, self.cx1, True, True); clipped = True
        if maxx >= self.cx2 and len(work) > 2: work = self._clip(work, 0, self.cx2 - 1, False, True); clipped = True
        if miny < self.cy1 and len(work) > 2: work = self._clip(work, 1, self.cy1, True, False); clipped = True
        if maxy >= self.cy2 and len(work) > 2: work = self._clip(work, 1, self.cy2 - 1, False, False); clipped = True
        if len(work) <= 2: return
        if clipped:
            xs = [p[0] for p in work]; ys = [p[1] for p in work]
            minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
        x1buf, x2buf = {}, {}
        x1dst, x2dst = x1buf, x2buf
        curx, cury = work[0]
        for i in range(1, len(work)):
            newx, newy = work[i]; sdx, sax = newx, newy
            if newy != cury:
                if cury == miny or cury == maxy: x1dst, x2dst = x2dst, x1dst
                if curx >= newx: curx, newx = newx, curx; cury, newy = newy, cury
                di = cury; d = 1
                if cury >= newy: d = -1; cury, newy = newy, cury
                cury, newy = newy, cury
                cury -= newy
                x2dst[di] = curx; di += d
                newx -= curx; err = cdiv(cury, 2)
                for _ in range(cury):
                    err += newx
                    while err >= cury: err -= cury; curx += 1
                    x2dst[di] = curx; di += d
            curx, cury = sdx, sax
        for y in range(miny, maxy + 1):
            if y not in x1dst or y not in x2dst: raise KeyError('row covered by one edge table only (uninitialised stack data in comet)')
            a, b = x1dst[y], x2dst[y]
            if a > b: a, b = b, a
            self.sv_hline(a, y, b, color)

    # ---- run-coded bitmap: CometSurface::drawAnimationCelSprite. `rows` = list of rows, each a list of (skip, bytes) runs as stored; w16 = width in pixels ----
    def draw_cel_sprite(self, rows, width, height, cel_flags, x, y, flags):
        line_width = width
        flags ^= (cel_flags >> 8) & 0xFF
        y -= height; y += 1
        if x + width >= self.cx2: width = self.cx2 - x
        if y + height >= self.cy2: height = self.cy2 - y
        first = 0
        if y < self.cy1:
            if y + height - 1 < self.cy1: return
            height -= self.cy1 - y
            first = self.cy1 - y; y = self.cy1
        skipx = 0
        if x < self.cx1:
            if x + width - 1 < self.cx1: return
            skipx = self.cx1 - x; x = self.cx1
        if x >= self.cx2 or y >= self.cy2: return
        for r in range(first, first + max(height, 0)):
            lb = bytearray(line_width); pos = 0
            for col, data in rows[r]:                          # rows come from Sprite.bitmap() as (absolute column, bytes); comet's skip byte is the gap to the previous run
                skip = col - pos; pos += skip; lb[pos:pos + len(data)] = data; pos += len(data)
            for xc in range(skipx, width):
                v = lb[line_width - xc - 1] if flags & 0x80 else lb[xc]
                if v != 0: self.px[(y + r - first) * W + x + xc - skipx] = v

    # ---- delta-coded bitmap (type 10): CometSurface::drawAnimationCelRle, transcribed switch by switch. data = bytes after the 2-byte w/h header ----
    def draw_cel_rle(self, data, x, y, size_guard=True):
        offsets = [(y + yc) * W + x for yc in range(200)]     # offsets[yc] = getBasePtr(x, y + yc)
        px = self.px; line = 0; pos = 0
        def memset(o, v, n):
            for k in range(n):
                a = o + k
                if 0 <= a < W * H: px[a] = v
        def rd():
            nonlocal pos
            b = data[pos]; pos += 1; return b
        while True:
            flags = rd(); count = rd()
            if flags & 0x80: line = rd()
            pixel = rd(); dh = 1
            while True:
                cmd = rd(); dl = cmd
                cmd = ((cmd & 0xC0) | (flags & 0x3E)) >> 1
                def U8(v): return v & 0xFF
                def do_rows(n, sign, memset_on, absolute=False):
                    nonlocal dh, dl, line
                    cl = dh
                    for _ in range(n):
                        cl = U8(dh + sign * (dl & 1)) if absolute else U8(cl + sign * (dl & 1)); dl >>= 1
                        if memset_on: memset(offsets[line], pixel, cl)
                        offsets[line] += cl; line += 1
                    dh = cl
                if cmd in (0, 1, 8, 9, 22, 23):
                    ms = (cmd % 2 == 0)
                    for _ in range(6):
                        cl = U8(dh + (dl & 1)); dl >>= 1
                        if ms: memset(offsets[line], pixel, cl)
                        offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (11, 13, 15, 35, 57):
                    cl = dh
                    for _ in range(6):
                        cl = U8(cl - (dl & 1)); dl >>= 1
                        offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (32, 40, 54):
                    for _ in range(6):
                        cl = U8(dh - (dl & 1)); dl >>= 1
                        memset(offsets[line], pixel, cl); offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (2, 4, 6, 24, 26, 42):
                    cl = dh
                    for _ in range(6):
                        cl = U8(cl + (dl & 1)); dl >>= 1
                        memset(offsets[line], pixel, cl); offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (48, 50, 52, 16, 18, 20, 17, 19, 21, 49, 51, 53):
                    sign = 1 if cmd in (16, 18, 20, 17, 19, 21) else -1
                    draw = cmd in (48, 50, 52, 16, 18, 20)
                    bh = U8(dh + sign * (dl & 1)); dl >>= 1
                    bl = U8(dh + sign * (dl & 1)); dl >>= 1
                    dh = U8(dh + sign * (dl & 1)); dl >>= 1
                    dl &= 7; dl += 1
                    while dl:
                        dl -= 1
                        for v in (bh, bl, dh):
                            if draw: memset(offsets[line], pixel, v)
                            offsets[line] += v; line += 1
                elif cmd in (3, 5, 7, 25, 27, 43):
                    cl = dh
                    for _ in range(6):
                        cl = U8(cl + (dl & 1)); dl >>= 1
                        offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (10, 12, 14, 34, 56):
                    cl = dh
                    for _ in range(6):
                        cl = U8(cl - (dl & 1)); dl >>= 1
                        memset(offsets[line], pixel, cl); offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (28, 60, 92, 124):
                    while True:
                        memset(offsets[line], pixel, count & 7); offsets[line] += count & 7; line += 1
                        count >>= 3
                        if not (count & 7): break
                    pos -= 1; count = 1
                elif cmd in (30, 36, 38, 64, 66, 78, 80):
                    for _ in range(3):
                        cl = U8(dh + (dl & 3)); dl >>= 2
                        memset(offsets[line], pixel, cl); offsets[line] += cl; line += 1; dh = cl
                elif cmd in (96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 126):
                    dh = dl & 0x3F; memset(offsets[line], pixel, dh); offsets[line] += dh; line += 1
                elif cmd in (44, 46, 70, 72, 74, 82):
                    for _ in range(3):
                        cl = U8(dh - (dl & 3)); dl >>= 2
                        memset(offsets[line], pixel, cl); offsets[line] += cl; line += 1; dh = cl
                elif cmd in (33, 41, 55):
                    for _ in range(6):
                        cl = U8(dh - (dl & 1)); dl >>= 1
                        offsets[line] += cl; line += 1
                    dh = cl
                elif cmd in (58, 59, 86, 87, 88, 89):
                    ms = (cmd % 2 == 0)
                    for _ in range(3):
                        cl = U8(dh + (dl & 3) - 1); dl >>= 2
                        if ms: memset(offsets[line], pixel, cl)
                        offsets[line] += cl; line += 1; dh = cl
                elif cmd in (76, 77, 84, 85, 94, 95):
                    ms = (cmd % 2 == 0)
                    for _ in range(2):
                        cl = U8(dh + (dl & 7)); dl >>= 3
                        if ms: memset(offsets[line], pixel, cl)
                        offsets[line] += cl; line += 1; dh = cl
                elif cmd in (31, 37, 39, 65, 67, 79, 81):
                    for _ in range(3):
                        cl = U8(dh + (dl & 3)); dl >>= 2
                        offsets[line] += cl; line += 1; dh = cl
                elif cmd in (62, 63, 68, 69, 90, 91):
                    ms = (cmd % 2 == 0)
                    for _ in range(2):
                        cl = U8(dh - (dl & 7)); dl >>= 3
                        if ms: memset(offsets[line], pixel, cl)
                        offsets[line] += cl; line += 1; dh = cl
                elif cmd in (45, 47, 71, 73, 75, 83):
                    for _ in range(3):
                        cl = U8(dh - (dl & 3)); dl >>= 2
                        offsets[line] += cl; line += 1; dh = cl
                elif cmd in (97, 99, 101, 103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 123, 127):
                    dh = dl & 0x3F; offsets[line] += dh; line += 1
                elif cmd in (29, 61, 93, 125):
                    while True:
                        offsets[line] += count & 7; line += 1
                        count >>= 3
                        if not (count & 7): break
                    pos -= 1; count = 1
                else:
                    raise ValueError(f'comet: Unknown RLE command {cmd}')
                count -= 1
                if count <= 0: break
            if data[pos] == 0: break


# ---- interpolation: InterpolatedAnimationElement::build / draw (graphics.cpp) ----
class ICmd:
    def __init__(self, cmd, a1, a2, b1, b2): self.cmd, self.a1, self.a2, self.b1, self.b2 = cmd, a1, a2, b1, b2; self.pts = []


def comet_build_interp(e1, e2):
    """e1, e2 = lists of commands (type, npts, p1, p2, points) of two elements. Returns list of ICmd. Transcribes InterpolatedAnimationElement::build."""
    out = []
    mn = min(len(e1), len(e2)); mx = max(len(e1), len(e2))
    for ci in range(mx):
        c1 = e1[ci] if ci < len(e1) else None; c2 = e2[ci] if ci < len(e2) else None
        if not c1 or not c2: continue                      # comet: `if (!cmd1 || !cmd2) continue;`
        p1, p2 = c1[4], c2[4]
        mnp, mxp = min(len(p1), len(p2)), max(len(p1), len(p2))
        if ci < mn:
            if c1[0] == c2[0]:
                ic = ICmd(c1[0], c1[2], c1[3], c2[2], c2[3])
                for k in range(mxp):
                    if k < mnp: ic.pts += [p1[k], p2[k]]
                    elif mnp == len(p1): ic.pts += [p1[-1], p2[k]]
                    else: ic.pts += [p1[k], p2[-1]]
                out.append(ic)
            else:
                ic = ICmd(c1[0], c1[2], c1[3], c2[2], c2[3])
                for k in range(len(p1)): ic.pts += [p1[k], p2[0]]
                out.append(ic)
                ic = ICmd(c2[0], c2[2], c2[3], c2[2], c2[3])
                for k in range(len(p2)): ic.pts += [p1[0], p2[k]]
                out.append(ic)
        # (the two `else if (minCmdCount == ...)` branches of the C code are unreachable after the `continue` above)
    return out


def comet_draw_interp(scr, cmds, x, y, mul):
    """InterpolatedAnimationCommand::draw: ALWAYS the colours of element A (aarg1/aarg2), points x + p1 + (p2 - p1) * mul / 256 with C division."""
    for ic in cmds:
        pts = []
        for i in range(0, len(ic.pts), 2):
            a, b = ic.pts[i], ic.pts[i + 1]
            pts.append((x + a[0] + cdiv((b[0] - a[0]) * mul, 256), y + a[1] + cdiv((b[1] - a[1]) * mul, 256)))
        c1, c2 = ic.a1, ic.a2
        if ic.cmd == 4: scr.draw_filled_polygon(pts, c2, c1)
        elif ic.cmd == 5: scr.draw_rectangle(pts, c2, c1)
        elif ic.cmd == 6: scr.draw_polygon(pts, c2)
        elif ic.cmd == 7: scr.draw_pixels(pts, c2)
        else: raise ValueError(f'comet: interpolated command {ic.cmd} not supported')


# ---- Screen::buildRedPalette / setWhitePalette / buildPalette (screen.cpp); values are plain C int arithmetic stored into bytes ----
def comet_build_palette(src, value): return bytes(((b * value) >> 8) & 0xFF for b in src)


def comet_build_red_palette(src, value):
    out = bytearray()
    for i in range(256):
        r, g, b = src[3 * i:3 * i + 3]
        out.append((cdiv((cdiv(r + g + b + 100, 4) - r) * value, 16) + r) & 0xFF)    # ((r+g+b+100)/4 - r) * value / 16 + r
        out.append(cdiv(g * (16 - value), 16) & 0xFF)
        out.append(cdiv(b * (16 - value), 16) & 0xFF)
    return bytes(out)


def comet_set_white_palette(src, value): return bytes((b + cdiv(256 - b, 16) * value) & 0xFF for b in src)
