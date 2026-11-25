#!/usr/bin/env python3
"""Step 34 (a): our own decoder / renderer for the effect clips (script op 0x1E), built from the verified pieces only (render_va2 = verified drawing, morph = verified morph builder,
va2anim = animation tables) and from the player's loop read in 1b34:10d1 / 1b34:0d75 (contracts/clip_player.md).
A clip is an entry of the chapter's A0n.PAK (a vector file with the usual four sections; an optional fifth section would be a palette).  Per presented frame the player copies the background
buffer, draws ONE record of the chosen animation (position = base 0,0 plus the dx/dy of records 0..f) and presents; a morph record repeats until its counter wraps.
Usage: re/.venv/bin/python re/tools/clip_render.py <SHADOWCD/SHADOW dir> <out dir>      (contact sheets of every clip used by the scripts -> re/renders/clips/)"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, va2anim, clip_survey, render_scene as S
from emu_raster import Screen

W, H = 320, 200


def s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


def records(data, anim):
    """animation `anim` of section 2: list of (frame, mode, param, dx, dy); the player reads count = byte 1 of the animation"""
    A, _ = va2anim.parse_animations(data)
    return A[anim][1]


def draw_record(scr, spr, recs, f, counter, c12):
    """1b34:0d75 (verified in Step 23): returns (new counter, new c12).  x, y = sum of dx, dy over records 0..f (16-bit wrap)."""
    x = y = 0
    for r in recs[:f + 1]: x = s16(x + r[3]); y = s16(y + r[4])
    frame, mode, param = recs[f][0], recs[f][1], recs[f][2]
    ne = len(spr.elements)
    if (frame & 0xFFF) >= ne or (mode == 1 and f + 1 < len(recs) and (recs[f + 1][0] & 0xFFF) >= ne):
        return (0, c12, False) if mode != 1 else (0, c12, False)        # the record names an element one past the table: the original reads the table's padding as an offset (see contract)
    if mode == 1:
        nxt = recs[f][0] if f == len(recs) - 1 else recs[f + 1][0]
        n = param if param else 1
        factor = ((counter << 8) & 0xFFFF) // n
        ok = R.draw_interpolated(scr, spr, frame, nxt, factor, x, y, c12)
        counter += 1
        if counter >= (param & 0x3FFF): counter = 0
        return counter, c12, ok
    if mode == 0:
        R.draw_element(scr, spr, frame, x, y)
        flags = spr.elements[frame & 0xFFF][0]
        if spr.elements[frame & 0xFFF][1]: c12 = ((frame >> 8) & 0xA0) | flags
    elif mode == 2: R.draw_element(scr, spr, frame, x, y, mode='scaled', param=param, c12=c12)
    elif mode == 3: R.draw_element(scr, spr, frame, x, y, mode='rotated', param=param & 0xFF, c12=c12)
    return 0, c12, True


def clip_frames(data, anim, bg, reps, c12=0):
    """what the player presents: a list of (f, counter passed in, screen bytes, repetition), in order, for `reps` repetitions.  bg = the 64,000-byte background buffer (black when w == 0)."""
    spr = R.Sprite(data); recs = records(data, anim); frames = []; unsupported = set()
    for rep in range(reps):
        f = 0; counter = 0
        while f < len(recs):
            s = Screen(); s.px[:] = bg
            try: new, c12, ok = draw_record(s, spr, recs, f, counter, c12)
            except KeyError:                       # polygon rows covered by one edge table only: the original reads stale data, the model cannot say what it draws
                unsupported.add((f, 'polygon with rows covered by one edge table (stale data in the original)')); frames.append((f, counter, None, rep)); counter = 0; f += 1; continue
            if not ok: unsupported.add((f, 'element index past the table or unsupported morph'))
            frames.append((f, counter, bytes(s.px), rep))
            if new != 0: f -= 1
            counter = new; f += 1
    return frames, unsupported


def scene_background(root, chapter, scene):
    """the picture on screen when the clip starts, for w = 0x7D00 ('keep the screen'): the scene's background pair (set by op 0x3A in the scene's scripts), RAW + baked overlay.
    Returns (pixels, pair index or None)."""
    import glob, os
    from script_parse import records as recs_of, scripts_of, disasm
    f = f'/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R0{chapter}.CC4'
    d, offs = recs_of(f); rec = d[offs[scene]:offs[scene + 1]]; so = scripts_of(rec); pair = None
    for s in range(len(so) - 1):
        for p, op, args, q in disasm(rec, so[s], so[s + 1]):
            if op == 0x3A and pair is None: pair = args[0]
    if pair is None: return bytes(W * H), None
    import render_layers as L
    nm, nm2, before, after, spr, drawn = L.build(root, f'D0{chapter}.PAK', pair)
    return after, pair


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    R.EXE_PATH = root.parent / 'SHADOW.EXE'; pal = S.palettes(root)['CTU']; seen = set()
    from PIL import Image
    for u in clip_survey.uses():
        if u['file'].startswith('MUSEE'): continue
        key = (u['chapter'], u['entry'], u['anim'])
        if key in seen: continue
        seen.add(key)
        nm, data = R.load_entry(root / f"A0{u['chapter']}.PAK", u['entry'])
        bg, pair = (bytes(W * H), None) if u['w'] == 0 else scene_background(root, u['chapter'], u['scene'])
        frames, uns = clip_frames(data, u['anim'], bg, 1)
        pick = sorted({0, len(frames) // 3, 2 * len(frames) // 3, len(frames) - 1}) if frames else []
        if not pick: continue
        sheet = Image.new('RGB', (len(pick) * 322, 202), (40, 40, 40))
        for k, i in enumerate(pick):
            if frames[i][2]: sheet.paste(S.image(frames[i][2], pal), (k * 322, 0))
        sheet.save(out / f"clip_A0{u['chapter']}_{u['entry']}_{nm[:-4]}_anim{u['anim']}.png")
        print(f"A0{u['chapter']} entry {u['entry']} {nm} anim {u['anim']}: {len(frames)} frames, background {'black' if u['w'] == 0 else 'scene pair ' + str(pair)}", 'UNSUPPORTED ' + str(uns) if uns else '')


if __name__ == '__main__': main()
