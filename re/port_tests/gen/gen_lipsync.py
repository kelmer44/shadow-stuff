#!/usr/bin/env python3
"""Case generator for kind=lipsync (harness H2, row P047 of re/PORT_WORKLIST.md, CD): which byte of a voice sample the game looks at to close the talking portrait's mouth.
Original: the REAL voice tick 1f04:0516 in Unicorn (tools/input_rig.py Rig over SHADOWCD/SHADOW.EXE) with the REAL timer handler 1f8c:0000 (run as an interrupt, once per
timer tick: it adds 870 to the position DS:62A6 and keeps it within 0x8000), the real position reset 1f8c:0078 and the real peek 1f8c:0085. Memory: the EMS window (DS:5E10) holds the
piece the voice routine would have loaded: a 0x20-byte header (first byte 0, 24-bit length = bytes + 2) and the next 0xFFDF bytes of a REAL voice file of the CD (D00..D07.NAR); the sound
driver query 1fb1:00b5 says 'playing' and the animation setter 168f:0f68 is a stand-in that records its arguments. The tick 'closes the mouth' when that stand-in is called with
animation 0 for the record at DS:305C.
Each case: a voice entry, and the time since the voice started in milliseconds; the piece that plays at that time (0xFFDF bytes at the file's sample rate) and the number of timer ticks since the
piece began (15 Hz in the game: the timer runs at 60.0011 Hz and every 4th interrupt calls INT 1Ch) are the part of the original that the game takes from the sound card and the timer, taken here as the engine takes them (ideal), not measured.
Only moments where the position still lies inside the piece's data are used (past it the original reads what an earlier voice left in the EMS window).
Engine: TalkText::isVoiceSilent.
Run with the project venv:  re/.venv/bin/python gen/gen_lipsync.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from input_rig import Rig, DS

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
FRAME_SEG = 0x8000
PIECE = 0xFFDF


def entries(name):
    d = (CD / name).read_bytes(); first = struct.unpack_from('<I', d, 0)[0]; n = first // 4
    offs = [struct.unpack_from('<I', d, 4 * i)[0] for i in range(n)]
    out = []
    for i in range(n):
        if offs[i] == 0: continue
        nxt = next((o for o in offs[i + 1:] if o), len(d))
        out.append((i, d[offs[i]:nxt - 1]))          # the engine's loader drops the last byte of an entry
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 47
    rnd = random.Random(seed); rig = Rig(); rig.unstub_all()
    log = []
    rig.stub(0x1FB1, 0x00B5, 'playing', 0, lambda r, a: 1)
    rig.stub(0x168F, 0x0F68, 'set_anim', 3, None, lambda r, a: log.append(a) or None)
    w = CaseWriter('lipsync'); made = 0; silent = 0; tries = 0
    pool = []; quiet = []; loud = []
    for f in ('D00.NAR', 'D01.NAR', 'D02.NAR', 'D03.NAR', 'D04.NAR', 'D05.NAR', 'D07.NAR'):
        pool += [(f, i, e) for i, e in entries(f) if len(e) > 0x1000 and e[0x1E] == 194]
    while made < n:
        tries += 1
        f, idx, e = rnd.choice(pool)
        rate = 1000000 // (256 - e[0x1E])
        total_ms = (len(e) - 0x20) * 1000 // rate
        ms = rnd.choice([rnd.randrange(0, total_ms + 1), rnd.randrange(0, min(total_ms, 6000) + 1), rnd.randrange(0, min(total_ms, 3000) + 1)])
        piece = ms * rate // 1000 // PIECE
        piece_ms = piece * PIECE * 1000 // rate
        ticks = (ms - piece_ms) * 1193182 // 79544000
        data = e[0x20 + piece * PIECE:0x20 + (piece + 1) * PIECE]
        position = (ticks * 870 - 1) % 0x8000 + 1 if ticks else 0
        if position - 0x20 >= len(data) and position >= 0x20: continue            # past the data of the piece: what the window holds is not known
        hdr = bytearray(e[:0x20]); hdr[0] = 0; hdr[0x1B:0x1E] = (len(data) + 2).to_bytes(3, 'little')
        d = bytearray(rig.dseg0)
        struct.pack_into('<HH', d, 0x5E10, 0, FRAME_SEG)
        rig.reset(d); rig.uc.mem_write(FRAME_SEG * 16, bytes(65536)); rig.uc.mem_write(FRAME_SEG * 16, bytes(hdr) + data)
        rig.call(0x1F8C, 0x0078, ())
        for _ in range(ticks): rig.call(0x1F8C, 0x0000, (), iret=True)
        log.clear(); rig.call(0x1F04, 0x0516, ())
        closed = 1 if any(a[0] == 0x305C and a[2] == 0 for a in log) else 0
        pos = struct.unpack_from('<I', rig.ds(), 0x62A6)[0]
        if pos != position: sys.exit(f'position {pos} but the model says {position} (ms {ms}, ticks {ticks})')
        silent += closed
        total_ms_left = total_ms - ms
        if total_ms_left > 500 and ms > 100: (quiet if closed else loud).append((f, idx, ms))
        w.add(f'lipsync:{made}', 'lipsync', None, group='piece0' if piece == 0 else 'later', dir=str(CD), nar=f, index=idx, ms=ms, exp=closed); made += 1
    # a voice at a silent moment while no portrait is on screen: the portrait actor is left alone (the speech goes on, its animation stays what it was)
    for k, (f, idx, ms) in enumerate(quiet[:40]):
        w.add(f'lipsync:portrait:{k}', 'lipsync', None, group='portrait', dir=str(CD), nar=f, file=int(f[1:3]), index=idx, ms=ms, portrait=1, exp_playing=1, exp_anim=7)
    # with the portrait on screen the mouth closes at the silent moments only, going by how much of the voice has been played: a pause of the mixer does not count
    for name, moments, anim in (('quiet', quiet[:40], 0), ('loud', loud[:40], 7)):
        for k, (f, idx, ms) in enumerate(moments):
            for pause in (0, 3000):
                w.add(f'lipsync:{name}:{k}:{pause}', 'lipsync', None, group='paused' if pause else 'visible', dir=str(CD), nar=f, file=int(f[1:3]), index=idx, ms=ms, portrait=1, visible=1, pause=pause, exp_playing=1, exp_anim=anim)
    p = w.close(); print(f'{w.n} cases written to {p} (mouth closed in {silent}; {tries} tried)')


if __name__ == '__main__':
    main()
