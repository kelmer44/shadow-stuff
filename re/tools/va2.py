#!/usr/bin/env python3
"""Parser for the vector-animation (.VA2) elements, written from the assembly of 207c:0483 (draw) and its shape handlers.
It is a *reading check*: if the format reading is right, every element of every file parses to exactly the next element's offset.

File layout (from 207c:0483):  u16 [0] = offset of section 0 (the element section, 0x10 in every file seen); the header holds u32 section offsets.
Section 0 starts with a u32 offset table (first entry = table size, as in .CC4); element i is at section0 + table[i].
Element: u8 flags, u8 command_count, then commands, then a u16 tail on every element except the last of the file (meaning unknown, not read by the draw routines). Command: u8 type, u8 point_count, u8 param1 (outline/second colour or index lo),
u8 param2 (colour or index hi), then points: (x, y) as two int16 each, or two signed bytes each when flags & 0x10.
Types 2 and 3 are followed, in the draw routine, by a skip of (256 - point_count) * 4 bytes (see 207c:08f2).

Usage: python3 -I re/tools/va2.py <DIR with PAKs>
"""
import struct, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec


def parse_element(d, pos, limit, has_tail=True):
    """Return (flags, commands, end_pos). commands = [(type, npts, p1, p2, points)]."""
    flags, ncmd = d[pos], d[pos + 1]; pos += 2
    cmds = []
    for _ in range(ncmd):
        t, n, p1, p2 = d[pos:pos + 4]; pos += 4
        pts = []
        for _ in range(n):
            if flags & 0x10:
                x, y = struct.unpack_from('<bb', d, pos); pos += 2
            else:
                x, y = struct.unpack_from('<hh', d, pos); pos += 4
            pts.append((x, y))
        if t in (2, 3): pos += (256 - n) * 4
        cmds.append((t, n, p1, p2, pts))
        if pos > limit: raise ValueError('element overruns its slot')
    tail = None
    if has_tail:
        tail = struct.unpack_from('<H', d, pos)[0]; pos += 2    # a 2-byte word after the commands; no draw routine reads it
    return flags, cmds, pos, tail


def parse_file(d):
    sec0 = struct.unpack_from('<H', d, 0)[0]
    sec1 = struct.unpack_from('<I', d, 4)[0]            # next section: end of section 0
    n = struct.unpack_from('<I', d, sec0)[0] // 4
    offs = [struct.unpack_from('<I', d, sec0 + 4 * i)[0] for i in range(n)]
    out = []
    for i, o in enumerate(offs):
        end = (offs[i + 1] if i + 1 < n else sec1 - sec0)
        flags, cmds, e, tail = parse_element(d, sec0 + o, sec0 + end + 4, has_tail=(i + 1 < n))   # the last element has no tail word
        out.append((flags, cmds, e - (sec0 + end), tail))      # third value: difference to the slot end (0 = exact)
    return out


def main(dirpath):
    types = Counter(); flagc = Counter(); tails = Counter(); files = ok_files = elems = exact = bad = 0; problems = []; npcounts = Counter()
    for f in sorted(Path(dirpath).glob('*.PAK')):
        d = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            data = d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            files += 1
            try: res = parse_file(data)
            except Exception as e:
                bad += 1
                if len(problems) < 5: problems.append((f.name, i, name[2:12], str(e)))
                continue
            ok_files += 1
            for fl, cmds, diff, tail in res:
                if tail is not None: tails[tail] += 1
                elems += 1; exact += (diff == 0); flagc[fl & 0xB0] += 1
                if diff != 0 and len(problems) < 8: problems.append((f.name, i, name[2:12], f'slot ends {diff:+d} bytes from parsed end'))
                for t, n, p1, p2, pts in cmds: types[t] += 1
    print(f'{files} VA2 files: {ok_files} parsed without error, {bad} failed; {elems} elements, {exact} end exactly at their slot end ({100*exact/max(elems,1):.2f}%)')
    print('command types seen:', dict(sorted(types.items())))
    print('element flag bits (0x10 byte coords, 0x20/0x80 mirror):', dict(sorted(flagc.items())))
    print('tail word values:', dict(tails.most_common(8)))
    for p in problems[:8]: print('  ', p)


if __name__ == '__main__':
    main(sys.argv[1])
