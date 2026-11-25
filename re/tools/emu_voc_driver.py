#!/usr/bin/env python3
"""Runs the REAL play routine (AH=6, handler 0x11A) of DRV_BZ.COM (PC-speaker sample driver, interface INT F1h) in Unicorn over every sample of SMP.PAK
and checks what the driver derives from the Creative Voice header against tools/voc.py:
  - data pointer (CS:0x1F9 / segment CS:0x1F4) = first data byte, i.e. block offset 26 + 6;
  - remaining-sample counter CS:0x110 = (block size low word) - 3 = data length - 1, or 0xFFFF if the block size has a non-zero high byte;
  - repeat counter CS:0x10E = CX argument;
  - rate byte CS:0x20A = (rate*256) // 0x469E with rate = 1000000 // (256 - divisor).
(BZ was chosen because its start-up and play code does not touch the sound hardware beyond the timer; DRV_SB's AH=6 reads the same header fields.)
Usage: re/.venv/bin/python re/tools/emu_voc_driver.py"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from voc import load_pak, parse_voc
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_INSN
from unicorn.x86_const import *

SEG, SAMP, SENT = 0x2000, 0x4000, 0xFFF0
COM = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/DRV_BZ.COM').read_bytes()

def run(data, repeat):
    uc = Uc(UC_ARCH_X86, UC_MODE_16); uc.mem_map(0, 0x100000)
    uc.mem_write(SEG * 16 + 0x100, COM); uc.mem_write(SEG * 16 + SENT, b'\xf4'); uc.mem_write(SAMP * 16, data)
    uc.hook_add(UC_HOOK_INSN, lambda *a: None, None, 1, 0, UC_X86_INS_OUT)
    uc.hook_add(UC_HOOK_INSN, lambda uc, p, s, u: 0, None, 1, 0, UC_X86_INS_IN)
    for r in (UC_X86_REG_CS, UC_X86_REG_DS, UC_X86_REG_SS): uc.reg_write(r, SEG)
    uc.reg_write(UC_X86_REG_ES, SAMP); uc.reg_write(UC_X86_REG_SI, 0); uc.reg_write(UC_X86_REG_CX, repeat)
    uc.reg_write(UC_X86_REG_SP, 0xFF00); uc.mem_write(SEG * 16 + 0xFF00, struct.pack('<H', SENT))
    uc.emu_start(SEG * 16 + 0x11A, SEG * 16 + SENT, count=500000)
    g = lambda o: struct.unpack('<H', bytes(uc.mem_read(SEG * 16 + o, 2)))[0]
    return g(0x1f9), g(0x1f4), g(0x110), g(0x10e), uc.mem_read(SEG * 16 + 0x20a, 1)[0], g(0x107)

ok = bad = 0; skipped = []
for label, p in (('CD', '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/SMP.PAK'), ('floppy', '/Users/gabriel/Desktop/ags/SHADOW/SMP.PAK')):
    for i, name, typ, data in load_pak(p):
        rate, pcm, _ = parse_voc(data)
        size = data[27] | data[28] << 8 | data[29] << 16
        div = data[30]
        for rep in (1, 3):
            ptr, seg, cnt, repc, rb, playing = run(data, rep)
            exp_cnt = (size - 3) & 0xFFFF if (size >> 16) == 0 else 0xFFFF
            exp_rb = ((rate << 8) // 0x469E) & 0xFF
            good = (ptr == 32 and seg == SAMP and cnt == exp_cnt and repc == rep and rb == exp_rb and playing == 1 and exp_cnt == len(pcm) - 1)
            if good: ok += 1
            else:
                bad += 1
                if bad < 5: print('MISMATCH', label, i, rep, 'ptr', ptr, 'cnt', cnt, 'exp', exp_cnt, 'len-1', len(pcm) - 1, 'rate byte', rb, exp_rb, 'playing', playing)
print(f'BZ driver AH=6 over every sample (both releases, repeat 1 and 3): {ok} ok, {bad} bad, skipped {skipped}')
