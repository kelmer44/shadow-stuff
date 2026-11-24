#!/usr/bin/env python3
"""Scene assembly (Step 22): run the REAL routines in Unicorn on real PAK data and compare with a Python model written from the assembly.
 T0 2004:0126  background buffer -> work screen copy
 T1 1b34:1504  bake: draw element 0 of the paired VA2 over the RAW (every D0x pair that has one)
 T2 168f:0939 + 168f:08c6  the depth-order list (seed from the overlay pieces, insert actors by Y)
 T3 1b34:13e5 (+ real 1b34:0f9c, 207c, 247b ...) the whole per-frame layer pass: actors from the real actor records interleaved with the overlay pieces
Set BREAK=1 (insert with '<') or BREAK=2 (pieces always before actors) to prove the test notices a wrong model.
Usage: re/.venv/bin/python re/tools/emu_scene.py <SHADOWCD/SHADOW dir> [rounds_per_scene]"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, pakdec
from emu_raster import Real, Screen, W, H, SCR_SEG
import emu_puzzle
from emu_puzzle import DS
emu_puzzle.STUBS.clear()     # the puzzle tests stub 247b:01b0 (the x clip setter) and others; here every routine must be the real one

OVL, ACT, BG = 0x7000, 0x7800, 0x8000          # segments for the overlay VA2, the actor sprite, the background buffer
SNAP = {}


def reset(real):
    if not SNAP: SNAP['img'] = bytes(real.uc.mem_read(0x10000, 0x50000))
    real.uc.mem_write(0x10000, SNAP['img']); real.uc.ctl_flush_tb()    # the original patches its own code (flip flags): drop Unicorn's stale translations


def w16(real, off, *v): real.uc.mem_write(DS * 16 + off, struct.pack(f'<{len(v)}H', *[x & 0xFFFF for x in v]))
def r8(real, off, n): return bytes(real.uc.mem_read(DS * 16 + off, n))


def overlay_cmds(data):
    """element 0 of a VA2: list of (type, index word, x, y) of its commands; each has exactly one point (checked)."""
    s0 = struct.unpack_from('<I', data, 0)[0]; eo = s0 + struct.unpack_from('<I', data, s0)[0]
    flags, n = data[eo], data[eo + 1]; q = eo + 2; out = []
    assert flags == 0
    for _ in range(n):
        t, pc, p1, p2 = data[q:q + 4]; assert pc == 1
        x, y = struct.unpack_from('<hh', data, q + 4); out.append((t, p1 | p2 << 8, x, y)); q += 8
    return out


def model_seed(cmds): return [((y & 0xFF), 0x10) for (_, _, _, y) in cmds]
def model_insert(lst, y, n):
    i = 0
    while i < len(lst) and (lst[i][0] <= (y & 0xFF) if os.environ.get('BREAK') != '1' else lst[i][0] < (y & 0xFF)): i += 1
    return lst[:i] + [((y & 0xFF), n)] + lst[i:]


def read_list(real):
    cnt = r8(real, 0x34DE, 1)[0]; raw = r8(real, 0x34E0, 2 * cnt)
    return [(raw[2 * i], raw[2 * i + 1]) for i in range(cnt)]


def anim_element(data, anim, frame):
    s2 = struct.unpack_from('<I', data, 8)[0]; a = s2 + struct.unpack_from('<I', data, s2 + 4 * anim)[0]
    return struct.unpack_from('<H', data, a + 2 + 8 * frame)[0]


def model_frame(bg_px, ovl_data, cmds, lst, actors, act_spr, act_data):
    """what 1b34:13e5 should leave on the work screen: lst order; actors = {n: (x, y, anim, frame, clip)}"""
    s = Screen(); s.px[:] = bg_px; ospr = R.Sprite(ovl_data); k = 0
    if os.environ.get('BREAK') == '2': lst = sorted(lst, key=lambda e: e[1] & 0xF0 == 0)     # wrong model: all actors first, pieces on top is the same as list order; here pieces first
    for key, val in lst:
        if val & 0xF0 == 0:
            x, y, anim, frame, clip = actors[val & 15]
            s.clip = clip; R.draw_element(s, act_spr, anim_element(act_data, anim, frame), x, y); s.clip = (0, 0, 319, 199)
        elif val & 0xF0 == 0x10:
            t, idx, x, y = cmds[k]; k += 1
            if t == 1: R.draw_bitmap(s, ospr, idx, x, y)
            else: R.draw_element(s, ospr, idx, x, y)
    return bytes(s.px)


def main():
    root = Path(sys.argv[1]); rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    exe = root.parent / 'SHADOW.EXE'; R.EXE_PATH = exe; real = Real(str(exe)); rnd = random.Random(1993)
    _, act_data = R.load_entry(root / 'RES.PAK', 2); act_spr = R.Sprite(act_data); n_anim = struct.unpack_from('<I', act_data, struct.unpack_from('<I', act_data, 8)[0])[0] // 4
    real.uc.mem_write(ACT * 16, act_data)
    st = {k: [0, 0] for k in ('T0 copy', 'T1 bake', 'T2 list', 'T3 frame')}; skipped = []; drew_actor_hidden = 0; scenes = 0; mism = []
    for pak in sorted(root.glob('D0*.PAK')):
        d = pak.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            nm = name[2:].split(b'\0')[0].decode()      # the full name field (render_va2.load_entry cuts it at 10 characters)
            if not nm.endswith('.RAW') or usize != 64000: continue
            if i % 2: skipped.append((pak.name, nm, 'RAW at an odd index: the game addresses RAWs at even indexes (DS:2E14 = 2*b); not a scene background')); continue
            try: _, va = R.load_entry(pak, i + 1)
            except Exception as e: skipped.append((pak.name, nm, f'no pair: {e}')); continue
            _, raw = R.load_entry(pak, i)
            try: cmds = overlay_cmds(va)
            except AssertionError: skipped.append((pak.name, nm, 'element 0 not (flags 0, one point per command)')); continue
            tag = f'{pak.name}:{nm}'; scenes += 1
            # T0: background buffer -> work screen
            reset(real); real.setup((0, 0, 319, 199)); real.uc.mem_write(BG * 16, raw); w16(real, 0x5E82, 0, BG); w16(real, 0x5E4A, 0)
            real.run(0x2004, 0x0126, ()); ok = real.screen() == raw; st['T0 copy'][ok] += 1
            if not ok: mism.append((tag, 'T0'))
            # T1: bake the overlay (1b34:1504 draws element 0 of DS:4212 at 0,0 when it has commands)
            real.uc.mem_write(OVL * 16, va); w16(real, 0x4212, 0, OVL)
            real.setup((0, 0, 319, 199)); real.uc.mem_write(SCR_SEG * 16, raw)
            try: real.run(0x1B34, 0x1504, ())
            except Exception as e: skipped.append((tag, 'T1', f'real code raised {e!r}')); reset(real); continue
            m = Screen(); m.px[:] = raw; sp = R.Sprite(va)
            if cmds: R.draw_element(m, sp, 0, 0, 0)
            baked = real.screen(); ok = baked == bytes(m.px); st['T1 bake'][ok] += 1
            if not ok: mism.append((tag, 'T1', sum(a != b for a, b in zip(baked, m.px))))
            # T2: list
            real.run(0x168F, 0x0939, ()); lst = read_list(real); exp = model_seed(cmds); ok = lst == exp
            for _ in range(rounds):
                n = rnd.randrange(1, 11); ys = [rnd.randrange(-30, 300) for _ in range(n)]
                for a, y in enumerate(ys):
                    real.run(0x168F, 0x08C6, (y, a)); exp = model_insert(exp, y, a)
                ok = ok and read_list(real) == exp
                real.run(0x168F, 0x0939, ()); exp = model_seed(cmds)
            st['T2 list'][ok] += 1
            if not ok: mism.append((tag, 'T2'))
            # T3: whole layer pass with real actor drawing (1b34:0f9c) from real actor records
            for r in range(rounds):
                n = rnd.randrange(1, 6); actors = {}
                real.uc.mem_write(DS * 16 + 0x2E54, bytes(11 * 0x34))
                w16(real, 0x3286 + 6 * 1 + 2, 0, ACT); w16(real, 0x3D40, 0)
                real.run(0x168F, 0x0939, ())
                for a in range(n):
                    x, y = rnd.randrange(10, 300), rnd.randrange(20, 199); anim = rnd.randrange(0, n_anim)
                    clip = (0, 0, 319, 199) if rnd.random() < .5 else (rnd.randrange(0, 100), rnd.randrange(0, 80), rnd.randrange(200, 320), rnd.randrange(120, 200))
                    rec = bytearray(0x34); struct.pack_into('<hh', rec, 0, x, y); rec[0xB] = 1; struct.pack_into('<H', rec, 0xC, anim); struct.pack_into('<H', rec, 0xE, 0)
                    struct.pack_into('<H', rec, 6, 1); struct.pack_into('<H', rec, 0x1A, 1); rec[0x32] = 1
                    struct.pack_into('<H', rec, 0x2C, clip[0]); struct.pack_into('<H', rec, 0x2E, clip[2]); rec[0x30] = clip[1]; rec[0x31] = clip[3]
                    real.uc.mem_write(DS * 16 + 0x2E54 + a * 0x34, bytes(rec)); actors[a] = (x, y, anim, 0, clip)
                    real.run(0x168F, 0x08C6, (y, a))
                lst = read_list(real)
                real.setup((0, 0, 319, 199)); real.uc.mem_write(SCR_SEG * 16, baked)
                try: real.run(0x1B34, 0x13E5, ())
                except Exception as e: skipped.append((tag, f'T3 round {r}', f'real code raised {e!r}')); continue
                got = real.screen(); want = model_frame(baked, va, cmds, lst, actors, act_spr, act_data)
                ok = got == want; st['T3 frame'][ok] += 1
                if not ok: mism.append((tag, 'T3', r, sum(a != b for a, b in zip(got, want)), [(a[4], a[2]) for a in actors.values()]))
                # was any actor pixel actually hidden by a piece? (model without pieces differs from model with)
                nop = model_frame(baked, va, cmds, [e for e in lst if e[1] & 0xF0 == 0], actors, act_spr, act_data)
                drew_actor_hidden += nop != want
    print(f'scenes (RAW + paired VA2) tested: {scenes}')
    for k, (b, g) in st.items(): print(f'  {k}: identical {g}/{g + b}')
    print(f'  T3 frames where the foreground pieces visibly change the picture (hide part of an actor): {drew_actor_hidden}')
    print(f'skipped: {len(skipped)}'); [print('  ', s) for s in skipped[:12]]
    print(f'mismatches: {len(mism)}'); [print('  ', s) for s in mism[:12]]


if __name__ == '__main__': main()
