#!/usr/bin/env python3
"""Python models of the full-screen menus the key dispatcher opens (Step 31), written from the assembly (contracts/screens.md).
  168f:05d4 pause            112a:0569 restore-background dispatcher    112a:0475 main-menu highlight     112a:31be text with 8-way shadow
  112a:27da inventory list   112a:2998 inventory screen
  112a:2184 journal page     112a:245b page text fade   112a:2399 page-turn animation   112a:24bd journal screen
  112a:1e9e main menu
Outside routines are logged as (name, args...) exactly like the rig's stubs. Input is scripted: every 'poll point' (a spin-loop head, the frame presenter) applies script(t) to memory.
Deliberately wrong versions are selected by `mut` (self-test)."""
from input_model import Mem, s16, u16
import screens_common as SC


class Hang(Exception): pass


SHADOW = [(1, 1), (1, -1), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, 1), (-1, -1)]


def itoa16(v):
    v &= 0xFFFF
    if v & 0x8000: return b'-' + str((-v) & 0xFFFF).encode()
    return str(v).encode()


class Screens(Mem):
    def __init__(self, ds, script, rets=None, mut=0, limit=2500):
        super().__init__(ds, b''); self.script = script; self.t = 0; self.mut = mut; self.rets = rets or {}; self.limit = limit

    def c(self, *a): self.log.append(a)
    def ret(self, name, *a):
        self.c(name, *a); return self.rets[name].pop(0) if self.rets.get(name) else 0

    # ---- input scripting
    def poll(self):
        t = self.t; self.t += 1
        if self.t > self.limit: raise Hang()
        for a, (v, n) in self.script(t).items(): (self.sw if n == 2 else self.sb)(a, v)

    def present(self): self.c('present'); self.poll()

    # ---- helpers shared by all screens
    def hit(self, x, y, base, count, default):
        for i in range(max(s16(count), 0)):
            r = (base + 10 * i) & 0xFFFF
            if s16(self.w(r)) <= s16(x) and s16(self.w(r + 4)) >= s16(x) and s16(self.w(r + 2)) <= s16(y) and s16(self.w(r + 6)) >= s16(y): return self.w(r + 8)
        return default & 0xFFFF

    def wait_released(self):                                  # 112a:0006: three spin loops, every head evaluation polls
        for addr, size in ((0x5A0C, 2), (0x5A06, 1), (0x5A04, 1)):
            while True:
                self.poll()
                if (self.w(addr) if size == 2 else self.b(addr)) == 0: break

    def sound_stop(self):                                     # 112a:001c (its leaf calls are stubs)
        self.c('sample_stop')
        while True:
            self.c('is_playing')
            break
        self.sw(0x420C, 0xFFFF); self.c('voice_stop')
        for a, b in ((0x15, 0), (0x16, 1), (0x17, 2), (0x18, 3)): self.c('ems', a, b)
        self.sw(0x5DB4, self.w(0x5E10)); self.sw(0x5DB6, self.w(0x5E12))

    def draw_el(self, idx, x, y): self.c('draw_element', idx & 0xFFFF, x & 0xFFFF, y & 0xFFFF, self.w(0x5DB4), self.w(0x5DB6))
    def text(self, x, y, s, scr=0x59F4): self.c('draw_string', x & 0xFFFF, y & 0xFFFF, self.w(scr), self.w(scr + 2), bytes(s))
    def colour(self, c): self.c('set_colour', c & 0xFFFF)
    def cursor(self, a, b): self.c('cursor', a & 0xFFFF, b & 0xFFFF)
    def copy_bg_to_work(self): self.c('copy_screen', self.w(0x5E82), self.w(0x5E84), self.w(0x59F0), self.w(0x59F2))
    def cstr(self, off, limit=0x400):
        e = self.m.index(0, off); return bytes(self.m[off:min(e, off + limit)])

    # ---- 168f:05d4 pause
    def pause(self):
        if self.b(0x5A06) != 0x19: return
        while True:
            self.poll()
            if self.b(0x5A06) != 0x19: break
        s = bytes(self.m[0x4322:0x4322 + 0x14]).split(b'\0')[0]
        x = ((0x140 - SC.width_of(s)) & 0xFFFF) >> 1; y = 0xB4
        self.colour(0x50)
        for dx, dy in (SHADOW if self.mut != 6 else SHADOW[::-1]): self.text(x + dx, y + dy, s)
        self.colour(0x5F); self.text(x, y, s)
        self.sb(0x5A04, 0); self.c('sample_stop'); self.c('voice_stop')
        while True:
            self.poll()
            if self.b(0x5A06) != 0 or self.b(0x5A04) != 0 or self.w(0x5A0C) != 0: break

    # ---- 112a:0475 / 31be / 0569
    def menu_highlight(self, sel):
        self.draw_el(0xA, 0, 0); self.draw_el(0xB, 0x89, (sel * 0x17 + 0x41) & 0xFFFF)

    def shadow_text(self, x, y, s, c_main, c_shadow):
        self.colour(c_shadow)
        for dx, dy in SHADOW: self.text(x + dx, y + dy, s, 0x59F0)
        self.colour(c_main); self.text(x, y, s, 0x59F0)

    def restore_bg(self, arg):
        w = self.w; d = lambda: w(0x5DAE)
        a = u16(arg - 4)
        if a > 7: return
        if a in (0, 1, 2, 7):
            if d() == 1: self.c('load_bg')
            if d() == 2: self.copy_bg_to_work()
            return
        # arg 8 / 7 / 9 / 10: a chain of blocks, each: depth 3 -> copy, verb bar 6, highlight; depth 2 -> copy, highlight; else fall to the next block of the chain
        first = {4: 0, 3: 1, 5: 2, 6: 3}[a]
        chain = [(1, 'a8'), (0, 'a7'), (2, 'a9'), (3, 'a10')][first:]
        for sel, _ in chain:
            if d() == 3: self.copy_bg_to_work(); (self.c('verb_bar', 6) if self.mut != 4 else None); self.menu_highlight(sel); return
            if d() == 2: self.copy_bg_to_work(); self.menu_highlight(sel); return

    # ---- 112a:27da inventory list: entries = list of (flag, item id)
    def inv_list(self, n, entries, first, sel, anim):
        w = self.w; n = s16(n); first = s16(first)
        self.draw_el(0x10, 0, 0)
        if first > 0: self.draw_el(0x34, 0, 0)
        if s16(first + 10) < n: self.draw_el(0x35, 0, 0)
        i = 0
        while i < 10 and s16(i + first) < n:
            ident = entries[(i + first) & 0xFFFF][1]
            ptr = SC.menu_text_ptr(ident); self.c('menu_text', ident & 0xFFFF, w(0x60C8), w(0x60CA))
            s = self.cstr(ptr)
            x0 = 0x4A + 0x15; y0 = (i * 0xC + 0x40 + 1) & 0xFFFF
            self.colour(0x78); self.text(x0 + 1, y0 + 1, s, 0x59F0)
            self.colour(0x77); self.text(x0, y0, s, 0x59F0)
            self.c('verb_item', ident, 0x4A, (i * 0xC + 0x40 - 3) & 0xFFFF, anim & 0xFF, w(0x5DAA), w(0x5DAC))
            i += 1
        if n != 0:
            y = ((s16(sel) - first) * 0xC + 0x40 - 1) & 0xFFFF
            self.c('rect_outline', 0x5A, y, 0xFD, (y + 0xB) & 0xFFFF, self.b(0x6F2))
            self.sb(0x6F2, self.b(0x6F2) + 1)
            if self.b(0x6F2) >= 0x60: self.sb(0x6F2, 0x50)

    # ---- 112a:2998 inventory screen
    def inventory(self):
        w, sw = self.w, self.sw
        n = 0; res = 0; sel = 0; first = 0; anim = 0; entries = []; counter = 0
        self.sound_stop(); sw(0x5DAE, w(0x5DAE) + 1); self.cursor(0, 0x40)
        if w(0x5DAE) == 1: self.c('copy_screen', w(0x59F4), w(0x59F6), w(0x5E82), w(0x5E84))
        self.cursor(0, 0); self.wait_released()
        for i in range(0xFF):
            if w(0x4210) != 0 and i == w(0x4210): sw(0x55E, i); sw(0x4210, 0)
            if s16(w((0x392A + 2 * i) & 0xFFFF)) >= 1:
                entries.append((w((0x392A + 2 * i) & 0xFFFF), i))
                if i == w(0x55E): first = 0 if n < 5 else n - 5; sel = n
                n += 1
        if n == 0:
            self.inv_list(0, entries, first, sel, 0); self.present()
            while True:
                self.poll()
                if self.b(0x5A06) != 0: break
            self.wait_released(); res = 0
            return self.inv_exit(res, False)
        while True:
            cntrows = (n - first if n - first < 10 else 10) + 2
            hit = self.hit(w(0x5A14), w(0x5A16), 0x76C, cntrows, 0xFFFF)
            if s16(hit) >= 0: sel = s16(hit) + first
            self.inv_list(n, entries, first, sel, anim); anim = (anim + 1) & 0xFF; self.present()
            if w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0: continue
            ev = 0
            if w(0x5A0C) & 1: ev = 1
            elif w(0x5A0C) & 2 and hit != 0xFFFF:
                if hit == (0xFFFE if self.mut != 2 else 0xFFFD):
                    if sel - first < 9 and n - 1 > sel: sel += 1
                    else:
                        if first + 10 < n: first += 1; sel += 1
                elif hit == 0xFFFD:
                    if sel > first: sel -= 1
                    else:
                        if first > 0: first -= 1; sel -= 1
                else: ev = 0x16
            if self.b(0x5A04) & 2:
                if sel - first < 9 and n - 1 > sel:
                    if s16(hit) >= 0 and first + s16(hit) == sel:
                        sw(0x5A16, w(0x5A16) + w((0x76C + 10 * (s16(hit) + 3) + 2) & 0xFFFF) - w((0x76C + 10 * (s16(hit) + 2) + 2) & 0xFFFF))
                    sel += 1
                else:
                    if first + 10 < n: first += 1; sel += 1
            if self.b(0x5A04) & 1:
                if sel > first:
                    if s16(hit) >= 0 and first + s16(hit) == sel:
                        sw(0x5A16, w(0x5A16) - (w((0x76C + 10 * (s16(hit) + 3) + 2) & 0xFFFF) - w((0x76C + 10 * (s16(hit) + 2) + 2) & 0xFFFF)))
                    sel -= 1
                else:
                    if first > 0: first -= 1; sel -= 1
            if ev == 0: ev = self.b(0x5A06)
            if ev == 1: res = 2
            elif ev in (0x16, 0x1C):
                for i in range(0xFF):
                    if w((0x392A + 2 * i) & 0xFFFF) == 2: sw((0x392A + 2 * i) & 0xFFFF, 1)
                ident = entries[sel][1]; sw(0x55E, ident)
                if ev == 0x16: sw((0x392A + 2 * ident) & 0xFFFF, 2)
                res = 1
            if self.b(0x5A04) & 3:
                counter = max(counter, 0x61A80)
            if counter < 0x61698 and self.mut != 7: self.wait_released(); counter = 0
            if self.b(0x5A04) == 0: counter = 0
            anim = (anim + 1) & 0xFF
            if res != 0: break
        return self.inv_exit(2 - res, True)

    def inv_exit(self, res, chosen):
        if res == 0: self.restore_bg(4)
        else: self.c('load_bg')
        self.sw(0x5DAE, self.w(0x5DAE) - 1); return res

    # ---- 112a:2184 journal page text, 245b fade, 2399 page turn
    def journal_page(self, page, total, colour):
        w = self.w
        self.sound_stop()
        txt = SC.gen_text(2, page); self.c('load_text', 2, page & 0xFFFF)
        self.draw_el(0x1E, 0, 0)
        if s16(page) < s16(total): self.draw_el(0x25, 0, 0)
        self.colour(0x3A)
        buf = b'- ' + self.itoa(page * 2 + 1) + b' -'
        x = ((((0x6A - SC.width_of(buf)) & 0xFFFF) >> 1) + 0x3A) & 0xFFFF
        self.text(x, 0xB4, buf, 0x59F0)
        buf = b'- ' + self.itoa(page * 2 + 2) + b' -'
        x = ((((0x6A - SC.width_of(buf)) & 0xFFFF) >> 1) + 0x3A) & 0xFFFF
        self.text(x + (0x73 if self.mut != 5 else 0x72), 0xB4, buf, 0x59F0)
        self.colour(colour)
        x0, y0, line, p = 0x3A, 0x30, 0, 1
        while txt[p] != 0x2A:
            e = txt.index(0, p) if 0 in txt[p:] else len(txt); s = txt[p:e]
            x = ((((0x6A - SC.width_of(s)) & 0xFFFF) >> 1) + x0) & 0xFFFF
            if s16(x) < 0: x = 0
            self.text(x, (line * 10 + y0) & 0xFFFF, s, 0x59F0); line += 1
            if line == 0xD: x0 += 0x73; y0 -= 0x82
            while txt[p] != 0 and txt[p] != 0x2A: p += 1
            p += 1

    def itoa(self, v):
        s = itoa16(v); self.m[0x59D6:0x59D6 + len(s) + 1] = s + b'\0'; return s

    def page_fade(self, up, page, total):
        self.sound_stop()
        if up != 0:
            t = 0x40
            while t < (0x48 if self.mut != 8 else 0x46): self.journal_page(page, total, t); self.present(); t += 2
        else:
            t = 0x48
            while t > 0x40: self.journal_page(page, total, t); self.present(); t -= 2

    def page_turn(self, fwd):
        self.sound_stop()
        if fwd != 0:
            k = 0x26
            while k < 0x31: self.draw_el(0x1E, 0, 0); self.draw_el(k, 0, 0); self.present(); k += 1
        else:
            k = 0x31
            while k > 0x26: self.draw_el(0x1E, 0, 0); self.draw_el(k, 0, 0); self.present(); k -= 1
        self.sound_stop()

    # ---- 112a:24bd journal screen
    def journal(self):
        w, sw = self.w, self.sw
        exit_ = 0; last = 0xFFFF
        total = cur = w((0x3B2A + 2 * w(0x4264)) & 0xFFFF)
        self.sound_stop(); sw(0x5DAE, w(0x5DAE) + 1)
        self.page_fade(0, cur, total)
        saved = w(0x2E16); sw(0x2E16, 7); self.c('voice_init')
        def turn(fwd):
            nonlocal cur
            self.sound_stop(); self.page_fade(1, cur, total); self.page_turn(fwd); cur = (cur + (1 if fwd else -1)) & 0xFFFF; self.page_fade(0, cur, total)
        while exit_ == 0:
            self.journal_page(cur, total, 0x40); self.present()
            while True:
                if self.b(0x568) in (1, 2):
                    if cur != last:
                        if cur != 0: self.c('voice_play', cur)
                        else: self.c('voice_stop'); self.sound_stop()
                    last = cur
                    self.c('voice_tick')
                hit = self.hit(w(0x5A14), w(0x5A16), 0x848, 2, 0xFFFF)
                if hit == 0xFFFF: self.c('cursor_shape', 1, 0, 0)
                elif hit == 0: self.c('cursor_shape', 0, w(0xA0), w(0xA2))
                elif hit == 1: self.c('cursor_shape', 0, w(0x9C), w(0x9E))
                self.cursor(0, 0)
                self.poll()
                if w(0x5A0C) != 0 or self.b(0x5A06) != 0 or self.b(0x5A04) != 0: break
            ev = 0
            if w(0x5A0C) & 1: ev = 1
            elif w(0x5A0C) & 2 and hit != 0xFFFF:
                if hit == (0 if self.mut != 3 else 1):
                    if s16(cur) > 0: turn(0)
                elif hit == 1:
                    if s16(cur) < s16(total): turn(1)
            if ev == 0: ev = self.b(0x5A06)
            if ev == 0x1C: exit_ = 1
            if ev == 1: exit_ = 2
            if self.b(0x5A04) & 8:
                if hit == 0: sw(0x5A14, w(0x5A14) + 0x72)
                if s16(cur) < s16(total): turn(1)
            if self.b(0x5A04) & 4:
                if hit == 1: sw(0x5A14, w(0x5A14) - 0x72)
                if s16(cur) > 0: turn(0)
            self.wait_released()
        self.wait_released(); self.c('voice_stop'); sw(0x3D50, 0); sw(0x2E16, saved); self.c('voice_init')
        r = 2 - exit_
        if r == 0: self.restore_bg(0xB)
        else: self.c('load_bg')
        sw(0x5DAE, w(0x5DAE) - 1); return r & 0xFFFF

    # ---- 112a:1e9e main menu
    def main_menu(self):
        w, sw = self.w, self.sw
        sel = w(0x6FC); res = 0
        self.sound_stop(); sw(0x5DAE, w(0x5DAE) + 1); self.cursor(0, 0x40)
        if w(0x5DAE) == 1: self.c('copy_screen', w(0x59F4), w(0x59F6), w(0x5E82), w(0x5E84))
        self.cursor(0, 0)
        targets = {0x1F: 'f0cac', 0x26: 'f109f', 0x14: 'f17d6', 0x2D: 'f1dbc_0174'}
        by_sel = [0x1F, 0x26, 0x14, 0x2D]
        y1 = lambda i: w((0x744 + 10 * i + 2) & 0xFFFF)
        self.wait_released()
        while res == 0:
            while True:
                hit = self.hit(w(0x5A14), w(0x5A16), 0x744, 4, 0xFFFF)
                if hit != 0xFFFF: sel = hit
                self.menu_highlight(sel); self.present()
                if not (w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0): break
            ev = 0
            if w(0x5A0C) & 1: ev = 1
            elif w(0x5A0C) & 2 and hit != 0xFFFF and hit <= 3: ev = by_sel[hit]
            if self.b(0x5A04) & 2:
                if s16(sel) < 3:
                    if hit == sel: sw(0x5A16, w(0x5A16) + y1(s16(sel) + 1) - y1(s16(sel)))
                    sel += 1
                else:
                    if hit == sel: sw(0x5A16, w(0x5A16) - (y1(s16(sel)) - w(0x746)))
                    sel = 0 if self.mut != 1 else 1
            if self.b(0x5A04) & 1:
                if s16(sel) > 0:
                    if hit == sel: sw(0x5A16, w(0x5A16) - (y1(s16(sel)) - y1(s16(sel) - 1)))
                    sel -= 1
                else:
                    if hit == sel: sw(0x5A16, w(0x5A16) + (w(0x764) - w(0x746)))
                    sel = 3
            if ev == 0: ev = self.b(0x5A06)
            if ev in targets:
                sel = by_sel.index(ev); self.menu_highlight(sel); self.present(); res = self.ret(targets[ev])
            elif ev == 1: res = 2
            elif ev == 0x1C:
                if (sel & 0xFFFF) <= 3: res = self.ret(targets[by_sel[sel & 0xFFFF]])
            self.wait_released()
        self.wait_released(); sw(0x6FC, sel)
        r = (2 - res) & 0xFFFF
        if r == 0: self.restore_bg(6)
        else: self.c('load_bg')
        sw(0x5DAE, w(0x5DAE) - 1); return r

    # ---- 112a:32e2 map screen
    def map_screen(self):
        w, sw = self.w, self.sw
        loc = bytes(self.m[0x8F4:0x8F4 + 0x5C]) + bytes(self.m[0x950:0x950 + 0x50]) + bytes(self.m[0x9A0:0x9A0 + 0x28])     # contiguous locals: positions, rects, destinations
        lw = lambda o: loc[o] | (loc[o + 1] << 8)
        xmin, xmax, ymin, ymax, dx, dy = 0x40, 0x10D, 0x41, 0xBB, 8, 8
        self.c('cursor_shape', 1, 0, 0); self.cursor(0, 0); self.wait_released()
        f = [w((0x3B2A + 2 * w(a)) & 0xFFFF) for a in (0x4266, 0x4268, 0x426A)]
        labels = []
        for i in range(10):
            self.c('load_text', 2, 0x28 + i); t = SC.gen_text(2, 0x28 + i); labels.append(t[1:].split(b'\0')[0])
        self.cursor(0, 0x40)
        sc = w(0x2DF8)
        while s16(sc) >= 0x1E: sc = u16(sc - 0x1E)
        cx = lw(4 * sc); cy = lw(4 * sc + 2); sw(0x5A14, cx); sw(0x5A16, cy)
        self.c('copy_screen', w(0x59F4), w(0x59F6), w(0x59F0), w(0x59F2))
        done = 0
        while done == 0:
            x, y = w(0x5A14), w(0x5A16)
            if xmin < s16(x) < xmax: cx = x
            elif s16(x) < xmax: cx = xmin + 1
            else: cx = xmax - 1
            if ymin < s16(y) < ymax: cy = y
            elif s16(y) < ymax: cy = ymin + 1
            else: cy = ymax - 1
            keys = self.b(0x5A04)
            if keys & 8:
                cx = u16(cx + dx)
                if not cx < xmax: cx = xmax - 1
                sw(0x5A14, cx)
            if keys & 4:
                cx = u16(cx - dx)
                if cx <= xmin: cx = xmin + 1
                sw(0x5A14, cx)
            if keys & 1:
                cy = u16(cy - dy)
                if cy <= ymin: cy = ymin + 1
                sw(0x5A16, cy)
            if keys & 2:
                cy = u16(cy + dy)
                if not cy < ymax: cy = ymax - (1 if self.mut != 10 else 0)
                sw(0x5A16, cy)
            self.draw_el(0x32, 0, 0)
            if self.b(0x5A06) == 1 or w(0x5A0C) & 1: done = 1
            anyhit = 0
            for i in range(10):
                mask = 1 << i; r = 0x5C + 8 * i
                if not (s16(lw(r)) < s16(cx) and s16(lw(r + 4)) > s16(cx) and s16(lw(r + 2)) < s16(cy) and s16(lw(r + 6)) > s16(cy)): continue
                if not (f[0] & mask): continue
                c0 = 0; wd = SC.width_of(labels[i])
                if u16(wd + cx - 2) >= 0x11B: c0 = u16(wd + cx - 0x11D)
                self.shadow_text(u16(cx - 2 - c0), u16(cy - 6), labels[i], 0x77, 0x78)
                anyhit |= 1
                if self.b(0x5A06) != 0x1C and not (w(0x5A0C) & 2): continue
                sw(0x2DF4, lw(0x5C + 0x50 + 4 * i)); sw(0x2DFA, lw(0x5C + 0x50 + 4 * i + 2))
                if f[1] == 1: sw(0x2DF4, w(0x2DF4) + (6 if self.mut != 9 else 5))
                elif s16(f[2]) >= 2: sw(0x2DFA, w(0x2DFA) + (f[2] - 1) * 0x1E)
                if sc in (7, 8) and w((0x3B2A + 2 * w(0x426C)) & 0xFFFF) == 2 and w((0x3B2A + 2 * w(0x426E)) & 0xFFFF) == 0 and i not in (6, 7, 4): sw(0x2DFA, 0x24 if self.mut != 11 else 0x25)
                done = 2
            if anyhit == 0: self.c('draw_element', 0x33, cx, cy, w(0x5DB4), w(0x5DB6))
            self.present()
        self.wait_released(); self.cursor(0, 0); return 1
