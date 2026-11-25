#!/usr/bin/env python3
"""Step 32: Python models of the four main-menu sub-screens and everything they use, written from the assembly (contracts/menus.md).
  112a:0cac save screen        112a:109f load screen        112a:17d6 options screen (+ 112a:1527 its drawing)      1dbc:0174 quit confirmation
  112a:0716 slot scan          112a:084d slot list draw     112a:0979 name editor                                    112a:00c0 / 01f5 message boxes
  112a:0329 language select    1dbc:0a37 state write        1dbc:08f6 state read       1dbc:06ab XOR scramble       1dbc:05e8 resource reload
  1dbc:0490 'insert disc' hook of the file-open wrapper      1dbc:008d frame box      2315:0031/0006/0191/0114/022d the file wrappers (on top of tools/dos_vfs.py)
  1f04:01d4 voice stop, 1f04:000b EMS pages, 1fb1:007c / 00b5 sample stop / playing (at software-interrupt level)
Outside routines are logged as (name, args...) exactly like the rig's stubs; DOS calls are logged by the VDos object (same list). Input is scripted like in Step 31.
Wrong versions are selected by `mut` (self-test)."""
import struct
from input_model import s16, u16
from screens_model import Screens, Hang
import screens_common as SC

SIG = b'NED\0'
NSLOT, SLOTLEN = 10, 0x1E
STATE_LO, STATE_HI = 0x2DEE, 0x3D2C            # the saved game block of the data segment (3902 bytes)
STATE_LEN = (STATE_HI - STATE_LO) // 2 * 2
YES_KEY = {0: 0x18, 1: 0x15, 2: 0x1F, 3: 0x24, 4: 0x1F}
YES_KEY_MUT = {0: 0x18, 1: 0x15, 2: 0x1F, 3: 0x24, 4: 0x24}
XBUF_SEG = 0x6000


class Exit(Exception): pass


def sx8(v): return (v - 0x100 if v & 0x80 else v) & 0xFFFF           # CBW before the push


class Menus(Screens):
    def __init__(self, ds, script, vdos, rets=None, mut=0, limit=2500, drive0=0):
        super().__init__(ds, script, rets, mut, limit)
        self.dos = vdos; vdos.log = self.log
        self.far = {sg: bytearray(0x1000) for sg in (0x6000, 0x7000, 0x7100, 0x7200)}     # far memory the tests point DS pointers at (replaced by the test)
        self.xbuf = self.far[0x6000]                 # the far buffer DS:60CC (the test points it at 6000:0)
        self.int_ret = {}                            # scripted answers: 'playing'
        self.loc_ret = {}

    # ----- outside calls with a return value taken from the script (same order as the rig's stubs)
    def sig(self): return self.cstr(self.w(0x548))          # DS:548 = far pointer to the file signature "NED" (DS:9C8)

    def far_peek(self, off, seg): return self.far[seg][off & 0xFFFF] if seg in self.far else 0
    def far_copy(self, so, sseg, do, dseg, n):               # 2699:000f (src_off, src_seg, dst_off, dst_seg, count): only far test memory
        src = self.far[sseg]; dst = self.far[dseg]; dst[do:do + n] = src[so:so + n]

    def draw_line(self, a, b, c, d, col): self.c('draw_line', a & 0xFFFF, b & 0xFFFF, c & 0xFFFF, d & 0xFFFF, col)
    def fill_rect(self, a, b, c, d, col): self.c('fill_rect', a & 0xFFFF, b & 0xFFFF, c & 0xFFFF, d & 0xFFFF, col)
    def outline(self, a, b, c, d, col): self.c('rect_outline', a & 0xFFFF, b & 0xFFFF, c & 0xFFFF, d & 0xFFFF, col)
    def menu_text(self, ident):
        self.c('menu_text', ident, self.w(0x60D0), self.w(0x60D2)); return SC.menu_text_ptr(ident)
    def width(self, s): return SC.width_of(bytes(s))
    SUB = {'f0cac': 'save_screen', 'f109f': 'load_screen', 'f17d6': 'options_screen', 'f1dbc_0174': 'quit_screen'}

    def ret(self, name, *a):                                 # the main menu of Step 31 calls its four entries through ret(): here they are the real models
        if name in self.SUB: return getattr(self, self.SUB[name])()
        return super().ret(name, *a)

    def ret2(self, name, *a):
        self.c(name, *a); return self.rets[name].pop(0) if self.rets.get(name) else (0, 0)
    def exit_game(self, code): self.c('exit', code); raise Exit()

    # ----- the sample / voice / EMS leaves at INT level (sound.md: INT F1h; EMS INT 67h)
    def sample_stop(self):                                   # 1fb1:007c
        if self.w(0x4664) != 0: self.c('int', 0xF1, 0x08)
    def play_once(self, off, seg):                           # 1fb1:0036
        if self.w(0x4664) != 0: self.c('int', 0xF1, 6, 1, seg & 0xFFFF, off & 0xFFFF)
    def sample_playing(self):                                # 1fb1:00b5: returns the driver's answer (scripted)
        if self.w(0x4664) == 0: return 0
        self.c('int', 0xF1, 0x0E); return self.loc_ret['playing'].pop(0) if self.loc_ret.get('playing') else 0
    def ems(self, page, log_page):                           # 2238:005b: INT 67h AH=44h
        self.c('int', 0x67, 0x44, page & 0xFF, log_page & 0xFFFF, self.w(0x5E16))
    def ems4(self, a, b, c, d):                              # 1f04:000b
        for p, l in enumerate((a, b, c, d)): self.ems(p, l)
    def voice_stop(self):                                    # 1f04:01d4
        self.sample_stop(); self.sb(0x3D2A, 0); self.sw(0x427E, 0)
        if self.b(0x568) == 2 and self.w(0x3D62) == 0: self.sw(0x3D50, 0); self.sw(0x60C4, 0)
        self.sb(0x4626, 0); self.sb(0x608A, 0)
    def sound_stop(self):                                    # 112a:001c on the leaves above
        self.sample_stop()
        while True:
            if self.sample_playing() == 0: break
        self.sw(0x420C, 0xFFFF); self.voice_stop(); self.ems4(0x15, 0x16, 0x17, 0x18)
        self.sw(0x5DB4, self.w(0x5E10)); self.sw(0x5DB6, self.w(0x5E12))

    # ----- the file wrappers 2315:xxxx on the DOS calls
    def f_open_entry(self, off, mode): return self.f_open(self.cstr(off), mode)

    def f_open(self, path, mode):                            # 2315:0031 -> handle (0 = failure)
        d = self.dos; mode &= 0xFFFF; path = path.decode('latin-1') if isinstance(path, bytes) else path
        if mode == 0x3EE:
            c, a, _ = d.create(path, 0)
            if c: self.sw(0x59FE, a); return 0
            return a
        al = 2 if mode == 0x4D2 else 0
        while True:
            c, a, _ = d.open(path, al)
            if not c: return a
            self.sw(0x59FE, a)
            if self.w(0x59F8) == 0 and self.w(0x59FA) == 0: return 0
            self.sb(0x59FC, d.get_drive() & 0xFF)
            d.set_drive(0); c, a, _ = d.open(path, 0)
            if not c: return a
            d.log.append(('int11',))
            if (d.equip & 0xC0) and self.mut != 11:
                d.set_drive(1); c, a, _ = d.open(path, 0)
                if not c: return a
            d.set_drive(self.b(0x59FC))
            if self.mut == 20: pass
            r = self.disc_hook(path)
            if r == 0: return 0
            al = 0                                           # the retry restarts at the read-only open (2315:0045)

    def f_seek(self, h, off, whence_minus1):                 # 2315:0006 (only the DOS call matters here)
        c, a, d = self.dos.seek(h, (whence_minus1 + 1) & 0xFF, off); return 0xFFFFFFFF if c else 0

    def f_read(self, h, n):                                  # 2315:0191 -> bytes (chunks of 0xBB80)
        out = bytearray(); left = n
        while True:
            k = min(left, 0xBB80); left -= k
            c, a, _, data = self.dos.read(h, k)
            if c: return bytes(), 0
            out += data
            if a != k or left == 0: break
        return bytes(out), len(out)

    def f_write(self, h, data):                              # 2315:0114
        total = 0; pos = 0; left = len(data)
        while True:
            k = min(left, 0xBB80); left -= k
            c, a, _ = self.dos.write(h, data[pos:pos + k])
            if c: return 0
            total += a; pos += k
            if a != k or left == 0: break
        return total

    def f_close(self, h): self.dos.close(h)

    # ----- 1dbc:0490 'insert disc' hook: called by f_open after every failed open (with the path)
    def disc_hook(self, path):
        if self.w(0x461E) == 0:
            self.sw(0x461E, 1); self.c('cd_recheck'); self.sb(0x4280, 0xFF); return 1 if self.mut != 10 else 0
        self.sw(0x461E, 0)
        save = (self.w(0x59F0), self.w(0x59F2)); self.sw(0x59F0, self.w(0x59F4)); self.sw(0x59F2, self.w(0x59F6))
        self.frame_box(0x6E, 0x55, 0xD2, 0x73, 0x9C)
        self.colour(0)
        p = self.menu_text(1)
        self.c('draw_string', 0x78, 0x5A, self.w(0x59F4), self.w(0x59F6), self.cstr(p))
        self.c('draw_string', 0x86, 0x68, self.w(0x59F4), self.w(0x59F6), path if isinstance(path, bytes) else path.encode('latin-1'))
        self.sw(0x59F0, save[0]); self.sw(0x59F2, save[1])
        self.sb(0x5A06, 0)
        while True:
            self.poll()
            if self.b(0x5A06) != 0: break
        if self.b(0x5A06) == 1: self.quit_screen()
        while True:
            self.poll()
            if self.b(0x5A06) == 0: break
        return 1

    def frame_box(self, x0, y0, x1, y1, col):                # 1dbc:008d
        self.draw_line(x0, y0, x1, y0, 0x97); self.draw_line(x1, y0, x1, y1, 0x97); self.draw_line(x0, y0, x0, y1, 0x97)
        self.draw_line(x0 + 1, y0 + 1, x1 - 2, y0 + 1, 0x9F); self.draw_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1, 0x9A)
        self.draw_line(x0 + 1, y0 + 2, x0 + 1, y1 - 1, 0x9E); self.draw_line(x0 + 1, y1, x1 - 1, y1, 0x99)
        self.fill_rect(x0 + 2, y0 + 2, x1 - 2, y1 - 1, col)

    # ----- 112a:00c0 / 01f5 message boxes (text = bytes)
    def box(self, s):
        w = self.width(s); x0 = (s16(0x140 - w) // 2 if (0x140 - w) >= 0 else -((-(0x140 - w)) // 2)) - 10
        x1 = x0 + w + (0x14 if self.mut != 14 else 0x15); y0, y1 = 0x55, 0x73
        self.draw_line(x0, y0, x1, y0, 0x15); self.draw_line(x0, y0, x0, y1, 0x15)
        self.draw_line(x1, y0, x1, y1, 0x11); self.draw_line(x0, y1, x1, y1, 0x11)
        self.fill_rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, 0x13)
        self.colour(0x78); self.text(x0 + 0xB, y0 + 0xB, s, 0x59F0)
        self.colour(0x77); self.text(x0 + 0xA, y0 + 0xA, s, 0x59F0)
        self.c('present'); self.poll()

    def box_wait(self, s):                                   # 112a:00c0
        self.box(s); self.wait_released()
        while True:
            self.poll()
            if self.b(0x5A06) != 0: break
            if self.w(0x5A0C) != 0: break

    def box_nowait(self, s): self.box(s)                     # 112a:01f5: draws, presents, then a 5000-iteration busy loop (no input polled)

    # ----- 112a:0329 language select
    def language_select(self):
        lang = self.w(0x564)
        if self.b((0x6F3 + lang) & 0xFFFF) == 0:
            self.sw(0x564, self.w(0x5C4)); return
        self.sw(0x5A20, 0 if lang == 0 else 1); self.sw(0x3D50, 0); self.sb(0x4626, 0)
        self.m[0x42CE] = self.b((0x6F3 + lang) & 0xFFFF) ^ (1 if self.mut == 13 else 0)              # DS:423A = far pointer to the language letter of the file-name template (value checked in the test)
        self.c('load_table', self.w(0x60D0), self.w(0x60D2), 0, 0x3E8, 0)
        self.c('load_table', self.w(0x60C8), self.w(0x60CA), 1, 0x898, 0)

    # ----- 112a:0716 slot scan: returns 0xFFFF (no drive B), or bit 0 = at least one valid file
    def slot_path(self, i):
        p = bytearray(self.cstr(0x5A2)); p[0] = (self.b(0x5A0) + 0x41) & 0xFF
        idx = self.w(0x5C2)
        if idx < len(p): p[idx] = (i + 0x30) & 0xFF
        return bytes(p)

    def slot_scan(self):
        ret = 0; self.sw(0x59FA, 0); self.sw(0x59F8, 0)
        if self.w(0x5A0) == 1 and (self.dos.equip & 0xC0) == 0:
            ret = 0xFFFF
        else:
            for i in range(NSLOT):
                self.set_path(i)
                h = self.f_open(self.cstr(0x5A2), 0x3ED)
                if h == 0: continue
                n = len(self.sig()) + 1
                data, got = self.f_read(h, n)
                base = 0x5C6 + i * SLOTLEN
                self.m[base:base + len(data)] = data
                if bytes(self.m[base:base + 4]) == b'NED\0' or self.mut == 4:
                    data, got = self.f_read(h, SLOTLEN); self.m[base:base + len(data)] = data; ret |= 1
                else:
                    self.m[base] = 0
                self.f_close(h)
        self.sw(0x59FA, 0x1DBC); self.sw(0x59F8, 0x490)
        return ret

    def set_path(self, i):
        self.sb(0x5A2, self.b(0x5A0) + 0x41); self.m[(self.w(0x5C2) + 0x5A2) & 0xFFFF] = (i + 0x30) & 0xFF

    def strcmp(self, off, sig):                              # 268d:0009 on a DS string vs a bytes object: 0 if equal
        a = self.cstr(off); return 0 if a == sig else 1

    # ----- 112a:084d slot list
    def slots_draw(self, sel, mode):
        self.draw_el(0xE if mode == 0 else 0xF, 0, 0)
        for i in range(10):
            base = 0x5C6 + i * SLOTLEN; s = self.cstr(base)
            self.colour(0x78); w = self.width(s); x = ((0x87 - w) & 0xFFFF) >> 1
            self.text(x + 0x5F + 1, 0xC * i + 0x40 + 1, s, 0x59F0)
            self.colour(0x77); self.text(x + 0x5F, 0xC * i + 0x40, s, 0x59F0)
        self.outline(0x5F - 2, 0xC * sel + 0x40 - 2, 0x5F + 0x8A, 0xC * sel + 0x40 + 9, 0x77)

    # ----- 112a:0979 name editor (key, slot) -> 1 accepted, 0 cancelled
    def edit_name(self, key, slot):
        base = 0x5C6 + slot * SLOTLEN; res = 0; ln = 0
        saved = bytes(self.m[base:base + SLOTLEN]); self.m[base] = 0
        TAB = bytes(self.m[0x57C:0x57C + 0x24])
        while True:
            self.fill_rect(0x5E, 0xC * slot + 0x3F, 0xE8, 0xC * slot + 0x48, 0x13)
            s = self.cstr(base)
            self.colour(0x78); w = self.width(s); x = ((0x87 - w) & 0xFFFF) >> 1
            self.text(x + 0x5F + 1, 0xC * slot + 0x40 + 1, s, 0x59F0)
            self.colour(0x77); self.text(x + 0x5F, 0xC * slot + 0x40, s, 0x59F0)
            self.c('present'); self.poll()
            if key == 0x1C or (self.w(0x5A0C) & 2):
                self.m[base + ln] = 0; res = 1; break
            if key == 1 or (self.w(0x5A0C) & 1):
                self.m[base:base + SLOTLEN] = saved; res = 2; break
            if key == 0x0E and ln > 0:
                ln -= 1; self.m[base + ln] = 0; self.wait_released()
            if self.b(0x5A06) == 0x39:
                if self.width(self.cstr(base)) < 0x82:
                    self.m[base + ln] = 0x20; ln += 1; self.m[base + ln] = 0; self.wait_released()
            for i in range(0x24):
                tv = TAB[i] if TAB[i] < 0x80 else TAB[i] - 0x100
                if tv != s16(key): continue
                if ln >= 0x1D: continue
                if self.width(self.cstr(base)) >= 0x80: continue
                if i < 0x1A:
                    if i in (0x18, 0x19) and self.w(0x564) == 3 and self.mut != 9: ch = 0x5A if i == 0x18 else 0x59
                    else: ch = 0x41 + i
                else: ch = i + 0x16
                self.m[base + ln] = ch; ln += 1; self.m[base + ln] = 0; self.wait_released()
            key = self.b(0x5A06)
        self.wait_released()
        return 2 - res

    # ----- 112a:0569 restore by depth is inherited (Screens.restore_bg)

    # ----- shared arrow handling of the slot lists (save / load)
    def slot_arrows(self, hit, skip_empty):
        w = self.w
        if self.b(0x5A04) & 2:
            self.slot_down(hit, skip_empty)
        if self.b(0x5A04) & 1:
            self.slot_up(hit, skip_empty)

    def rect(self, i, k): return self.w((0x7E4 + 10 * i + 2 * k) & 0xFFFF)

    def slot_down(self, hit, skip_empty):
        w = self.w
        if not skip_empty:
            if s16(w(0x560)) < 9:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) + (self.rect(hit + 1, 1) - self.rect(hit, 1)) + (1 if self.mut == 12 else 0))
                self.sw(0x560, w(0x560) + 1)
            else:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) - (w(0x840) - w(0x7E6)))
                self.sw(0x560, 0)
            return hit
        first = True
        while True:
            if s16(w(0x560)) < 9:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) + (self.rect(hit + 1, 1) - self.rect(hit, 1)))
                self.sw(0x560, w(0x560) + 1)
            else:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) - (w(0x840) - w(0x7E6)))
                self.sw(0x560, 0)
            hit = w(0x560)
            if self.m[(0x5C6 + hit * SLOTLEN) & 0xFFFF] != 0: return hit

    def slot_up(self, hit, skip_empty):
        w = self.w
        first = True
        while True:
            if s16(w(0x560)) > 0:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) - (self.rect(hit, 1) - self.rect(hit - 1, 1)))
                self.sw(0x560, w(0x560) - 1)
            else:
                if w(0x560) == hit: self.sw(0x5A16, w(0x5A16) + (w(0x840) - w(0x7E6)))
                self.sw(0x560, 9)
            if not skip_empty: return hit
            hit = w(0x560)
            if self.m[(0x5C6 + hit * SLOTLEN) & 0xFFFF] != 0: return hit

    # ----- state serialisation
    def xor_scramble(self, buf, n):                          # 1dbc:06ab
        v = 5
        for i in range(n & 0xFFFF):
            buf[i] ^= v & 0xFF; v += (5 if self.mut != 2 else 4)

    def state_write(self, h):                                # 1dbc:0a37 -> 1 if everything was written
        self.c('free_c')
        n = STATE_LEN; self.xbuf[0:n] = self.m[STATE_LO:STATE_LO + n]
        if self.mut != 1: self.xor_scramble(self.xbuf, n)
        got = self.f_write(h, bytes(self.xbuf[:n]))
        return 1 if got == n else 0

    def state_read(self, h):                                 # 1dbc:08f6
        self.c('clear_work'); self.c('present'); self.poll(); self.sample_stop()
        self.c('f18dd_0125'); self.sb(0x2E5F, 0xFF); self.c('free_a'); self.c('free_b')
        n = STATE_LEN
        data, got = self.f_read(h, n)
        self.xbuf[0:len(data)] = data
        if got != n: self.exit_game(0xD)
        self.xor_scramble(self.xbuf, n)
        self.m[STATE_LO:STATE_LO + n] = self.xbuf[:n]
        self.c('chapter_files', self.w(0x2DF2), self.w(0x2DF8))
        self.sw(0x3D30, 1); self.c('scene_script'); self.c('load_bg_img'); self.reload_slots(); self.sw(0x3D30, 0)
        self.c('scale_palette', self.w(0x5E76), self.w(0x5E78), self.w(0x5E5E), self.w(0x5E60), self.b(0x2E06), 0x100)
        self.c('set_palette', self.w(0x5E5E), self.w(0x5E60))
        if self.w(0x2E2C) != 0: self.c('red_palette', self.w(0x2E2C))
        self.c('music_cmd', self.w(0x2E0E), 0, 0x2000)
        return 1

    def reload_slots(self):                                  # 1dbc:05e8: 20 records of 6 bytes at DS:3286
        for i in range(20):
            r = 0x3286 + 6 * i
            if self.b(r) == 0 and (self.w(r + 2) | self.w(r + 4)) != 0:
                dx, ax = self.ret2('load_slot_a', self.w(0x422E), self.w(0x4230), sx8(self.b(r + 1)))                       # 168f:0410 (name far ptr, number)
            else:
                dx, ax = self.ret2('load_slot_b', sx8(self.b(r)))                                                             # 168f:03c6
            self.sw(r + 2, ax); self.sw(r + 4, dx)

    # ----- 112a:0cac save screen
    def save_screen(self):
        w = self.w
        res = 0; self.sw(0x5DAE, w(0x5DAE) + 1); self.wait_released()
        n = self.slot_scan()
        if n == 0xFFFF:
            self.box_wait(self.cstr(self.menu_text(8)))
            if w(0x3D4A) != 0: self.quit_screen()
            self.restore_bg(7); self.sw(0x5DAE, w(0x5DAE) - 1); return 0
        sel = w(0x560)
        self.sw(0x5A14, (self.rect(sel, 0) + self.rect(sel, 2)) >> 1 if False else ((s16(self.rect(sel, 0)) + s16(self.rect(sel, 2))) >> 1) & 0xFFFF)
        self.sw(0x5A16, ((s16(self.rect(sel, 1)) + s16(self.rect(sel, 3))) >> 1) & 0xFFFF)
        key = 0; hit = 0
        while res == 0:
            hit = self.hit(w(0x5A14), w(0x5A16), 0x7E4, 10, 0xFFFF)
            if hit != 0xFFFF: self.sw(0x560, hit)
            self.slots_draw(w(0x560), 0); self.c('present'); self.poll()
            if w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0: continue
            key = 0
            if w(0x5A0C) & 1: key = 1
            elif w(0x5A0C) & 2 and hit != 0xFFFF and s16(hit) >= 0: key = 0x1C
            if key == 0:
                key = self.b(0x5A06); TAB = self.m[0x57C:0x57C + 0x1A]
                for i in range(0x1A):
                    tv = TAB[i] if TAB[i] < 0x80 else TAB[i] - 0x100
                    if tv == key:
                        if self.edit_name(key, w(0x560)) != 0: key = 0x1C
            if key == 0x1C:
                slot = w(0x560)
                if self.b(0x5C6 + slot * SLOTLEN) == 0:
                    self.c('puts', b'\x07')
                else:
                    self.sw(0x3D50, 0); self.sb(0x4626, 0); self.sw(0x3D46, 0); self.set_path(slot & 0xFF)
                    self.voice_stop()
                    h = self.f_open(self.cstr(0x5A2), 0x3EE)
                    if h == 0:
                        self.box_wait(self.cstr(self.menu_text(8)))
                        if self.mut == 17: continue
                    else:
                        self.f_write(h, self.sig() + (b'\0' if self.mut != 3 else b''))
                        self.f_write(h, bytes(self.m[0x5C6 + slot * SLOTLEN:0x5C6 + slot * SLOTLEN + SLOTLEN]))
                        self.f_write(h, bytes(self.m[0x55C:0x55C + 0x1E]))
                        self.state_write(h); self.f_close(h)
                        self.box_nowait(self.cstr(self.menu_text(0x13)))
                    res = 1
            if key == 1: res = 2
            if self.b(0x5A04) & 2: self.slot_down(hit, False)
            if self.b(0x5A04) & 1: self.slot_up(hit, False)
            self.wait_released()
        self.wait_released(); res = 2 - res
        if res == 0: self.restore_bg(7)
        else: self.c('load_bg')
        self.sw(0x5DAE, w(0x5DAE) - 1); return res

    # ----- 112a:109f load screen (labels follow the assembly: LOOP 1103, OPEN 1268, AFTER 13c2, EXIT 14fa)
    def load_screen(self):
        w = self.w
        res = 0; key = 0; hit = 0                                    # [bp-0x12], [bp-0xa], [bp-8]: the last two are uninitialised in the assembly (the test zeroes the stack)
        self.sound_stop(); self.sw(0x5DAE, w(0x5DAE) + 1); self.wait_released()
        n = self.slot_scan(); state = 'LOOP'
        if s16(n) < 1:
            res = 2; self.box_wait(self.cstr(self.menu_text(7)))
            if w(0x3D4A) == 0: return self._load_exit(res)
            self.m[0x5A2:0x5A2 + 9] = b'init.sav\0'; state = 'OPEN'
        while True:
            if state == 'LOOP':
                hit = self.hit(w(0x5A14), w(0x5A16), 0x7E4, 10, 0xFFFF)
                if hit != 0xFFFF and self.b(0x5C6 + hit * SLOTLEN) != 0: self.sw(0x560, hit)
                self.slots_draw(w(0x560), 1); self.c('present'); self.poll()
                if w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0: continue
                key = 0
                if w(0x5A0C) & 1: key = 1
                elif w(0x5A0C) & 2 and hit != 0xFFFF and s16(hit) >= 0 and self.b(0x5C6 + hit * SLOTLEN) != 0: key = 0x1C
                if key == 0: key = self.b(0x5A06)
                if key == 0x1C and self.b(0x5C6 + w(0x560) * SLOTLEN) != 0:
                    self.c('clear_work'); self.c('present'); self.poll()
                    if w(0x566) == 1:
                        self.far_copy(w(0x5D96), w(0x5D98), w(0x5E76), w(0x5E78), 0x300)
                        self.far_copy(w(0x5D96), w(0x5D98), w(0x5E5E), w(0x5E60), 0x300)
                        self.c('set_palette', w(0x5E76), w(0x5E78)); self.sw(0x566, 0)
                    self.sw(0x3D50, 0); self.sb(0x4626, 0); self.sw(0x3D46, 0); self.set_path(w(0x560) & 0xFF)
                    state = 'OPEN'
                else: state = 'AFTER'
            if state == 'OPEN':
                h = self.f_open(self.cstr(0x5A2), 0x3ED)
                if h == 0: res = 1
                else:
                    self.sw(0x5C4, w(0x564))
                    data, _ = self.f_read(h, len(self.sig()) + 1)
                    loc = bytearray(6); loc[:len(data)] = data
                    if bytes(loc[:4]) != b'NED\0':
                        self.box_wait(self.cstr(self.menu_text(1))); return self._load_exit(res if self.mut != 5 else 0)
                    d2, _ = self.f_read(h, SLOTLEN); b0 = 0x5C6 + w(0x560) * SLOTLEN; self.m[b0:b0 + len(d2)] = d2
                    d3, _ = self.f_read(h, 0x1E); self.m[0x55C:0x55C + len(d3)] = d3
                    self.state_read(h)
                    if w(0x566) == 1: self.sw(0x566, 0)
                    self.f_close(h); (self.language_select() if self.mut != 16 else None); self.sw(0x420C, 0xFFFF); self.sample_stop(); self.voice_stop()
                    self.ems(0, 0); self.ems(1, 1); self.ems(2, 2); self.ems(3, 3); self.c('voice_init')
                    res = 1
                state = 'AFTER'
            if state == 'AFTER':
                if key == 1:
                    if w(0x3D4A) != 0: self.quit_screen()
                    else: res = 2
                if self.b(0x5A04) & 2: hit = self.slot_down(hit, True)
                if self.b(0x5A04) & 1: hit = self.slot_up(hit, True)
                self.wait_released()
                if res != 0: break
                state = 'LOOP'
        return self._load_exit(res)

    def _load_exit(self, res):
        w = self.w
        self.wait_released(); res = 2 - res
        if res == 0: self.restore_bg(8)
        else: self.c('load_bg')
        self.sw(0x5DAE, w(0x5DAE) - 1); return res

    # ----- 112a:1527 options drawing
    def options_draw(self, sel, v1, v2, v3, v4, z, lang, anim):
        w = self.w; sel, v1, v2, v4, anim = s16(sel), s16(v1), s16(v2), s16(v4), s16(anim)
        self.draw_el(0x19, 0, 0)
        if sel not in (5, 6): self.draw_el(0x1C, 0x6B, 0x14 * sel + 0x41)
        else: self.outline(w(0x898), w(0x89A), w(0x89C), w(0x89E), 0x77)
        self.draw_el(0x1B, 4 * v1 + 0x80, 0x46)
        self.draw_el(0x1B, 4 * v2 + 0x80, 0x46 + 0x14)
        self.draw_el(0x1B, 4 * v4 + 0x80, 3 * 0x14 + 0x46)
        self.draw_el(lang + 0x20, 0x81, 0x9D)
        if v1 == 0: self.draw_el(0x37, 0, 0)
        if 0 < v1 < 8: self.draw_el(0x47 if anim < 0x10 else 0x48, 0, 0)
        if v1 >= 8: self.draw_el(0x49 if anim < 0x10 else 0x4A, 0, 0)
        if z == 0 and False: pass
        # the item picture routine 112a:03a1 (id, 0, 0, anim, DS:5DAA, DS:5DAC)
        if v2 == 0: self.c('verb_item', 1, 0, 0, anim & 0xFFFF, w(0x5DB4), w(0x5DB6))
        elif v2 < 7: self.c('verb_item', 2, 0, 0, anim & 0xFFFF, w(0x5DB4), w(0x5DB6))
        else: self.c('verb_item', 3, 0, 0, anim & 0xFFFF, w(0x5DB4), w(0x5DB6))
        self.draw_el(self.b(0x568) + 0x4F, 0, 0)
        if v4 < 5: self.draw_el(0x4B, 0, 0)
        if 5 <= v4 < 10: self.draw_el(0x4C, 0, 0)
        if v4 >= 10: self.draw_el(0x4D, 0, 0)

    def idiv(self, a, b):                                    # signed 16-bit idiv (truncates toward zero)
        a, b = s16(a), s16(b); q = abs(a) // abs(b); return -q if (a < 0) != (b < 0) else q

    # ----- 112a:17d6 options screen
    def options_screen(self):
        w = self.w
        res = 0; sel = w(0x6FA); lim = 5; anim = 0; flag3 = 1
        v1 = self.idiv(w(0x2E0E), 8); v2 = self.idiv(w(0x2E10), 8); v3 = (2 - w(0x2E18)) & 0xFFFF; v4 = w(0x2E12)
        drive = w(0x5A0); lang = w(0x564); drive0 = drive
        self.sw(0x5DAE, w(0x5DAE) + 1)
        self.wait_released()
        while res == 0:
            hit = self.hit(w(0x5A14), w(0x5A16), 0x85C, 13, 0xFFFF)
            if hit != 0xFFFF: sel = hit
            if s16(sel) >= 0x1E: sel = (sel - 0x1E) & 0xFFFF
            self.c('music_cmd', (v1 << 3) & 0xFFFF, 0, 0x2000)
            anim += 1
            if anim == 0x20: anim = 0
            self.options_draw(sel, v1, v2, v3, v4, 0, lang, anim)
            self.c('present'); self.poll()
            if w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0: continue
            key = 0
            if w(0x5A0C) & 1: key = 1
            elif (w(0x5A0C) & 2) and hit != 0xFFFF:
                x = min(max(s16(w(0x5A14)), 0x7F), 0xBD)
                h = s16(hit)
                if h == 6: key = 0x1C
                elif h > 6:
                    c = h - 0x1E
                    if 0 <= c <= 4:
                        if c == 0: v1 = 8
                        elif c == 1: v2 = 8
                        elif c == 2: self.sb(0x568, self.b(0x568) + 1); self.sb(0x568, 0) if self.b(0x568) > 2 else None
                        elif c == 3: v4 = 8
                        else:
                            while True:
                                lang += 1
                                if lang == 5: lang = 0
                                if self.b((0x6F3 + lang) & 0xFFFF) != 0: break
                elif 0 <= h <= 4:
                    if h == 0: flag3 = 0; v1 = self.idiv(x - 0x7F, 4)
                    elif h == 1: flag3 = 0; v2 = self.idiv(x - 0x7F, 4)
                    elif h == 2: self.sb(0x568, self.b(0x568) + 1); self.sb(0x568, 0) if self.b(0x568) > 2 else None
                    elif h == 3: flag3 = 0; v4 = self.idiv(x - 0x7F, 4)
                    else:
                        while True:
                            lang += 1
                            if lang == 5: lang = 0
                            if self.b((0x6F3 + lang) & 0xFFFF) != 0: break
            if key == 0: key = self.b(0x5A06)
            if key == 0x1C and (sel in (5, 6) if self.mut != 15 else sel == 5): res = 1
            if key == 1: res = 2
            R = lambda i, k: w(0x85C + 10 * i + 2 * k)
            if self.b(0x5A04) & 2:
                if s16(sel) < lim:
                    if hit == sel or (sel + 0x1E) & 0xFFFF == hit:
                        self.sw(0x5A16, w(0x5A16) + (R(sel + 1, 1) - R(sel, 1)))
                        if s16(R(sel + 1, 2)) < s16(w(0x5A14)): self.sw(0x5A14, R(sel + 1, 2))
                        if s16(R(sel + lim + 2, 0)) > s16(w(0x5A14)): self.sw(0x5A14, R(sel + lim + 2, 0))
                    sel += 1
                else:
                    if hit == sel or (sel + 0x1E) & 0xFFFF == hit:
                        self.sw(0x5A16, w(0x5A16) - (R(lim, 1) - w(0x85E)))
                        if s16(w(0x5A14)) > s16(w(0x860)): self.sw(0x5A14, w(0x860))
                        if s16(R(lim + 1, 0)) > s16(w(0x5A14)): self.sw(0x5A14, R(lim + 1, 0))
                    sel = 0
            if self.b(0x5A04) & 1:
                if s16(sel) > 0:
                    if hit == sel or (sel + 0x1E) & 0xFFFF == hit:
                        self.sw(0x5A16, w(0x5A16) - (R(sel, 1) - R(sel - 1, 1)))
                        if s16(R(sel - 1, 2)) < s16(w(0x5A14)): self.sw(0x5A14, R(sel - 1, 2))
                        if s16(R(sel + lim, 0)) > s16(w(0x5A14)): self.sw(0x5A14, R(sel + lim, 0))
                    sel -= 1
                else:
                    if hit == sel or (sel + 0x1E) & 0xFFFF == hit:
                        self.sw(0x5A16, w(0x5A16) + (R(lim, 1) - w(0x85E)))
                        if s16(R(lim, 2)) < s16(w(0x5A14)): self.sw(0x5A14, R(lim, 2))
                        if s16(R(2 * lim + 1, 0)) > s16(w(0x5A14)): self.sw(0x5A14, R(2 * lim + 1, 0))
                    sel = lim
            kr, kl = self.b(0x5A04) & 8, self.b(0x5A04) & 4
            if kr and sel == 0 and s16(v1) < 15: flag3 = 0; v1 += 1
            if kl and sel == 0 and s16(v1) > 0: flag3 = 0; v1 -= 1
            if kr and sel == 1 and s16(v2) < 15: flag3 = 0; v2 += 1
            if kl and sel == 1 and s16(v2) > 0: flag3 = 0; v2 -= 1
            if sel == 2 and (kr or kl):
                self.sb(0x568, self.b(0x568) + 1)
                if self.b(0x568) > 2: self.sb(0x568, 0)
            if kr and sel == 3 and s16(v4) < 15: flag3 = 0; v4 += 1
            if kl and sel == 3 and s16(v4) > 0: flag3 = 0; v4 -= 1
            if kr and sel == 4 and s16(lang) < 4:
                while True:
                    lang += 1
                    if lang == 5: lang = 0
                    if self.b((0x6F3 + lang) & 0xFFFF) != 0: break
            if kl and sel == 4 and s16(lang) > 0:
                while True:
                    if lang == 0: lang = 5
                    lang -= 1
                    if self.b((0x6F3 + lang) & 0xFFFF) != 0: break
            if flag3 == 1: self.wait_released()
            else: flag3 = 1
        self.wait_released(); res = 2 - res
        self.sw(0x6FA, sel)
        if res == 0 and self.mut == 7: self.sw(0x2E12, v4)
        if res == 0: self.restore_bg(9)
        else:
            self.sw(0x2E0E, v1 << (3 if self.mut != 6 else 2)); self.sw(0x2E10, v2 << 3); self.sw(0x2E18, 2 - v3); self.sw(0x2E12, v4); self.sw(0x5A0, drive); self.sw(0x564, lang)
            self.language_select(); self.c('music_cmd', w(0x2E0E), 0, 0x2000)
            if drive != drive0: self.restore_bg(9); res = 0
            else: self.c('load_bg')
        self.sw(0x5DAE, w(0x5DAE) - 1); return res

    # ----- 1dbc:0174 quit confirmation: returns 0 (or never returns: the game ends)
    def quit_screen(self):
        w = self.w
        flag = 0; x0, y0, x1, y1 = 0x57, 0x52, 0xE5, 0x7E; hit = 0xFFFF
        self.sw(0x5DAE, w(0x5DAE) + 1); self.wait_released()
        self.c('cursor_shape', 1, 0, 0); self.c('cursor', 0, 0)
        p = self.menu_text(0); s = self.cstr(p); wd = self.width(s)
        tx = ((x1 - x0 - wd) & 0xFFFF) >> 1; ty = ((y1 - y0 - 8) & 0xFFFF) >> 1; sel = 1
        while True:
            self.draw_el(w(0x564) + 0x5E, 0, 0)
            self.colour(0x78); self.text(x0 + tx + 1, y0 + ty + 1, s, 0x59F0)
            self.colour(0x77); self.text(x0 + tx, y0 + ty, s, 0x59F0)
            if self.b(0x5DA8) == 1: hit = self.hit(w(0x5A14), w(0x5A16), 0x460A, 2, 0xFFFF)
            if hit != 0xFFFF: sel = hit
            r = 0x460A + 10 * (sel & 0xFFFF)
            self.outline(w(r), w(r + 2), w(r + 4), w(r + 6), 0x77)
            self.c('present'); self.poll()
            if flag == 1: self.wait_released(); flag = 0
            if w(0x5A0C) == 0 and self.b(0x5A06) == 0 and self.b(0x5A04) == 0: continue
            key = 0
            if w(0x5A0C) & 1: key = 1
            elif w(0x5A0C) & 2:
                if sel == 0:
                    if w(0x564) <= 4: key = (YES_KEY if self.mut != 8 else YES_KEY_MUT)[w(0x564)]
                elif sel == 1: key = 0x31
            if key == 0: key = self.b(0x5A06)
            lang = w(0x564)
            if (key == 0x18 and lang == 0) or (key == 0x15 and lang == 1) or (key == 0x1F and lang == 2) or (key == 0x24 and lang == 3) or (key == 0x1F and lang == 4) or (key == 0x1C and sel == 0):
                self.exit_game(1)
            if key == 0x31 or key == 1 or (key == 0x1C and sel == 1): break
            if not (self.b(0x5A04) & 0xF) and key != 0x0F: continue
            flag = 1; sel = 1 if sel == 0 else 0
            if self.b(0x5DA8) != 1 or hit == 0xFFFF: continue
            r = 0x460A + 10 * sel
            self.sw(0x5A14, (s16(w(r + 4)) + s16(w(r))) >> 1); self.sw(0x5A16, (s16(w(r + 2)) + s16(w(r + 6))) >> 1)
        self.restore_bg(0xA); self.sw(0x5DAE, w(0x5DAE) - 1); return 0

