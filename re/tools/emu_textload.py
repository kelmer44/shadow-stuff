#!/usr/bin/env python3
"""Run the game's own text loader 168f:0a97 (table, id, dest far ptr) -> length, with the tiny DOS layer of emu_loader.py, over EVERY string of every
language file of both installs, and compare the bytes it leaves in the destination buffer and its returned length with tools/text_cc4.py.
Usage: re/.venv/bin/python re/tools/emu_textload.py <SHADOWCD/SHADOW.EXE> [strings per file limit]
The file name is taken from the far pointer DS:423A/423C (the game patches the language letter into the template at DS:42CE); here we point it at our own name.
"""
import struct, sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_loader as L
import text_cc4 as T
from unicorn.x86_const import *

DS = 0x27C4; NAME = 0x2FA0; DEST = 0x7000


class M(L.Machine):
    def read(self, root, name, table, i):
        uc = self.uc; self.cur = L.Dos(root)
        uc.mem_write(NAME * 16, name.encode() + b'\0')
        uc.mem_write(DS * 16 + 0x423A, struct.pack('<HH', 0, NAME))
        uc.mem_write(DS * 16 + 0x59F8, b'\0\0\0\0')
        uc.mem_write(DEST * 16, b'\xEE' * 4096)
        sp = 0xFFF0
        stack = struct.pack('<HH', 0, L.STUB_SEG) + struct.pack('<HHHH', table, i, 0, DEST)
        sp -= len(stack); uc.mem_write(L.STK_SEG * 16 + sp, stack)
        for r, v in ((UC_X86_REG_SS, L.STK_SEG), (UC_X86_REG_SP, sp), (UC_X86_REG_DS, DS), (UC_X86_REG_ES, DS),
                     (UC_X86_REG_CS, 0x168F), (UC_X86_REG_IP, 0x0A97), (UC_X86_REG_BP, 0), (UC_X86_REG_EFLAGS, 2)):
            uc.reg_write(r, v)
        uc.emu_start(0x168F * 16 + 0x0A97, L.STUB_SEG * 16, count=5_000_000)
        n = (uc.reg_read(UC_X86_REG_DX) << 16) | uc.reg_read(UC_X86_REG_AX)
        return n, bytes(uc.mem_read(DEST * 16, min(n, 4096)))


def main():
    exe = sys.argv[1]; limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
    m = M(exe, T.CD)
    tot = good = 0; bad = []
    for root, names in ((T.CD, 'DEIST'), (T.FLOPPY, 'S')):
        for nm in names:
            name = f'{nm}.CC4'; lf = T.LangFile((root / name).read_bytes()); g = n = 0
            for k, tab in enumerate(lf.tables):
                for i, s in enumerate(tab):
                    if n >= limit: break
                    ln, got = m.read(root, name, k, i); n += 1
                    if ln == len(s) and got == s: g += 1
                    elif len(bad) < 5: bad.append((root.name, name, k, i, ln, len(s), got[:20], s[:20]))
            print(f'{"CD" if root == T.CD else "floppy":6s} {name}: real loader identical to text_cc4 on {g}/{n} strings'); tot += n; good += g
    print(f'total {good}/{tot}')
    for b in bad: print('  MISMATCH', b)
    return 0 if good == tot else 1


if __name__ == '__main__':
    sys.exit(main())
