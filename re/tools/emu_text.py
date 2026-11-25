#!/usr/bin/env python3
"""Text drawing: Python model written from the assembly of 2529:011f (set font + colour), 2529:0014 (draw string), 2529:018e (string width),
1b34:0324 / 0382 (set colour / draw one line), 1b34:03c2 (draw a block of up to 3 lines, centred or left) and 1b34:0483 (measure a block),
compared with the REAL routines run in Unicorn (harness re/tools/emu_raster.py Real; SS == DS, row table DS:0000).

Font file (.PFN, CTU.PFN = RES.PAK entry 0, 1,120 bytes), read from 2529:011f:
  +0 u16 first character code (only the low byte is used)   +2 u8 glyph height (rows)   +3 u8 row stride in bytes; if 0 the u16 at +4 is the stride
  +4 u16 (stride when +3 is 0)   +6 u16 BIG-endian: offset of the character table (char c -> entry at table + 2*(c - first))   +8 bitmap strip
  The bitmap strip is ONE 1-bit-per-pixel picture, 'stride' bytes wide, 'height' rows tall, glyphs side by side.
  Table entry = u16 big endian: top 4 bits = glyph width (0 = space, advance 3), low 12 bits = bit offset of the glyph's left edge in each row.
Draw (2529:0014) has NO clipping and no bounds check: pixel (x+col, y+row) is written at rowtable[y+row] + x + col (16-bit wrap in the screen segment),
colour byte for each set bit; advance = width + 1, space = 2 + 1.

Usage: re/.venv/bin/python re/tools/emu_text.py <SHADOW.EXE> [rounds]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_raster import Real, DS, SCR_SEG
import pakdec

FONT_SEG, STR_SEG = 0x7100, 0x7200
CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')


def load_font():
    d = (CD / 'RES.PAK').read_bytes()
    for i, off, disc, us, typ, fl, name, ds in pakdec.entries(d):
        if i == 0:
            return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], us, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]


class Font:
    def __init__(self, data):
        self.d = data
        self.first = struct.unpack_from('<H', data, 0)[0] & 0xFF
        self.height = data[2]
        self.stride = data[3] if data[3] else struct.unpack_from('<H', data, 4)[0]
        self.tab = struct.unpack_from('>H', data, 6)[0]
        self.base = 8

    def entry(self, c):                               # table word at tab + 2*(c-first); the real code reads whatever is there (even below/above the table)
        o = self.tab + 2 * (c - self.first)
        if 0 <= o + 1 < len(self.d): return (self.d[o] << 8) | self.d[o + 1]
        return None

    def width_of(self, c):
        e = self.entry(c); return None if e is None else e >> 12


class Model:
    """The drawing state of the real code (a few bytes patched into 2529's code) plus the screen segment."""
    def __init__(self, font, scr=None):
        self.f = font; self.colour = 0; self.scr = scr if scr is not None else bytearray(65536)
        import os
        self.space, self.gap = (3, 1) if os.environ.get('BREAK') == '1' else (2, 1)                   # immediates inside 2529:018e/00c4 (cs:d5, cs:c5): never changed by the game, see the contract

    def set_font(self, colour): self.colour = colour & 255                  # 2529:011f

    def width(self, s):                               # 2529:018e
        t = 0
        for c in s:
            if c == 0: break
            w = self.f.width_of(c)
            t += (w if w else self.space) + self.gap
        return t & 0xFFFF

    def draw(self, x, y, s, rowtab):                  # 2529:0014; rowtab = list of row offsets (DS:0000 table, 200 entries)
        f = self.f
        for c in s:
            if c == 0: break
            e = f.entry(c)
            w = e >> 12; off = e & 0xFFF
            if w == 0:
                x += self.space + self.gap; continue
            for r in range(f.height):
                di = (rowtab[y + r] + x) & 0xFFFF
                bit = off
                for k in range(w):
                    b = f.d[f.base + (bit >> 3) + r * f.stride]
                    if b & (0x80 >> (bit & 7)): self.scr[(di + k) & 0xFFFF] = self.colour if __import__('os').environ.get('BREAK') != '2' else (self.colour ^ (1 if k == 0 and r == 4 else 0))
                    bit += 1
            x += w + 1

    # ---- 1b34:03c2: block of up to 3 lines; mode 0 = centred on x, else left (draws only if the stale stack word 'half' is non-zero)
    def block(self, s, x, y, colour, mode, rowtab, pitch, stale_half=0):
        i = 0; lines = 0; left = x; cur = max(y, 3) if y < 3 else y
        while s[i] != 0x2A:
            half = stale_half
            if mode == 0:
                width = self.width(s[i:]); half = width >> 1 if width < 0x8000 else (width - 0x10000) >> 1
                left = x - half; right = x + half
                if left < 3: left = 3
                if right > 0x13C: left -= right - 0x13C
            if half != 0:                             # 1b34:0432
                self.set_font(colour); self.draw(left, cur, s[i:], rowtab)     # 0382: 0324 then 2529:0014
                cur += pitch
            i = s.index(0, i) + 1                     # 1b34:03ab: pointer after the next NUL
            lines += 1
            if lines == 3: break
        return cur

    def measure(self, s, speed):                      # 1b34:0483 -> dict of the globals it writes
        i = 0; n = 0; wmax = 0; nz = 0; dur = 0; more = 0
        while s[i] != 0x2A:
            w = self.width(s[i:]); w = w - 0x10000 if w >= 0x8000 else w
            q = int(w / 4)                            # idiv truncates toward zero
            dur += q
            if dur < 100: dur = 100
            if w > wmax: wmax = w
            i = s.index(0, i) + 1
            if w != 0: nz += 1
            n += 1
            if n == 3:
                if s[i] != 0x2A: more = 1
                break
        return dict(wmax=wmax >> 1, nz=nz, more=more, dur=dur, end=i, speed=speed)


def finish_measure(m, speed, pitch):
    dur = m['dur']
    if speed == 0: dur >>= 1
    if speed == 2: dur += dur >> 1
    return dict(half=m['wmax'], height=(m['nz'] * pitch) & 0xFFFF, more=m['more'], dur=dur, end=m['end'])


class RealText(Real):
    def load(self, font_bytes):
        self.uc.mem_write(FONT_SEG * 16, font_bytes)
        self.uc.mem_write(DS * 16 + 0x5E6C, struct.pack('<HH', 0, FONT_SEG))

    def clear(self):
        self.uc.mem_write(SCR_SEG * 16, bytes(65536))          # the whole 64 KB segment

    def screen64(self): return bytes(self.uc.mem_read(SCR_SEG * 16, 65536))

    def put(self, s):
        self.uc.mem_write(STR_SEG * 16, bytes(s) + b'\0' * 16)

    def g16(self, off): return struct.unpack('<H', bytes(self.uc.mem_read(DS * 16 + off, 2)))[0]
    def s16(self, off): return struct.unpack('<h', bytes(self.uc.mem_read(DS * 16 + off, 2)))[0]
    def w16(self, off, v): self.uc.mem_write(DS * 16 + off, struct.pack('<H', v & 0xFFFF))

    def call_ax(self, seg, off, args):
        return self.call(seg, off, args)

    def fill_stale(self, word):                                # the stack area below the call frames, where uninitialised locals live
        self.uc.mem_write(self.ss * 16 + 0xFF00, struct.pack('<128H', *([word] * 128)))


def rand_text(rnd, maxlen, lo=0x20, hi=0xFE):
    ch = [c for c in range(lo, hi + 1) if c != 0x2A]
    return bytes(rnd.choice(ch) for _ in range(rnd.randrange(0, maxlen + 1)))




def model_box(x1, y1, x2, y2):
    """1b34:0563 (speech/menu frame): list of (element, x, y) calls of 207c:0483 on the speech-bubble sprite (BULLE.VA2: 0 top-left, 1 left, 2 bottom-left,
    3 top, 4 bottom, 5 top-right, 6 right, 7 bottom-right, 8 centre fill; all 8x8 tiles; y is the tile's bottom line)."""
    def idiv(a, b): q = abs(a) // abs(b); return q if (a < 0) == (b < 0) else -q
    calls = []
    x2 += idiv(x2 - x1 + 8, 8) * 8 - (x2 - x1)
    y2 += idiv(y2 - y1 + 8, 8) * 8 - (y2 - y1)
    if x1 < 0: x2 -= x1; x1 = 0
    if x2 > 0x13F: x1 -= x2 - 0x13F; x2 = 0x13F
    if y1 < 0: h = y2 - y1; y1 = 0; y2 = h
    if y2 > 0xC7: h = y2 - y1; y2 = 0xC7; y1 = y2 - h
    yy = y1 + 8
    while y2 - 8 >= yy:
        xx = x1 + 8
        while x2 - 8 > xx: calls.append((8, xx, yy)); xx += 8
        yy += 8
    xx = x1 + 8
    while x2 - 8 > xx:
        calls.append((3, xx, y1 + 8)); calls.append((4, xx, y2)); xx += 8
    yy = y1 + 16
    while yy < y2:
        calls.append((1, x1, yy)); calls.append((6, x2 - 16, yy)); yy += 8
    calls += [(0, x1, y1 + 8), (5, x2 - 16, y1 + 8), (2, x1, y2), (7, x2 - 16, y2)]
    return calls


def box_test(exe, rnd, rounds):
    from unicorn import UC_HOOK_CODE
    from unicorn.x86_const import UC_X86_REG_SS, UC_X86_REG_SP, UC_X86_REG_CS, UC_X86_REG_IP
    real = RealText(exe); log = []
    def hook(uc, addr, size, ud):
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        ip, cs, e, x, y = struct.unpack('<HHhhh', bytes(uc.mem_read(ss * 16 + sp, 10)))
        log.append((e, x, y)); uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)
    a = 0x207C * 16 + 0x0483
    real.uc.hook_add(UC_HOOK_CODE, hook, begin=a, end=a)
    good = bad = 0; first = None
    for n in range(rounds):
        x1 = rnd.randrange(-20, 330); y1 = rnd.randrange(-20, 210); x2 = x1 + rnd.randrange(0, 200); y2 = y1 + rnd.randrange(0, 120)
        log.clear(); real.call(0x1B34, 0x0563, (x1, y1, x2, y2))
        ref = model_box(x1, y1, x2, y2)
        if log == ref: good += 1
        else:
            bad += 1; first = first or ((x1, y1, x2, y2), log[:4], ref[:4])
    print(f'  1b34:0563 frame box: sequence of 207c:0483 calls (element, x, y) identical {good}/{good + bad}' + (f'  MISMATCH {first}' if bad else ''))
    return bad

def variants(fd, rnd):
    """Fonts that the game never ships but the code must handle: entries with width 0 (space path, advance 2+1), widths up to 15 and arbitrary
    bit offsets; the stride given in header byte +3 instead of the word at +4."""
    out = []
    a = bytearray(fd)
    for c in rnd.sample(range(0x20, 0xFF), 40):
        o = 674 + 2 * (c - 0x20)
        w = rnd.choice([0, 0, 1, 7, 9, 12, 15]); off = rnd.randrange(0, 74 * 8 - 16)
        a[o] = (w << 4) | (off >> 8); a[o + 1] = off & 255
    out.append(('mutated table entries', bytes(a)))
    b = bytearray(a); b[3] = 74; b[4:6] = struct.pack('<H', 0x5555)
    out.append(('stride in byte +3', bytes(b)))
    return out


def variant_test(exe, rnd, rounds):
    rowtab = [y * 320 for y in range(200)]; good = bad = 0
    for name, fd in variants(load_font(), rnd):
        font = Font(fd); real = RealText(exe); real.load(fd); g = b = 0; zero = 0
        for n in range(rounds):
            s = rand_text(rnd, 40); x = rnd.randrange(-12, 330); y = rnd.randrange(0, 192); col = rnd.randrange(1, 256)
            real.clear(); real.put(s + b'\0')
            real.call(0x2529, 0x011F, (0, FONT_SEG, col)); w = real.call(0x2529, 0x018E, (0, STR_SEG)) & 0xFFFF
            real.call(0x2529, 0x0014, (x, y, 0, SCR_SEG, 0, STR_SEG))
            m = Model(font); m.set_font(col); m.draw(x, y, s + b'\0', rowtab)
            zero += any(font.width_of(c) == 0 for c in s)
            if real.screen64() == bytes(m.scr) and w == Model(font).width(s): g += 1
            else: b += 1
        print(f'  variant font "{name}": width + draw identical {g}/{g + b} (strings containing a width-0 glyph: {zero})')
        good += g; bad += b
    return bad

def main():
    exe = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    rnd = random.Random(1993)
    fd = load_font(); font = Font(fd)
    print(f'font: first={font.first:#x} height={font.height} stride={font.stride} table@{font.tab} glyph strip {font.stride}x{font.height} '
          f'(= {font.stride * font.height} bytes, ends at {font.base + font.stride * font.height}); table entries {(len(fd) - font.tab) // 2}')
    real = RealText(exe); real.load(fd)
    rowtab = [y * 320 for y in range(200)]
    res = {}
    def rec(k, ok, why=None):
        r = res.setdefault(k, [0, 0, {}])
        if ok is None: r[2][why] = r[2].get(why, 0) + 1
        else: r[0 if ok else 1] += 1
    first_bad = {}
    # 1. width of random strings (all chars 0x20..0xFE) and the same strings through 2529:018e
    for n in range(rounds):
        s = rand_text(rnd, 60); real.put(s + b'\0'); real.call(0x2529, 0x011F, (0, FONT_SEG, 7))
        w = real.call(0x2529, 0x018E, (0, STR_SEG)) & 0xFFFF
        m = Model(font); ok = m.width(s) == w; rec('width 2529:018e', ok)
        if not ok: first_bad.setdefault('width', (s, w, m.width(s)))
    # 2. draw 2529:0014: random strings, positions (including off-screen x, wrap), colours, whole 64 KB compared
    drew = 0
    for n in range(rounds):
        s = rand_text(rnd, 45); x = rnd.randrange(-12, 330); y = rnd.randrange(0, 192); col = rnd.randrange(1, 256)
        real.clear(); real.put(s + b'\0')
        a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200)))
        real.uc.mem_write(DS * 16 + 0x192, struct.pack('<4h', c, d, a, b))       # a random clip window: the original ignores it
        real.call(0x2529, 0x011F, (0, FONT_SEG, col)); real.call(0x2529, 0x0014, (x, y, 0, SCR_SEG, 0, STR_SEG))
        m = Model(font); m.set_font(col); m.draw(x, y, s + b'\0', rowtab)
        ok = real.screen64() == bytes(m.scr); drew += any(m.scr); rec('draw 2529:0014 (whole 64 KB, random clip window set, ignored)', ok)
        if not ok: first_bad.setdefault('draw', (s, x, y, col))
    # 3. 1b34:0382 draw one line through the game's own wrapper (font pointer DS:5E6C, screen DS:59F0)
    for n in range(rounds // 2):
        s = rand_text(rnd, 30); x = rnd.randrange(0, 300); y = rnd.randrange(0, 190); col = rnd.randrange(1, 256)
        real.clear(); real.put(s + b'\0')
        real.call(0x1B34, 0x0382, (0, STR_SEG, x, y, col))
        m = Model(font); m.set_font(col); m.draw(x, y, s + b'\0', rowtab)
        rec('1b34:0382 one line', real.screen64() == bytes(m.scr))
    # 4. 1b34:03c2: blocks of 1..4 lines, centred (mode 0) and left (mode 1, stale stack word 0 / non-zero), pitch DS:45FE
    pitches = [9, 10, 11, 12, 14]
    for n in range(rounds * 2):
        nl = rnd.randrange(1, 5); lines = [rand_text(rnd, rnd.choice([0, 1, 2, 8, 20, 36])) for _ in range(nl)]
        blk = b''.join(l + b'\0' for l in lines) + b'*'
        pitch = rnd.choice(pitches); real.w16(0x45FE, pitch)
        mode = rnd.choice([0, 0, 0, 1]); stale = rnd.choice([0, 0x1234]) if mode else 0
        x = rnd.randrange(-5, 330); y = rnd.randrange(-3, 195 - 8 - 2 * pitch); col = rnd.randrange(1, 256)
        real.clear(); real.put(blk); real.fill_stale(stale)
        r = real.call(0x1B34, 0x03C2, (0, STR_SEG, x, y, col, mode)); r = r - 0x10000 if r >= 0x8000 else r
        m = Model(font); yy = m.block(blk, x, y, col, mode, rowtab, pitch, stale)
        ok = real.screen64() == bytes(m.scr) and r == yy
        rec(f'1b34:03c2 block mode {"centre" if mode == 0 else "left stale=" + str(stale)} (screen + returned y)', ok)
        if not ok: first_bad.setdefault('block', (blk, x, y, col, mode, stale, pitch, r, yy))
    # 5. 1b34:0483 measure: the globals it writes
    for n in range(rounds):
        nl = rnd.randrange(1, 6); lines = [rand_text(rnd, rnd.choice([0, 3, 20, 40, 70])) for _ in range(nl)]
        blk = b''.join(l + b'\0' for l in lines) + b'*'
        speed = rnd.randrange(0, 3); pitch = rnd.choice(pitches); real.w16(0x45FE, pitch); real.w16(0x2E18, speed)
        real.put(blk); real.call(0x1B34, 0x0483, (0, STR_SEG))
        got = dict(half=real.s16(0x5EEE), height=real.g16(0x5EF0), more=real.g16(0x3D52), dur=real.s16(0x60C4), end=real.g16(0x5E54))
        m = Model(font); ref = finish_measure(m.measure(blk, speed), speed, pitch)
        ok = got == ref and real.s16(0x60E8) == ref['dur']
        rec('1b34:0483 measure (6 globals)', ok)
        if not ok: first_bad.setdefault('measure', (blk, speed, pitch, got, ref))
    bad_v = variant_test(exe, rnd, rounds) + box_test(exe, rnd, rounds)
    print()
    for k, (g, b, sk) in res.items():
        print(f'  {k:90s} identical {g}/{g + b}' + (f'  skipped {sk}' if sk else ''))
    print(f'  (2529:0014 cases that drew at least one pixel: {drew}; real code reads glyph entries only for chars 0x20..0xFE; no clipping exists in the original, so no clip windows apply)')
    for k, v in first_bad.items(): print('  MISMATCH', k, v)
    return 0 if all(b == 0 for g, b, sk in res.values()) and not bad_v else 1


if __name__ == '__main__':
    sys.exit(main())
