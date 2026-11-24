#!/usr/bin/env python3
"""Run the real type-10 bitmap routine 210c:0678 on every type-10 bitmap record of the CD's sprite files and compare the 64 KB screen
segment with tools/type10.py. Usage: re/.venv/bin/python re/tools/emu_type10.py <SHADOWCD/SHADOW dir>"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec, va2, type10
from emu_raster import Real, SCR_SEG
from emu_draw import SPR_SEG

def main():
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'
    real = Real(str(exe)); image = open(exe, 'rb').read()[0x1c0 * 16:]
    table = type10.load_table(image)
    stats = dict(files=0, records=0, identical=0, different=0, model_error=0, skipped_big=0); samples = []; groups = 0
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2') or usize > 0x2E000: continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            used = {(p2 << 8) | p1 for fl, cmds, dd, tl in va2.parse_file(data) for (t, n, p1, p2, pts) in cmds if t == 10}
            if not used: continue
            stats['files'] += 1; real.uc.mem_write(SPR_SEG * 16, data)
            s1 = struct.unpack_from('<I', data, 4)[0]
            for idx in sorted({u & 0x3FFF for u in used}):                      # the handler shifts the index left twice in a 16-bit register: bits 14-15 vanish
                rec = s1 + struct.unpack_from('<I', data, s1 + 4 * idx)[0]
                w, h = data[rec], data[rec + 1]
                if h > 190 or w * 16 > 316: stats['skipped_big'] += 1; continue
                x, y = (320 - 16 * w) // 2, (200 - h) // 2
                real.setup((0, 0, 319, 199))
                lin = rec + 2
                real.run(0x210C, 0x0678, (x, y, lin & 15, SPR_SEG + (lin >> 4)))
                got = bytes(real.uc.mem_read(SCR_SEG * 16, 65536))
                buf = bytearray(65536)
                def emit(start, n, colour, skip):
                    if not skip:
                        for k in range(n): buf[(start + k) & 0xFFFF] = colour
                stats['records'] += 1
                try: type10.decode(data[rec + 2:], x, y, table, emit)
                except Exception as e:
                    stats['model_error'] += 1
                    if len(samples) < 4: samples.append((name[2:12], idx, f'model error {e}'))
                    continue
                if bytes(buf) == got: stats['identical'] += 1
                else:
                    stats['different'] += 1
                    if len(samples) < 4: samples.append((name[2:12], idx, 'differs', sum(1 for a, b in zip(buf, got) if a != b)))
    print(stats)
    for s in samples: print('  ', s)


def fuzz(root, rounds=3000):
    import random
    exe = root.parent / 'SHADOW.EXE'; real = Real(str(exe)); image = open(exe, 'rb').read()[0x1c0 * 16:]
    table = type10.load_table(image); rnd = random.Random(10)
    cover = {}; good = bad = err = 0; samples = []
    for n in range(rounds):
        stream = bytearray()
        for g in range(rnd.randrange(1, 4)):
            hdr = rnd.randrange(1, 256) | (0x80 if g == 0 or rnd.random() < 0.3 else 0)
            cnt = rnd.randrange(1, 6)
            stream += bytes([hdr, cnt])
            if hdr & 0x80: stream.append(rnd.randrange(0, 100))
            stream.append(rnd.randrange(1, 256))
            stream += bytes(rnd.randrange(0, 256) for _ in range(cnt))
        stream.append(0)
        x, y = rnd.randrange(0, 100), rnd.randrange(0, 40)
        buf = bytearray(65536)
        def emit(start, n, colour, skip):
            if not skip:
                for k in range(n): buf[(start + k) & 0xFFFF] = colour
        seen = []
        class T:
            def __getitem__(self, i): seen.append(table[i]); return table[i]
        try: type10.decode(bytes(stream), x, y, T(), emit)
        except Exception: err += 1; continue
        real.setup((0, 0, 319, 199)); real.uc.mem_write(SPR_SEG * 16, bytes(stream))
        real.uc.mem_write(SCR_SEG * 16, bytes(65536))          # setup() clears only 64,000 bytes; random runs can overflow past the screen
        real.run(0x210C, 0x0678, (x, y, 0, SPR_SEG))
        got = bytes(real.uc.mem_read(SCR_SEG * 16, 65536))
        for t in set(seen): cover[t] = cover.get(t, 0) + 1
        if bytes(buf) == got: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((bytes(stream), x, y))
    print(f'fuzz: {good} identical, {bad} different, {err} streams the model rejects (row beyond 199 or no explicit first row); fragment families exercised: {len(cover)} of 26')
    for s_ in samples: print('  DIFF', s_)


if __name__ == '__main__':
    main()
    fuzz(Path(sys.argv[1]))
