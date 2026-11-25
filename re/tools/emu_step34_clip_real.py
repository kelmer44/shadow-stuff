#!/usr/bin/env python3
"""Step 34 (a), pixels: the REAL effect-clip player 1b34:10d1 with the REAL drawing code on the REAL clip files of every one of the 74 script uses (CD data), against our own
renderer (tools/clip_render.py).  Real inside the run: the player, 1b34:036e/033b (clip reset), 247b clip setters, 168f:0528/055d (section lookups) with the C far-pointer helpers,
1b34:0d75 (animation record walker), 1e68:000d + 207c:06ad (morph), 207c:0483/050b/059f (drawing), 24cb:000e (screen copy), 2546:00f9 (clear), 1b34:0caf + 077c (frame housekeeping).
Stand-ins (logged): the loader 168f:0410 (returns the entry decoded by tools/pakdec.py, placed in far memory), wait 168f:0000, present 2546:0109 (captures the work screen), pause 168f:05d4 (no key),
sample / voice / EMS / SMP loader / palette setter / memory free / background reload.
Per use: every presented frame (64,000 bytes) of the original equals our rendering; frame count; sample trigger frames; call log shape.
Background for 'keep screen' (w = 0x7D00): the scene's own background pair + baked overlay (what the screen shows at that moment is not known exactly: actors are absent; the test is about the clip's drawing).
Usage: re/.venv/bin/python re/tools/emu_step34_clip_real.py [--only N] [--png]       MUT=n selects a deliberately wrong renderer (MUT 21..23 in clip_render hooks below)"""
import os, struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
import render_va2 as R, clip_render as CR, clip_survey
from emu_raster import SCR_SEG
from unicorn import UC_HOOK_CODE

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'); R.EXE_PATH = ROOT.parent / 'SHADOW.EXE'
MUT = int(os.environ.get('MUT', '0'))
FILE_SEG, MORPH_SEG, REC_SEG, DISP_SEG, BG_SEG = 0x7000, 0x7C00, 0x7E00, 0x8000, 0x4000
STUBS = {
    (0x1FB1, 0x007C): ('sample_stop', 0), (0x1F04, 0x01D4): ('voice_stop', 0), (0x168F, 0x1F9F): ('dismiss_text', 0), (0x168F, 0x0410): ('load', 3),
    (0x1F04, 0x000B): ('ems', 4), (0x2436, 0x000C): ('load_into', 5), (0x1D54, 0x0674): ('set_palette', 2), (0x1FB1, 0x0036): ('play_once', 2),
    (0x1DBC, 0x0174): ('quit_confirm', 0), (0x238F, 0x0067): ('dos_free', 2), (0x1B34, 0x1547): ('load_bg_raw', 0), (0x168F, 0x0000): ('wait', 0),
}


def setup(rig, data, u, bg, pal_section=False):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    for a, v in ((0x59F4, 0), (0x59F6, DISP_SEG), (0x5E82, 0), (0x5E84, BG_SEG), (0x60CC, 0), (0x60CE, MORPH_SEG), (0x3D5A, u['nrec']), (0x60DC, 0), (0x60DE, REC_SEG),
                 (0x420C, 0xFFFF), (0x2E10, 127), (0x3D50, 0), (0x3D54, 0), (0x4212, 0), (0x4214, 0), (0x5E7E, 0), (0x5E80, 0x7F00)):
        W16(d, a, v)
    d[0x3D62] = 0; d[0x5A06] = 0
    rig.reset(d)
    rig.uc.mem_write(FILE_SEG * 16, bytes(0xB000)); rig.uc.mem_write(FILE_SEG * 16, data)
    rec = bytes(b for r in u['recs'] for b in r) + bytes(8); rig.uc.mem_write(REC_SEG * 16, rec)
    rig.uc.mem_write(DISP_SEG * 16, bg); rig.uc.mem_write(MORPH_SEG * 16, bytes(0x2000))
    rig.uc.mem_write(0x207C * 16 + 0x12, b'\0')                       # patch state CS:[12] = 0 (as tools/emu_interp.py: the renderer starts with c12 = 0)
    rig.frames = []; rig.sample_at = []


def install(rig):
    rig.unstub_all()
    def ret_load(r, a): return (0, FILE_SEG)
    for (sg, of), (nm, n) in STUBS.items():
        rig.stub(sg, of, nm, n, ret_load if nm == 'load' else None)
    def present(r, a):
        r.frames.append(bytes(r.uc.mem_read(SCR_SEG * 16, 64000))); return 0
    rig.stub(0x2546, 0x0109, 'present', 0, present)
    rig.stub(0x168F, 0x05D4, 'pause_screen', 0, lambda r, a: 0)


def run_use(rig, u, data, bg):
    setup(rig, data, u, bg); install(rig)
    # background for w == 0: the real code clears the work screen; for 0x7D00 it copies DS:59F4 (= DISP_SEG) to the work screen
    t = time.time()
    res = real_call(rig, 0x1B34, 0x10D1, (u['entry'], u['anim'], u['w'], u['reps']), max_ins=600_000_000)
    return res, time.time() - t


def palette_variant(rig, rows):
    """the five-section header (first dword 0x14, section 4 = palette) occurs in NO shipped file; build it from real clips (every offset +4, 768-byte palette appended) and run the original:
    the palette setter must get the section-4 pointer once at the first presented frame, the saved game palette (DS:5E5E) at the end, and the frames must equal the four-section run."""
    good = 0; bad = []
    for u, data, bg in rows:
        hdr = list(struct.unpack_from('<4I', data, 0)); body = data[16:]
        new = struct.pack('<5I', 0x14, hdr[1] + 4, hdr[2] + 4, hdr[3] + 4, len(data) + 4) + body
        pal = bytes((i * 7 + 3) & 0xFF for i in range(768)); new += pal
        setup(rig, new, u, bg); install(rig)
        rig.uc.mem_write(DS * 16 + 0x5E5E, struct.pack('<HH', 0x1234, 0x5678))
        res = real_call(rig, 0x1B34, 0x10D1, (u['entry'], u['anim'], u['w'], u['reps']), max_ins=600_000_000)
        sp = [e for e in rig.log if e[0] == 'set_palette']
        want_phys = FILE_SEG * 16 + len(data) + 4
        first_ok = len(sp) == 2 and (sp[0][2] * 16 + sp[0][1]) == want_phys and bytes(rig.uc.mem_read(sp[0][2] * 16 + sp[0][1], 768)) == pal
        order_ok = [e[0] for e in rig.log].index('set_palette') < [e[0] for e in rig.log].index('present') and [e[0] for e in rig.log][-6:].count('set_palette') >= 0
        last_ok = len(sp) == 2 and sp[1][1:] == (0x1234, 0x5678)
        base = [bytes(f) for f in rig.frames]
        frames, _ = CR.clip_frames(new, u['anim'], bytes(64000) if u['w'] == 0 else bg, u['reps'])
        same = res[0] == 'ok' and len(base) == len(frames) and all(px is None or px == r for (f, c, px, rep), r in zip(frames, base))
        if first_ok and order_ok and last_ok and same: good += 1
        else: bad.append((u['entry'], u['anim'], res, sp[:2], first_ok, order_ok, last_ok, same))
    return good, bad


def main():
    only = int(sys.argv[sys.argv.index('--only') + 1]) if '--only' in sys.argv else None
    rig = new_rig(); uses = [u for u in clip_survey.uses() if not u['file'].startswith('MUSEE')]
    cache = {}; tot = dict(uses=0, ok=0, frames=0, frames_ok=0, frames_skipped=0, frames_bad=0); problems = []; notes = []; sample_events = []
    for n, u in enumerate(uses):
        if only is not None and n != only: continue
        nm, data = R.load_entry(ROOT / f"A0{u['chapter']}.PAK", u['entry'])
        key = (u['chapter'], u['scene'], u['w'])
        if key not in cache: cache[key] = bytes(64000) if u['w'] == 0 else CR.scene_background(ROOT, u['chapter'], u['scene'])[0]
        bg = cache[key]
        res, secs = run_use(rig, u, data, bg)
        tot['uses'] += 1
        tag = f"{u['file']} scene {u['scene']} script {u['script']} @ {u['pos']}: A0{u['chapter']}#{u['entry']} {nm} anim {u['anim']} w={u['w']:#x} reps {u['reps']}"
        if res[0] != 'ok': problems.append((tag, 'real run did not finish', res)); continue
        model_bg = bytes(64000) if u['w'] == 0 else bg
        if MUT == 21: model_bg = bytes(64000)
        frames, uns = CR.clip_frames(data, u['anim'], model_bg, u['reps'] if MUT != 22 else max(1, u['reps'] - 1))
        names = [x[0] for x in rig.log]
        if len(rig.frames) != len(frames): problems.append((tag, f'frame count real {len(rig.frames)} model {len(frames)}')); continue
        bad = skipped = 0
        for i, ((f, c, px, rep), real_px) in enumerate(zip(frames, rig.frames)):
            if px is None: skipped += 1; continue
            if MUT == 23 and i == 0: px = bytes(64000)
            if px != real_px: bad += 1
        tot['frames'] += len(frames); tot['frames_skipped'] += skipped; tot['frames_bad'] += bad; tot['frames_ok'] += len(frames) - skipped - bad
        # sample sync: where did the original call play_once relative to the presented frames?
        present_idx = 0; plays = []
        for e in rig.log:
            if e[0] == 'present': present_idx += 1
            if e[0] == 'play_once': plays.append(present_idx)
        loads = [e for e in rig.log if e[0] == 'load_into']
        expect = []
        if u['nrec']:
            trig = u['recs'][0][1]; done = set()
            for i, (f, c, px, rep) in enumerate(frames):
                if f == trig and rep not in done: expect.append(i + 1); done.add(rep)      # the first iteration with f == trigger frame, once per repetition (record count 1), after its present
        sample_events.append((tag, u['recs'], plays, expect, [e[3] for e in loads]))
        if plays != expect: problems.append((tag, f'sample trigger: real after presents {plays}, expected {expect}'))
        if bad: problems.append((tag, f'{bad} of {len(frames)} frames differ'))
        if res[0] == 'ok' and not bad and plays == expect: tot['ok'] += 1
        if uns: notes.append((tag, sorted(uns)))
        if '--png' in sys.argv and n == 0: pass
        print(f"[{n:2d}] {tag}: {len(frames)} frames, {skipped} not renderable by the model, {bad} different; plays {plays}  ({secs:.1f}s)", flush=True)
    if '--only' not in sys.argv:
        rows = []; seenk = set()
        for u in uses:
            k = (u['chapter'], u['entry'], u['anim'])
            if k in seenk or len(rows) >= 6: continue
            seenk.add(k); rows.append((u, R.load_entry(ROOT / f"A0{u['chapter']}.PAK", u['entry'])[1], cache[(u['chapter'], u['scene'], u['w'])]))
        g, b = palette_variant(rig, rows); print(f"five-section variant (synthetic palette section) of {len(rows)} real clips: {g} behave as read, {len(b)} not")
        for x in b: problems.append(('palette variant', x))
    print(f"\nuses run {tot['uses']}, fully identical {tot['ok']}; frames {tot['frames']}: identical {tot['frames_ok']}, different {tot['frames_bad']}, model cannot render {tot['frames_skipped']}; MUT={MUT}")
    for p in problems[:12]: print('  PROBLEM', p)
    for p in notes: print('  NOTE', p)
    sys.exit(1 if problems else 0)


if __name__ == '__main__': main()
