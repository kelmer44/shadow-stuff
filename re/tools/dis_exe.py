#!/usr/bin/env python3
"""Disassemble a stretch of a real-mode MZ program (Ghidra-style seg:off, load segment 0x1000).  Usage: dis_exe.py floppy|cd|demo1 SEG:OFF LENGTH
Branch targets inside the stretch are labelled; far calls show the callee segment as Ghidra would (file segment + 0x1000)."""
import struct, sys, capstone
P = {'demo1': '/Users/gabriel/Desktop/source/shadow-stuff/re/demo/DEMO1.EXE', 'floppy': '/Users/gabriel/Desktop/source/shadow-stuff/re/floppy/SHADOW.EXE', 'cd': '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'}
d = open(P[sys.argv[1]], 'rb').read(); h = struct.unpack_from('<14H', d, 0); img = d[h[4] * 16:]
seg, off = (int(x, 16) for x in sys.argv[2].split(':')); n = int(sys.argv[3], 0)
o = (seg - 0x1000) * 16 + off
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
for i in md.disasm(img[o:o + n], off):
    extra = ''
    if i.bytes[0] == 0x9a: extra = '   ; far call %04x:%04x' % (struct.unpack_from('<H', bytes(i.bytes), 3)[0] + 0x1000, struct.unpack_from('<H', bytes(i.bytes), 1)[0])
    print('%04x  %-24s %-6s %s%s' % (i.address, bytes(i.bytes).hex(' '), i.mnemonic, i.op_str, extra))
