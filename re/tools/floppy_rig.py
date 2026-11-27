#!/usr/bin/env python3
"""A small Unicorn rig for the FLOPPY program (re/floppy/SHADOW.EXE): loads it with its relocations at segment 0x1000 (so Ghidra's addresses apply, data
segment 0x213A), calls far routines with word arguments, runs hardware interrupt routines with a scripted port 0x60, and stands in for chosen callees
(arguments recorded). Written for Step 69 (rows F036 / F037 of re/FLOPPY_WORKLIST.md); the pacing rig of emu_floppy_pace.py is the ancestor.
Usage as a module:
    r = FloppyRig(); r.reset(); r.stub(0x13F2, 0x10C6, 'stop', 2)
    r.isr(0x1E23, 0x01CE, scan)          # keyboard interrupt with `scan` on port 0x60
    r.call(0x13F2, 0x1E9C)               # far call, returns when the routine returns
    r.w(0x41C4) / r.b(0x41C8) / r.setw(addr, value)   # data segment access
"""
import struct
from pathlib import Path
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_CODE, UC_HOOK_INSN, UcError
from unicorn.x86_const import *

EXE = Path(__file__).resolve().parents[1] / 'floppy' / 'SHADOW.EXE'
LOAD = 0x1000; DS = 0x213A; STUB = 0x9000


def load_exe():
    d = EXE.read_bytes(); h = struct.unpack_from('<14H', d, 0)
    img = bytearray(d[h[4] * 16:]); nrel, roff = h[3], h[12]
    for i in range(nrel):
        o, s = struct.unpack_from('<HH', d, roff + 4 * i); a = s * 16 + o
        struct.pack_into('<H', img, a, (struct.unpack_from('<H', img, a)[0] + LOAD) & 0xFFFF)
    return bytes(img)


class FloppyRig:
    def __init__(self):
        self.img = load_exe(); self.uc = Uc(UC_ARCH_X86, UC_MODE_16); self.uc.mem_map(0, 0x100000)
        self.port60 = 0; self.log = []; self.stubs = {}; self.hooks = {}
        self.uc.hook_add(UC_HOOK_INSN, self._in, None, 1, 0, UC_X86_INS_IN)
        self.uc.hook_add(UC_HOOK_INSN, self._out, None, 1, 0, UC_X86_INS_OUT)
        self.uc.hook_add(UC_HOOK_CODE, self._code)
        self.uc.mem_write(LOAD * 16, self.img); self.snap = bytes(self.uc.mem_read(DS * 16, 0x10000))

    # ---- state
    def reset(self):
        self.uc.mem_write(LOAD * 16, self.img); self.uc.mem_write(DS * 16, self.snap); self.uc.ctl_flush_tb(); self.log = []
    def b(self, a): return self.uc.mem_read(DS * 16 + a, 1)[0]
    def w(self, a): return struct.unpack('<H', bytes(self.uc.mem_read(DS * 16 + a, 2)))[0]
    def setw(self, a, v): self.uc.mem_write(DS * 16 + a, struct.pack('<H', v & 0xFFFF))
    def setb(self, a, v): self.uc.mem_write(DS * 16 + a, bytes([v & 0xFF]))

    # ---- hooks
    def _in(self, uc, port, size, ud): return self.port60 if port == 0x60 else 0
    def _out(self, uc, port, size, val, ud): self.log.append(('out', port, val))
    def stub(self, seg, off, name, nargs, ret=None, fn=None): self.stubs[seg * 16 + off] = (name, nargs, ret, fn)   # ret: value left in AX; fn(rig) runs when the stub is hit
    def on(self, seg, off, fn): self.hooks[seg * 16 + off] = fn         # fn(rig) is called each time execution reaches seg:off (before the instruction runs)
    def _code(self, uc, addr, size, ud):
        h = self.hooks.get(addr)
        if h: h(self)
        s = self.stubs.get(addr)
        if not s: return
        name, n, ret, fn = s; ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        raw = bytes(uc.mem_read(ss * 16 + sp, 4 + 2 * n)); ip, cs = struct.unpack_from('<HH', raw)
        self.log.append((name,) + struct.unpack_from('<%dH' % n, raw, 4))
        if ret is not None: uc.reg_write(UC_X86_REG_AX, ret & 0xFFFF)
        if fn: fn(self)
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)       # far return

    # ---- running
    def _run(self, seg, off, max_ins):
        uc = self.uc
        for r in (UC_X86_REG_DS, UC_X86_REG_ES): uc.reg_write(r, DS)
        uc.reg_write(UC_X86_REG_CS, seg); uc.reg_write(UC_X86_REG_IP, off)
        try: uc.emu_start(seg * 16 + off, STUB * 16, count=max_ins)
        except UcError as e: raise RuntimeError('emulation error %s at %04x:%04x' % (e, uc.reg_read(UC_X86_REG_CS), uc.reg_read(UC_X86_REG_IP)))
        if uc.reg_read(UC_X86_REG_CS) != STUB: raise RuntimeError('instruction limit reached at %04x:%04x' % (uc.reg_read(UC_X86_REG_CS), uc.reg_read(UC_X86_REG_IP)))
    def call(self, seg, off, args=(), max_ins=200000):
        uc = self.uc; uc.reg_write(UC_X86_REG_SS, 0x5000); sp = 0xF000
        for a in reversed(args): sp -= 2; uc.mem_write(0x5000 * 16 + sp, struct.pack('<H', a & 0xFFFF))
        sp -= 4; uc.mem_write(0x5000 * 16 + sp, struct.pack('<HH', 0, STUB))                  # far return address
        uc.reg_write(UC_X86_REG_SP, sp); self._run(seg, off, max_ins)
    def isr(self, seg, off, scan, max_ins=20000):
        """hardware interrupt: flags, cs, ip of the stub on the stack (iret returns there), scan code on port 0x60"""
        uc = self.uc; self.port60 = scan; uc.reg_write(UC_X86_REG_SS, 0x5000); sp = 0xF000 - 6
        uc.mem_write(0x5000 * 16 + sp, struct.pack('<HHH', 0, STUB, 0x0202)); uc.reg_write(UC_X86_REG_SP, sp)
        self._run(seg, off, max_ins)


if __name__ == '__main__':
    r = FloppyRig(); r.reset(); r.setw(0x41CC, 0)
    for name, scan in (('up down', 0x48), ('left down', 0x4B), ('space down', 0x39), ('Enter down', 0x1C), ('Enter up', 0x9C), ('left up', 0xCB)):
        r.isr(0x1E23, 0x01CE, scan); print('%-11s -> keys DS:41C4 = %#04x   last key DS:41C8 = %#04x   buttons DS:41CE = %#x' % (name, r.b(0x41C4), r.b(0x41C8), r.w(0x41CE)))
