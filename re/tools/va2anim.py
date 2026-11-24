#!/usr/bin/env python3
"""Parser for section 2 of the .VA2 files = the ANIMATION TABLE (read from 1b34:0d75, 1b34:0f9c, 1b34:0d5c and 168f:055d), with an exact-fit check.

Where it comes from: the actor drawing code `1b34:0f9c` asks `1b34:0d5c` for entry `[actor+0xC]` of **section 2** of the actor's sprite file
(`1b34:0d5c` = `168f:055d(sprite, section 2, entry)`: sprite + u32 header offset [2] -> table; table + u32 [entry] -> the animation) and adds 2.
The result (animation start + 2) is the **record array** that `1b34:0d75` walks.

Layout (same container idea as section 0): a u32 offset table (first entry = table size, entries relative to the section start; one u16 of padding
after the table in the files seen), then the animations back to back:
  animation = u8 flags (0 in all files), u8 record_count, record_count * 8 bytes, u16 tail (absent on the last animation of the file; always 0 so far)
  record    = u16 frame (element index in section 0), u16 mode_and_param, i16 dx, i16 dy
  mode = mode_and_param >> 14 (0 plain draw 207c:0483, 1 interpolate towards the NEXT record's frame 1e68:000d + 207c:06ad, 2 scaled 207c:050b with
         param = low 14 bits as the 8.8 factor, 3 rotated 207c:059f with param & 0xFF as the angle), param = mode_and_param & 0x3FFF
  The position of record r is the base position plus the SUM of dx / dy of records 0..r (the walk in 1b34:0d75: `x += rec[k].dx` for k = 0..r).
Section 3 (header u32 at file byte 12) is **empty in all 615 CD files** (its offset equals the file size).

Usage: python3 -I re/tools/va2anim.py <DIR with the PAKs>        -> checks every animation of every VA2 file
"""
import struct, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec


def parse_animations(d):
    """Return (animations, problems). animation = (flags, [(frame, mode, param, dx, dy)], tail or None). problems = list of strings (exact-fit violations)."""
    s2, s3 = struct.unpack_from('<II', d, 8)
    out, problems = [], []
    if s3 <= s2: return out, problems
    first = struct.unpack_from('<I', d, s2)[0]
    n = first // 4                                         # e.g. first = 0x2e = 46 bytes: 11 entries + 2 bytes of padding
    offs = [struct.unpack_from('<I', d, s2 + 4 * i)[0] for i in range(n)]
    for i, o in enumerate(offs):
        end = offs[i + 1] if i + 1 < n else s3 - s2
        pos = s2 + o
        flags, cnt = d[pos], d[pos + 1]
        recs = []
        for r in range(cnt):
            fr, w, dx, dy = struct.unpack_from('<HHhh', d, pos + 2 + 8 * r)
            recs.append((fr, w >> 14, w & 0x3FFF, dx, dy))
        expected = 2 + 8 * cnt + (2 if i + 1 < n else 0)
        tail = struct.unpack_from('<H', d, pos + 2 + 8 * cnt)[0] if i + 1 < n else None
        if pos + expected != s2 + end: problems.append(f'animation {i}: record end {expected} bytes, slot {end - o} bytes')
        out.append((flags, recs, tail))
    return out, problems


def main(dirpath):
    files = anims = recs = exact = 0; modes = Counter(); flags = Counter(); tails = Counter(); sec3 = Counter(); bad = []
    for f in sorted(Path(dirpath).glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, fl, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]
            files += 1
            s2, s3 = struct.unpack_from('<II', data, 8); sec3[len(data) - s3] += 1
            try: A, probs = parse_animations(data)
            except Exception as e: bad.append((f.name, i, str(e))); continue
            for p in probs: bad.append((f.name, i, p))
            for flg, rs, tail in A:
                anims += 1; flags[flg] += 1; recs += len(rs); exact += 1
                if tail is not None: tails[tail] += 1
                for r in rs: modes[r[1]] += 1
            exact -= len(probs)
    print(f'{files} VA2 files, {anims} animations ({recs} records): {exact} end exactly at their slot, {anims - exact} do not')
    print('flags byte values:', dict(flags), ' tail word values:', dict(tails), ' bytes between section 3 offset and file end:', dict(sec3))
    print('record modes (0 plain, 1 interpolate, 2 scaled, 3 rotated):', dict(sorted(modes.items())))
    for b in bad[:10]: print('  PROBLEM', b)


if __name__ == '__main__':
    main(sys.argv[1])
