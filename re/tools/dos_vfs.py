#!/usr/bin/env python3
"""A tiny in-memory DOS for the Step 32 tests: files, handles, current drive, the BIOS equipment word.
The same object serves two roles: (1) behind an emulated INT 21h for the REAL file wrappers of SHADOW.EXE (2315:xxxx) running in Unicorn,
(2) called directly by the Python models, which re-implement the wrappers on top of the same DOS-level calls.
Every DOS-level call is appended to `log`, so the sequence of calls (not only the final files) is compared.
Failure injection (all deterministic from the test's seed): `create_fail` (create returns error 5), `write_limit` (a write stores at most that many
bytes in total and returns the short count, as a full disk does), `appear` ({full name: (n, data)}: the file appears after n failed opens, a disc being inserted).
Names are upper-cased; a name without a drive letter belongs to the current drive; a drive letter is 'A:'.. 'Z:'."""
import struct


class DosError(Exception): pass


class VDos:
    def __init__(self, files=None):
        self.files = {k.upper(): bytearray(v) for k, v in (files or {}).items()}
        self.handles = {}; self.next = 5; self.cur = 2          # current drive C:
        self.log = []; self.create_fail = False; self.write_limit = None; self.written = 0
        self.appear = {}; self.miss = {}; self.equip = 0x0041     # one floppy; bit 6-7 = number of floppies - 1
        self.drives_with = {'C'}                                 # drives that exist (A: and B: do not unless the test says so)

    def full(self, name):
        n = name.upper()
        return n if len(n) > 1 and n[1] == ':' else chr(ord('A') + self.cur) + ':' + n

    # ---- the DOS calls; each returns (carry, ax, dx)
    def open(self, name, al):
        f = self.full(name); self.log.append(('open', f, al))
        if f not in self.files:
            self.miss[f] = self.miss.get(f, 0) + 1
            if f in self.appear and self.miss[f] > self.appear[f][0]: self.files[f] = bytearray(self.appear.pop(f)[1])
            else: return (1, 2, 0)
        h = self.next; self.next += 1; self.handles[h] = [f, 0, al & 3]; return (0, h, 0)

    def create(self, name, attr):
        f = self.full(name); self.log.append(('create', f))
        if self.create_fail: return (1, 5, 0)
        self.files[f] = bytearray(); h = self.next; self.next += 1; self.handles[h] = [f, 0, 2]; return (0, h, 0)

    def close(self, h):
        self.log.append(('close', h))
        if h not in self.handles: return (1, 6, 0)
        del self.handles[h]; return (0, 0, 0)

    def read(self, h, n):
        if h not in self.handles: self.log.append(('read', h, n, 'bad')); return (1, 6, 0, b'')
        f, pos, _ = self.handles[h]; d = bytes(self.files[f][pos:pos + n]); self.handles[h][1] = pos + len(d)
        self.log.append(('read', h, n, len(d))); return (0, len(d), 0, d)

    def write(self, h, data):
        if h not in self.handles: self.log.append(('write', h, len(data), 'bad')); return (1, 6, 0)
        f, pos, _ = self.handles[h]; n = len(data)
        if self.write_limit is not None: n = max(0, min(n, self.write_limit - self.written))
        buf = self.files[f]
        if pos > len(buf): buf.extend(bytes(pos - len(buf)))
        buf[pos:pos + n] = data[:n]; self.handles[h][1] = pos + n; self.written += n
        self.log.append(('write', h, len(data), n)); return (0, n, 0)

    def seek(self, h, whence, off):
        self.log.append(('seek', h, whence, off))
        if h not in self.handles: return (1, 6, 0)
        f, pos, m = self.handles[h]
        np = off if whence == 0 else pos + off if whence == 1 else len(self.files[f]) + off
        self.handles[h][1] = np & 0xFFFFFFFF; return (0, np & 0xFFFF, (np >> 16) & 0xFFFF)

    def get_drive(self): self.log.append(('get_drive',)); return self.cur
    def set_drive(self, d): self.log.append(('set_drive', d)); self.cur = d

    def state(self): return ({k: bytes(v) for k, v in self.files.items()}, sorted((h, v[0], v[1]) for h, v in self.handles.items()), self.cur)

    # ---- Unicorn binding
    def int21(self, rig, uc, intno):
        from unicorn.x86_const import (UC_X86_REG_AX, UC_X86_REG_BX, UC_X86_REG_CX, UC_X86_REG_DX, UC_X86_REG_DS, UC_X86_REG_EFLAGS)
        if intno == 0x11:
            uc.reg_write(UC_X86_REG_AX, self.equip); self.log.append(('int11',)); return
        if intno != 0x21: raise RuntimeError(f'unexpected int {intno:#x}')
        ax = uc.reg_read(UC_X86_REG_AX); ah, al = ax >> 8, ax & 0xFF
        bx, cx, dx = (uc.reg_read(r) for r in (UC_X86_REG_BX, UC_X86_REG_CX, UC_X86_REG_DX)); ds = uc.reg_read(UC_X86_REG_DS)
        fl = uc.reg_read(UC_X86_REG_EFLAGS)

        def ret(c, a=None, d=None):
            if a is not None: uc.reg_write(UC_X86_REG_AX, a & 0xFFFF)
            if d is not None: uc.reg_write(UC_X86_REG_DX, d & 0xFFFF)
            uc.reg_write(UC_X86_REG_EFLAGS, (fl | 1) if c else (fl & ~1))

        def cstr(seg, off): return bytes(uc.mem_read(seg * 16 + off, 128)).split(b'\0')[0].decode('latin-1')
        if ah == 0x3D: c, a, d = self.open(cstr(ds, dx), al); return ret(c, a)
        if ah == 0x3C: c, a, d = self.create(cstr(ds, dx), cx); return ret(c, a)
        if ah == 0x3E: c, a, d = self.close(bx); return ret(c, a)
        if ah == 0x3F:
            c, a, d, data = self.read(bx, cx)
            if data: uc.mem_write(ds * 16 + dx, data)
            return ret(c, a)
        if ah == 0x40:
            c, a, d = self.write(bx, bytes(uc.mem_read(ds * 16 + dx, cx))); return ret(c, a)
        if ah == 0x42:
            c, a, d = self.seek(bx, al, (cx << 16) | dx); return ret(c, a, d)
        if ah == 0x19: uc.reg_write(UC_X86_REG_AX, self.get_drive() & 0xFF); return
        if ah == 0x0E:
            self.set_drive(dx & 0xFF); uc.reg_write(UC_X86_REG_AX, 26); return
        raise RuntimeError(f'unsupported DOS call ah={ah:#x}')
