#!/usr/bin/env python3
"""Case generator for kind=implode (row P002, harness H1).
One case per type-1 (imploded) entry of every *.PAK in the CD install and the floppy install: 778 + 677 = 1,455.
Expected bytes: tools/pakdec.py, which re/emu_implode_result.txt proved identical to the real game routine (23dc:0318)
on exactly these entries (778/778 CD, 677/677 floppy). Run with:  python3 -I gen/gen_implode.py <CD game dir> <floppy dir>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec
from portlib import CaseWriter

def main(cd, fl):
    w = CaseWriter('implode')
    stored = 0
    for label, root in (('CD', cd), ('floppy', fl)):
        for f in sorted(Path(root).glob('*.PAK')):
            d = f.read_bytes()
            for i, off, disc, usize, typ, flags, name, dstart in pakdec.entries(d):
                if typ != 1:
                    stored += 1
                    continue
                lit, big = pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags)
                exp, _ = pakdec.implode(d[dstart:dstart + disc], usize, lit, big)
                assert len(exp) == usize
                w.add(f'{label}:{f.name}:{i}', 'implode', exp, pak=str(f), data_off=dstart, disc=disc, usize=usize, flags=flags)
    p = w.close()
    print(f'{w.n} implode cases written to {p} ({stored} stored type-0 entries are not decoded by DecompressImplode and are not cases)')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
