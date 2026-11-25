#!/usr/bin/env python3
"""Render a REAL walk (Step 28): scene chapter 0 / scene 0 (D00.PAK pair 0, the walk area, blocking rectangles and exit of R00.CC4 scene 0) with the hero
(MARCHE0.VA2 from RES.PAK #2, drawn by the verified renderer) moved by the verified walking logic (tools/actor_model.py) along the walk targets of the real
script (script 1 of that scene: walk_y 151, then walk_to (104,171)). The same ticks are also run on the REAL routines in Unicorn (168f:120d + 168f:1e9e) and
the actor record must be identical at every tick.
Outputs (game art, not committed): re/renders/walk_sheet.png (frames side by side), re/renders/walk_path.png (feet path, walk-area line, blocks).
Usage: re/.venv/bin/python re/tools/render_walk.py"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, render_scene as S, render_layers as L
import emu_actor as E, actor_model as M, scene_geom
from emu_raster import Screen
from PIL import Image, ImageDraw
from emu_puzzle import DS

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'); OUT = Path(__file__).resolve().parents[1] / 'renders'
ACT = M.ACT


def new_hero(d, x, y, dirn):
    """168f:0fd9 (actor init, kind 0) followed by the script ops set_pos (18dd:15dc -> 168f:1ef4) and actor_turn_anim (op 1)"""
    rec = ACT
    for i in range(0x34): d[rec + i] = 0
    st = lambda off, v: struct.pack_into('<H', d, rec + off, v & 0xFFFF)
    st(4, 4); st(8, 1)
    d[rec + 0xB] = 0; d[rec + 0x15] = 4; d[rec + 0x16] = 2; d[rec + 0x14] = 0xFF
    st(0x2E, 0x13F); d[rec + 0x31] = 0xC7; d[rec + 0x32] = 1; st(0x1E, 0xFFFF); st(0x20, 0xFFFF); d[rec + 0x1C] = 0x15; st(0x1A, 10)
    # 10b7(rec, 0): mode 4 -> 0 and +6 = 1 ; then 0f68(rec, 0) (the animation set-up below, done by the model)
    st(4, 0); st(6, 1)
    st(0, x); st(2, y); d[rec + 0x19] = 0; st(0x22, 0)


def main():
    OUT.mkdir(exist_ok=True)
    sc = next(s for s in scene_geom.all_scenes() if s['chapter'] == 0 and s['scene'] == 0)
    import random
    rig = E.Rig(); rnd = random.Random(3)
    d = E.base_ds(rig, rnd)
    # geometry exactly as the scene script's ops leave it: walk area (op 0x16), the two blocks that always exist (op 0x3c), one exit (op 0x17)
    E.install_scene(d, {'walk': sc['walk'], 'exits': sc['exits'], 'blocks': sc['blocks'][:2]}, rnd)
    new_hero(d, 110 * 2, 122, 3)
    m = M.World(d, {0: rig.anim, 1: rig.anim, -1: rig.anim}); m.floor_line()
    w = M.World; ds0 = bytearray(m.m)
    # replicate on the real code: same floor (built by the model, verified identical to 2004:047e), same record
    rig.reset(ds0)
    real_ds = lambda: rig.ds()
    # script 1 of the scene: actor_turn_anim 3 ; walk_y 151 ; (wait) ; walk_to (104,171)
    steps = [('turn', 3), ('walk', 220, 151), ('walk', 104, 171)]
    trace = []; ok_ticks = 0; bad_ticks = 0; tick = 0
    # 0f68 for the first animation (168f:0fd9 does it): model and real
    m.set_anim(ACT, 0)
    rig.call(0x168F, 0x0F68, (ACT, DS, 0))
    for st in steps:
        if st[0] == 'turn':
            m.sw(ACT + 6, 0); m.set_dir(ACT, st[1])
            rig.uc.mem_write(DS * 16 + ACT + 6, b'\0\0'); rig.call(0x168F, 0x108C, (ACT, DS, st[1]))
            continue
        _, tx, ty = st
        started = m.walk_to(0, tx, ty)
        r_started, _ = rig.call(0x1CC6, 0x0250, (0, tx, ty))
        assert started == (r_started & 0xFFFF), (started, r_started)
        for _ in range(400):
            tick += 1
            rig.call(0x168F, 0x120D, (ACT, DS, 0)); rig.call(0x168F, 0x1E9E)
            m.step_anim(ACT, 0); m.move_all()
            got = rig.ds()[ACT:ACT + 0x34]
            if got == bytes(m.m[ACT:ACT + 0x34]): ok_ticks += 1
            else: bad_ticks += 1
            trace.append((tick, m.w(ACT), m.w(ACT + 2), m.w(ACT + 0xC), m.w(ACT + 0xE), m.w(ACT + 8), m.w(ACT + 0x22), (tx, ty)))
            if not (m.w(ACT + 0x22) & 3): break
    print(f'real code vs model: actor record identical on {ok_ticks} of {ok_ticks + bad_ticks} ticks')
    print('ticks', tick, 'start', trace[0][1:3], 'end', trace[-1][1:3])
    # ---- frames
    nm, nm2, before, baked, spr, drawn = L.build(ROOT, 'D00.PAK', 0)
    pals = S.palettes(ROOT); _, ad = R.load_entry(ROOT / 'RES.PAK', 2); aspr = R.Sprite(ad)
    def frame(t):
        s = Screen(); s.px[:] = baked
        _, x, y, anim, fr, *_ = t
        R.draw_element(s, aspr, rig.anim.word(anim, fr, 0), M.s16(x), M.s16(y))
        return S.image(bytes(s.px), pals['CTU'])
    pick = [trace[int(i * (len(trace) - 1) / 7)] for i in range(8)]
    sheet = Image.new('RGB', (4 * 320, 2 * 200))
    for i, t in enumerate(pick): sheet.paste(frame(t), ((i % 4) * 320, (i // 4) * 200))
    sheet.resize((sheet.width * 2 // 1, sheet.height * 2 // 1), Image.NEAREST).save(OUT / 'walk_sheet.png')
    # ---- path picture: background, the feet path, walk-area line, blocking rectangles
    img = S.image(baked, pals['CTU']).convert('RGB'); dr = ImageDraw.Draw(img)
    for x in range(319): dr.point((x, m.b(M.FLOOR + x)), fill=(255, 255, 0))
    for i in range(m.b(0x3542)):
        a = M.BLOCKS + 4 * i; dr.rectangle([m.b(a) * 2, m.b(a + 1), m.b(a + 2) * 2, m.b(a + 3)], outline=(255, 0, 0))
    pts = [(t[1], t[2]) for t in trace]
    dr.line(pts, fill=(0, 255, 255)); dr.point(pts, fill=(255, 255, 255))
    img.resize((img.width * 3, img.height * 3), Image.NEAREST).save(OUT / 'walk_path.png')
    # a short text trace
    for t in trace[::max(1, len(trace) // 14)]: print('  tick %3d  x %3d y %3d  anim %d frame %2d dir %d walkflags %02x  target %s' % t)
    return bad_ticks


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
