#!/usr/bin/env python3
"""Case generator for kind=samplegate (P069, Step 166): is a sample started when the options 'sample volume' is 0. Oracle: read from the original's code, NOT run: the script sample opcode 18dd:0737
loads the sample (SMP.PAK entry N, DS:420C := N) and starts it only when DS:2E10 is not 0 (`cmp word ptr [0x2e10], 0 / je skip` at 18dd:07a9); DS:2E10 = the options value v * 8 (v 0..15, the
engine keeps v * 17 in `sfx_volume`). The clip player and the puzzle gate the same way (contracts/clip_player.md, 14ce_puzzle.md). Run:  re/.venv/bin/python gen/gen_samplegate.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CaseWriter

CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def main():
    w = CaseWriter('samplegate'); n = 0
    for vol in (0, 1, 8, 16, 17, 18, 34, 100, 187, 255):
        for sample, loops in ((5, 1), (75, 1), (20, 3)):
            started = 0 if vol // 17 == 0 else 1
            w.add(f'samplegate:{n}', 'samplegate', None, group='volume', label=f'v{vol}_s{sample}', dir=CD, volume=vol, sample=sample, loops=loops, exp_started=started, exp_loaded=sample); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()
