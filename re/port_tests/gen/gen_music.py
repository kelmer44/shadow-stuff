#!/usr/bin/env python3
"""Case generator for kind=music (harness H2, rows F028 / P061 of the worklists): what the engine's music player writes to the OPL chip for a song,
against the REAL game driver ADLIBM.COM in Unicorn (tools/emu_adlib.py), called as the game calls it: load song (AH=6), reset (AH=4), start with volume
(AH=0Ah, DX=0x80); the last value of each of those registers after that is reported as tick -1; then one tick (AH=0) at a time. Observed: per tick, every write to the frequency / key-on registers A0..A8, B0..B8 and to the rhythm
register BD (sorted by register inside a tick, the order of writes within a tick is not audible). Every song of the CD's MUS.PAK and the floppy's, 3600 ticks (one minute).
The song files are written to build/cases/music/ for the engine side.
Run with the project venv:  re/.venv/bin/python gen/gen_music.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES
import emu_adlib as A
from voc import load_pak

TICKS = 3600
PAKS = (('cd', '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/MUS.PAK', '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', 0),
        ('floppy', '/Users/gabriel/Desktop/ags/SHADOW/MUS.PAK', '/Users/gabriel/Desktop/ags/SHADOW', 1))


def main():
    real = A.Real(); w = CaseWriter('music'); (CASES / 'music').mkdir(exist_ok=True)
    for label, pak, gamedir, floppy in PAKS:
        for i, name, typ, data in load_pak(pak):
          for allv in (0, 1):
            real.writes.clear(); real.tick = 0
            A.load_song(real, data)
            if allv and data[0x3D]: real.api(0x1A, CX=1)        # the option: a melodic song keeps its own mode (driver call AH=1Ah, never sent by the game)
            real.api(0x0A, CX=127, SI=0, DX=0x80)
            last = {}
            for (_, r, v) in real.writes:
                if 0xA0 <= r <= 0xA8 or 0xB0 <= r <= 0xB8 or r == 0xBD: last[r] = v
            real.writes.clear()
            per = ['-1,' + ','.join(f'{r:02x}.{v:02x}' for r, v in sorted(last.items()))]
            for t in range(TICKS):
                real.tick = t; n = len(real.writes); real.api(0x00)
                ws = sorted([(r, v) for (_, r, v) in real.writes[n:] if 0xA0 <= r <= 0xA8 or 0xB0 <= r <= 0xB8 or r == 0xBD], key=lambda x: x[0])
                if ws: per.append(f'{t},' + ','.join(f'{r:02x}.{v:02x}' for r, v in ws))
            f = CASES / 'music' / f'{label}_{i}.bin'; f.write_bytes(data)
            w.add(f'music:{label}:{i}:{"all" if allv else "orig"}', 'music', None, group=f'{label}_{"all" if allv else "orig"}', song=str(f), floppy=floppy, ticks=TICKS, dir=gamedir, all=allv, exp_writes=';'.join(per))
    p = w.close(); print(f'{w.n} music cases written to {p}')


if __name__ == '__main__':
    main()
