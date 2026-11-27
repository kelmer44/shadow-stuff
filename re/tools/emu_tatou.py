#!/usr/bin/env python3
"""Runs the floppy loader TATOU.COM (the program SHADOW.COM starts) in Unicorn on a tiny DOS, to see how it turns CTUS.CC1 into the game
and to save the unpacked program. Every interrupt call is logged. Usage: re/.venv/bin/python re/tools/emu_tatou.py [--max N] [--dump DIR]
Floppy folder: /Users/gabriel/Desktop/ags/SHADOW (read only)."""
import struct, sys, os
from pathlib import Path
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_INTR, UC_HOOK_CODE, UC_HOOK_MEM_UNMAPPED, UcError
from unicorn.x86_const import *

FLOPPY = Path('/Users/gabriel/Desktop/ags/SHADOW')
PSP = 0x1000
MEMTOP = 0xA000                      # first segment past conventional memory


class Dos:
    def __init__(self, uc, tail=b''):
        self.uc = uc; self.log = []; self.files = {}; self.next = 5; self.dta = (PSP, 0x80)
        self.free = []; self.blocks = {PSP: MEMTOP - PSP}; self.vec = {}; self.drive = 2; self.cwd = ''
        self.find = []; self.out = b''; self.exited = None; self.count = {}

    def r(self, reg): return self.uc.reg_read(reg)
    def w(self, reg, v): self.uc.reg_write(reg, v & 0xFFFF)
    def carry(self, c):
        fl = self.r(UC_X86_REG_EFLAGS); self.uc.reg_write(UC_X86_REG_EFLAGS, (fl | 1) if c else (fl & ~1))
    def cstr(self, seg, off, n=128): return bytes(self.uc.mem_read(seg * 16 + off, n)).split(b'\0')[0].decode('latin-1')
    def path(self, name):
        n = name.replace('\\', '/').strip().upper()   # DOS ignores trailing spaces in a name
        if len(n) > 1 and n[1] == ':': n = n[2:]
        n = n.lstrip('/')
        for p in FLOPPY.iterdir():
            if p.name.upper() == n: return p
        return None

    def merge(self):
        self.free.sort(); out = []
        for a, b in self.free:
            if b <= a: continue
            if out and out[-1][1] >= a: out[-1] = (out[-1][0], max(out[-1][1], b))
            else: out.append((a, b))
        self.free = out
    def alloc(self, paras):
        self.merge()
        for i, (a, b) in enumerate(self.free):
            if b - a >= paras:
                self.free[i] = (a + paras, b); self.blocks[a] = paras; return a
        return None
    def biggest(self): self.merge(); return max([b - a for a, b in self.free] + [0])
    def resize(self, seg, paras):
        old = self.blocks.get(seg)
        if old is None: return False
        if paras <= old: self.free.append((seg + paras, seg + old)); self.blocks[seg] = paras; self.merge(); return True
        self.merge()
        for i, (a, b) in enumerate(self.free):
            if a == seg + old and b - a >= paras - old:
                self.free[i] = (a + (paras - old), b); self.blocks[seg] = paras; return True
        return False

    def interrupt(self, uc, intno, ud):
        ax = self.r(UC_X86_REG_AX); ah, al = ax >> 8, ax & 0xFF
        bx, cx, dx = self.r(UC_X86_REG_BX), self.r(UC_X86_REG_CX), self.r(UC_X86_REG_DX)
        ds, es, si, di = self.r(UC_X86_REG_DS), self.r(UC_X86_REG_ES), self.r(UC_X86_REG_SI), self.r(UC_X86_REG_DI)
        key = (intno, ah); self.count[key] = self.count.get(key, 0) + 1
        if intno == 0x21: return self.dos(ah, al, ax, bx, cx, dx, ds, es, si, di)
        self.log.append(f'int {intno:02x} ax={ax:04x} bx={bx:04x} cx={cx:04x} dx={dx:04x}')
        if intno == 0x10 and ah == 0x0F: self.w(UC_X86_REG_AX, 0x5003); self.w(UC_X86_REG_BX, 0)
        elif intno == 0x11: self.w(UC_X86_REG_AX, 0x0021)
        elif intno == 0x12: self.w(UC_X86_REG_AX, 640)
        elif intno == 0x16 and ah in (0, 1): self.w(UC_X86_REG_AX, 0x1C0D); self.carry(0)
        elif intno == 0x33: self.w(UC_X86_REG_AX, 0)
        elif intno == 0x20: self.exited = ('int20',); self.uc.emu_stop()
        elif intno in (0x10, 0x13, 0x15, 0x16, 0x1A, 0x67, 0xF0, 0xF1): pass
        else: raise RuntimeError(f'unhandled int {intno:#x} ax={ax:#x}')

    def dos(self, ah, al, ax, bx, cx, dx, ds, es, si, di):
        U = self.uc
        if ah == 0x30: self.w(UC_X86_REG_AX, 0x0005); self.w(UC_X86_REG_BX, 0); self.w(UC_X86_REG_CX, 0)
        elif ah == 0x25: self.vec[al] = (ds, dx)
        elif ah == 0x35: s, o = self.vec.get(al, (0xF000, 0xFF53)); self.w(UC_X86_REG_ES, s); self.w(UC_X86_REG_BX, o)
        elif ah == 0x1A: self.dta = (ds, dx)
        elif ah == 0x50: pass
        elif ah == 0x55:           # create child PSP at DX:0 (copy of the current one)
            U.mem_write(dx * 16, bytes(U.mem_read(PSP * 16, 0x100))); self.log.append(f'child PSP at {dx:04x} size {self.r(UC_X86_REG_SI):04x}')
        elif ah in (0x51, 0x62): self.w(UC_X86_REG_BX, PSP)
        elif ah == 0x2F: self.w(UC_X86_REG_ES, self.dta[0]); self.w(UC_X86_REG_BX, self.dta[1])
        elif ah == 0x19: self.w(UC_X86_REG_AX, self.drive)
        elif ah == 0x0E: self.drive = dx & 0xFF; self.w(UC_X86_REG_AX, 26); self.log.append(f'set drive {dx & 0xFF}')
        elif ah == 0x47: U.mem_write(ds * 16 + si, b'\0')
        elif ah == 0x3B: self.log.append('chdir ' + self.cstr(ds, dx)); self.carry(0)
        elif ah == 0x09:
            s = bytes(U.mem_read(ds * 16 + dx, 256)).split(b'$')[0]; self.out += s; self.log.append('print ' + repr(s))
        elif ah == 0x02: self.out += bytes([dx & 0xFF])
        elif ah == 0x4A:
            ok = self.resize(es, bx); self.log.append(f'resize {es:04x} to {bx:04x}' + ('' if ok else ' FAILED')); self.carry(0 if ok else 1)
            if not ok: self.w(UC_X86_REG_AX, 8); self.w(UC_X86_REG_BX, self.biggest())
        elif ah == 0x48:
            if bx > self.biggest(): self.carry(1); self.w(UC_X86_REG_AX, 8); self.w(UC_X86_REG_BX, self.biggest()); self.log.append(f'alloc {bx:04x} FAILED (max {self.biggest():04x})')
            else: a = self.alloc(bx); self.carry(0); self.w(UC_X86_REG_AX, a); self.log.append(f'alloc {bx:04x} -> {a:04x}')
        elif ah == 0x49:
            n = self.blocks.pop(es, None); self.log.append(f'free {es:04x}')
            if n: self.free.append((es, es + n))
            self.carry(0)
        elif ah == 0x3D:
            n = self.cstr(ds, dx); p = self.path(n); self.log.append(f'open {n!r} -> ' + (p.name if p else 'NOT FOUND'))
            if p is None: self.carry(1); self.w(UC_X86_REG_AX, 2)
            else: h = self.next; self.next += 1; self.files[h] = [p, 0]; self.carry(0); self.w(UC_X86_REG_AX, h)
        elif ah == 0x3E: self.files.pop(bx, None); self.carry(0)
        elif ah == 0x3F:
            if bx not in self.files: self.carry(1); self.w(UC_X86_REG_AX, 6); return
            p, pos = self.files[bx]
            with open(p, 'rb') as f: f.seek(pos); d = f.read(cx)
            U.mem_write(ds * 16 + dx, d); self.files[bx][1] = pos + len(d); self.carry(0); self.w(UC_X86_REG_AX, len(d))
            self.log.append(f'read {p.name} @{pos:#x} n={cx:#x} got {len(d):#x} -> {ds:04x}:{dx:04x}')
        elif ah == 0x40:
            d = bytes(U.mem_read(ds * 16 + dx, cx))
            if bx in (1, 2): self.out += d
            self.log.append(f'write h{bx} n={cx}'); self.carry(0); self.w(UC_X86_REG_AX, cx)
        elif ah == 0x42:
            if bx not in self.files: self.carry(1); self.w(UC_X86_REG_AX, 6); return
            p, pos = self.files[bx]; off = (cx << 16) | dx
            if off & 0x80000000: off -= 1 << 32
            size = p.stat().st_size; np = off if al == 0 else pos + off if al == 1 else size + off
            self.files[bx][1] = np; self.carry(0); self.w(UC_X86_REG_AX, np & 0xFFFF); self.w(UC_X86_REG_DX, (np >> 16) & 0xFFFF)
            self.log.append(f'seek {p.name} {al} {off:#x} -> {np:#x}')
        elif ah == 0x4E:
            pat = self.cstr(ds, dx); p = self.path(pat); self.log.append(f'findfirst {pat!r} -> ' + (p.name if p else 'none'))
            if p is None: self.carry(1); self.w(UC_X86_REG_AX, 2)
            else:
                sz = p.stat().st_size; nm = p.name.upper().encode() + b'\0'
                U.mem_write(self.dta[0] * 16 + self.dta[1] + 0x15, bytes([cx & 0xFF]) + struct.pack('<HHI', 0, 0, sz) + nm.ljust(13, b'\0')); self.carry(0)
        elif ah == 0x44:
            self.log.append(f'ioctl {al:02x} bx={bx:04x}'); self.carry(0); self.w(UC_X86_REG_DX, 0x80 if bx < 5 else 0)
        elif ah == 0x4B:
            n = self.cstr(ds, dx); self.log.append(f'EXEC {al} {n!r} block {es:04x}:{bx:04x}'); self.exited = ('exec', n, al, (es, bx)); U.emu_stop()
        elif ah == 0x4C: self.log.append(f'EXIT {al}'); self.exited = ('exit', al); U.emu_stop()
        elif ah in (0x0B, 0x0C): self.w(UC_X86_REG_AX, 0)
        else:
            self.log.append(f'dos ah={ah:02x} ax={ax:04x} bx={bx:04x} cx={cx:04x} dx={dx:04x}'); raise RuntimeError(f'unhandled DOS call ah={ah:#x}')


def main():
    maxn = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 50_000_000
    tail = b''
    code = (FLOPPY / 'TATOU.COM').read_bytes()
    uc = Uc(UC_ARCH_X86, UC_MODE_16); uc.mem_map(0, 0x100000)
    # PSP: INT 20h, memory top, command tail
    uc.mem_write(PSP * 16, b'\xcd\x20' + struct.pack('<H', MEMTOP) + bytes(0x7C)); uc.mem_write(PSP * 16 + 0x80, bytes([len(tail)]) + tail + b'\r')
    uc.mem_write(PSP * 16 + 0x2C, struct.pack('<H', 0)); uc.mem_write(PSP * 16 + 0x100, code)
    for r in (UC_X86_REG_CS, UC_X86_REG_DS, UC_X86_REG_ES, UC_X86_REG_SS): uc.reg_write(r, PSP)
    uc.reg_write(UC_X86_REG_SP, 0xFFFE); uc.reg_write(UC_X86_REG_IP, 0x100); uc.mem_write(PSP * 16 + 0xFFFE, b'\0\0')
    dos = Dos(uc); uc.hook_add(UC_HOOK_INTR, dos.interrupt)
    n = [0]
    try: uc.emu_start(PSP * 16 + 0x100, 0, count=maxn)
    except Exception as e: print('STOPPED:', type(e).__name__, e, 'at', hex(uc.reg_read(UC_X86_REG_CS)), hex(uc.reg_read(UC_X86_REG_IP)))
    print('end at %04x:%04x' % (uc.reg_read(UC_X86_REG_CS), uc.reg_read(UC_X86_REG_IP)))
    print('\n'.join(dos.log[-80:])); print('exit:', dos.exited, 'screen text:', dos.out[:200])
    print('calls:', {f'{k[0]:02x}/{k[1]:02x}': v for k, v in sorted(dos.count.items())})
    return uc, dos


if __name__ == '__main__':
    main()
