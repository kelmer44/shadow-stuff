#!/usr/bin/env python3
"""Creative Voice File (VOC) parser for the SMP.PAK samples, checked on every entry, and WAV export.

Usage:  python3 -I re/tools/voc.py test  <DIR-with-SMP.PAK> [more dirs]   parse every entry, report exceptions
        python3 -I re/tools/voc.py wav   <SMP.PAK> <INDEX> <OUT.wav>      convert one entry (8-bit mono PCM)
        python3 -I re/tools/voc.py all   <SMP.PAK> <OUTDIR>               convert all entries (re/renders/audio/ is git-ignored)
Format as the sound drivers read it (DRV_BZ 0x11a, DRV_SB 0x161): header 26 bytes ('Creative Voice File', 0x1A, u16 header size = 26,
u16 version, u16 check = ~version + 0x1234), then ONE block of type 1 (u24 size, u8 divisor, u8 codec 0 = 8-bit unsigned PCM, data), then a type 0
terminator. Sample rate = 1,000,000 / (256 - divisor). Verified against every entry of both releases by the 'test' command.
"""
import struct, sys, wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec

def load_pak(path):
    d = Path(path).read_bytes(); out = []
    for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
        data = d[ds:ds + disc]
        if typ != 0:
            lit, big = pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags)
            data, _ = pakdec.implode(data, usize, lit, big)
        out.append((i, name, typ, data))
    return out

def parse_voc(d):
    """Returns (rate, pcm bytes, list of block types). Raises ValueError on anything that is not the expected layout."""
    if d[:20] != b'Creative Voice File\x1a': raise ValueError('bad magic')
    hs, ver, chk = struct.unpack_from('<HHH', d, 20)
    if hs != 26 or chk != ((~ver + 0x1234) & 0xFFFF): raise ValueError('bad header')
    o = hs; blocks = []; pcm = b''; rate = None
    while True:
        bt = d[o]; blocks.append(bt)
        if bt == 0: o += 1; break
        size = d[o + 1] | d[o + 2] << 8 | d[o + 3] << 16
        if bt == 1:
            div, codec = d[o + 4], d[o + 5]
            if codec != 0: raise ValueError(f'codec {codec}')
            rate = 1000000 // (256 - div); pcm += d[o + 6:o + 4 + size]
        else: raise ValueError(f'block type {bt}')
        o += 4 + size
    if o != len(d): raise ValueError(f'{len(d) - o} trailing bytes')
    return rate, pcm, blocks

def write_wav(path, rate, pcm):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(1); w.setframerate(rate); w.writeframes(pcm)

def main():
    cmd = sys.argv[1]
    if cmd == 'test':
        for dirp in sys.argv[2:]:
            es = load_pak(Path(dirp) / 'SMP.PAK'); bad = []; rates = {}; mx = 0
            for i, name, typ, data in es:
                try:
                    r, pcm, bl = parse_voc(data); rates[r] = rates.get(r, 0) + 1; mx = max(mx, len(pcm))
                except Exception as e: bad.append((i, str(e)))
            print(f'{dirp}: {len(es)} entries, {len(es) - len(bad)} parse as single-block 8-bit VOC, exceptions {bad}, longest {mx} bytes, rates {dict(sorted(rates.items()))}')
    elif cmd == 'wav':
        es = load_pak(sys.argv[2]); i, name, typ, data = es[int(sys.argv[3])]
        r, pcm, _ = parse_voc(data); write_wav(sys.argv[4], r, pcm); print(name, r, len(pcm))
    elif cmd == 'all':
        out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
        for i, name, typ, data in load_pak(sys.argv[2]):
            r, pcm, _ = parse_voc(data); write_wav(out / f'{Path(sys.argv[2]).parent.name}_{i:03d}.wav', r, pcm)
if __name__ == '__main__':
    main()
