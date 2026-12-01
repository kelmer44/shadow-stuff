#!/usr/bin/env python3
"""Scan every entry of the spoken-text files (D00..D07.NAR): offsets, first byte (the original's piece flag), VOC layout, and the engine's end-of-entry rule.
Engine rule (resourcemgr.cpp NarResourceLoader::load): offset = dword[index]; end = the next non-zero dword within the table, else the file size; data = bytes [offset, end - 1) .
Usage: python3 -I re/tools/nar_scan.py <NAR file> [...]"""
import struct, sys
from pathlib import Path

def scan(path):
    d = Path(path).read_bytes()
    k = 0
    while struct.unpack_from('<I', d, 4 * k)[0] == 0 and 4 * k < len(d) - 4: k += 1      # the loader skips leading zero dwords
    first = struct.unpack_from('<I', d, 4 * k)[0]
    n = first // 4; offs = list(struct.unpack_from('<%dI' % n, d, 0))
    res = dict(file=Path(path).name, size=len(d), table=n, zero=[], flag={}, bad=[], nonmono=0, over64=0, maxlen=0, pieces_mismatch=[])
    prev = 0
    for i, o in enumerate(offs):
        if i == 0: continue                                  # entry 0 is the table size itself
        if o == 0: res['zero'].append(i); continue
        if o < prev: res['nonmono'] += 1
        prev = max(prev, o)
        nxt = next((x for x in offs[i + 1:] if x), len(d))   # the engine's rule: next non-zero table entry, else the file size
        end = nxt - 1                                        # dataSize = next - offset - 1
        e = d[o:end]
        fb = e[0] if e else -1; res['flag'][fb] = res['flag'].get(fb, 0) + 1
        # the VOC body as the sound driver reads it: header 26 bytes, one data block, terminator
        if e[1:19] != b'reative Voice File' or e[19] != 0x1A: res['bad'].append((i, 'magic')); continue
        hs, ver, chk = struct.unpack_from('<HHH', e, 20)
        if hs != 26 or chk != ((~ver + 0x1234) & 0xFFFF): res['bad'].append((i, 'header')); continue
        bt = e[26]; size = e[27] | e[28] << 8 | e[29] << 16
        if bt != 1: res['bad'].append((i, 'block %d' % bt)); continue
        res['maxlen'] = max(res['maxlen'], len(e)); res['over64'] += len(e) > 65536
        tail = len(e) - 26 - 4 - size                        # bytes after the data block: the terminator (1) expected
        if tail not in (0, 1): res['pieces_mismatch'].append((i, len(e), size, tail))
        if nxt - o - 1 != len(e): res['bad'].append((i, 'len'))
    return res

if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = scan(p)
        print('%s: %d bytes, table %d entries, %d zero offsets %s, non-monotonic %d, first-byte values %s, longest entry %d, entries over 64 KB %d' % (
            r['file'], r['size'], r['table'], len(r['zero']), r['zero'][:12], r['nonmono'], dict(sorted(r['flag'].items())), r['maxlen'], r['over64']))
        print('   not a plain VOC / bad: %s; block length vs entry length (index, entry, block, tail) differing: %s' % (r['bad'][:8], r['pieces_mismatch'][:8]))
