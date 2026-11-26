#!/usr/bin/env python3
"""Step 36 (b): Python model, written from the assembly, of the debug / code-word text routine of module 256f and the decimal converters of module 23ce:
  256f:0091 text(x, y, buf_off, buf_seg, fmt_off, fmt_seg, ...)   a printf-like routine: draws the format string with the 8x8 ROM font (INT 43h vector) into the 320-byte-per-row picture at buf
  256f:000f (clip a character row: DS:0192/0194 = top/bottom clip row), 256f:00f4 (draw one 8x8 character), the letter handlers reached through the table at DS:5A44
  23ce:0056 long_to_text(lo, hi) -> DS:59D6 (or the constant '*Overflow*' at DS:59E4),  23ce:0008 int_to_text(v) (the 16-bit sibling, reached from the handlers %B %U %W).
The game's one call (112a:38f4 after the code word) uses the constant format "Test OK": only plain characters.  The handlers below, including %H (hex dump through a buffer inside the code segment), are modelled and run too, but nothing in the game reaches them.
State: `St` holds the DS copy (0xF000 bytes), the 64 KB around the destination segment, the font memory, and the self-modified bytes of the code segment 256f (CS[0] = argument pointer,
CS[0xB] / CS[0xD] = font row skip / row count, CS[0x103] = background colour, CS[0x121] = foreground colour, CS[0x132] = the 2 bytes that make the draw opaque or transparent).
MUT=n: deliberate faults (the test must fail)."""
import os, struct

MUT = int(os.environ.get('MUT', '0'))
u16 = lambda v: v & 0xFFFF
s16 = lambda v: ((v & 0xFFFF) ^ 0x8000) - 0x8000
TABLE = {3: None, 5: None, 8: None, 9: None, 11: None, 13: None, 14: None, 15: None, 16: None, 18: None, 20: None}     # letters whose table entry is a bare `ret` (E G J K M O P Q R T V)
OPAQUE, TRANSP = 0x9090, 0x3C47


def sub_flags(a, b):
    """flags after 16-bit SUB/CMP a, b -> (result, ZF, SF, OF)"""
    r = u16(a - b); zf = r == 0; sf = bool(r & 0x8000); of = bool(((a ^ b) & (a ^ r)) & 0x8000)
    return r, zf, sf, of


class St:
    def __init__(self, ds, buf, bufseg, font, fontbase, fontseg, fontoff, fmt_mem, extras, cs):
        self.fontbase = fontbase; self.ds = ds; self.buf = buf; self.bufseg = bufseg; self.font = font; self.fontseg = fontseg; self.fontoff = fontoff
        self.extras = list(extras); self.cs = dict(cs)             # cs: {0, 0xB, 0xD, 0x103, 0x121, 0x132}
        self.fmt_mem = fmt_mem                                     # callable (seg, off) -> byte
        self.base = self.cs[0]; self.hexbuf = bytearray(9)           # CS:0002..000A
    def dsw(self, o): return struct.unpack_from('<H', self.ds, u16(o))[0]
    def stack_word(self):
        v = self.extras.pop(0); self.cs[0] = u16(self.cs[0] + 2); return v


def text_clip(st, y):
    """256f:000f. in: DX = row.  out: None (nothing to draw: carry set) or (row, rows, font bytes to skip)"""
    rows = 8 if MUT != 6 else 7; cs_b = 0
    ax, zf, sf, of = sub_flags(u16(st.dsw(0x194) + 1), y)
    if (zf if MUT != 15 else False) or sf != of: return None                                 # JLE: nothing to draw
    r, zf, sf, of = sub_flags(ax, rows)
    if not (sf == of): rows = ax                                   # JGE not taken: fewer rows left than 8
    ax, zf, sf, of = sub_flags(y, st.dsw(0x192))
    if sf != of:                                                   # row above the clip window
        ax = u16(-ax); r, zf, sf, of = sub_flags(rows, ax); rows = r
        if zf or sf != of: return None
        cs_b = u16(ax << 1) if MUT != 1 else ax; y = st.dsw(0x192) if MUT != 17 else y
    return y, rows, cs_b


def draw_char(st, ch, di, y, rows, cs_b):
    """256f:00f4: AL = ch, DI = column offset, DX = row.  Returns DI + 8"""
    saved = di
    di = u16(di + (st.dsw(u16(y << 1)) if MUT != 16 else 0))
    si = u16(u16(st.fontoff + ((ch & 0xFF) << 3)) + cs_b)
    fg = st.cs[0x121]; bg = st.cs[0x103]; opaque = st.cs[0x132] == OPAQUE
    for _ in range(rows):
        ah = st.font[(st.fontseg * 16 + si) - st.fontbase]; si = u16(si + 1)
        for bit in range(8):
            ah_bit = bool(ah & 0x80); pix = (fg if ah_bit else bg) if MUT != 5 else (bg if ah_bit else fg); ah = (ah << 1) & 0xFF
            if (opaque and MUT != 4) or ah_bit and not (MUT == 4 and not opaque): st.buf[di] = pix
            di = u16(di + 1)
        di = u16(di + 0x138)
    return u16(saved + (8 if MUT != 7 else 9))


def dec_digits(st, v, signed32=False, hi=0):
    """23ce:0008 (16-bit) / 23ce:0056 (32-bit): text into DS:59D6, returns the pointer (offset in DS)"""
    ds = st.ds; di = 0x59D6
    def put(c):
        nonlocal di
        ds[di] = c & 0xFF; di += 1
    if not signed32:
        ax = u16(v)
        if ax & 0x8000: put(0x2D); ax = u16(-ax)
        dx = ax; bp = 0
        for cx in (10000, 1000, 100, 10):
            q, dx = dx // cx, dx % cx
            if q != 0 or bp or MUT == 10: bp = 1; put(q + 0x30)
        put(dx + 0x30); put(0)
        return 0x59D6
    lo = u16(v); hi = u16(hi)
    if hi & 0x8000:
        if MUT != 11: put(0x2D)
        n = (-(hi << 16 | lo)) & 0xFFFFFFFF; lo, hi = n & 0xFFFF, n >> 16
    if hi > (9 if MUT != 12 else 8): return 0x59E4
    n = hi << 16 | lo
    bl = n % 10; dx = n // 10; bp = 0
    for cx in (10000, 1000, 100, 10):
        q, dx = dx // cx, dx % cx
        if q != 0 or bp: bp = 1; put(q + 0x30)
    if dx != 0 or bp: put(dx + 0x30)
    put(bl + 0x30); put(0)
    return 0x59D6


def hexval(al):
    if al < 0x30: return 0
    if al <= 0x39: return al - 0x30
    if al < 0x41 or al > 0x46: return 0
    return al - (0x37 if MUT != 9 else 0x36)


def text(st, x, y, bufoff, fmtoff, fmtseg):
    """256f:0091 (the buffer segment is st.bufseg)"""
    di = u16(bufoff + x)
    st.cs[0xB] = 0
    c = text_clip(st, u16(y))
    if c is None: return
    y, rows, cs_b = c
    st.cs[0xB] = cs_b; st.cs[0xD] = rows; st.cs[0] = st.base                 # the argument pointer is only set once the clip test has passed
    si = fmtoff
    def rd(o): return st.fmt_mem(fmtseg, u16(o))
    def drawstr(ptr):
        nonlocal di
        while True:
            ch = st.ds[ptr]; ptr += 1
            if ch == 0: break
            di = draw_char(st, ch, di, y, rows, cs_b)
    while True:
        al = rd(si); si = u16(si + 1)
        if al == 0: return
        if al != 0x25:
            di = draw_char(st, al, di, y, rows, cs_b); continue
        al = rd(si); si = u16(si + 1)                              # after '%'
        if al == 0: return
        if (0x61 if MUT != 14 else 0x63) <= al <= 0x7A: al -= 0x20
        if al < (0x42 if MUT != 13 else 0x43) or al > 0x57: return
        k = al - 0x42; letter = chr(al)
        # handlers run with DS = 0x27C4: a handler that reads the format string reads it from the data segment
        if k == 1 or k == 4:                                       # %C foreground, %F background colour: one hex digit
            d = st.ds[si] if fmtseg == 0x27C4 else None; si = u16(si + 1)
            if d is None: raise RuntimeError('format string outside the data segment: the handler reads the data segment (not modelled)')
            if 0x61 <= d <= 0x66: d -= 0x20
            st.cs[(0x121 if k == 1 else 0x103) if MUT != 8 else (0x103 if k == 1 else 0x121)] = hexval(d) & 0xF
        elif k == 7: st.cs[0x132] = TRANSP if MUT != 2 else OPAQUE   # %I transparent
        elif k == 12: st.cs[0x132] = OPAQUE if MUT != 18 else st.cs[0x132]                          # %N opaque
        elif k == 6:                                                 # %H<B|W|L>: hex dump of the next argument(s) through a text buffer inside the code segment (CS:0002..)
            if fmtseg != 0x27C4: raise RuntimeError('format string outside the data segment (not modelled)')
            sub = st.ds[si]; si = u16(si + 1)
            if sub == 0: return
            if 0x62 <= sub <= 0x77: sub -= 0x20
            if sub == 0x42: n = 1
            elif sub == 0x57: n = 2
            elif sub == 0x4C: n = 4
            else: return                                            # STC: the whole text call ends
            if n == 1: vals = [st.stack_word() & 0xFF]
            elif n == 2: w = st.stack_word(); vals = [w >> 8, w & 0xFF]
            else: lo = st.stack_word(); hi = st.stack_word(); vals = [hi >> 8, hi & 0xFF, lo >> 8, lo & 0xFF]
            hx = bytearray()
            for v in vals:
                for nib in (v >> 4, v & 15):
                    c = nib + 0x30
                    if c > 0x39: c += 7
                    hx.append(c)
            hx.append(0)
            st.hexbuf[0:len(hx)] = hx
            for c in hx[:-1]: di = draw_char(st, c, di, y, rows, cs_b)
        elif k in TABLE: pass
        elif k == 0:                                                 # %B: signed decimal of the LOW BYTE of the next argument word (the handler does CBW)
            v = st.stack_word() & (0xFF if MUT != 3 else 0xFFFF); drawstr(dec_digits(st, v - 256 if v & 0x80 else v))
        elif k in (19, 21):                                          # %U %W: signed 16-bit decimal of the next argument word
            drawstr(dec_digits(st, st.stack_word()))
        elif k == 2:                                                 # %D: unsigned 16-bit as a 32-bit value
            drawstr(dec_digits(st, st.stack_word(), True, 0))
        elif k == 10:                                                # %L: 32-bit (low word first)
            lo = st.stack_word(); hi = st.stack_word(); drawstr(dec_digits(st, lo, True, hi))
        elif k == 17:                                                # %S: far string pointer (offset, segment)
            off = st.stack_word(); seg = st.stack_word()
            if seg != 0x27C4: raise RuntimeError('string outside the data segment (not modelled)')
            drawstr(off)
        else: raise RuntimeError(f'handler %{letter} not modelled')
