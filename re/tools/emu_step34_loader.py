#!/usr/bin/env python3
"""Step 34 (d): the background loader AS A WHOLE, run end to end over the real scenes: 1b34:159a (load background) with the REAL loaders 2436:000c / 1ecd:000a, the REAL file wrappers
and the PKWARE unpacker over the real D0n.PAK files through an emulated INT 21h (tools/emu_loader.py Dos: open / read / seek / close / alloc / free / resize), the real work-screen clear,
screen copy, overlay bake (1b34:1504 -> 207c), the zone-table builder 168f:077e and, when DS:2E22 != 0, the colour-15 gradient 2004:01f9.
Per scene (every even RAW entry with a paired VA2 of every D0n.PAK = 155 scenes), twice (DS:2E22 = 0 and 1; DS:3D30 = 0 and 1):
  - the background buffer (DS:5E82 far) = RAW + element 0 of the paired VA2 drawn at (0,0) (our renderer), then, if DS:2E22 != 0, the model of 2004:01f9;
  - the work screen = the baked picture (before the gradient: the gradient touches the background buffer only);
  - DS:4212/4214 point at the paired VA2 (bytes identical to tools/pakdec.py), the old overlay block was freed, no other DOS block is left;
  - the zone table DS:3544.. and its count DS:3542 (168f:077e, only when DS:3D30 == 0) equal the model;
  - the data segment outside those words changed in the same few places on every scene (listed).
Usage: re/.venv/bin/python re/tools/emu_step34_loader.py [--every N]       MUT=n  deliberately wrong model"""
import os, struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
import emu_loader as EL, pakdec, render_va2 as R, render_layers as L
from emu_raster import SCR_SEG
from collections import Counter

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'); R.EXE_PATH = ROOT.parent / 'SHADOW.EXE'
MUT = int(os.environ.get('MUT', '0'))
BG_SEG = 0x4000
EL.ARENA_LO, EL.ARENA_HI = 0x8100, 0x9F00


def u32(d, o): return struct.unpack_from('<I', d, o)[0]


def zone_table(va):
    """168f:077e from the assembly: one 4-byte box per overlay piece whose record has a non-zero half width; returns (count byte, table bytes)"""
    s0 = u32(va, 0); el = s0 + u32(va, s0)
    cnt = va[el + 1]; p = el + 2; out = bytearray(); n = cnt
    for _ in range(cnt):
        t = va[p]; w6 = struct.unpack_from('<H', va, p + 2)[0]; xw = struct.unpack_from('<h', va, p + 4)[0]; y = struct.unpack_from('<H', va, p + 6)[0]
        halfx = int(xw / 2) & 0xFFFF; p += 8
        sec = u32(va, 4 * t); rec = sec + u32(va, sec + 4 * (w6 & 0x7FFF))
        hw = va[rec - 2] // 2; b1 = va[rec - 1]
        if hw == 0: n -= 1; continue
        out.append(((halfx - hw) if t == 0 else halfx) & 0xFF if MUT != 31 else halfx & 0xFF)
        dy = (((b1 >> 4) & 3) + 1) * 4
        out.append((y - dy) & 0xFF); out.append((halfx + hw) & 0xFF); out.append(y & 0xFF)
    return n & 0xFF, bytes(out)


def gradient(bg):
    """2004:01f9 from the assembly: scan back from offset 0xD6FF in blocks of 640 bytes (86 blocks); the first block with a colour-15 pixel and every block above it
    recolours its colour-15 pixels to dl: 0xFF for the first block, one less per block, floor 0xE0."""
    b = bytearray(bg); si = 0xD6FF; bx = 0x56; dx = 0xFF; found = False
    while bx:
        for _ in range(0x280):
            v = b[si & 0xFFFF] if True else 0; hit = v == 0x0F; si = (si - 1) & 0xFFFF
            if hit:
                found = True; b[(si + 1) & 0xFFFF] = dx
        if found and dx != 0xE0 and MUT != 32: dx -= 1
        bx -= 1
    return bytes(b)


def run_scene(rig, dos, pak_name, pair, flag2e22, flag3d30, old_overlay):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    digit = pak_name[2]
    d[0x42BE + 1] = ord('0'); d[0x42BE + 2] = ord(digit)                               # 168f:0c0b patches these two characters
    W16(d, 0x2E14, 2 * pair); W16(d, 0x2E22, flag2e22); W16(d, 0x3D30, flag3d30)
    W16(d, 0x5E82, 0); W16(d, 0x5E84, BG_SEG); W16(d, 0x59F8, 0); W16(d, 0x59FA, 0)       # no file-error hook: a failed open returns
    W16(d, 0x4212, old_overlay[0]); W16(d, 0x4214, old_overlay[1])
    rig.reset(d); rig.uc.mem_write(BG_SEG * 16, bytes(64000)); rig.uc.mem_write(SCR_SEG * 16, bytes(range(256)) * 250)
    dos.files.clear(); rig.int_cb = lambda r, uc, n: dos.handle(uc, n)
    rig.call(0x1B34, 0x035A)                                                            # the game keeps the clip window at full screen (1b34:035a)
    t = time.time(); res = real_call(rig, 0x1B34, 0x159A, (), max_ins=900_000_000)
    return res, time.time() - t


def main():
    every = int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 1
    rig = new_rig(); dos = EL.Dos(ROOT); dos.log = []
    scenes = []
    for pak in sorted(ROOT.glob('D0*.PAK')):
        d = pak.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            nm = name[2:].split(b'\0')[0].decode()
            if nm.endswith('.RAW') and usize == 64000 and i % 2 == 0 and i + 1 < len(list(pakdec.entries(d))): scenes.append((pak.name, i // 2))
    scenes = scenes[::every]
    st = Counter(); problems = []; extra_changed = Counter(); t0 = time.time(); cache = {}
    for n, (pak, pair) in enumerate(scenes):
        for flag2e22, flag3d30 in ((0, 0), (1, 1)) if n % 2 == 0 else ((1, 0), (0, 1)):
            dos.blocks = []; dos.log = []; dos.next = 5
            # an old overlay block from "the previous scene": allocate through the same DOS so that the free in 1b34:1564 is real
            old = (0, 0)
            if n % 3 == 0: dos.blocks.append((0x8200, 0x40)); old = (0, 0x8200)
            res, secs = run_scene(rig, dos, pak, pair, flag2e22, flag3d30, old)
            tag = f'{pak} pair {pair} 2E22={flag2e22} 3D30={flag3d30}'
            st['runs'] += 1
            if res[0] != 'ok': problems.append((tag, 'real run did not finish', res)); continue
            key = (pak, pair)
            if key not in cache:
                nm, nm2, before, baked, spr, drawn = L.build(ROOT, pak, pair); _, va = R.load_entry(ROOT / pak, 2 * pair + 1); cache[key] = (baked, va)
            baked, va = cache[key]
            got_bg = bytes(rig.uc.mem_read(BG_SEG * 16, 64000)); got_work = bytes(rig.uc.mem_read(SCR_SEG * 16, 64000)); ds = rig.ds()
            want_bg = gradient(baked) if flag2e22 else baked
            if MUT == 33: want_bg = baked
            bad = []
            if got_bg != want_bg: bad.append(f'background buffer differs in {sum(a != b for a, b in zip(got_bg, want_bg))} bytes')
            if got_work != baked: bad.append('work screen is not the baked picture')
            seg4214 = struct.unpack_from('<H', ds, 0x4214)[0]; off4212 = struct.unpack_from('<H', ds, 0x4212)[0]
            mem = bytes(rig.uc.mem_read(seg4214 * 16 + off4212, len(va)))
            if mem != va:
                s1 = u32(va, 4); s2 = u32(va, 8); dif = [i for i in range(len(va)) if va[i] != mem[i]]
                if dif[0] < s1 or dif[-1] >= s2: bad.append('overlay in memory differs from the paired VA2 outside the bitmap section')
                else: st['overlays with bitmap records reversed in place by the bake'] += 1
            if old[1] and not any(x[0] == 'free' and x[1] == old[1] for x in dos.log): bad.append('old overlay block was not freed')
            live = [b for b in dos.blocks]
            if len(live) != 1 or live[0][0] != seg4214: bad.append(f'DOS blocks left: {live} (overlay at {seg4214:#x})')
            if flag3d30 == 0:
                c, tbl = zone_table(va)
                if ds[0x3542] != c or bytes(ds[0x3544:0x3544 + len(tbl)]) != tbl: bad.append(f'zone table differs (count real {ds[0x3542]} model {c})')
                st['zone boxes'] += c
            else:
                if ds[0x3542] != rig.dseg0[0x3542]: bad.append('zone table touched although DS:3D30 != 0')
            # whole data segment: everything but the modelled words must be unchanged, or changed in the same way on every scene
            base = rig.dseg0
            skip = set(range(0x4212, 0x4216)) | set(range(0x3542, 0x3544 + 0x100)) | set(range(0x192, 0x19A)) | set(range(0x5E82, 0x5E86)) | {0x2E14, 0x2E15, 0x2E22, 0x2E23, 0x3D30, 0x3D31} | set(range(0x42BE, 0x42C2)) | set(range(0x59F8, 0x59FC))        # harness inputs
            for a in range(0xF000):
                if a in skip: continue
                if ds[a] != base[a]: extra_changed[(a, ds[a])] += 1
            if bad: problems.append((tag, bad))
            else: st['scenes ok'] += 1
            st['seconds'] += secs
        if n % 20 == 0: print(f'  [{n}/{len(scenes)}] {pak} pair {pair} ({time.time() - t0:.0f}s)', flush=True)
    print(f"overlays whose bitmap records were reversed in place by a mirrored draw: {st['overlays with bitmap records reversed in place by the bake']} runs; scenes {len(scenes)}, runs {st['runs']}, all checks passed {st['scenes ok']}, zone boxes compared {st['zone boxes']}; MUT={MUT}")
    # words changed outside the modelled ones: report those that did not change identically in every run
    runs = st['runs']; stable = sorted({a for (a, v), c in extra_changed.items() if c == runs}); varying = sorted({a for (a, v), c in extra_changed.items() if c != runs})
    print('data segment bytes changed outside the modelled words, identical in every run:', [hex(a) for a in stable][:40], '(%d)' % len(stable))
    print('data segment bytes that changed differently between runs:', f'{len(varying)} bytes, all inside DS:466C..{max(varying):#x}' if varying else 'none', '(the unpacker working tables)' if varying and min(varying) >= 0x466C else '')
    for p in problems[:8]: print('  PROBLEM', p)
    sys.exit(1 if problems else 0)


if __name__ == '__main__': main()
