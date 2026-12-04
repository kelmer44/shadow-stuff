#!/usr/bin/env python3
"""Global symbols of the Borland (Turbo Debugger) table appended to an MZ file, e.g. the demo's BA2.EXE.
Table: u16 0x52FB, u16 version, u32 name pool size, u16 names, u16 types, u16 members, u16 symbols, u16 globals, u16 modules, ...
Name pool = the last bytes of the file (NUL terminated, indices from 1). Symbol record (9 bytes): u16 name, u16 type, u16 offset,
u16 segment (relative to the load image), u8 class. The offset of the record array is found by locating the record of '_main'.
Usage: python3 -I re/tools/tds_symbols.py <EXE>     prints  SEG:OFF class name"""
import struct, sys

d = open(sys.argv[1], 'rb').read()
h = struct.unpack_from('<14H', d)
t = d[(h[2] - 1) * 512 + h[1] if h[1] else h[2] * 512:]
magic, ver, poolsize, nnames, ntypes, nmembers, nsyms, nglobals = struct.unpack_from('<HHIHHHHH', t)
assert magic == 0x52FB
names = t[len(t) - poolsize:].split(b'\0')[:nnames]
want = names.index(b'_main') + 1


def rec(base, i):
    return struct.unpack_from('<HHHHB', t, base + 9 * i)


def score(base):
    r = [rec(base, i) for i in range(nglobals)]
    return sum(0 < x[0] <= nnames and x[3] < 0x2000 for x in r) + 1000 * any(x[0] == want for x in r)


base = max(range(16, 200), key=score)
print(f'# version {ver:04x}, {nglobals} globals, record array at table+{base}, {score(base) % 1000} records plausible', file=sys.stderr)
for i in range(nglobals):
    n, typ, off, seg, cls = rec(base, i)
    if 0 < n <= nnames:
        print(f'{seg:04x}:{off:04x} {cls} {names[n - 1].decode("latin1")}')
