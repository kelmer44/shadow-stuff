#!/usr/bin/env python3
"""Case generator for kind=narstream (P048, Step 157): every entry of the spoken-text files that is made of several VOC files (73 entries), the entries without a sample (offset 0) and a random 250 of the single ones,
against the samples the file holds (the 8-bit data of every VOC piece one after the other, as the original plays them: each piece is played when the previous one has ended).
The oracle reads the files directly, not the original's player (that was only run on synthetic entries, Step 32). Run:  re/.venv/bin/python gen/gen_narstream.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CaseWriter

ROOT = '/Users/gabriel/Desktop/ags/SHADOWCD'
FILES = [('SHADOW', 'D00'), ('SHADOW', 'D01'), ('SHADOW', 'D02'), ('SHADOW', 'D03'), ('SHADOW', 'D04'), ('SHADOW', 'D05'), ('SHADOW', 'D07'), ('MUSEE', 'D06')]
M = 0xFFFFFFFFFFFFFFFF


def entries(path):
    d = Path(path).read_bytes(); k = 0
    while struct.unpack_from('<I', d, 4 * k)[0] == 0: k += 1
    n = struct.unpack_from('<I', d, 4 * k)[0] // 4; offs = struct.unpack_from('<%dI' % n, d, 0)
    for i, o in enumerate(offs):
        if i == 0: continue
        if o == 0: yield i, None; continue
        nxt = next((x for x in offs[i + 1:] if x), len(d))
        yield i, d[o:nxt - 1]                                  # the engine's end rule (one byte short: the last terminator)


def expected(e):
    pcm = b''; pos = 0; rate = 0
    while pos + 36 <= len(e) and e[pos + 26] == 1:
        sz = e[pos + 27] | e[pos + 28] << 8 | e[pos + 29] << 16
        if not rate: rate = 1000000 // (256 - e[pos + 30])
        pcm += e[pos + 32:pos + 30 + sz]; pos += 26 + 4 + sz + 1
    h = 1469598103934665603
    for b in pcm:
        v = ((b - 128) << 8) & 0xFFFF                          # unsigned 8-bit to signed 16-bit as the mixer does
        for x in (v & 255, v >> 8): h ^= x; h = (h * 1099511628211) & M
    return rate, len(pcm), '%016x' % h


def main():
    w = CaseWriter('narstream'); rnd = random.Random(157); n = 0
    for d, name in FILES:
        path = '%s/%s/%s.NAR' % (ROOT, d, name); multi = []; single = []; zero = []
        for i, e in entries(path):
            if e is None: zero.append(i)
            elif e[0] > 0: multi.append(i)
            else: single.append(i)
        pick = [(i, 'multi') for i in multi] + [(i, 'single') for i in rnd.sample(single, min(len(single), 40))] + [(i, 'zero') for i in zero[:3]]
        ents = dict(entries(path))
        for i, kind in pick:
            e = ents[i]
            kw = dict(group=kind, label='%s_%d' % (name, i), dir='%s/%s' % (ROOT, d), file='%s.NAR' % name, index=i)
            if e is None: kw.update(exp_null=1, exp_samples=0, exp_hash='0')
            else:
                rate, cnt, h = expected(e); kw.update(exp_null=0, exp_rate=rate, exp_samples=cnt, exp_hash=h)
            w.add(f'narstream:{n}', 'narstream', None, **kw); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()
