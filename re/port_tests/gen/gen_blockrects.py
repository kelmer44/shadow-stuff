#!/usr/bin/env python3
"""Case generator for kind=blockrects (harness H2, row P025 of re/PORT_WORKLIST.md, CD): the walking blocking rectangles built from a scene's overlay pieces.
Original: the table the REAL routine 168f:077e builds into DS:3544 (count in DS:3542), from `zone_table` of tools/emu_step34_loader.py (written from the assembly and compared with the
real loader on all 155 scenes, `emu_step34_loader_result.txt`), one 4-byte box per piece whose record has a non-zero half width: x1, y_top, x2, y_bottom in half-pixel units, bytes.
Inputs: the paired overlay (.VA2) of every scene of the CD's D0n.PAK files (155), and for each two perturbed copies (piece x and y positions made odd, negative, large, so the
rounding and the byte wrap are exercised) and a third with the sizes of the pieces' records changed (widths 0, 1, odd, large; any height); the expectation for those is the same model. Engine: Scene::initBlockingRectsFromAnimation on the overlay read by AnimationResource,
reported as the same bytes (rect / 2 for x, modulo 256).
Run with the project venv:  re/.venv/bin/python gen/gen_blockrects.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES
import pakdec
import emu_step34_loader as L

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')


def unpack(d, i, off, disc, usize, typ, flags, name, ds):
    return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]


def main():
    rnd = random.Random(25); w = CaseWriter('blockrects'); (CASES / 'blk').mkdir(exist_ok=True); n = 0; boxes = 0
    for pak in sorted(ROOT.glob('D0*.PAK')):
        d = pak.read_bytes(); entries = list(pakdec.entries(d))
        for e in entries:
            i, off, disc, usize, typ, flags, name, ds = e
            nm = name[2:].split(b'\0')[0].decode()
            if not (nm.endswith('.RAW') and usize == 64000 and i % 2 == 0 and i + 1 < len(entries)): continue
            va = unpack(d, *entries[i + 1])
            variants = [('real', bytes(va))]
            s0 = struct.unpack_from('<I', va, 0)[0]; el = s0 + struct.unpack_from('<I', va, s0)[0]; cnt = va[el + 1]
            for v in range(2):
                b = bytearray(va)
                for k in range(cnt):
                    p = el + 2 + 8 * k
                    struct.pack_into('<h', b, p + 4, rnd.choice([rnd.randrange(-60, 700), rnd.randrange(-60, 700) | 1, rnd.randrange(0, 640)]))
                    struct.pack_into('<H', b, p + 6, rnd.randrange(0, 260))
                variants.append((f'var{v}', bytes(b)))
            b = bytearray(va)                                   # piece sizes: widths 0, 1, odd, large and every height class, in the records the pieces use
            for k in range(cnt):
                p = el + 2 + 8 * k; t = va[p]
                if t != 0: continue
                w6 = struct.unpack_from('<H', va, p + 2)[0]; u32 = lambda o: struct.unpack_from('<I', va, o)[0]
                sec = u32(0); rec = sec + u32(sec + 4 * (w6 & 0x7FFF))
                b[rec - 2] = rnd.choice([0, 1, 2, 3, 5, 7, 8, 15, 33, 255, rnd.randrange(256)]); b[rec - 1] = rnd.randrange(256)
                struct.pack_into('<h', b, p + 4, rnd.choice([rnd.randrange(-60, 700), rnd.randrange(-60, 700) | 1]))
            variants.append(('sizes', bytes(b)))
            for tag, data in variants:
                cnt_, tbl = L.zone_table(data)
                path = CASES / 'blk' / f'{pak.stem}_{i}_{tag}.bin'; path.write_bytes(data)
                boxes += cnt_
                w.add(f'blockrects:{n}', 'blockrects', None, group=tag, file=str(path), exp_count=cnt_, exp=tbl.hex()); n += 1
    p = w.close(); print(f'{w.n} cases written to {p} ({boxes} boxes in total)')


if __name__ == '__main__':
    main()
