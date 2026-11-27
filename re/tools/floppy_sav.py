#!/usr/bin/env python3
"""Reader of the FLOPPY save file layout (read from 108b:093f save, 108b:0b48 load, 108b:04c6 slot scan, 1a52:07c3 / 1a52:0696 state write / read, 1a52:0458 scramble):
  bytes 0..29    slot name (NUL-terminated text typed by the player; 'INIT' in INIT.SAV)
  bytes 30..59   30 bytes = 15 words from DS:0094 (selected item, selected slot, verb, language DS:009C, voice/palette state ...)
  bytes 60..3959 3,900 bytes = DS:23B2..32ED, each byte i XOR (5 * (i + 1)) & 0xFF
  There is NO 'NED' signature (the CD has 4 signature bytes first, name at 4..33, block at 34..63, state 64..3965 = 3,902 bytes DS:2DEE..3D2B).
  Any existing file counts as a save in the slot scan. Path: '<drive letter>:ctu<digit>.sav' (letter = 'A' + DS:00DA, default C); INIT.SAV is opened from the path at DS:0304.
Usage: python3 -I re/tools/floppy_sav.py <file>"""
import struct, sys

def decode(d):
    if len(d) != 3960: raise ValueError('size %d, expected 3960' % len(d))
    name = d[:30].split(b'\0')[0].decode('latin-1'); block = d[30:60]
    st = bytes(b ^ ((5 * (i + 1)) & 0xFF) for i, b in enumerate(d[60:3960]))
    return name, block, st

if __name__ == '__main__':
    name, block, st = decode(open(sys.argv[1], 'rb').read())
    w = lambda o: struct.unpack_from('<h', st, o)[0]
    print('name %r' % name); print('block words', struct.unpack('<15h', block))
    print('state: chapter (DS:23B6) %d, scene (DS:23BC) %d, music vol (23D2) %d, sample vol (23D4) %d, speed row (23D6) %d, 3-position row (23DC) %d' % (w(0x04), w(0x0A), w(0x20), w(0x22), w(0x24), w(0x2A)))
