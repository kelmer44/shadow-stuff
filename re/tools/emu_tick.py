#!/usr/bin/env python3
"""Step 31: the end-of-tick routine 1b34:0003 run for real in Unicorn vs tools/tick_model.py: every palette branch (chapters 9 / 5 / 0), the fade, dissolve and zoom selection, plain present.
Outside routines are stubs (arguments compared in order): 1d54:02f1 / 04a4 / 05e6, 1b34:10b9, 2699:000f (memmove), 2546:00f9 / 0109, 1d54:0674 (set palette), 1062:01a1, 2004:0190 / 0322 / 02a9 / 0236,
168f:0000 (pacing), 18dd:0942 / 0a75 (fades). Their own behaviour is verified elsewhere (palette.md, input_layer.md, 168f_2100.md).
Compared: whole data segment (0xF000 bytes) and the log of outside calls.  Usage: re/.venv/bin/python re/tools/emu_tick.py [rounds] [seed]   MUT=1..5 wrong models"""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import tick_model as TM

MUT = int(os.environ.get('MUT', '0'))
STUBS = [(0x1D54, 0x02F1, 'f1d54_02f1', 0), (0x1D54, 0x04A4, 'f1d54_04a4', 0), (0x1D54, 0x05E6, 'f1d54_05e6', 0), (0x1B34, 0x10B9, 'f1b34_10b9', 0), (0x2699, 0x000F, 'memmove', 5),
         (0x2546, 0x00F9, 'clear_work', 0), (0x2546, 0x0109, 'present', 0), (0x1D54, 0x0674, 'set_palette', 2), (0x1062, 0x01A1, 'cursor', 2), (0x2004, 0x0190, 'dissolve', 0),
         (0x2004, 0x0322, 'zoom2', 2), (0x2004, 0x02A9, 'zoom3', 2), (0x2004, 0x0236, 'zoom4', 2), (0x168F, 0x0000, 'pacing', 0), (0x18DD, 0x0942, 'fade_in', 0), (0x18DD, 0x0A75, 'fade_out', 0)]


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig(); good = bad = 0; cov = {}; samples = []
    rig.unstub_all()
    for sg, of, nm, n in STUBS: rig.stub(sg, of, nm, n)
    for n in range(rounds):
        d = bytearray(rig.dseg0)
        for a in (0x3D58, 0x3D42, 0x60D8, 0x3D3E):
            W16(d, a, rnd.choice([0, 1, 1, 2]))
        W16(d, 0x60AC, rnd.choice([0, 1, 2, 5, 0xFFFF, 0x8000, rnd.randrange(65536)]))
        W16(d, 0x2DF2, rnd.choice([0, 0, 5, 5, 9, 9, 1, 3]))
        W16(d, 0x2DF8, rnd.choice([0, 0, 1, 1, 2, rnd.randrange(65536)]))
        W16(d, 0x566, rnd.choice([0, 0, 1, 2, 3, 3, rnd.randrange(65536)]))
        W16(d, 0x3D5C, rnd.choice([0, 1, 1, 2])); W16(d, 0x3D46, rnd.choice([0, 0, 0, 1, 2, 3, 4, 0xFFFF])); W16(d, 0x6084, rnd.choice([0, 0, 0, 1, 2, 3]))
        for a in (0x5E76, 0x5E78, 0x5D92, 0x5D94, 0x5D96, 0x5D98, 0x5D9E, 0x5DA0, 0x5E5E, 0x5E60, 0x2E1E, 0x2E20): W16(d, a, rnd.randrange(65536))
        rig.reset(d)
        try: rig.call(0x1B34, 0x0003, ())
        except Exception as e: print('REAL RAISED', type(e).__name__, e); bad += 1; continue
        m = TM.Tick(d, MUT); m.run()
        ok = rig.ds() == bytearray(m.m[:0xF000]) and rig.log == m.log
        for l in m.log: cov[l[0]] = cov.get(l[0], 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, rig.log, m.log))
    print(f'end of tick 1b34:0003: {good}/{rounds} identical, {bad} different, seed {seed}\n  outside calls seen: {cov}')
    for s in samples: print('  DIFF', s)
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
