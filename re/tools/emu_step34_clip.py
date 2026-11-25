#!/usr/bin/env python3
"""Step 34 (a), control flow: the REAL effect-clip player 1b34:10d1 in Unicorn (rig = tools/input_rig.py) against tools/step34_clip_model.py.
Real inside the run: the player itself, 1b34:036e (clip reset -> 033b), 1b34:077c (text-state reset).  Stand-ins (arguments compared, results scripted and shared with the model): the loader 168f:0410, the section
helpers 168f:0528 / 055d, the animation drawing 1b34:0d75, the frame housekeeping 1b34:0caf, drawing and copy routines, palette, sound, voice, pause, quit question, memory free.
(The pixel level - real 0d75 / 207c / copy / section helpers on the real clip files - is tools/emu_step34_clip_real.py.)
Compared after every run: the whole data segment (0xF000 bytes), the far memory, the ordered log of outside calls, and whether the run ended.
Usage: re/.venv/bin/python re/tools/emu_step34_clip.py [rounds] [seed]        MUT=n  deliberately wrong model (see mutation_step34.py)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
import step34_clip_model as CM
from emu_script import Mem

SEG = 0x7000
STUBS = {
    (0x1FB1, 0x007C): ('sample_stop', 0, None), (0x1F04, 0x01D4): ('voice_stop', 0, None), (0x168F, 0x1F9F): ('dismiss_text', 0, None),
    (0x247B, 0x01B0): ('clip_x', 2, None), (0x247B, 0x01C3): ('clip_y', 2, None), (0x168F, 0x0410): ('load', 3, 'load'),
    (0x168F, 0x0528): ('section_ptr', 3, 'section4'), (0x168F, 0x055D): ('section_entry', 4, 'table'), (0x2546, 0x00F9): ('clear_work', 0, None),
    (0x207C, 0x0483): ('draw_element', 5, None), (0x24CB, 0x000E): ('copy_screen', 4, None), (0x1F04, 0x000B): ('ems', 4, None),
    (0x2436, 0x000C): ('load_into', 5, None), (0x1B34, 0x0D75): ('draw_anim', 9, 'anim'), (0x1B34, 0x0CAF): ('housekeeping', 0, None),
    (0x1D54, 0x0674): ('set_palette', 2, None), (0x2546, 0x0109): ('present', 0, None), (0x1FB1, 0x0036): ('play_once', 2, None),
    (0x168F, 0x05D4): ('pause_screen', 0, 'key'), (0x1DBC, 0x0174): ('quit_confirm', 0, None), (0x238F, 0x0067): ('dos_free', 2, None),
    (0x1B34, 0x1547): ('load_bg_raw', 0, None), (0x168F, 0x0000): ('wait', 0, None),
}
COV = {}


def cov(k): COV[k] = COV.get(k, 0) + 1


def install(rig, env):
    rig.unstub_all(); rig.exit_hit = False
    for (sg, of), (nm, n, kind) in STUBS.items():
        if kind in ('load', 'section4', 'table'): ret = (lambda r, a, k=kind: env.pop(k))
        elif kind == 'anim': ret = (lambda r, a: env.pop('anim'))
        elif kind == 'key':
            def ret(r, a):
                r.uc.mem_write(DS * 16 + 0x5A06, bytes([env.pop('key') & 0xFF])); return 0
        else: ret = None
        rig.stub(sg, of, nm, n, ret)


def make_case(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    far = {SEG: bytearray(0x1000)}; f = far[SEG]
    count = rnd.choice([0, 1, 1, 2, 3, 4]); hdr_kind = rnd.choice(['pal', 'nopal', 'nopal', 'palhi'])
    struct.pack_into('<I', f, 0x100, 0x10 if hdr_kind == 'nopal' else 0x14 if hdr_kind == 'pal' else 0x10014)
    f[0x200] = 0; f[0x201] = count
    ncnt = rnd.choice([0, 0, 1, 1, 2, 3])
    recs = []
    for i in range(ncnt):
        recs.append((rnd.choice([3, 81, 200, 255, 0, 127]), rnd.choice([0, 1, 2, count - 1 if count else 0, 5, 200, 255]), rnd.randrange(256)))
    for i, r in enumerate(recs): f[0x400 + 3 * i:0x400 + 3 * i + 3] = bytes(r)
    f[0x400 + 3 * ncnt:0x400 + 3 * ncnt + 8] = bytes([0x55] * 8)          # bytes read past the last record (the original reads them too)
    W16(d, 0x3D5A, ncnt); W16(d, 0x60DC, 0x400); W16(d, 0x60DE, SEG)
    first = recs[0][0] if recs else 0
    W16(d, 0x420C, rnd.choice([first, first, (first | 0xFF00) if first >= 128 else first, rnd.randrange(65536)]))
    W16(d, 0x2E10, rnd.choice([0, 8, 127])); W16(d, 0x3D50, rnd.choice([0, 1])); d[0x3D62] = rnd.randrange(256); W16(d, 0x3D54, rnd.randrange(65536))
    for a in (0x422E, 0x4230, 0x4212, 0x4214, 0x59F0, 0x59F2, 0x59F4, 0x59F6, 0x5E82, 0x5E84, 0x5E7E, 0x5E80, 0x5E5E, 0x5E60): W16(d, a, rnd.randrange(65536))
    d[0x5A06] = rnd.randrange(256)
    w = rnd.choice([0, 0x7D00, 0x7D00, 0x7D01, 0xFFF0, 0x0005, 0x1234, 0x7FFF, 0x8000, 0xFFFF]); reps = rnd.choice([0, 1, 1, 2, 3, 0xFFFE, 0x8000])
    entry, anim = rnd.randrange(0, 100), rnd.randrange(0, 20)
    q = {'load': [(0x100, SEG)], 'table': [(0x200, SEG)], 'section4': [(0x300, SEG)],
         'anim': [rnd.choice([0, 0, 0, 0, 1, 2, 0x155]) for _ in range(40)], 'key': [rnd.choice([0, 0, 0, 0, 0, 0, 0x1C, 1, 0x19, 0x39]) for _ in range(40)]}
    return d, far, entry, anim, w, reps, q, dict(count=count, hdr=hdr_kind, ncnt=ncnt)


def case(rig, rnd):
    d, far, entry, anim, w, reps, q, info = make_case(rnd, rig)
    rig.reset(d); rig.uc.mem_write(SEG * 16, bytes(far[SEG])); install(rig, Env({k: list(v) for k, v in q.items()}, {'anim': lambda i: 0, 'key': lambda i: 0}))
    r_env = Env({k: list(v) for k, v in q.items()}, {'anim': lambda i: 0, 'key': lambda i: 0})
    # the real stand-ins pop from the Env that install() captured: rebuild so that real and model each have their own copy
    env_real = Env({k: list(v) for k, v in q.items()}, {'anim': lambda i: 0, 'key': lambda i: 0}); install(rig, env_real)
    res = real_call(rig, 0x1B34, 0x10D1, (entry, anim, w, reps), max_ins=3_000_000)
    got_ds, got_log, got_far = rig.ds(), list(rig.log), bytes(rig.uc.mem_read(SEG * 16, 0x1000))
    m = Mem(d); mod = CM.Clip(m, r_env, far); err = None
    try: mod.run(entry, anim, w, reps)
    except Exception as e: err = repr(e)
    bad = []
    if res[0] != 'ok': bad.append(('real run did not finish', res))
    if err: bad.append(('model raised', err))
    if got_log != mod.log: bad.append(('log', next(((i, a, b) for i, (a, b) in enumerate(zip(got_log, mod.log)) if a != b), (len(got_log), len(mod.log)))))
    dd = diff_ds(got_ds, m.b)
    if dd: bad.append(('data segment', dd))
    if got_far != bytes(far[SEG]): bad.append(('far memory differs',))
    # coverage
    names = [x[0] for x in got_log]
    cov('runs'); cov(f"w={'0' if w == 0 else 'keep' if w == 0x7D00 else 'neg' if w & 0x8000 else 'scene' if w < 0x7D00 else 'above'}")
    cov('palette set at first frame') if names.count('set_palette') >= 1 and info['hdr'] == 'pal' else None
    for k in ('play_once', 'load_into', 'quit_confirm', 'draw_anim', 'dismiss_text'):
        if k in names: cov('calls ' + k)
    if 'draw_anim' in names and any(a[0] == 'draw_anim' and a[6 - 0] == 0 and a[5] != 0 for a in got_log): cov('frame repeated (state != 0 passed back)')
    return bad


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1993
    rnd = random.Random(seed); rig = new_rig(); good = 0; fails = []
    for n in range(rounds):
        b = case(rig, rnd)
        if b: fails.append((n, b))
        else: good += 1
    print(f'seed {seed}: {good}/{rounds} identical (whole data segment, far memory, ordered call log); MUT={CM.MUT}')
    print('  coverage:', dict(sorted(COV.items())))
    for n, b in fails[:4]: print('  FAIL run', n, b)
    sys.exit(1 if fails else 0)


if __name__ == '__main__': main()
