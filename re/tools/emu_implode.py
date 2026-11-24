#!/usr/bin/env python3
"""Run the game's own implode routine (SHADOW.EXE 23dc:0318) in Unicorn and compare it with tools/pakdec.py.

Usage: re/.venv/bin/python re/tools/emu_implode.py <SHADOW.EXE> <PAK DIR> [max_entries]

Real-mode 16-bit: the MZ image is loaded at paragraph 0x1000 (the same base as the Ghidra program) with its
relocations applied, so every address in the ledger is directly runnable. Only the routine and its callees run;
no DOS, no game state.
Call convention (from the decompilation and the caller 1ecd:000a), cdecl, far, args pushed right to left:
    implode(flags, src_off, src_seg, dst_off, dst_seg, size_lo, size_hi, scratch_off, scratch_seg)
"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_CODE, UcError
from unicorn.x86_const import *

BASE = 0x1000
SRC_SEG, SCR_SEG, DST_SEG, STK_SEG, STUB_SEG = 0x3000, 0x5000, 0x6000, 0x9000, 0x9f00
FUNC_CS, FUNC_IP = 0x23dc, 0x0318


def load_image(path):
    d = Path(path).read_bytes()
    nrel = struct.unpack_from('<H', d, 6)[0]; hdr = struct.unpack_from('<H', d, 8)[0] * 16
    roff = struct.unpack_from('<H', d, 0x18)[0]
    img = bytearray(d[hdr:])
    for i in range(nrel):
        off, seg = struct.unpack_from('<HH', d, roff + 4 * i)
        lin = seg * 16 + off
        w = struct.unpack_from('<H', img, lin)[0]
        struct.pack_into('<H', img, lin, (w + BASE) & 0xFFFF)
    return bytes(img)


class Emu:
    def __init__(self, exe):
        self.image = load_image(exe)
        self.uc = Uc(UC_ARCH_X86, UC_MODE_16)
        self.uc.mem_map(0, 0x100000)
        self.uc.mem_write(BASE * 16, self.image)
        self.uc.mem_write(STUB_SEG * 16, b'\xf4')   # HLT, never reached: we stop at its address

    def call(self, flags, src, dst_size, max_ins=200_000_000):
        uc = self.uc
        uc.mem_write(SRC_SEG * 16, src)
        uc.mem_write(DST_SEG * 16, b'\xaa' * dst_size)       # poison: untouched bytes would show up
        uc.mem_write(SCR_SEG * 16, b'\x00' * 0x10000)
        args = [flags, 0, SRC_SEG, 0, DST_SEG, dst_size & 0xFFFF, dst_size >> 16, 0, SCR_SEG]
        sp = 0xFFF0
        stack = struct.pack('<HH', 0, STUB_SEG) + struct.pack('<9H', *args)   # far return address, then args
        sp -= len(stack)
        uc.mem_write(STK_SEG * 16 + sp, stack)
        for r, v in ((UC_X86_REG_SS, STK_SEG), (UC_X86_REG_SP, sp), (UC_X86_REG_DS, 0x27c4 + BASE - BASE),
                     (UC_X86_REG_ES, 0x27c4), (UC_X86_REG_CS, FUNC_CS), (UC_X86_REG_IP, FUNC_IP),
                     (UC_X86_REG_BP, 0), (UC_X86_REG_FLAGS, 0x0002)):
            uc.reg_write(r, v)
        n = [0]
        def hook(u, addr, size, ud): n[0] += 1
        h = uc.hook_add(UC_HOOK_CODE, hook)
        try:
            uc.emu_start(FUNC_CS * 16 + FUNC_IP, STUB_SEG * 16, count=max_ins)
        finally:
            uc.hook_del(h)
        out = bytes(uc.mem_read(DST_SEG * 16, dst_size))
        return out, n[0], uc.reg_read(UC_X86_REG_SP)


def main():
    exe, pakdir = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    emu = Emu(exe)
    done = same = diff = untouched = skipped = 0
    worst = 0; first_diff = []
    for f in sorted(Path(pakdir).glob('*.PAK')):
        d = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            if typ != 1: continue
            if usize > 0x2f000 or disc > 0x1f000: skipped += 1; continue
            if done >= limit: break
            lit, big = pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags)
            ours, _ = pakdec.implode(d[ds:ds + disc], usize, lit, big)
            try:
                theirs, ins, sp = emu.call(flags, d[ds:ds + disc], usize)
            except UcError as e:
                diff += 1; first_diff.append((f.name, i, f'emulation error {e}')); done += 1; continue
            done += 1; worst = max(worst, ins)
            if theirs == ours: same += 1
            else:
                diff += 1
                k = next((j for j in range(usize) if theirs[j] != ours[j]), -1)
                if len(first_diff) < 5: first_diff.append((f.name, i, usize, 'first differing byte', k, 'untouched bytes', theirs.count(0xaa)))
    print(f'entries run {done}: identical {same}, different {diff}; most instructions for one entry {worst:,}; skipped (too big for the harness memory map) {skipped}')
    for x in first_diff: print('  ', x)


if __name__ == '__main__':
    main()
