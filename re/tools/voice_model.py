#!/usr/bin/env python3
"""Step 32 (b): models of the spoken-text ("voice") routines of module 1F04, written from the assembly (contracts/voice.md).
  1f04:00a7 close voice file   1f04:00d9 open voice file + read its offset table   1f04:0428 play entry n   1f04:0204 load the sample into the EMS frame and start it
  1f04:0047 patch the 0x20-byte VOC header   1f04:04c5 start the next piece   1f04:0516 per-frame voice tick   (1f04:01d4 stop and 1f04:000b EMS pages are in menus_model.py)
Outside calls are logged like the rig's stubs; DOS calls through VDos."""
from menus_model import Menus
from input_model import s16, u16
import menus_model as MM

FRAME_LIM = 0x10100


class Voice(Menus):
    def far_write(self, off, seg, data):
        r = self.far[seg]; off &= 0xFFFF; r[off:off + len(data)] = data[:max(0, len(r) - off)]

    def far_read(self, off, seg, n):
        off &= 0xFFFF; return bytes(self.far[seg][off:off + n])

    def u32_far(self, off, seg): d = self.far_read(off, seg, 4); return int.from_bytes(d, 'little')

    def dos_free(self, off, seg): self.c('dos_free', off & 0xFFFF, seg & 0xFFFF)

    def voice_close(self):                                   # 1f04:00a7
        self.f_close(self.w(0x427A)); self.dos_free(self.w(0x60A8), self.w(0x60AA))
        self.sw(0x427C, 0); self.sw(0x427A, 0); self.sb(0x4626, 0)

    def voice_init(self):                                    # 1f04:00d9
        w = self.w
        if (w(0x427A) | w(0x427C)) != 0: self.voice_close()
        self.sb(0x4280, 0xFF); self.sw(0x62A0, 0xFFFF)
        i = (w(0x2E16) << 2) & 0xFFFF
        name = self.cstr(w(0x4286 + i))                      # far pointer into the data segment (DS:4286 table)
        self.c('cd_recheck')
        h = self.f_open(name, 0x3ED)
        self.sw(0x427C, 0); self.sw(0x427A, h)
        if h == 0: self.exit_game(0xC)
        loc = bytearray(4)
        while True:
            data, got = self.f_read(h, 4); loc[:len(data)] = data
            if int.from_bytes(loc, 'little') != 0: break
        size = int.from_bytes(loc, 'little')
        self.f_seek(h, 0, 0xFFFFFFFF)
        dx, ax = self.ret2('dos_alloc', size & 0xFFFF, size >> 16)
        self.sw(0x60AA, dx); self.sw(0x60A8, ax)
        if (ax | dx) == 0: self.exit_game(0xC)
        data, got = self.f_read(h, size)
        self.far_write(ax, dx, data)
        self.sw(0x62A0, size & 0xFFFF)

    def voice_hdr(self, hdr, n):                             # 1f04:0047 (hdr = bytearray of the local 0x20-byte header, n = 32-bit count)
        n = (n + (2 if self.mut != 20 else 1)) & 0xFFFFFFFF
        hdr[0] = 0; hdr[0x1B] = n & 0xFF; hdr[0x1C] = (n & 0xFF00) >> 8; hdr[0x1D] = (n >> 16) & 0xFF
        self.far_write(self.w(0x5E92), self.w(0x5E94), bytes(hdr))

    def voice_play(self, n):                                 # 1f04:0428
        w = self.w
        self.sample_stop()
        entry = self.u32_far((w(0x60A8) + ((n << (2 if self.mut != 23 else 1)) & 0xFFFF)) & 0xFFFF, w(0x60AA))
        self.sw(0x629E, entry & 0xFFFF)
        if entry == 0:
            self.box_wait(b'No Sample for the following Text')
            self.c('itoa', n & 0xFFFF); txt = str(s16(n)).encode(); self.m[0x7C80:0x7C80 + len(txt) + 1] = txt + b'\0'      # the itoa stand-in writes its text here
            self.box_wait(txt)
            self.voice_stop(); return
        self.f_seek(w(0x427A), entry, 0xFFFFFFFF)
        self.sb(0x3D2A, 0); self.sw(0x3D50, 1); self.sb(0x4626, 1); self.sw(0x427E, 0); self.sw(0x4628, 0); self.sb(0x608A, 0)
        self.voice_load()

    def voice_load(self):                                    # 1f04:0204
        w = self.w
        self.sw(0x420C, 0xFFFF)
        if self.b(0x3D2A) == 0:
            self.sb(0x608A, 0); self.sw(0x4628, 0); self.ems4(0, 1, 2, 3)
            data, got = self.f_read(w(0x427A), 0x20)
            hdr = bytearray(0x20); hdr[:len(data)] = data
            T = ((hdr[0x1B] | hdr[0x1C] << 8 | hdr[0x1D] << 16) + 0x1F) & 0xFFFFFFFF
            self.sw(0x427E, 1 if hdr[0] != 0 else 0)
            hi, lo = T >> 16, T & 0xFFFF; nb = hdr[0]
            if hi >= 1 and not (hi == 1 and lo == 0):
                if hi == 1 and lo <= 0xFFDF: nb = 2
                elif hi > 2 or (hi == 2 and lo > (0xFFBE if self.mut != 24 else 0xFFBF)): nb = 4
                else: nb = 3
            self.sw(0x629C, nb)
            A = 0; i = 0
            while True:
                if ((A + 0xFFDF) & 0xFFFFFFFF) >= ((T - 0x20) & 0xFFFFFFFF):
                    rem = (T - 0x20 - A) & 0xFFFFFFFF
                    d2, g2 = self.f_read(w(0x427A), rem); cnt = (g2 - 1) & 0xFFFFFFFF
                else:
                    d2, g2 = self.f_read(w(0x427A), 0xFFDF); cnt = g2; A = (A + 0xFFDF) & 0xFFFFFFFF
                self.far_write(w(0x5E92) + 0x20, w(0x5E94), d2)
                self.voice_hdr(hdr, cnt)
                self.sb(0x3D2A, self.b(0x3D2A) + 1); self.sw(0x4628, w(0x4628) + 4)
                p = w(0x4628); self.ems4(p, p + 1, p + 2, p + 3)
                i += 1
                if nb > i: continue
                break
            self.sb(0x608A, self.b(0x3D2A))
        if self.b(0x3D2A) == self.b(0x608A): self.ems4(0, 1, 2, 3)
        self.sw(0x62A8, 0); self.sw(0x62A6, 0)
        self.play_once(w(0x5E92), w(0x5E94)); self.sb(0x3D2A, self.b(0x3D2A) - 1)

    def voice_next(self):                                    # 1f04:04c5
        self.sample_stop()
        a = ((self.b(0x608A) - self.b(0x3D2A)) & 0xFF) << (2 if self.mut != 21 else 1) & 0xFF
        self.ems4(a, a + 1, a + 2, a + 3); self.sb(0x4626, 1); self.voice_load()

    def voice_tick(self):                                    # 1f04:0516
        w = self.w
        if self.sample_playing() == 0:
            if w(0x427E) != 0 or self.b(0x3D2A) != 0: self.voice_next()
            else: self.voice_stop()
        v = self.far_peek((w(0x5E10) + w(0x62A6)) & 0xFFFF, w(0x5E12))
        if 0x7E <= v <= (0x80 if self.mut != 22 else 0x7F): self.c('set_anim', 0x305C, 0x27C4, 0)
