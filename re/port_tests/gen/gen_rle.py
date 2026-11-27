#!/usr/bin/env python3
"""Case generator for kind=rle (row P005, harness H1): the engine's CometSurface::drawAnimationCelRle (the "type 10" run-coded bitmap draw)
on every type-10 bitmap record of the CD's sprite files (*.VA2 inside the PAKs), at three kinds of positions:
  centre  the record centred on the screen, like tools/emu_type10.py (records up to 190 rows high and 316 wide). Expected = the ORIGINAL routine
          210c:0678 run in Unicorn, whole 64 KB segment; the same cases check that the decoder model tools/type10.py equals it.
  edge    two random positions per record that let part of the bitmap fall outside the screen (any side, including rows beyond the 200-row
          cursor table's reach for tall records). Expected = tools/type10.py with every write outside the 64,000-byte screen buffer dropped
          (flat addressing like the original: a run that leaves a row continues on the next one; only the part outside the buffer goes).
  tall    records taller than 190 rows or wider than 316 at (0, 0), by the same rule.
Only the hash and the non-zero count of the expected screen are stored. Records the model cannot decode (a row past the 200-entry table) are skipped and counted.
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_rle.py <SHADOWCD/SHADOW dir>
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec, va2, type10
from emu_raster import Real, SCR_SEG
from emu_draw import SPR_SEG
from portlib import CaseWriter, BUILD, fnv1a64

SCREEN = 320 * 200


def model(data, x, y, table):
    buf = bytearray(SCREEN)
    def emit(start, n, colour, skip):
        if not skip:
            for k in range(n):
                o = start + k
                if 0 <= o < SCREEN: buf[o] = colour
    type10.decode(data, x, y, table, emit)
    return bytes(buf)


def main(root):
    root = Path(root); exe = root.parent / 'SHADOW.EXE'
    real = Real(str(exe)); image = open(exe, 'rb').read()[0x1c0 * 16:]; table = type10.load_table(image)
    rnd = random.Random(2026)
    BUILD.joinpath('cases').mkdir(parents=True, exist_ok=True)
    dat_path = BUILD / 'cases' / 'rle.dat'; dat = open(dat_path, 'wb'); dat_off = 0
    w = CaseWriter('rle'); stats = dict(records=0, centre=0, edge=0, tall=0, skipped_model=0, model_not_equal_original=0)
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2') or usize > 0x2E000: continue
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]
            used = {(p2 << 8) | p1 for fl, cmds, dd, tl in va2.parse_file(data) for (t, n, p1, p2, pts) in cmds if t == 10}
            if not used: continue
            base = dat_off; dat.write(data); dat_off += len(data); real.uc.mem_write(SPR_SEG * 16, data)
            s1 = struct.unpack_from('<I', data, 4)[0]
            for idx in sorted({u & 0x3FFF for u in used}):
                rec = s1 + struct.unpack_from('<I', data, s1 + 4 * idx)[0]
                wd, ht = data[rec], data[rec + 1]
                stats['records'] += 1
                rec_len = min(len(data) - rec - 2, 30000)
                common = dict(dat=str(dat_path), rec_off=base + rec, rec_len=rec_len)
                ident = f'{f.name}:{i}:{idx}'
                def add(group, x, y, exp):
                    w.add(f'rle:{group}:{ident}:{x}:{y}', 'rle', None, group=group, x=x, y=y, exp_fnv='%016x' % fnv1a64(exp),
                          exp_nz=sum(1 for v in exp if v), **common)
                    stats[group] += 1
                try:
                    if ht <= 190 and wd * 16 <= 316:
                        x, y = (320 - 16 * wd) // 2, (200 - ht) // 2
                        real.setup((0, 0, 319, 199)); lin = rec + 2
                        real.run(0x210C, 0x0678, (x, y, lin & 15, SPR_SEG + (lin >> 4)))
                        got = bytes(real.uc.mem_read(SCR_SEG * 16, 65536))
                        exp = model(data[rec + 2:], x, y, table)
                        if got[:SCREEN] != exp or any(got[SCREEN:]): stats['model_not_equal_original'] += 1; continue
                        add('centre', x, y, got[:SCREEN])
                    else:
                        add('tall', 0, 0, model(data[rec + 2:], 0, 0, table))
                    for _ in range(2):
                        x = rnd.randrange(-16 * wd - 10, 330); y = rnd.randrange(-ht - 10, 215)
                        add('edge', x, y, model(data[rec + 2:], x, y, table))
                except (IndexError, ValueError, KeyError):
                    stats['skipped_model'] += 1
    dat.close(); p = w.close()
    print(f'{w.n} rle cases written to {p}: {stats}')
    if stats['model_not_equal_original']: sys.exit('the decoder model differs from the original routine on some centred records: edge expectations cannot be trusted')

if __name__ == '__main__':
    main(sys.argv[1])
