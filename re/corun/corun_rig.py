#!/usr/bin/env python3
"""Co-run rig, original side (Step 136): the REAL SHADOW.EXE code in Unicorn with only the machine around it emulated:
 - DOS: files from the real game folder (opened by base name), memory arena (INT 21h 48 / 49 / 4A), get / set vector,
 - EMS (INT 67h 41 / 42 / 43 / 44 / 45) with the page frame at D000,
 - mouse, keyboard and timer words are written by the script (DS:5A14.. / 5A06 / 0190), the sample driver (INT F1h) and the music driver are stubs.
Nothing of the game's own logic is replaced. Built on tools/input_rig.py (Rig)."""
import os, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from input_rig import Rig, DS, W16, U16
from unicorn.x86_const import *

ROOT = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
ARENA_LO, ARENA_HI = 0x37D0, 0x9F00
EMS_FRAME = 0xD000


class Ports(dict):
    """IN from a port: the VGA status port alternates (vertical retrace on / off) so that the game's wait loops end; everything else reads 0"""
    n = 0
    def __missing__(self, port):
        if port == 0x3DA: Ports.n += 1; return 8 if Ports.n & 1 else 1
        return 0


class Corun:
    log = property(lambda self: self.rig.log)
    def __init__(self, root=ROOT, lang=1):
        self.rig = Rig(); self.rig.unstub_all(); self.uc = self.rig.uc
        self.files = {n.upper(): open(os.path.join(root, n), 'rb').read() for n in os.listdir(root) if os.path.isfile(os.path.join(root, n))}
        self.files['SHADO_CD.CFG'] = b'100' + bytes([lang, 1, 4, 3, 6, 0]) + b'\\SHADO_CD\\FILES\0SHADOW\0'      # the installer's configuration file: the game copies it into DS:62AA.. ('100', then the language byte 0 French / 1 English, then sound settings)
        self.written = {}
        self.handles = {}; self.next_h = 5
        self.blocks = []
        self.ems_pages = {}; self.ems_next = 1; self.ems_map = {}
        self.vec = {}
        self.ints = {}
        self.rig.int_cb = self.on_int
        self.rig.ports = Ports()
        self.script = lambda t: {}; self.t = 0
        self.poll_script = None; self.polls = 0
        from unicorn import UC_HOOK_CODE
        for a in [0x112A * 16 + o for o in (0x0006, 0x000D, 0x0014, 0x01E3)] + [0x1DBC * 16 + o for o in (0x054D, 0x055F)]:
            self.uc.hook_add(UC_HOOK_CODE, self._poll, begin=a, end=a)
        self.uc.hook_add(UC_HOOK_CODE, self._timer, begin=0x168F * 16, end=0x168F * 16)
        self.uc.hook_add(UC_HOOK_CODE, self._frame, begin=0x2546 * 16 + 0x109, end=0x2546 * 16 + 0x109)
        self.cur_drive = 2
        self.mouse = [0, 160, 100]; self.mouse_x2 = True; self.mouse_calls = {}

    def _timer(self, uc, addr, size, ud):
        # 168f:0000 is the game's pacing wait: it spins until the timer handler's counter (DS:[4320]) reaches a limit; every pass stands for one timer interrupt
        p = int.from_bytes(uc.mem_read(DS * 16 + 0x4320, 2), 'little'); a = DS * 16 + p
        uc.mem_write(a, ((int.from_bytes(uc.mem_read(a, 2), 'little') + 1) & 0xFFFF).to_bytes(2, 'little'))

    def _poll(self, uc, addr, size, ud):
        # the places where the game's wait loops look at the input words: the keyboard handler / mouse reader would have changed them in between
        if self.poll_script:
            for ad, (v, n_) in self.poll_script(self.polls).items(): uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n_])
            self.polls += 1

    def _frame(self, uc, addr, size, ud):
        # every presented frame: the scripted keyboard / mouse words are written into the data segment (what the keyboard handler and the mouse reader would have done)
        t = self.t; self.t += 1
        for ad, (v, n) in self.script(t).items(): uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n])

    # ---------------------------------------------------------------- memory arena
    def free_runs(self):
        runs, cur = [], ARENA_LO
        for s, n in sorted(self.blocks):
            if s > cur: runs.append((cur, s - cur))
            cur = s + n
        if cur < ARENA_HI: runs.append((cur, ARENA_HI - cur))
        return runs

    # ---------------------------------------------------------------- interrupts
    def on_int(self, rig, uc, n):
        self.ints[n] = self.ints.get(n, 0) + 1
        ax = uc.reg_read(UC_X86_REG_AX); ah = ax >> 8; al = ax & 0xFF
        bx = uc.reg_read(UC_X86_REG_BX); cx = uc.reg_read(UC_X86_REG_CX); dx = uc.reg_read(UC_X86_REG_DX)
        ds = uc.reg_read(UC_X86_REG_DS); es = uc.reg_read(UC_X86_REG_ES); fl = uc.reg_read(UC_X86_REG_EFLAGS)
        def ok(**r):
            for k, v in r.items(): uc.reg_write(getattr(__import__('unicorn.x86_const', fromlist=['x']), 'UC_X86_REG_' + k.upper()), v & 0xFFFF)
            uc.reg_write(UC_X86_REG_EFLAGS, fl & ~1)
        def err(code, **r):
            for k, v in r.items(): uc.reg_write(getattr(__import__('unicorn.x86_const', fromlist=['x']), 'UC_X86_REG_' + k.upper()), v & 0xFFFF)
            uc.reg_write(UC_X86_REG_AX, code); uc.reg_write(UC_X86_REG_EFLAGS, fl | 1)
        if n == 0x21:
            if ah == 0x3D:
                raw = bytes(uc.mem_read(ds * 16 + dx, 80)).split(b'\0')[0].decode('latin1'); name = raw.replace('\\', '/').split('/')[-1].upper()
                data = self.written.get(name, self.files.get(name))
                if data is None: self.log.append(('open-miss', raw)); return err(2)
                h = self.next_h; self.next_h += 1; self.handles[h] = [name, 0]; self.log.append(('open', raw)); return ok(ax=h)
            if ah == 0x3C:
                raw = bytes(uc.mem_read(ds * 16 + dx, 80)).split(b'\0')[0].decode('latin1'); name = raw.replace('\\', '/').split('/')[-1].upper()
                self.written[name] = bytearray(); h = self.next_h; self.next_h += 1; self.handles[h] = [name, 0]; return ok(ax=h)
            if ah == 0x3E: self.handles.pop(bx, None); return ok(ax=0)
            if bx < 5 and ah in (0x3F, 0x40, 0x42):
                if ah == 0x40: self.log.append(('dev_write', bx, bytes(uc.mem_read(ds * 16 + dx, min(cx, 80)))))
                return ok(ax=cx if ah == 0x40 else 0)
            if ah == 0x3F:
                name, pos = self.handles[bx]; data = self.written.get(name, self.files.get(name)); chunk = bytes(data[pos:pos + cx]); self.handles[bx][1] = pos + len(chunk)
                uc.mem_write(ds * 16 + dx, chunk); return ok(ax=len(chunk))
            if ah == 0x40:
                name, pos = self.handles[bx]; buf = self.written.setdefault(name, bytearray(self.files.get(name, b''))); d = bytes(uc.mem_read(ds * 16 + dx, cx))
                if pos > len(buf): buf.extend(bytes(pos - len(buf)))
                buf[pos:pos + len(d)] = d; self.handles[bx][1] = pos + len(d); return ok(ax=len(d))
            if ah == 0x42:
                name, pos = self.handles[bx]; data = self.written.get(name, self.files.get(name)); off = (cx << 16) | dx
                np_ = off if al == 0 else pos + off if al == 1 else len(data) + off; self.handles[bx][1] = np_ & 0xFFFFFFFF; return ok(ax=np_ & 0xFFFF, dx=(np_ >> 16) & 0xFFFF)
            if ah == 0x48:
                runs = self.free_runs(); largest = max((r for _, r in runs), default=0)
                if bx > largest: return err(8, bx=largest)
                s = next(s for s, r in runs if r >= bx); self.blocks.append((s, bx)); return ok(ax=s)
            if ah == 0x49: self.blocks = [(s, r) for s, r in self.blocks if s != es]; return ok()
            if ah == 0x4A: self.blocks = [(s, bx if s == es else r) for s, r in self.blocks]; return ok()
            if ah == 0x35:
                if al == 0x67: uc.mem_write(0x9E00 * 16 + 0x0A, b'EMMXXXX0'); return ok(es=0x9E00, bx=0)
                v = self.vec.get(al, (0, 0)); return ok(es=v[1], bx=v[0])
            if ah == 0x25: self.vec[al] = (dx, ds); return ok()
            if ah == 0x44 and al == 0: return ok(dx=0x80 if bx < 3 else 0)
            if ah in (0x1A, 0x0C, 0x0B, 0x50, 0x51): return ok()
            if ah == 0x62: return ok(bx=0x1000)
            if ah in (0x4E, 0x4F): return err(18)
            if ah == 0x2A: return ok(cx=1994, dx=0x0101)
            if ah == 0x02: self.log.append(('putc', uc.reg_read(UC_X86_REG_DX) & 0xFF)); return ok()
            if ah == 0x09: self.log.append(('puts', bytes(uc.mem_read(ds * 16 + dx, 80)).split(b'$')[0])); return ok()
            if ah == 0x4C: raise SystemExit('game exit %d' % al)
            if ah == 0x47: uc.mem_write(ds * 16 + uc.reg_read(UC_X86_REG_SI), b'SHADOW\0'); return ok()
            if ah == 0x3B: return ok()
            if ah == 0x30: return ok(ax=0x0005, bx=0, cx=0)
            if ah == 0x2C: return ok(cx=0x0C00, dx=0x0000)     # fixed time of day
            if ah == 0x19: return ok(ax=self.cur_drive)
            if ah == 0x0E: self.cur_drive = dx & 0xFF; return ok(ax=26)
            raise RuntimeError(f'unsupported DOS call ah={ah:#x} al={al:#x}')
        if n == 0x67:
            self.log.append(('ems', hex(ah), hex(al), hex(bx), hex(dx)))
            if ah == 0x40: return ok(ax=0)
            if ah == 0x46: return ok(ax=0x0040)
            if ah == 0x41: return ok(ax=0, bx=EMS_FRAME)
            if ah == 0x42: free = 0x100 - sum(len(v) for v in self.ems_pages.values()); return ok(ax=0, bx=free, dx=0x100)
            if ah == 0x43:
                h = self.ems_next; self.ems_next += 1; self.ems_pages[h] = [bytearray(0x4000) for _ in range(bx)]; return ok(ax=0, dx=h)
            if ah == 0x44:
                # flush the page being replaced, then copy the logical page in
                old = self.ems_map.get(al)
                if old: self.ems_pages[old[0]][old[1]][:] = bytes(uc.mem_read(EMS_FRAME * 16 + al * 0x4000, 0x4000))
                if bx == 0xFFFF: self.ems_map.pop(al, None); return ok(ax=0)
                uc.mem_write(EMS_FRAME * 16 + al * 0x4000, bytes(self.ems_pages[dx][bx])); self.ems_map[al] = (dx, bx); return ok(ax=0)
            if ah == 0x45: self.ems_pages.pop(dx, None); return ok(ax=0)
            raise RuntimeError(f'unsupported EMS call ah={ah:#x}')
        if n == 0x2F:                                      # MSCDEX: one CD drive (C:), requests complete at once
            if ax == 0x1500: return ok(bx=1, cx=2)
            if ax == 0x150B: return ok(ax=1, bx=0xADAD)
            if ax == 0x150C: return ok(bx=0x020A)
            if ax == 0x1510:
                es_ = uc.reg_read(UC_X86_REG_ES); uc.mem_write(es_ * 16 + bx + 3, b'\x00\x01'); return ok()
            return ok()
        if n == 0x10: return ok()                          # video BIOS: mode set and the like
        if n == 0xF1: return ok(ax=0)                      # sample driver: nothing playing
        if n == 0x33:                                      # mouse driver: position and buttons are set by the script
            self.mouse_calls[ax] = self.mouse_calls.get(ax, 0) + 1
            if ax == 0: return ok(ax=0xFFFF, bx=2)
            if ax == 3:
                if self.poll_script:
                    for ad, (v, n_) in self.poll_script(self.polls).items(): uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n_])
                    self.polls += 1
                return ok(bx=self.mouse[0], cx=self.mouse[1] * 2 if self.mouse_x2 else self.mouse[1], dx=self.mouse[2])
            if ax == 0x0B: return ok(cx=0, dx=0)
            return ok()
        raise RuntimeError(f'unexpected int {n:#x} ah={ah:#x}')


if __name__ == '__main__':
    c = Corun(); rig = c.rig
    d = bytearray(rig.dseg0); rig.reset(d)
    try:
        r = rig.call(0x1062, 0x05EF, (), max_ins=200_000_000)
        print('resident resources returned', hex(r), 'ints', c.ints, 'open', [l for l in rig.log if l[0].startswith('open')][:6])
    except Exception as e:
        print('stopped:', type(e).__name__, e, 'ints', c.ints, 'last log', rig.log[-4:])


def boot(c):
    """what main() does before the first tick, minus the hardware checks: resident resources, then the title-mode load of INIT.SAV through the real load screen"""
    rig = c.rig
    d = bytearray(rig.dseg0); rig.reset(d)
    uc = c.uc
    wr = lambda a, v, n=2: uc.mem_write(DS * 16 + a, int(v).to_bytes(n, 'little'))
    wr(0x7B, 0x0FF0)                                # the C start-up code keeps the program segment prefix here
    wr(0x4284, 1); wr(0x568, 1, 1); wr(0x5DA4, 9); wr(0x5DA2, 0)
    rig.call(0x1062, 0x01C2, (), max_ins=300_000_000)     # configuration / hardware set-up: screens, keyboard and timer handlers
    wr(0x5DA4, 9); wr(0x5DA2, 0)
    rig.call(0x1062, 0x05EF, (), max_ins=300_000_000)
    wr(0x3D4A, 1)                                   # title mode: the load screen takes INIT.SAV
    r = rig.call(0x112A, 0x109F, (), max_ins=900_000_000)
    return r
