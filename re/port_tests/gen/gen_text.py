#!/usr/bin/env python3
"""Case generator for kind=text (harness H2, row F005 of re/FLOPPY_WORKLIST.md): every string of every table of the floppy's S.CC4 and of the CD's five language
files, as the engine's own CC4 loader gives them, against the decoder tools/text_cc4.py (written from the original loader 168f:0a97 / 168f:09d2).
The engine's string pointer starts after the leading '*' (the previous string's terminator), so the engine's string is the decoder's string without its first byte. One case per table: the case lists those lengths, the engine's strings of those lengths are concatenated and hashed (FNV-1a 64).
Run with the project venv:  re/.venv/bin/python gen/gen_text.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
import text_cc4

CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'; FL = '/Users/gabriel/Desktop/ags/SHADOW'


def fnv(b):
    return '%016x' % fnv1a64(b)      # the harness's own constant (portlib)


def main():
    w = CaseWriter('text'); nstr = 0
    for base, floppy, names in ((FL, 1, ('S',)), (CD, 0, ('D', 'E', 'I', 'S', 'T'))):
        for nm in names:
            lf = text_cc4.LangFile((Path(base) / f'{nm}.CC4').read_bytes())
            for k, t in enumerate(lf.tables):
                nstr += len(t)
                w.add(f'{"fl" if floppy else "cd"}_{nm}_{k}', 'text', None, group='floppy' if floppy else 'cd', dir=base, floppy=floppy, file=f'{nm}.CC4', table=k,
                      lens=','.join(str(len(s) - 1) for s in t), exp_fnv=fnv(b''.join(s[1:] for s in t)), exp_count=len(t))
    p = w.close(); print(f'{w.n} text cases ({nstr} strings) written to {p}')


if __name__ == '__main__':
    main()
