#!/usr/bin/env python3
"""Case generator for kind=initsav (harness H2, rows P059 / P060 of re/PORT_WORKLIST.md, CD): importing a save of the original CD version into the engine.
Source: the CD's INIT.SAV (3,966 bytes: 'NED\\0', 30 name, 30 settings block, 3,902 state bytes scrambled x XOR 5*(i+1)) and the floppy's (3,960 bytes: no
signature, 30 + 30, 3,900 state bytes), the state a new game starts from. Both keep every mapped field at the same state offset.
Expected: an independent decode of the unscrambled bytes with the field maps of contracts/actors.md, contracts/scripts.md and contracts/menus.md, written in the
engine's own save layout (what each subsystem's sync() writes). It checks the engine's field map against the contracts; it is not a run of the original.
Also checked against the real R00.CC4 (chapter 0, scene 0): on the CD every script's saved start offset is the entry of the scene record's offset table (so
'instruction pointer minus start' is the engine's offset into the script) and the instruction pointers lie inside their scripts; the floppy's file was saved from
another revision of that scene script (14 scripts, the shipped record has 13, two scripts have another length), which is only reported.
Run:  python3 -I gen/gen_initsav.py"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, CASES
import script_parse as SP

CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
FLOPPY = Path('/Users/gabriel/Desktop/ags/SHADOW')


def unscramble(b): return bytearray(x ^ ((5 * (i + 1)) & 0xFF) for i, x in enumerate(b))
def scramble(b): return bytes(x ^ ((5 * (i + 1)) & 0xFF) for i, x in enumerate(b))


def expected(st):
    w = lambda o: struct.unpack_from('<H', st, o)[0]
    u16 = lambda v: struct.pack('<H', v & 0xFFFF)
    out = {}
    a = b''
    for i in range(11):
        r = 0x66 + i * 0x34
        slot = 0xFFFF if st[r + 0x0B] == 0xFF else st[r + 0x0B]
        play = 0xFFFF if st[r + 0x14] == 0xFF else st[r + 0x14]
        a += (u16(w(r)) + u16(w(r + 2)) + u16(w(r + 4)) + u16(w(r + 6)) + u16(w(r + 8)) + bytes([st[r + 0x0A]]) + u16(slot) + u16(w(r + 0x0C)) + u16(w(r + 0x0E)) +
              u16(w(r + 0x10)) + u16(w(r + 0x12)) + u16(play) + u16(st[r + 0x15]) + u16(st[r + 0x16]) + u16(st[r + 0x17]) + u16(st[r + 0x18]) + bytes([st[r + 0x19]]) +
              u16(w(r + 0x1A)) + bytes([st[r + 0x1C], st[r + 0x1D]]) + u16(w(r + 0x1E)) + u16(w(r + 0x20)) + u16(w(r + 0x22)) + u16(w(r + 0x24)) + u16(w(r + 0x26)) +
              u16(w(r + 0x28)) + u16(w(r + 0x2A)) + u16(w(r + 0x2C)) + u16(st[r + 0x30]) + u16(w(r + 0x2E)) + u16(st[r + 0x31]) + bytes([1 if st[r + 0x32] else 0]))
    out['actors'] = a
    an = b''
    for i in range(20):
        r = 0x498 + i * 6
        used = struct.unpack_from('<I', st, r + 2)[0] != 0
        an += u16(st[r] if used else 0xFFFF) + u16(st[r + 1] if used else 0xFFFF)
    out['anims'] = an
    nex = w(0x0E)
    sc = bytes([nex])
    for i in range(nex):
        r = 0x2A2 + i * 8
        sc += u16(st[r]) + u16(st[r + 1]) + u16(st[r + 2]) + u16(w(r + 4)) + u16(w(r + 6))
    sc += bytes([0])                                           # the engine's walk polygon is not part of the state
    sc += bytes([0])                                           # no hot spots
    nr = st[0x754]
    sc += bytes([nr])
    for i in range(nr):                                        # unsigned bytes; an inverted row (a piece left of the screen has x1 = 255) is stored disabled
        x1, y1, x2, y2 = st[0x756 + i * 4], st[0x756 + i * 4 + 1], st[0x756 + i * 4 + 2], st[0x756 + i * 4 + 3]
        r = (x1 * 2, y1, x1 * 2, y1) if (x1 > x2 or y1 > y2) else (x1 * 2, y1, x2 * 2, y2)
        sc += b''.join(u16(v) for v in r)
    sc += bytes(st[0x5B0:0x5B0 + 320])
    out['scene'] = sc
    ns = w(0x14)
    sx = bytes([ns])
    for i in range(ns):
        r = 0x322 + i * 0x16
        sx += u16(w(r + 4) - w(r)) + bytes([st[r + 8]]) + u16(st[r + 9]) + u16(w(r + 0x0A)) + u16(w(r + 0x0C)) + u16(w(r + 0x0E)) + u16(w(r + 0x10)) + u16(w(r + 0x12)) + u16(w(r + 0x14))
    out['scripts'] = sx
    out['inv'] = b''.join(u16(w(0xB3C + i * 2)) for i in range(256))
    out['vars'] = b''.join(u16(w(0xD3C + i * 2)) for i in range(256))
    out['misc'] = b''.join(u16(w(o)) for o in (6, 4, 2, 12, 10, 8)) + bytes([st[0x18], st[0x3E]]) + u16(w(0x26))
    return {k: v.hex() for k, v in out.items()}


def main():
    (CASES / 'initsav').mkdir(parents=True, exist_ok=True)
    w = CaseWriter('initsav')
    for version, root, size, head in (('cd', CD, 3966, 64), ('floppy', FLOPPY, 3960, 60)):
        data = (root / 'INIT.SAV').read_bytes()
        assert len(data) == size and (version == 'floppy' or data[:4] == b'NED\0')
        st = unscramble(data[head:]).ljust(3902, b'\0')
        d, offs = SP.records(str(root / 'R00.CC4'))                # chapter 0, scene 0
        table = SP.scripts_of(d[offs[0]:offs[1]])[:-1]
        ns = struct.unpack_from('<H', st, 0x14)[0]
        starts = [struct.unpack_from('<H', st, 0x322 + i * 0x16)[0] for i in range(ns)]
        ips = [struct.unpack_from('<H', st, 0x322 + i * 0x16 + 4)[0] for i in range(ns)]
        if version == 'cd':                                         # the CD's saved scripts are the shipped ones
            assert starts == table, (starts, table)
            bounds = table + [len(d[offs[0]:offs[1]])]
            assert all(bounds[i] <= ips[i] <= bounds[i + 1] for i in range(ns))
            print(f'cd INIT.SAV: {ns} scripts, start offsets = the offset table of R00.CC4 scene 0, instruction pointers inside their scripts')
        else:                                                       # the floppy's INIT.SAV was saved from another revision of the scene script
            print(f'floppy INIT.SAV: {ns} scripts saved, the record of R00.CC4 scene 0 has {len(table)}; saved starts {starts[:4]}.. vs record {table[:4]}..')
            assert ns == 14 and len(table) == 13
        path = CASES / 'initsav' / f'{version}.sav'
        path.write_bytes(data)
        w.add(f'initsav:{version}', 'initsav', None, group=version, save=str(path), **{'exp_' + k: v for k, v in expected(st).items()})
    print(w.n, 'cases written to', w.close())


if __name__ == '__main__':
    main()
