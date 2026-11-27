#!/usr/bin/env python3
"""Case generator for kind=pak (row P003, harness H1): the engine's PakResourceLoader::load on whole PAK entries.
Two groups:
  real   every entry of every *.PAK of the CD and floppy installs. Expected bytes: stored entries as they are, imploded entries by tools/pakdec.py
         (identical to the game's own decoder, re/emu_implode_result.txt). Only length and hash are kept, not the bytes.
  synth  synthetic PAK files built here, whose entry header has an extension block (first dword X > 4, then X-4 bytes) before the
         discSize / unpackedSize / type / flags / nameLen record. Real data has X = 0 (one floppy entry X = 4), so this is the only way to
         exercise the rule of the original loader 1ecd:000a, step 4 of contracts/1ecd_000a.md. The expected bytes are what the ORIGINAL loader
         returns for the same synthetic files, run in Unicorn (tools/emu_loader.py); the generator stops if that is not the designed data.
         Designed data starts with a zero dword on purpose: the original then has nothing to convert into far pointers in its step 8, so
         what it returns is the entry's data and nothing else. Only stored (type 0) synthetic entries: no real imploded entry decodes to a
         leading zero dword, and the skip rule is the same for both types (it sits before the data starts).
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_pak.py <SHADOW.EXE> <CD game dir> <floppy game dir>
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec
from portlib import CaseWriter, BUILD, fnv1a64


def real_expected(d, disc, usize, typ, flags, ds):
    if typ == 0: return d[ds:ds + disc]
    lit, big = pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags)
    out, _ = pakdec.implode(d[ds:ds + disc], usize, lit, big)
    return out


def build_pak(entries):
    """entries: list of (ext_dword X, record bytes after the extension, name bytes, payload); returns the file bytes."""
    body = b''; offs = []
    head = 4 + 4 * len(entries)
    for X, (disc, usize, typ, flags), name, payload in entries:
        offs.append(head + len(body))
        # extension = X, then (X-4)/4 dwords. The original reads the whole block as a table of offsets for its step 8 (pointer fix-up):
        # dword i points at buf + table[i] - X, so every dword = X points at the start of the data, whose first dword is 0 -> nothing to convert
        ext = struct.pack('<I', X) + struct.pack('<I', X) * ((X - 4) // 4) if X else struct.pack('<I', 0)
        body += ext + struct.pack('<IIBBH', disc, usize, typ, flags, len(name)) + name + payload
    return struct.pack('<I', len(entries)) + b''.join(struct.pack('<I', o) for o in offs) + body


def main(exe, cd, fl):
    w = CaseWriter('pak'); rnd = random.Random(2026)
    nreal = 0
    for label, root in (('CD', cd), ('floppy', fl)):
        for f in sorted(Path(root).glob('*.PAK')):
            d = f.read_bytes()
            for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
                exp = real_expected(d, disc, usize, typ, flags, ds)
                w.add(f'real:{label}:{f.name}:{i}', 'pak', None, dir=str(root), pak=f.name, index=i, group='real',
                      exp_len=len(exp), exp_fnv='%016x' % fnv1a64(exp))
                nreal += 1
    # --- synthetic PAKs
    synth = BUILD / 'synth'; synth.mkdir(parents=True, exist_ok=True)
    # imploded entries whose decoded data starts with a zero dword (so the original's step 8 changes nothing)
    zero_first = []
    for f in sorted(Path(cd).glob('*.PAK')):
        d = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            if typ == 1 and 64 <= usize <= 30000 and len(zero_first) < 6:
                exp = real_expected(d, disc, usize, typ, flags, ds)
                if exp[:4] == b'\0\0\0\0': zero_first.append((disc, usize, flags, d[ds:ds + disc], exp))
    Xs = (0, 4, 8, 12, 40, 100, 400)                              # 400 = largest extension the original's 396-byte buffer holds
    entries = []; designed = []
    for X in Xs:
        for variant in range(2):                                    # stored entries with made-up data
            n = rnd.randrange(16, 1500)
            data = b'\0\0\0\0' + bytes(rnd.randrange(256) for _ in range(n - 4))
            entries.append((X, (len(data), len(data), 0, 0), b'SYN%02d.BIN' % len(entries), data)); designed.append(data)
        for disc, usize, flags, comp, exp in zero_first[:3]:        # real imploded entries wrapped in the extended header
            entries.append((X, (disc, usize, 1, flags), b'', comp)); designed.append(exp)
    # one PAK per entry-count chunk keeps the files small; the loader finds an entry by its index
    pak_name = 'SYNTH3'
    (synth / (pak_name + '.PAK')).write_bytes(build_pak(entries))
    from emu_loader import Machine
    m = Machine(exe, str(synth)); bad = 0
    for i, data in enumerate(designed):
        try: (seg, offp), dos = m.load(pak_name, i)
        except Exception as e: sys.exit('original loader failed on synthetic entry %d (X=%d type %d usize %d): %s' % (i, entries[i][0], entries[i][1][2], entries[i][1][1], e))
        got = bytes(m.uc.mem_read(seg * 16 + offp, len(data))) if seg else b''
        if got != data:
            bad += 1; print('ORACLE DIFFERENT from the designed data: entry', i, 'X =', entries[i][0], 'type', entries[i][1][2])
    if bad: sys.exit('the original loader did not return the designed data for %d synthetic entries: the synthetic design is wrong' % bad)
    for i, data in enumerate(designed):
        X, (disc, usize, typ, fl), name, payload = entries[i]
        w.add(f'synth:X{X}:t{typ}:{i}', 'pak', None, dir=str(synth), pak=pak_name + '.PAK', index=i, group='synth',
              X=X, exp_len=len(data), exp_fnv='%016x' % fnv1a64(data))
    p = w.close()
    print(f'{w.n} pak cases written to {p}: {nreal} real, {len(designed)} synthetic (the original loader returned the designed data for all the synthetic ones)')

if __name__ == '__main__':
    main(*sys.argv[1:4])
