#!/usr/bin/env python3
"""Reader / unpacker of the floppy version's .CC1 archives (CTUS.CC1 = the game, INFO.CC1 = the launcher menu).
Written from the assembly of TATOU.COM (the loader, 1000:0510 reads an entry, 1000:037b decompresses), not from any other source.

Archive:   u16 BE N (number of entries), then N x u32 BE offsets (relative to the end of this table, i.e. to 2 + 4*N),
           entry: u32 BE compressed size, u32 BE unpacked size, then the compressed data.
Data:      a sequence of blocks; a block starts with 4 bytes: n (u8), more (u8, non-zero: another block follows), len (u16 LE).
           n == 0: `len` raw bytes follow.
           else:   three tables of n bytes (A, B, C), then `len` coded bytes. Entry e (1..n) says: the symbol A[e] stands for B[e] followed by C[e].
                   A coded byte b is expanded by expand(b, limit = infinity): take the entry e < limit with A[e] == b that has the greatest index;
                   if there is none the byte is a literal, else the result is expand(B[e], e) + expand(C[e], e).
Usage:     python3 -I re/tools/cc1.py list <FILE.CC1>
           python3 -I re/tools/cc1.py extract <FILE.CC1> <INDEX> <OUT>"""
import struct, sys


def block_decode(d, pos):
    """decode one block at d[pos:]; returns (bytes, new pos, more flag)"""
    n, more, ln = d[pos], d[pos + 1], struct.unpack_from('<H', d, pos + 2)[0]; pos += 4
    if n == 0:
        return bytes(d[pos:pos + ln]), pos + ln, more
    A = d[pos:pos + n]; B = d[pos + n:pos + 2 * n]; C = d[pos + 2 * n:pos + 3 * n]; pos += 3 * n
    chain = [[] for _ in range(256)]                     # entries (1-based) per symbol, ascending
    for e in range(1, n + 1): chain[A[e - 1]].append(e)
    out = bytearray()

    def expand(sym, limit):
        stack = [(sym, limit)]
        while stack:
            s, lim = stack.pop()
            e = 0
            for c in reversed(chain[s]):
                if c < lim: e = c; break
            if e == 0: out.append(s)
            else: stack.append((C[e - 1], e)); stack.append((B[e - 1], e))      # left first
    for b in d[pos:pos + ln]: expand(b, 1 << 30)
    return bytes(out), pos + ln, more


def entry_table(d):
    n = struct.unpack_from('>H', d, 0)[0]
    base = 2 + 4 * n
    return [base + struct.unpack_from('>I', d, 2 + 4 * i)[0] for i in range(n)]


def read_entry(d, i):
    off = entry_table(d)[i]
    comp, size = struct.unpack_from('>II', d, off); pos = off + 8; end = pos + comp
    out = bytearray()
    while True:
        blk, pos, more = block_decode(d, pos)
        out += blk
        if not more: break
    if pos != end: raise ValueError('entry %d: coded data ends at %d, header says %d' % (i, pos, end))
    if len(out) != size: raise ValueError('entry %d: %d bytes unpacked, header says %d' % (i, len(out), size))
    return bytes(out)


if __name__ == '__main__':
    cmd, path = sys.argv[1], sys.argv[2]
    d = open(path, 'rb').read()
    if cmd == 'list':
        for i, off in enumerate(entry_table(d)):
            comp, size = struct.unpack_from('>II', d, off)
            print(i, 'offset', off, 'packed', comp, 'unpacked', size)
    elif cmd == 'extract':
        open(sys.argv[4], 'wb').write(read_entry(d, int(sys.argv[3])))
