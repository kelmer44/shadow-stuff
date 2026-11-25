#!/usr/bin/env python3
"""Step 4 (after the fresh results): comet's text code (reference/comet-sev resource.cpp TextResource/FontResource, screen.cpp drawText3/getTextWidth,
talktext.cpp setText) transcribed to Python and compared with our verified models on (a) every real string of all 5 CD language files and the
floppy file, (b) random strings. Usage: re/.venv/bin/python re/tools/comet_text_compare.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import text_cc4 as T, emu_text as E


def comet_text_resource(table_bytes):
    """TextResource::internalLoad + loadString/getString (resource.cpp)."""
    first = struct.unpack_from('<I', table_bytes, 0)[0]; size = len(table_bytes)
    count = first // 4
    offs = [0] + [struct.unpack_from('<I', table_bytes, 4 * i)[0] - first for i in range(1, count)] + [size - first]
    data = bytes((b - 0x54 * (i + 1)) & 255 for i, b in enumerate(table_bytes[first:]))
    return count, offs, data


def comet_getstring(offs, data, i, n):                 # loadString: memcpy(buffer, getString(i), off[i+1]-off[i])
    return data[offs[i] + 1: offs[i] + 1 + n]


class CometFont:
    def __init__(self, d):
        self.d = d; skip = d[0] * 2; self.h = d[2]; self.bpl = d[3] or struct.unpack_from('<H', d, 4)[0]
        self.cdata = 8; self.cinfo = struct.unpack_from('>H', d, 6)[0] - skip

    def info(self, c): o = self.cinfo + c * 2; return struct.unpack_from('>H', self.d, o)[0]

    def width(self, text):
        w = 0
        for c in text:
            if c == 0: break
            cw = (self.info(c) & 0xF000) >> 12
            w += cw + 1 if cw else 3
        return w

    def draw(self, x, y, buf, text, color):            # buf: 64000-byte array, no clipping, flat y*320 (C++ would write out of range; python wraps with a bigger buffer)
        for c in text:
            if c == 0: break
            ci = self.info(c); cw = (ci & 0xF000) >> 12
            if cw > 0:
                ci &= 0xFFF; p = self.cdata + (ci >> 3)
                for h in range(self.h):
                    mask = 0x80 >> (ci & 7); byte = self.d[p]; ofs = 0
                    for w in range(cw):
                        if mask & byte: buf[(x + w) + (y + h) * 320] = color
                        if mask & 1: ofs += 1; byte = self.d[p + ofs]; mask = 0x80
                        else: mask >>= 1
                    p += self.bpl
                x += cw + 1
            else: x += 3

    def text3(self, buf, x, y, text, color, flag):     # Screen::drawText3
        i = 0; lines = 0; tx = x; ty = max(y, 3) if y < 3 else y
        while text[i] != 0x2A:
            lines += 1
            if lines > 3: break
            if flag == 0:
                tw = self.width(text[i:]); tw2 = int(tw / 2); tx = x - tw2; tw_ = x + tw2
                if tx < 3: tx = 3
                if tw_ > 316: tx -= tw_ - 316
            else: tw2 = 1
            if tw2 != 0:
                self.draw(tx, ty, buf, text[i:], color); ty += 8
            i = text.index(0, i) + 1
        return ty

    def set_text(self, text, speed):                   # TalkText::setText
        i = 0; n = 0; dur = 0; wmax = 0; hcount = 0; more = False
        while text[i] != 0x2A:
            tw = self.width(text[i:]); dur += int(tw / 4)
            if dur < 100: dur = 100
            if tw > wmax: wmax = tw
            i = text.index(0, i) + 1
            if tw != 0: hcount += 1
            n += 1
            if n == 3 and text[i] != 0x2A: more = True; break
        wmax //= 2; hcount *= 8
        if speed == 0: dur //= 2
        elif speed == 2: dur = dur // 2 + dur
        return dict(half=wmax, height=hcount, more=more, dur=dur, end=i)


def main():
    fd = E.load_font(); font = E.Font(fd); cf = CometFont(fd); rowtab = [y * 320 for y in range(200)]
    rnd = random.Random(7)
    # (a) text decoding, every table of every file
    ok = bad = 0; junk = 0
    for root, names in ((T.CD, 'DEIST'), (T.FLOPPY, 'S')):
        for nm in names:
            raw = (root / f'{nm}.CC4').read_bytes(); lf = T.LangFile(raw)
            for k, tab in enumerate(lf.tables):
                a, e = lf.top[k], lf.end[k]; count, offs, data = comet_text_resource(raw[a:e])
                for i, s in enumerate(tab):
                    n = offs[i + 1] - offs[i]; got = comet_getstring(offs, data, i, n)
                    if i < count - 1 and got == s[1:] and n + 1 == len(s): ok += 1          # comet's string i is ours without the leading '*'
                    else:
                        if T.clean(s): bad += 1
                        else: junk += 1
    print(f'(a) decode: comet TextResource == ours on {ok} strings; differences on clean strings {bad}; on the {junk} junk tail strings (not real text) differ/unreached')
    # (b) width / draw / block / measure on real strings (E and S, all clean strings of tables 3-5) and random strings
    cnt = {'width': [0, 0], 'block': [0, 0], 'measure': [0, 0]}
    mdl = E.Model(font)
    real_strings = []
    for nm in 'EDIST':
        lf = T.LangFile((T.CD / f'{nm}.CC4').read_bytes())
        for tab in lf.tables: real_strings += [s[1:] for s in tab if T.clean(s)]
    sample = rnd.sample(real_strings, 3000)
    firstdiff = {}
    for s in sample:
        w1 = mdl.width(s); w2 = cf.width(s); cnt['width'][w1 != w2] += 1
        for speed in (0, 1, 2):
            a = E.finish_measure(mdl.measure(s, speed), speed, 8); b = cf.set_text(s, speed)
            same = (a['half'], a['height'], bool(a['more']), a['dur'], a['end']) == (b['half'], b['height'], b['more'], b['dur'], b['end'])
            cnt['measure'][not same] += 1
            if not same: firstdiff.setdefault('measure', (s, speed, a, b))
        x = rnd.randrange(-5, 330); y = rnd.randrange(-3, 170); col = rnd.randrange(1, 256)
        m = E.Model(font); yy = m.block(s, x, y, col, 0, rowtab, 8)
        buf = bytearray(65536); r = cf.text3(buf, x, y, s, col, 0)
        same = bytes(m.scr[:64000]) == bytes(buf[:64000]) and yy == r
        cnt['block'][not same] += 1
        if not same: firstdiff.setdefault('block', (s, x, y, yy, r))
    for k, (g, b) in cnt.items(): print(f'(b) {k:8s}: identical {g}/{g + b} on real strings (E, D, I, S, T)')
    for k, v in firstdiff.items(): print('   DIFF', k, v)
    # (c) mode != 0 (left aligned menus): comet's flag path vs the original (stale word = y2 of the last frame tile call, never 0)
    m = E.Model(font); s = rnd.choice(real_strings)
    buf = bytearray(65536); cf.text3(buf, 20, 30, s, 5, 1); m.block(s, 20, 30, 5, 1, rowtab, 8, stale_half=0x1234)
    print('(c) left-aligned block, original with a non-zero stale word == comet hack(textWidth2 = 1):', bytes(m.scr[:64000]) == bytes(buf[:64000]))


if __name__ == '__main__':
    main()
