#!/usr/bin/env python3
"""Compare a DOSBox-X OPL capture (.dro, version 2.0) of the running game with the real ADLIBM.COM driver run in Unicorn (tools/emu_adlib.py).
Usage: re/.venv/bin/python re/tools/dro_compare.py <capture.dro> <MUS.PAK> <song index> [song ticks=12000]
The capture may start in the middle of the song (DOSBox-X begins a .dro with a dump of the current registers): the song position is found by
the time offset that makes most capture key-ons (writes to B0..B8 with bit 0x20 set: hardware voice, value) coincide with the driver's.
Reports the offset, how many key-ons match within 40 ms, the largest difference and which hardware voices keyed on in the capture."""
import collections, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_adlib import Real, load_song
from voc import load_pak

def read_dro(path):
    d = Path(path).read_bytes()
    assert d[:8] == b'DBRAWOPL' and struct.unpack_from('<HH', d, 8) == (2, 0), 'only DRO v2.0'
    pairs, ms = struct.unpack_from('<II', d, 12); sd, ld, cm = d[0x17], d[0x18], d[0x19]
    cmap = d[0x1a:0x1a + cm]; data = d[0x1a + cm:]; t = 0; out = []
    for i in range(pairs):
        c, v = data[2 * i], data[2 * i + 1]
        if c == sd: t += v + 1
        elif c == ld: t += (v + 1) << 8
        else: out.append((t, cmap[c & 0x7F], v))
    return out, ms

cap, ms = read_dro(sys.argv[1])
ticks = int(sys.argv[4]) if len(sys.argv) > 4 else 12000
data = load_pak(sys.argv[2])[int(sys.argv[3])][3]
real = Real(); load_song(real, data); real.writes.clear()
real.api(0x0A, CX=0, SI=0, DX=0x80); real.api(0x0A, CX=127, SI=0, DX=0x2000)
for tk in range(ticks): real.tick = tk; real.api(0)
mk = [(round(tk * 1000 / 60.0011), r - 0xB0, v) for tk, r, v in real.writes if 0xB0 <= r <= 0xB8 and v & 0x20]
ck = [(t, r - 0xB0, v) for t, r, v in cap if 0xB0 <= r <= 0xB8 and v & 0x20 and t > 0]
cand = collections.Counter(mt - t for t, v, val in ck for mt, mv, mval in mk if mv == v and mval == val)
off, hits = cand.most_common(1)[0]
diffs = [min([abs(mt - off - t) for mt, mv, mval in mk if mv == v and mval == val] or [10**9]) for t, v, val in ck]   # 10**9 = no such key-on in the driver run
print(f'capture {ms} ms, {len(ck)} key-ons; best offset (song position of capture start) {off} ms; matched within 40 ms: {sum(d <= 40 for d in diffs)} of {len(ck)}, largest difference {max(diffs)} ms (10**9 = not found: wrong song or the capture spans a song change)')
print('hardware voices that keyed on in the capture:', sorted({v for t, v, val in ck}), '| in the driver run over the same window:', sorted({v for t, v, val in mk if 0 < t - off <= ms}))
bd = collections.Counter(v for t, r, v in cap if t > 0 and r == 0xBD)
print('capture, voices 6..8: key-on writes (B6..B8 with bit 0x20):', sum(1 for t, r, v in cap if t > 0 and 0xB6 <= r <= 0xB8 and v & 0x20),
      '| writes to B6..B8:', sum(1 for t, r, v in cap if t > 0 and 0xB6 <= r <= 0xB8),
      '| BD (rhythm) values written:', {hex(k): n for k, n in sorted(bd.items())}, '(rhythm enable = bit 0x20)')
