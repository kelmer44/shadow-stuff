#!/usr/bin/env python3
"""Step 36 (a): Python model, written from the assembly (tools/disasm.py, export/14ce_0524.asm) of the sliding-puzzle screen 14ce:0524, with the callees it reaches
modelled too, because they run for real in the Unicorn test:  memmove 2699:000f, hit test 1f95:000f, is_solved 14ce:044a, slide_row 14ce:0295, slide_column 14ce:0072,
draw_field 14ce:04b5 (+ tile 14ce:0005, finger 14ce:0055), the two clip setters 247b:01b0 / 247b:01c3.
Stand-ins (they log (name, args...)): cursor wrapper, PAK loaders, EMS map, sample stop / play, DOS free, copy_screen, draw_element, present, wait_released.
What the stand-ins change in the data segment (the input words DS:5A0C / 5A06 / 5A04 / 5A14 / 5A16) is scripted and shared with the real run (`Script`).
The real routine never ends by itself unless input arrives: the run stops after `limit` main-loop presents (class Limit).
MUT=n: deliberate faults (the test must fail)."""
import os, struct
from step35_fx_model import DS, u16, s16

MUT = int(os.environ.get('MUT', '0'))
INIT_BOARD, BOARD, RECTS = 0x09EC, 0x0A34, 0x0A7C
MX, MY = 0x5A14, 0x5A16
BTN, KEY, DIRS = 0x5A0C, 0x5A06, 0x5A04
SEL_X, SEL_Y, CLX, CLY = 0x5DEA, 0x5DEC, 0x5DEE, 0x5DF0
PIC_OFF, PIC_SEG = 0x5DF2, 0x5DF4
SND_OFF, SND_SEG = 0x5E7E, 0x5E80
BG_OFF, BG_SEG, WORK_OFF, WORK_SEG = 0x5E82, 0x5E84, 0x59F0, 0x59F2
SOUND_ON, SOUND_ID = 0x2E10, 0x420C

# jump table at 14ce:0638 -> (selected column DS:5DEA, selected row DS:5DEC) for hot-spot ids 0..19 (None = the cell is not set by that case)
HOT = {0: (1, 0), 1: (2, 0), 2: (3, 0), 3: (4, 0), 4: (5, 1), 5: (5, 2), 6: (5, 3), 7: (5, 4), 8: (1, 5), 9: (2, 5), 10: (3, 5), 11: (4, 5),
       12: (0, 1), 13: (0, 2), 14: (0, 3), 15: (0, 4), 16: (0, 0), 17: (5, 0), 18: (5, 5), 19: (0, 5)}


class Limit(Exception):
    pass


class Script:
    """Scripted input shared by the real stand-ins and the model.  events[k] = (buttons, scancode, direction bits, mouse x, mouse y); one is consumed by every main-loop present;
    when the list is used up the state is 'nothing pressed' (the loop then spins).  The wait-until-released stand-in clears buttons / key / directions."""
    def __init__(self, events, limit):
        self.events = list(events); self.k = 0; self.limit = limit; self.presents = 0
    def on_present(self, ds):
        self.presents += 1
        if self.k < len(self.events):
            b, key, dirs, x, y = self.events[self.k]; self.k += 1
            ds.sw(BTN, b); ds.b[KEY] = key & 0xFF; ds.b[DIRS] = dirs & 0xFF
            if x is not None: ds.sw(MX, x); ds.sw(MY, y)                          # x = None: the cursor stays where it is (the real mouse driver changes it only when the mouse moves)
        else:
            ds.sw(BTN, 0); ds.b[KEY] = 0; ds.b[DIRS] = 0
        if self.presents >= self.limit: raise Limit()
    def on_wait(self, ds):
        ds.sw(BTN, 0); ds.b[KEY] = 0; ds.b[DIRS] = 0


class Sim:
    def __init__(self, ds, script, pak_ret, cov=None):
        self.ds = ds; self.script = script; self.log = []; self.pak_ret = pak_ret; self.cov = cov if cov is not None else {}; self.slides = []
    def call(self, name, *args): self.log.append((name,) + tuple(u16(a) for a in args))
    def hit(self, k): self.cov[k] = self.cov.get(k, 0) + 1
    def script_present(self):            # the present-frame call at the end of the main loop (return address 14ce:075d): the scripted input arrives here
        self.call('present', 0); self.script.on_present(self.ds)
    def wait_released(self):             # 112a:0006 (stand-in): returns once the buttons / keys are up
        self.call('wait_released'); self.script.on_wait(self.ds)


def hit_test(ds, x, y, ptr, n, default):
    if MUT == 37: s16_ = u16
    else: s16_ = s16
    for i in range(n):
        a = ptr + 10 * i
        if s16_(ds.w(a)) > s16_(x): continue                      # x1 > x
        if s16(ds.w(a + 4)) < s16(x): continue                   # x2 < x
        if s16(ds.w(a + 2)) > s16(y): continue
        if s16(ds.w(a + 6)) < s16(y): continue
        return ds.w(a + 8)
    return default


def is_solved(ds):
    n = 0
    for x in range(1, 5):
        for y in range(1, 5):
            if ds.w(BOARD + x * 12 + y * 2) == u16((y - 1) * 4 + x - 1): n += 1
    return 1 if n == 16 else 0


# ---------------- drawing (14ce:0005 / 0055 / 04b5)
def draw_tile(s, x, y, xo, yo):
    ds = s.ds
    v = ds.w(BOARD + u16(x * 12) + u16(y << 1))
    X = u16(u16(u16(x - 1) * 24) + xo + 0x77); Y = u16(u16(u16(y - 1) * 24) + yo + 0x3C)
    s.call('draw_element', v, X, Y, ds.w(PIC_OFF), ds.w(PIC_SEG))


def draw_finger(s):
    ds = s.ds
    s.call('draw_element', 0x12 if MUT != 20 else 0x13, ds.w(CLX), ds.w(CLY), ds.w(PIC_OFF), ds.w(PIC_SEG))


def draw_field(s):
    ds = s.ds
    s.call('copy_screen', ds.w(BG_OFF), ds.w(BG_SEG), ds.w(WORK_OFF), ds.w(WORK_SEG))
    s.call('draw_element', 0x11, 0, 0, ds.w(PIC_OFF), ds.w(PIC_SEG))
    for x in range(1, 5):
        for y in range(1, 5): draw_tile(s, x, y, 0, 0)
    draw_finger(s)


def set_clip_x(ds, a, b): ds.sw(0x196, a); ds.sw(0x198, b)
def set_clip_y(ds, a, b): ds.sw(0x192, a); ds.sw(0x194, b)


def present_slide(s):
    s.call('present', 1)


def slide_row(s, y, d):
    ds = s.ds; y = u16(y)
    if s16(d) == -1:
        ds.sw(BOARD + 0x3C + 2 * y, ds.w(BOARD + 0x0C + 2 * y))      # board[5][y] = board[1][y]
        ofs = 0
        while s16(ofs) < 0x18:
            for x in range(1, 6 if MUT != 30 else 5):
                set_clip_x(ds, 0x78, 0xD7); draw_tile(s, x, y, -ofs if MUT != 27 else ofs, 0)
            set_clip_x(ds, 0, 0x13F); draw_finger(s); present_slide(s); ofs = u16(ofs + 2)
        for x in range(0, 5): ds.sw(BOARD + x * 12 + 2 * y, ds.w(BOARD + (x + 1) * 12 + 2 * y))
        ds.sw(BOARD + 0x3C + 2 * y, ds.w(BOARD + 0x0C + 2 * y))
    if s16(d) == 1:
        ds.sw(BOARD + 2 * y, ds.w(BOARD + 0x30 + 2 * y))                                          # board[0][y] = board[4][y]
        ofs = 0
        while s16(ofs) < 0x18:
            for x in range(0, 5):
                set_clip_x(ds, 0x78, 0xD7); draw_tile(s, x, y, ofs, 0)
            set_clip_x(ds, 0, 0x13F); draw_finger(s); present_slide(s); ofs = u16(ofs + 2)
        for x in range(5, 0, -1): ds.sw(BOARD + x * 12 + 2 * y, ds.w(BOARD + (x - 1) * 12 + 2 * y))
        if MUT != 28: ds.sw(BOARD + 2 * y, ds.w(BOARD + 0x30 + 2 * y))


def slide_column(s, x, d):
    ds = s.ds; x = u16(x); base = BOARD + u16(x * 12)
    if s16(d) == -1:
        ds.sw(base + 10, ds.w(base + 2))                                                          # board[x][5] = board[x][1]
        ofs = 0
        while s16(ofs) < 0x18:
            for y in range(1, 6):
                set_clip_y(ds, 0x3C, 0x9C); draw_tile(s, x, y, 0, -ofs)
            set_clip_y(ds, 0, 0x140 if MUT != 29 else 0x13F); draw_finger(s); present_slide(s); ofs = u16(ofs + 2)
        for y in range(0, 5): ds.sw(base + 2 * y, ds.w(base + 2 * (y + 1)))
        ds.sw(base + 10, ds.w(base + 2))
    if s16(d) == 1:
        ds.sw(base, ds.w(base + 8))                                                               # board[x][0] = board[x][4]
        ofs = 0
        while s16(ofs) < 0x18:
            for y in range(0, 5):
                set_clip_y(ds, 0x3C, 0x9C); draw_tile(s, x, y, 0, ofs)
            set_clip_y(ds, 0, 0x140); draw_finger(s); present_slide(s); ofs = u16(ofs + 2)
        for y in range(5, 0, -1): ds.sw(base + 2 * y, ds.w(base + 2 * (y - 1)))
        ds.sw(base, ds.w(base + 8))


# ---------------- the screen itself
def hot_to_cell(ds, hot):
    """the 21-way switch at 14ce:0638: hot-spot id -> selected cell"""
    if hot < 0: return 'none'
    if hot > 0x14:
        if MUT != 34: ds.sw(SEL_X, 0); ds.sw(SEL_Y, 0)
        return 'high'
    if hot == 0x14:
        ds.sw(SEL_X, u16(u16(ds.w(CLX) - (0x77 if MUT != 15 else 0x78)) // 0x18 + 1)); ds.sw(SEL_Y, u16(u16(ds.w(CLY) - 0x3C) // 0x18 + 1)); return 'grid'
    ds.sw(SEL_X, HOT[hot][0]); ds.sw(SEL_Y, HOT[hot][1]); return 'arrow'


def puzzle_screen(s):
    ds = s.ds; w = ds.w; sw = ds.sw; b = ds.b
    s.call('cursor', 0, 0x40)
    result = 0
    n_ = 0x48 if MUT != 31 else 0x46
    ds.b[BOARD:BOARD + n_] = ds.b[INIT_BOARD:INIT_BOARD + n_]               # memmove(src = 09EC, dst = 0A34, 0x48)
    s.call('pak_load_entry', 0xB4E, 0x27C4, 0x18 if MUT != 24 else 0x19); sw(PIC_OFF, s.pak_ret[0]); sw(PIC_SEG, s.pak_ret[1])
    s.call('sample_stop')
    s.call('ems_map', 0, 1, 2, 3)
    s.call('pak_load_into', 0xB56, 0x27C4, 0x4B, w(SND_OFF), w(SND_SEG))
    sw(SOUND_ID, 0x4B if MUT != 25 else 0x4A); sw(SEL_Y, 0 if MUT != 26 else 1); sw(SEL_X, 0)
    while result == 0:
        # ---- loop top (14ce:05b2)
        sw(CLX, w(MX)); sw(CLY, w(MY))
        if s16(w(MX)) < (0x67 if MUT != 1 else 0x66): sw(MX, 0x67); sw(CLX, 0x67); s.hit('clamp_x_lo')
        if s16(w(MX)) > (0xE7 if MUT != 2 else 0xE8): sw(MX, 0xE7); sw(CLX, 0xE7); s.hit('clamp_x_hi')
        if s16(w(MY)) < 0x2C: sw(MY, 0x2C if MUT != 3 else 0x2D); sw(CLY, 0x2C if MUT != 3 else 0x2D); s.hit('clamp_y_lo')
        if s16(w(MY)) > 0xAB: sw(MY, 0xAB if MUT != 4 else 0xAA); sw(CLY, 0xAB if MUT != 4 else 0xAA); s.hit('clamp_y_hi')
        hot = s16(hit_test(ds, w(CLX), w(CLY), RECTS, 0x15, 0xFFFF))
        kind = hot_to_cell(ds, hot); s.hit('hot_' + kind)
        draw_field(s)
        s.script_present()
        if MUT == 22 and is_solved(ds): result = 2
        if w(BTN) == 0 and b[KEY] == 0 and b[DIRS] == 0: s.hit('idle'); continue
        # ---- input arrived (14ce:0775)
        if is_solved(ds): result = 2 if MUT != 7 else 1; s.hit('solved_seen')
        key = 0
        if w(BTN) & 1: key = 1; s.hit('right_button')
        elif (w(BTN) & 2) and (hot >= 0 if MUT != 5 else hot > 0) and hot < (0x10 if MUT != 6 else 0x11): key = 0x1C; s.hit('left_button_arrow')
        if key == 0 or MUT == 33: key = b[KEY]
        dirs = b[DIRS]
        moved = 0
        if dirs & (1 if MUT != 9 else 2) and s16(w(SEL_Y)) > 0: moved = 1; sw(SEL_Y, w(SEL_Y) - 1)
        if dirs & 2 and s16(w(SEL_Y)) < (5 if MUT != 10 else 4): moved = 1; sw(SEL_Y, w(SEL_Y) + 1)
        if dirs & 4 and s16(w(SEL_X)) > (0 if MUT != 11 else 1): moved = 1; sw(SEL_X, w(SEL_X) - 1)
        if dirs & 8 and s16(w(SEL_X)) < 5: moved = 1; sw(SEL_X, w(SEL_X) + 1)
        if moved: s.hit('arrow_key_moved')
        if moved == 1:
            sx, sy = s16(w(SEL_X)), s16(w(SEL_Y)); hid = 0x14
            if sx == 0 and sy == 0: hid = 0x10 if MUT != 38 else 0x11
            if sx == 5 and sy == 0: hid = 0x11
            if sx == 5 and sy == 5: hid = 0x12
            if sx == 0 and sy == 5: hid = 0x13
            if 0 < sx < 5 and sy == 0: hid = sx - 1
            if 0 < sx < 5 and sy == 5: hid = sx + 7
            if 0 < sy < 5 and sx == 0: hid = sy + (11 if MUT != 12 else 10)
            if 0 < sy < 5 and sx == 5: hid = sy + 3
            if hid != 0x14:
                a = RECTS + 10 * hid
                sw(MX, s16(u16(w(a) + w(a + 4))) >> 1); sw(MY, s16(u16(w(a + 2) + w(a + (6 if MUT != 13 else 4)))) >> 1)
            else:
                sw(MX, (u16(w(SEL_X) - 1) * 0x18 + (0x82 if MUT != 14 else 0x81))); sw(MY, (u16(w(SEL_Y) - 1) * 0x18 + 0x47))
        if key == 1: result = 1 if MUT != 8 else 0; s.hit('esc_or_right')
        if key == 1 and MUT == 21: break
        if key == 0x1C:                                  # (this branch ends with a jump past the wait: no wait_released after Enter / a click)
            sx, sy = s16(w(SEL_X)), s16(w(SEL_Y)); s.hit('enter_or_click')
            if sx == 0 and 1 <= sy <= 4:
                if w(SOUND_ON) != 0 or MUT == 17: s.call('sample_play', w(SND_OFF), w(SND_SEG))
                s.slides.append(('row', s16(w(SEL_Y)), -1)); slide_row(s, w(SEL_Y), 0xFFFF); s.hit('slide_row_left')
            if sx == 5 and 1 <= sy <= 4:
                if w(SOUND_ON) != 0: s.call('sample_play', w(SND_OFF), w(SND_SEG))
                s.slides.append(('row', s16(w(SEL_Y)), 1)); slide_row(s, w(SEL_Y), 1); s.hit('slide_row_right')
            if sy == 0 and 1 <= sx <= 4:
                if w(SOUND_ON) != 0: s.call('sample_play', w(SND_OFF), w(SND_SEG))
                s.slides.append(('col', s16(w(SEL_X)), -1)); slide_column(s, w(SEL_X), 0xFFFF if MUT != 18 else 1); s.hit('slide_col_up')
            if sy == 5 and 1 <= sx <= 4:
                if w(SOUND_ON) != 0 and MUT != 16: s.call('sample_play', w(SND_OFF), w(SND_SEG))
                s.slides.append(('col', s16(w(SEL_X)), 1)); slide_column(s, w(SEL_X), 1); s.hit('slide_col_down')
            if MUT != 19: continue
        s.wait_released()
    s.call('dos_free', *((w(PIC_OFF), w(PIC_SEG)) if MUT != 35 else (w(PIC_SEG), w(PIC_OFF))))
    s.call('cursor', 0, 0 if MUT != 36 else 1)
    return (2 if result == 2 else 0) if MUT != 23 else result
