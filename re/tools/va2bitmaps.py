#!/usr/bin/env python3
"""Check the bitmap-record format read from 247b:01d6 against every bitmap in the VA2 files (section 1 of each file).
Reading: section 1 = u32 offset table (first entry = table size), record i at section1 + table[i]: u8 width_in_16px, u8 height, then per row:
u8 run_count; runs of (u8 skip, u8 quads, u8 rem, bytes[4*quads+rem]); u8 trailing skip.  A 16-bit flags word precedes each record.
Usage: python3 -I re/tools/va2bitmaps.py <DIR>"""
import struct, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec


def parse_record(d, pos):
    w, h = d[pos], d[pos + 1]; pos += 2
    rows = []
    for _ in range(h):
        n = d[pos]; pos += 1; runs = []
        for _ in range(n):
            skip, quads, rem = d[pos:pos + 3]; pos += 3
            ln = 4 * quads + rem; runs.append((skip, ln)); pos += ln
        pos += 1                                   # trailing skip
        rows.append(runs)
    return w, h, rows, pos


def main(dirpath):
    files = recs = exact = bad = 0; fl = Counter(); widths = Counter(); overw = 0; problems = []; tails = Counter()
    for f in sorted(Path(dirpath).glob('*.PAK')):
        data0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(data0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            d = data0[ds:ds + disc] if typ == 0 else pakdec.implode(data0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            s1 = struct.unpack_from('<I', d, 4)[0]; s2 = struct.unpack_from('<I', d, 8)[0]
            if s1 >= len(d): continue
            files += 1
            n = struct.unpack_from('<I', d, s1)[0] // 4
            offs = [struct.unpack_from('<I', d, s1 + 4 * k)[0] for k in range(n)]
            for k, o in enumerate(offs):
                end = (offs[k + 1] if k + 1 < n else s2 - s1)
                try: w, h, rows, e = parse_record(d, s1 + o)
                except Exception as ex: bad += 1; continue
                recs += 1
                diff = e - (s1 + end)
                tails[diff] += 1
                fl[struct.unpack_from('<H', d, s1 + o - 2)[0] >> 12] += 1
                if any(sum(sk + ln for sk, ln in r) > 16 * w for r in rows): overw += 1
    print(f'{files} files with a section 1; {recs} bitmap records parsed, {bad} errors')
    print('end of parsed record minus start of next record (bytes):', dict(tails.most_common(6)))
    print('flags word (top nibble) preceding each record:', dict(fl.most_common(6)))
    print('records with a row wider than width*16 pixels:', overw)


if __name__ == '__main__':
    main(sys.argv[1])
