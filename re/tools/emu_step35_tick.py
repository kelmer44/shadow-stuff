#!/usr/bin/env python3
"""Step 35 part 3: the REAL game tick 168f:23cf, scene change 168f:179a, chapter change 168f:1849 and 168f:1438 (step all animations) in Unicorn (rig = tools/input_rig.py)
against tools/step35_tick_model.py.  Every routine they call is a stand-in that logs its name and arguments (all verified in earlier steps); results of the stand-ins are not used by these routines.
Compared: whole data segment (0xF000 bytes) and the ordered log of outside calls.   Usage: re/.venv/bin/python re/tools/emu_step35_tick.py [rounds] [seed]     MUT=1..7 wrong models"""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import step35_tick_model as T
from step35_fx_model import DS as DSV, Ctx
MUT = T.MUT
N = {
 'tick': {(0x168F, 0x1849): ('chapter_change', 0), (0x168F, 0x179A): ('scene_change', 0), (0x2004, 0x0126): ('copy_background', 0), (0x1C9C, 0x029B): ('look_hotspot', 0), (0x1C9C, 0x01F5): ('take_hotspot', 0),
          (0x168F, 0x2100): ('player_controller', 0), (0x18DD, 0x254D): ('run_scripts', 0), (0x1B34, 0x15F4): ('exit_boxes', 0), (0x168F, 0x1438): ('step_anims', 0), (0x168F, 0x1E9E): ('move_actors', 0),
          (0x168F, 0x0939): ('depth_seed', 0), (0x168F, 0x1F2E): ('depth_insert', 0), (0x1C9C, 0x0130): ('hover', 1), (0x1B34, 0x13E5): ('draw_layers', 0), (0x1B34, 0x0CAF): ('housekeeping', 0),
          (0x1B34, 0x0B52): ('speech_tick', 0), (0x1B34, 0x0966): ('menu_update', 0), (0x1F04, 0x0516): ('voice_tick', 0), (0x112A, 0x005A): ('hint', 0), (0x1B34, 0x0003): ('frame_flip', 0), (0x1D54, 0x0614): ('energy', 0)},
 'scene': {(0x1062, 0x01A1): ('cursor', 2), (0x168F, 0x0C7B): ('free_slots_if_set', 0), (0x168F, 0x11F2): ('actor_stop', 2), (0x18DD, 0x01F5): ('load_scene_script', 0), (0x168F, 0x1559): ('find_entry_exit', 2)},
 'chapter': {(0x168F, 0x0106): ('slots_free_unused', 0), (0x168F, 0x0C66): ('free_slots_vector', 0), (0x168F, 0x0CB3): ('set_chapter_files', 2), (0x168F, 0x179A): ('scene_change', 0)},
 'digits': {}, 'tables': {(0x2695, 0x000A): ('memset', 4)}, 'dismiss': {(0x1F04, 0x01D4): ('voice_stop', 0)},
 'anims': {(0x168F, 0x120D): ('actor_step_anim', 2), (0x168F, 0x12F1): ('portrait_step', 2)},
}
CASES = {'game tick 168f:23cf': ('tick', (0x168F, 0x23CF), T.game_tick), 'scene change 168f:179a': ('scene', (0x168F, 0x179A), T.scene_change),
         'chapter change 168f:1849': ('chapter', (0x168F, 0x1849), T.chapter_change), 'step all anims 168f:1438': ('anims', (0x168F, 0x1438), T.step_all_anims),
         'chapter digits 168f:0c0b': ('digits', (0x168F, 0x0C0B), None), 'set chapter files 168f:0cb3': ('digits', (0x168F, 0x0CB3), None),
         'clear story tables 168f:09a9': ('tables', (0x168F, 0x09A9), T.clear_story_tables), 'dismiss text 168f:1f9f': ('dismiss', (0x168F, 0x1F9F), T.dismiss_text)}


def rds(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000); w = lambda a, v: W16(d, a, v)
    w(0x2E1A, rnd.choice([0, 0xFFFF, rnd.randrange(65536)])); w(0x2E1C, rnd.choice([0, 0xFFFF, rnd.randrange(65536)])); w(0x3D48, rnd.choice([0, 0xFFFF, rnd.randrange(65536)]))
    ch = rnd.choice([0, 1, 5, 0xFFFF]); sc = rnd.randrange(0, 60)
    w(0x2DF2, ch); w(0x2DF4, ch if rnd.random() < 0.5 else rnd.choice([0, 1, 5, 0xFFFF, 7])); w(0x2DF8, sc); w(0x2DFA, sc if rnd.random() < 0.5 else rnd.randrange(0, 60))
    w(0x2DF0, rnd.randrange(65536)); w(0x2DF6, rnd.randrange(65536))
    for a in (0x60E2, 0x60DA, 0x60E4, 0x60E0, 0x3D4A, 0x3D50, 0x3D54, 0x2E76): w(a, rnd.choice([0, 0, 1, rnd.randrange(65536)]))
    for a in (0x568, 0x3D62): d[a] = rnd.choice([0, 1, 2, 3, rnd.randrange(256)]) if a == 0x568 else rnd.choice([0, 1, rnd.randrange(256)])
    w(0x4278, rnd.randrange(0, 40)); w(0x4276, rnd.randrange(0, 40))
    for i in range(60): w(0x3B2A + 2 * i, rnd.choice([0, 1, 99, 100, 101, 0xFFFF, 0x8000, rnd.randrange(65536)]))
    w(0x2E5C, rnd.choice([0, 2, 4, 2, 4, rnd.randrange(65536)])); w(0x2E54, rnd.choice([0, 1, 0x13E, 0x13F, 0x140, 0xFFFF, 0x8000, rnd.randrange(65536)]))
    w(0x2E56, rnd.randrange(65536)); w(0x2E7A, rnd.randrange(65536))
    for a in (0x2E86, 0x2E6B, 0x2E6D, 0x2E84, 0x2E85, 0x2E80, 0x2E82, 0x3D2E): w(a, rnd.randrange(65536))
    for i in range(11): w(0x2E54 + 0x34 * i + 0x1A, rnd.choice([0, 0, 1, rnd.randrange(65536)]))
    for k, cell in enumerate((0x422E, 0x4232, 0x4236)): w(cell, 0x6000 + 0x20 * k + rnd.randrange(0, 8)); w(cell + 2, 0x27C4)       # far pointers to three scratch name buffers inside the data segment
    d[0x5DA8] = rnd.choice([0, 1, 2]); d[0x5A06] = rnd.choice([0, 0, 0x1C, 1]); w(0x5A0C, rnd.choice([0, 1, 3]))
    return d


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 500; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 35; bad = 0
    for name, (grp, entry, model) in CASES.items():
        rnd = random.Random(seed); rig = Rig(); rig.unstub_all(); fails = []; cov = {}
        for (sg, of), (nm, n) in N[grp].items(): rig.stub(sg, of, nm, n)
        for n in range(rounds):
            d = rds(rnd, rig); m = bytearray(d); c = Ctx(DSV(m), None)
            args = ()
            if grp == 'digits':
                ch = rnd.choice([0, 1, 5, 9, 10, 99, 100, 255, 0x7FFF, 0x8000, 0xFFFF, rnd.randrange(65536)]); sc = rnd.randrange(65536)
                args = (ch,) if entry[1] == 0x0C0B else (ch, sc)
                model = (lambda c, ch=ch: T.patch_chapter_digits(c, ch)) if entry[1] == 0x0C0B else (lambda c, ch=ch, sc=sc: T.set_chapter_files(c, ch, sc))
            hooks = []
            if grp == 'dismiss':
                from unicorn import UC_HOOK_CODE
                nloop = rnd.randrange(1, 6); st = {'n': 0}
                def poll(uc, addr, size, ud, st=st, nloop=nloop):
                    st['n'] += 1
                    if st['n'] >= nloop: uc.mem_write(DS * 16 + (0x5A06 if addr == 0x168F * 16 + 0x1FB7 else 0x5A0C), b'\0\0' if addr != 0x168F * 16 + 0x1FB7 else b'\0')
                hooks = [rig.uc.hook_add(UC_HOOK_CODE, poll, begin=0x168F * 16 + 0x1FB7, end=0x168F * 16 + 0x1FB7), rig.uc.hook_add(UC_HOOK_CODE, poll, begin=0x168F * 16 + 0x1FC0, end=0x168F * 16 + 0x1FC0)]
            rig.reset(d); rig.call(entry[0], entry[1], args, max_ins=200000)
            for h in hooks: rig.uc.hook_del(h)
            model(c)
            e = None
            if rig.log != c.log:
                i = next((i for i in range(min(len(rig.log), len(c.log))) if rig.log[i] != c.log[i]), min(len(rig.log), len(c.log)))
                e = f'log differs at {i}: real {rig.log[i] if i < len(rig.log) else None} model {c.log[i] if i < len(c.log) else None}'
            else:
                a = rig.ds()
                if a != bytearray(m[:0xF000]):
                    i = next(i for i in range(0xF000) if a[i] != m[i]); e = f'data segment differs at {i:#06x}: real {a[i]:#04x} model {m[i]:#04x}'
            if e: fails.append((n, e))
            for x in {tuple(y[:1]) for y in c.log}: cov[x[0]] = cov.get(x[0], 0) + 1
            cov['calls ' + str(min(len(c.log), 25))] = cov.get('calls ' + str(min(len(c.log), 25)), 0) + 1 if False else cov.get('calls ' + str(min(len(c.log), 25)), 0)
        print(f'{name}: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
        for n, e in fails[:2]: print(f'   run {n}: {e}')
        print('   runs in which each outside call happened:', {k: v for k, v in sorted(cov.items()) if not k.startswith('calls')})
        bad += len(fails)
    sys.exit(1 if bad else 0)


main()
