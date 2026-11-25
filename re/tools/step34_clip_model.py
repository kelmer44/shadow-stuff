#!/usr/bin/env python3
"""Step 34 (a): Python model of the effect-clip player 1b34:10d1(entry, anim, background word, repetitions) written from the assembly
(contracts/clip_player.md).  Every call to another module is appended to `log` as (name, 16-bit words as pushed, FIRST PARAMETER FIRST); results the original uses come
from the shared Env queue (step33_common.Env) in the order the stand-in of the real run pops them.  Far memory (the clip file, its animation table, the record bytes)
is a dict {segment: bytearray} shared with the real run.
MUT=n (environment) selects one deliberately wrong behaviour; the test must fail for each."""
import os, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_script import Mem, s16, u16
from step33_common import sx8

MUT = int(os.environ.get('MUT', '0'))
DSV = 0x27C4


class Clip:
    def __init__(self, mem, env, far):
        self.m = mem; self.env = env; self.far = far; self.log = []

    def call(self, name, *a): self.log.append((name,) + tuple(x & 0xFFFF for x in a))
    def fb(self, seg, off): return self.far[seg & 0xFFFF][off & 0xFFFF]

    def run(self, entry, anim, w, reps):
        m = self.m; W = m.w; call = self.call
        file_off = file_seg = 0; has_pal = 0
        call('sample_stop'); call('voice_stop'); call('dismiss_text')
        call('clip_x', 0, 0x13F); call('clip_y', 0, 0xC7)                           # 1b34:036e -> 033b -> 247b:01b0 / 01c3
        file_off, file_seg = self.env.pop('load'); call('load', W(0x422E), W(0x4230), entry)
        if ((self.fb(file_seg, file_off + 2) | self.fb(file_seg, file_off + 3) << 8) == 0 or MUT == 15) and (self.fb(file_seg, file_off) | self.fb(file_seg, file_off + 1) << 8) == 0x14:
            has_pal = 1
            call('section_ptr', 4, file_off, file_seg); pal_off, pal_seg = self.env.pop('section4')
        call('section_entry', 2, anim, file_off, file_seg); t_off, t_seg = self.env.pop('table')
        count = self.fb(t_seg, t_off + 1); t_off = u16(t_off + 2)
        ws = s16(w)
        if w == 0: call('clear_work') if MUT != 14 else call('draw_element', 0, 0, 0, file_off, file_seg)
        elif ws < 0: call('draw_element', -ws, 0, 0, file_off, file_seg)
        elif ws < 0x7D00 and MUT != 1: call('draw_element', w, 0, 0, W(0x4212), W(0x4214))
        elif ws == 0x7D00: call('copy_screen', W(0x59F4), W(0x59F6), W(0x59F0), W(0x59F2))
        call('copy_screen', W(0x59F0), W(0x59F2), W(0x5E82), W(0x5E84))
        rp_off, rp_seg = W(0x60DC), W(0x60DE); saved = (rp_off, rp_seg)
        cnt = W(0x3D5A); trig = 0
        if cnt:
            snd = u16(sx8(self.fb(rp_seg, rp_off))) if MUT != 9 else self.fb(rp_seg, rp_off); m.sw(0x60DC, W(0x60DC) + 1)
            if W(0x420C) != snd or MUT == 16:
                call('ems', 0, 1, 2, 3); call('load_into', 0x4602, DSV, snd, W(0x5E7E), W(0x5E80)); m.sw(0x420C, snd)
        rep = 0
        while (s16(rep) < s16(reps)) if MUT != 7 else (rep < reps):
            call('wait')
            if W(0x3D5A) and MUT != 13:
                m.sw(0x60DC, saved[0]); m.sw(0x60DE, saved[1]); cnt = W(0x3D5A)
                m.sw(0x60DC, W(0x60DC) + 1); trig = u16(sx8(self.fb(W(0x60DE), W(0x60DC)))); m.sw(0x60DC, W(0x60DC) + 1)
            st = 0; f = 0
            while s16(f) < count:
                call('copy_screen', W(0x5E82), W(0x5E84), W(0x59F0), W(0x59F2))
                call('draw_anim', file_off, file_seg, t_off, t_seg, f, st if MUT != 2 else 0, 0, 0, count); st = self.env.pop('anim')
                call('wait'); self.housekeeping()
                if has_pal == 1:
                    has_pal = 2; call('set_palette', pal_off, pal_seg)
                call('present')
                if cnt and (f == trig if MUT != 8 else f >= trig):
                    snd2 = u16(sx8(self.fb(W(0x60DE), W(0x60DC)))); m.sw(0x60DC, W(0x60DC) + 2)
                    if W(0x2E10) != 0 or MUT == 3: call('play_once', W(0x5E7E), W(0x5E80))
                    cnt = u16(cnt - 1) if MUT != 10 else cnt
                    if cnt != 0:
                        trig = u16(sx8(self.fb(W(0x60DE), W(0x60DC)))); m.sw(0x60DC, W(0x60DC) + 1)
                call('pause_screen'); key = self.env.pop('key'); m.sb(0x5A06, key)
                if st != 0 and MUT != 4: f = u16(f - 1)
                if key == 0x1C:
                    f = count; rep = reps if MUT != 5 else rep
                    if W(0x3D50) and MUT != 17: call('dismiss_text')
                if key == 1 and MUT == 11: f = count; rep = reps
                elif key == 1: call('quit_confirm')
                f = u16(f + 1)
            rep = u16(rep + 1)
        call('dos_free', file_off, file_seg)
        if (has_pal != 0 if MUT != 12 else has_pal == 2): call('set_palette', W(0x5E5E), W(0x5E60))
        if W(0x3D50):
            m.sw(0x3D54, 0); m.sb(0x3D62, 0); m.sw(0x3D50, 0)                         # 1b34:077c
        call('load_bg_raw')
        call('copy_screen', W(0x59F0), W(0x59F2), W(0x5E82), W(0x5E84)) if MUT == 6 else call('copy_screen', W(0x5E82), W(0x5E84), W(0x59F0), W(0x59F2))

    def housekeeping(self):                                                           # 1b34:0caf is stubbed in the control-flow test
        self.call('housekeeping')
