#!/usr/bin/env python3
"""Fresh decoder for .PAK entries (type 1 = PKWARE "implode", ZIP method 6) and a whole-archive test.

Written from the public description of the format (Shannon-Fano trees, LSB-first bit order), NOT from the
reference engine, so that comparing the two later is a real cross-check.

Usage:  python3 -I re/tools/pakdec.py test <DIR>        decode every entry of every *.PAK, check against headers
        python3 -I re/tools/pakdec.py extract <PAK> <INDEX> <OUT>
Entry layout (verified by tools/triage.py): at table offset: u32 ?, u32 discSize, u32 unpackedSize, u8 type, u8 flags,
u16 nameLen, name[nameLen], then discSize bytes of data.
"""
import struct, sys
from pathlib import Path


STATS = {'prefill_refs': 0, 'entry_prefill': 0, 'overshoot': 0, 'overshoot_entries': 0}


class Bits:
    def __init__(self, data):
        self.d = data; self.pos = 0; self.acc = 0; self.n = 0

    def bit(self):
        if self.n == 0:
            if self.pos >= len(self.d): raise EOFError('out of data')
            self.acc = self.d[self.pos]; self.pos += 1; self.n = 8
        b = self.acc & 1; self.acc >>= 1; self.n -= 1
        return b

    def bits(self, k):
        v = 0
        for i in range(k): v |= self.bit() << i
        return v

    def byte(self):
        return self.bits(8)


def read_tree(br, nsyms):
    """Read a stored Shannon-Fano tree. Returns {(length, code): symbol} with codes in LSB-first read order."""
    entries = br.byte() + 1
    lengths = []
    for _ in range(entries):
        b = br.byte()
        ln = (b & 0xF) + 1
        cnt = (b >> 4) + 1
        lengths += [ln] * cnt
    if len(lengths) != nsyms:
        raise ValueError(f'tree has {len(lengths)} symbols, expected {nsyms}')
    # 1. sort ascending by length, stable (keeps stored order inside a length)
    order = sorted(range(nsyms), key=lambda i: lengths[i])
    # 2. assign 16-bit left-aligned codes starting from the end (longest first)
    code = 0; inc = 0; last = 0
    codes = {}
    for i in reversed(order):
        code = (code + inc) & 0xFFFFFFFF
        if lengths[i] != last: inc = 1 << (16 - lengths[i])
        codes[i] = code & 0xFFFF
        last = lengths[i]
    # 3. reverse all 16 bits -> first bit read is the lowest bit; 4. keyed by original symbol
    table = {}
    for sym, c in codes.items():
        rev = int(f'{c:016b}'[::-1], 2)
        L = lengths[sym]
        table[(L, rev & ((1 << L) - 1))] = sym
    maxlen = max(lengths)
    return table, maxlen


def decode_sym(br, tree):
    table, maxlen = tree
    v = 0
    for L in range(1, maxlen + 1):
        v |= br.bit() << (L - 1)
        s = table.get((L, v))
        if s is not None: return s
    raise ValueError('bad code')


def implode(data, usize, literal_tree, big_window, prefill=8192):
    br = Bits(data)
    lit = read_tree(br, 256) if literal_tree else None
    ln = read_tree(br, 64)
    dist = read_tree(br, 64)
    minlen = 3 if literal_tree else 2
    lowbits = 7 if big_window else 6
    pre = prefill
    out = bytearray(pre)           # window starts zero-filled: matches may reach before the first output byte
    usize += pre
    while len(out) < usize:
        if br.bit():
            out.append(decode_sym(br, lit) if lit else br.byte())
        else:
            low = br.bits(lowbits)
            d = (decode_sym(br, dist) << lowbits | low) + 1
            l = decode_sym(br, ln)
            if l == 63: l += br.byte()
            l += minlen
            if d > len(out): raise ValueError(f'distance {d} beyond output {len(out)}')
            if d > len(out) - pre: STATS['prefill_refs'] += 1; STATS['entry_prefill'] = 1
            for k in range(l):
                out.append(out[-d])
                if len(out) >= usize:
                    if k < l - 1: STATS['overshoot'] = STATS.get('overshoot', 0) + (l - 1 - k)
                    break
    return bytes(out[pre:usize]), br.pos


def entries(d):
    first = struct.unpack_from('<I', d, 4)[0]
    for i in range(first // 4 - 1):
        off = struct.unpack_from('<I', d, 4 * (i + 1))[0]
        _, disc, usize, typ, flags, nlen = struct.unpack_from('<IIIBBH', d, off)
        name = d[off + 16:off + 16 + nlen]
        yield i, off, disc, usize, typ, flags, name, off + 16 + nlen


# the flags byte: how its bits map to (literal_tree, big_window). Candidates are tried; the test reports which one fits.
MAPS = {
    'zip(bit2=lit,bit1=8K)': lambda f: (bool(f & 4), bool(f & 2)),
    'bit0=lit,bit1=8K':      lambda f: (bool(f & 1), bool(f & 2)),
    'bit1=lit,bit0=8K':      lambda f: (bool(f & 2), bool(f & 1)),
    'bit0=lit,bit2=8K':      lambda f: (bool(f & 1), bool(f & 4)),
}


def test(dirpath):
    from collections import Counter
    flags_seen = Counter(); slack = Counter(); entries_with_prefill = 0
    results = {name: Counter() for name in MAPS}
    failures = []
    total = 0
    for f in sorted(Path(dirpath).glob('*.PAK')):
        d = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, dstart in entries(d):
            total += 1
            if typ == 0:
                results['__stored__'] = results.get('__stored__', Counter())
                results['__stored__']['size_eq' if disc == usize else 'size_ne'] += 1
                continue
            flags_seen[flags] += 1
            data = d[dstart:dstart + disc]
            for mname, m in MAPS.items():
                STATS['entry_prefill'] = 0
                lit, big = m(flags)
                try:
                    out, used = implode(data, usize, lit, big)
                    results[mname]['ok' if len(out) == usize else 'short'] += 1
                    results[mname]['consumed<=disc'] += (used <= disc)
                    if mname.startswith('zip'):
                        slack[disc - used] += 1
                        entries_with_prefill += STATS['entry_prefill']
                except Exception as e:
                    results[mname]['error'] += 1
                    if len(failures) < 3 and mname.startswith('zip'): failures.append((f.name, i, name, str(e)))
    print('entries', total, ' flag values seen on type-1 entries:', dict(flags_seen))
    for k, v in results.items(): print(f'  {k:28s} {dict(v)}')
    for x in failures: print('  sample failure (zip map):', x)
    print('  bytes of stream left unread (disc - consumed), zip map:', dict(sorted(slack.items())))
    print('  entries whose matches reach before the first output byte:', entries_with_prefill)


def extract(path, index, out):
    d = Path(path).read_bytes()
    for i, off, disc, usize, typ, flags, name, dstart in entries(d):
        if i == index:
            data = d[dstart:dstart + disc]
            if typ == 0: res = data
            else:
                lit, big = MAPS['zip(bit2=lit,bit1=8K)'](flags)
                res, _ = implode(data, usize, lit, big)
            Path(out).write_bytes(res); print(name, typ, flags, len(res)); return
    raise SystemExit('no such index')


if __name__ == '__main__':
    if sys.argv[1] == 'test': test(sys.argv[2])
    else: extract(sys.argv[2], int(sys.argv[3]), sys.argv[4])
