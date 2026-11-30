#!/usr/bin/env python3
"""Case generator for kind=draw, primitive `dotted` (harness H1, row P022 of re/PORT_WORKLIST.md): the clipped dotted line `2004:04e8` (the pointing line from the hero to the
item in sight). Same set-up and expectation as gen_draw.py: the ORIGINAL routine of SHADOW.EXE in Unicorn (tools/emu_raster.py `Real`) on an empty 320 x 200 screen, the
non-zero pixels stored sparse. Groups: `full` (clip window = the screen), `win` (a random smaller window), `edge` (end points on and one pixel outside the window edges, equal x,
equal y, |dx| = |dy|, one-pixel lines, lines through the window corners), `short` (the lengths the game really draws: a few to 60 pixels near the hero). A case whose original
run does not end (the clip loop can oscillate for far-out points) is dropped. Engine: CometSurface::drawDottedLine.
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_dotted.py <SHADOW.EXE> [rounds]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from emu_raster import Real


def sparse(px):
    return b''.join(struct.pack('<I', (i << 8) | v) for i, v in enumerate(px) if v)


def main(exe, rounds):
    rnd = random.Random(22); real = Real(exe); w = CaseWriter('dotted'); n = 0; dropped = 0
    def add(group, clip, x1, y1, x2, y2, colour):
        nonlocal n, dropped
        real.setup(clip)
        try: real.run(0x2004, 0x04E8, (x1, y1, x2, y2, colour))
        except Exception: dropped += 1; return
        w.add(f'dotted:{group}:{n}', 'draw', sparse(real.screen()), prim='dotted', group=group, cx1=clip[0], cy1=clip[1], cx2=clip[2], cy2=clip[3],
              x1=x1, y1=y1, x2=x2, y2=y2, colour=colour, pts='-'); n += 1
    for i in range(rounds):
        colour = rnd.randrange(1, 256)
        full = (0, 0, 319, 199)
        a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200)))
        co = lambda: (rnd.randrange(-40, 360), rnd.randrange(-40, 240))
        (x1, y1), (x2, y2) = co(), co(); add('full', full, x1, y1, x2, y2, colour)
        (x1, y1), (x2, y2) = co(), co(); add('win', (a, c, b, d), x1, y1, x2, y2, colour)
        x, y = rnd.randrange(20, 300), rnd.randrange(40, 180); L = rnd.randrange(3, 61)
        dx, dy = rnd.randrange(-L, L + 1), rnd.randrange(-L, L + 1)
        add('short', full, x, y, x + dx, y + dy, colour)
    for i in range(rounds // 2):
        a, b = sorted((rnd.randrange(2, 318), rnd.randrange(2, 318))); c, d = sorted((rnd.randrange(2, 198), rnd.randrange(2, 198)))
        if b - a < 3 or d - c < 3: continue
        clip = (a, c, b, d); colour = rnd.randrange(1, 256)
        ex = lambda: rnd.choice((a - 1, a, a + 1, b - 1, b, b + 1, rnd.randrange(a, b + 1)))
        ey = lambda: rnd.choice((c - 1, c, c + 1, d - 1, d, d + 1, rnd.randrange(c, d + 1)))
        kind = rnd.randrange(5)
        x1, y1, x2, y2 = ex(), ey(), ex(), ey()
        if kind == 1: x2 = x1                                        # equal x
        elif kind == 2: y2 = y1                                      # equal y
        elif kind == 3: y2 = y1 + (x2 - x1) * rnd.choice((1, -1))    # |dx| = |dy|
        elif kind == 4: x2, y2 = x1 + rnd.choice((-1, 0, 1)), y1 + rnd.choice((-1, 0, 1))   # one pixel
        add('edge', clip, x1, y1, x2, y2, colour)
    p = w.close(); print(f'{w.n} dotted-line cases written to {p} ({dropped} dropped: the original run did not end)')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 600)
