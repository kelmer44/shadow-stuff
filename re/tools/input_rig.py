#!/usr/bin/env python3
"""Shared Unicorn rig for the input layer (Step 30): runs the REAL routines of SHADOW.EXE (loaded at 1000 with relocations) with
 - stubs for outside routines: code hooks that pop a far return frame, record (name, args...) and optionally set AX/DX from a callback,
 - software interrupt hooks (INT 21h get/set vector, INT 33h mouse driver) driven by a Python callback,
 - IN/OUT port hooks (keyboard controller 60h, system control 61h, PIC 20h).
Return frame is 6 bytes (IP, CS, FLAGS): works for retf, ret-after-push-cs and iret alike.
The whole data segment (DS = 27C4) is compared by the callers; code memory is restored before every run (the keyboard tables live in code segment 223E)."""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_puzzle
from emu_raster import Real
from emu_puzzle import DS, STK_SEG, STUB_SEG
from unicorn import UC_HOOK_CODE, UC_HOOK_INTR, UC_HOOK_INSN
from unicorn.x86_const import *

emu_puzzle.STUBS.clear()
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
CS_KEY = 0x223E
W16 = lambda m, a, v: struct.pack_into('<H', m, a, v & 0xFFFF)
U16 = lambda m, a: struct.unpack_from('<H', m, a)[0]


class Rig:
    def __init__(self):
        self.real = Real(EXE); self.uc = self.real.uc
        self.dseg0 = bytes(self.uc.mem_read(DS * 16, 0x10000)); self.img = bytes(self.uc.mem_read(0x10000, 0x60000))
        self.log = []; self.stubs = {}; self.ports = {}; self.out = []; self.int_cb = None; self.reset_hit = False
        self.uc.hook_add(UC_HOOK_INTR, self._intr)
        self.uc.hook_add(UC_HOOK_INSN, self._in, None, 1, 0, UC_X86_INS_IN)
        self.uc.hook_add(UC_HOOK_INSN, self._out, None, 1, 0, UC_X86_INS_OUT)
        self.uc.mem_write(0xFFFF0, b'\xEA\x00\x00' + struct.pack('<H', STUB_SEG))     # FFFF:0000 (BIOS reset vector): far jump to the stop address
        self.uc.hook_add(UC_HOOK_CODE, self._reset, begin=0xFFFF0, end=0xFFFF0)

    # ---- stubs
    def stub(self, seg, off, name, nargs, ret=None, fmt=None):
        """ret: None, or callable(rig, args) -> value for AX (DX untouched)."""
        a = seg * 16 + off
        if a not in self.stubs: self.uc.hook_add(UC_HOOK_CODE, self._stub, begin=a, end=a)
        self.stubs[a] = (name, nargs, ret, fmt)

    def unstub_all(self):
        for a in self.stubs: self.stubs[a] = None

    def _stub(self, uc, addr, size, ud):
        if self.stubs[addr] is None: return
        name, n, ret, fmt = self.stubs[addr]
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        raw = bytes(uc.mem_read(ss * 16 + sp, 4 + 2 * n)); ip, cs = struct.unpack_from('<HH', raw)
        a = struct.unpack_from(f'<{n}H', raw, 4)
        logged = fmt(self, a) if fmt else a
        if logged is not None: self.log.append((name,) + tuple(logged))
        if ret:
            v = ret(self, a)
            if isinstance(v, tuple): uc.reg_write(UC_X86_REG_AX, v[0] & 0xFFFF); uc.reg_write(UC_X86_REG_DX, v[1] & 0xFFFF)
            else: uc.reg_write(UC_X86_REG_AX, v & 0xFFFF)
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)

    def _reset(self, uc, addr, size, ud):
        self.reset_hit = True

    # ---- interrupts and ports
    def _intr(self, uc, intno, ud):
        if self.int_cb is None: raise RuntimeError(f'unexpected int {intno:#x}')
        self.int_cb(self, uc, intno)

    def _in(self, uc, port, size, ud):
        self.log.append(('in', port)); return self.ports[port]

    def _out(self, uc, port, size, value, ud):
        self.log.append(('out', port, value & (0xFF if size == 1 else 0xFFFF)))

    # ---- state
    def reset(self, ds):
        self.uc.mem_write(0x10000, self.img); self.uc.ctl_flush_tb(); self.uc.mem_write(DS * 16, bytes(ds))
        self.log = []; self.reset_hit = False

    def ds(self): return bytearray(self.uc.mem_read(DS * 16, 0xF000))      # the top 4 KB hold the stack of the harness
    def cs(self, n=0x500): return bytearray(self.uc.mem_read(CS_KEY * 16, n))
    def set_cs(self, off, data): self.uc.mem_write(CS_KEY * 16 + off, bytes(data))

    def call(self, seg, off, args=(), regs=None, max_ins=2_000_000, iret=False):
        uc = self.uc; sp = 0xFFF0
        stack = struct.pack('<HHH' if iret else '<HH', *((0, STUB_SEG, 2) if iret else (0, STUB_SEG))) + struct.pack(f'<{len(args)}H', *[a & 0xFFFF for a in args])
        sp -= len(stack); uc.mem_write(DS * 16 + sp, stack)
        base = {UC_X86_REG_SS: DS, UC_X86_REG_SP: sp, UC_X86_REG_DS: DS, UC_X86_REG_ES: DS, UC_X86_REG_CS: seg, UC_X86_REG_IP: off,
                UC_X86_REG_BP: 0, UC_X86_REG_EFLAGS: 2, UC_X86_REG_AX: 0, UC_X86_REG_BX: 0, UC_X86_REG_CX: 0, UC_X86_REG_DX: 0, UC_X86_REG_SI: 0, UC_X86_REG_DI: 0}
        base.update(regs or {})
        for r, v in base.items(): uc.reg_write(r, v)
        uc.emu_start(seg * 16 + off, STUB_SEG * 16, count=max_ins)
        if uc.reg_read(UC_X86_REG_CS) * 16 + uc.reg_read(UC_X86_REG_IP) != STUB_SEG * 16: raise TimeoutError('instruction limit: the routine did not return')
        return uc.reg_read(UC_X86_REG_AX)

    def regs(self, names=('AX', 'BX', 'CX', 'DX', 'SI', 'DI', 'BP', 'DS', 'ES', 'SS')):
        return {n: self.uc.reg_read(getattr(__import__('unicorn.x86_const', fromlist=['x']), 'UC_X86_REG_' + n)) for n in names}
