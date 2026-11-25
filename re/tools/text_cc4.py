#!/usr/bin/env python3
"""Parser/decoder of the language files (D/E/I/S/T.CC4 on the CD, S.CC4 on the floppy), written from the original
loader 168f:0a97 and its byte decoder 168f:09d2 (reading the assembly, not comet).

Format (all little endian):
  file   = u32 table_offset[N]            N = first dword / 4; table k = bytes [off[k], off[k+1]) (last: to end of file)
  table  = u32 str_offset[M+1]            M+1 = first dword / 4; string i = bytes [str_offset[i], str_offset[i+1]) of the table,
                                          the last dword is an END SENTINEL (the table size), so there are M strings
  text   = obfuscated: plain[j] = (file[j] - 0x54 * (rel + j + 1)) & 0xFF   with rel = str_offset[i] - header_size,
           j = byte index inside the string; the loader reads (end - start + 1) bytes, one more than the string.
Decoded string = '*' line (NUL line)* NUL '*'  (a leading and trailing star bracket the lines; the drawing routines stop on '*').
Usage: python3 -I re/tools/text_cc4.py test        check every file of both installs
       python3 -I re/tools/text_cc4.py dump <file.CC4> <outdir>
"""
import struct, sys
from pathlib import Path

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
FLOPPY = Path('/Users/gabriel/Desktop/ags/SHADOW')


def decode_bytes(raw, rel):
    """168f:09d2: dest[j] -= (0x54 * (rel + j + 1)) & 0xFF (mod 256)."""
    return bytes((b - 0x54 * (rel + j + 1)) & 255 for j, b in enumerate(raw))


class LangFile:
    def __init__(self, data):
        self.d = data
        n = struct.unpack_from('<I', data, 0)[0] // 4
        self.top = list(struct.unpack_from(f'<{n}I', data, 0))
        self.end = self.top[1:] + [len(data)]
        self.problems = []
        self.tables = [self._table(k) for k in range(n)]

    def _table(self, k):
        d, a, e = self.d, self.top[k], self.end[k]
        hdr = struct.unpack_from('<I', d, a)[0]
        raw = list(struct.unpack_from(f'<{hdr // 4}I', d, a))
        offs = [raw[0]]                                   # the loader never counts: it only reads entry id and id+1.
        for v in raw[1:]:                                 # We keep entries while they increase and stay inside the table region;
            if v <= offs[-1] or v > e - a: break          # the dwords after that are stale bytes in the header gap (German table 4)
            offs.append(v)
        m = len(offs) - 1
        self.hdr_dwords = getattr(self, 'hdr_dwords', {}); self.hdr_dwords[k] = (hdr // 4, len(offs))
        self.sentinel = getattr(self, 'sentinel', {}); self.sentinel[k] = (offs[-1], e - a)
        out = []
        for i in range(m):
            c, dd = offs[i], offs[i + 1]
            out.append(decode_bytes(d[a + c:a + dd + 1], c - hdr))   # loader reads one extra byte
        return out


def clean(s):
    """A string that decodes like text: '*' ... '*', NUL terminated lines, no control bytes (0x01..0x1F) or 0x7F."""
    return s[:1] == b'*' and s[-1:] == b'*' and (len(s) == 1 + 1 or s[-2:] == b'\0*') and \
        not any(0 < c < 32 or c == 0x7f for c in s[1:-1]) and b'*' not in s[1:-1]


def lines_of(s):
    if s[:1] == b'*': s = s[1:]
    if s[-2:] == b'\0*': s = s[:-2]
    return s.split(b'\0')


def check(path, label):
    lf = LangFile(path.read_bytes())
    n = sum(len(t) for t in lf.tables)
    junk = [(k, i) for k, t in enumerate(lf.tables) for i, x in enumerate(t) if not clean(x)]
    gap = {k: v for k, v in lf.sentinel.items() if v[0] != v[1] - 1}
    print(f'{label:10s} {len(lf.tables)} tables, {n} strings, clean {n - len(junk)}, not clean {len(junk)} {junk[:8]}; '
          f'tables whose sentinel is not table size - 1: {len(gap)} {dict(list(gap.items())[:4])}')
    return lf, junk


def main():
    if sys.argv[1] == 'test':
        tot = 0
        for base, names in ((CD, ('D', 'E', 'I', 'S', 'T')), (FLOPPY, ('S',))):
            for nm in names:
                lf, bad = check(base / f'{nm}.CC4', ('CD ' if base == CD else 'floppy ') + nm)
                tot += len(bad)
        print('total failures', tot)
    elif sys.argv[1] == 'dump':
        lf = LangFile(Path(sys.argv[2]).read_bytes()); out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
        with open(out / (Path(sys.argv[2]).stem + '.txt'), 'w', encoding='utf-8') as f:
            for k, t in enumerate(lf.tables):
                f.write(f'=== table {k} ({len(t)} strings)\n')
                for i, s in enumerate(t):
                    f.write(f'[{k}:{i}] ' + ' | '.join(l.decode('cp437') for l in lines_of(s)) + '\n')


if __name__ == '__main__':
    main()
