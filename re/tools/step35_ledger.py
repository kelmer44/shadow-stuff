#!/usr/bin/env python3
"""Step 35: records the results in the ledger THROUGH tools/mark.py only (it regenerates CHECKLIST.md each time).  Never edits ledger.json itself.
  re/.venv/bin/python re/tools/step35_ledger.py verified   functions read and run in Unicorn in Step 35 -> status emu-compared, name, note
  re/.venv/bin/python re/tools/step35_ledger.py notes      every other function of the 272: tier (runtime only) and a note with the reachability verdict (status unchanged)
Safe to run twice: a function whose notes already contain 'Step 35' is skipped."""
import collections, json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
MARK = str(R / 'tools' / 'mark.py')
led = lambda: {r['addr']: r for r in json.loads((R / 'ledger.json').read_text())}


def mark(addr, status, note, name=None, tier=None):
    cmd = [sys.executable, MARK, addr, status, '--note', note]
    if name: cmd += ['--name', name]
    if tier: cmd += ['--tier', tier]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)


T = 'Step 35 emu-compared (Unicorn vs python model, 3 seeds x %s, whole data segment + outside-call log%s): %s'
VERIFIED = {
    '2546:0109': ('confirmed_present_frame', T % ('4000', ' + both screen segments', 'contracts/step35_present_and_dotted_line.md')),
    '2004:04e8': ('confirmed_draw_dotted_line_clipped', T % ('4000', ' + screen segment, divide faults predicted', 'contracts/step35_present_and_dotted_line.md') + '; the pointing line is dotted (2 on, 2 off)'),
    '238d:0004': ('confirmed_rng_shift_register', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:0243': ('inferred_spark_respawn', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:02f1': ('inferred_sparks_tick', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:03ee': ('inferred_lightning_bolt', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:04a4': ('inferred_lightning_tick', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:050d': ('inferred_noise_rect', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:05e6': ('inferred_noise_rect_from_vars', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:0614': ('inferred_energy_counter_tick', T % ('1500', '', 'contracts/step35_effects.md') + '; who reads DS:2E6E is unknown'),
    '1d54:0645': ('confirmed_sub_clamped_at_0x1a', T % ('1500', '', 'contracts/step35_effects.md')),
    '1d54:02a1': ('inferred_sparks_start', T % ('1500', '', 'contracts/step35_effects.md') + '; this is script native call 1 (18dd:0447)'),
    '112a:03a1': ('inferred_draw_anim_frame_element', T % ('1500', '', 'contracts/step35_effects.md') + '; animation-table frame lookup + draw (callees 168f:055d, 207c:0483 stand-ins)'),
    '2546:00e0': ('confirmed_wait_vretrace', 'Step 35 emu-compared inside the present-frame test (port 3DAh read sequence and count compared, 3 seeds x 4000): contracts/step35_present_and_dotted_line.md'),
    '1d54:006e': ('confirmed_music_play', T % ('1500', ' + INT F0h registers', 'contracts/step35_music_wrappers.md')),
    '1d54:0103': ('confirmed_music_jingle', T % ('1500', '', 'contracts/step35_music_wrappers.md')),
    '234f:0061': ('confirmed_music_sfx_start', T % ('1500', ' + INT F0h registers + code-segment bytes', 'contracts/step35_music_wrappers.md') + '; SELF-MODIFYING: its 3rd argument is stored into the immediate of its own later mov dx'),
    '14ce:0005': ('confirmed_puzzle_draw_tile', T % ('1500', '', 'contracts/step35_effects.md') + '; supersedes the earlier Step 35 reach note "not yet verified"; callee 207c:0483 stand-in'),
    '14ce:0055': ('confirmed_puzzle_draw_finger', T % ('1500', '', 'contracts/step35_effects.md') + '; supersedes the earlier Step 35 reach note'),
    '14ce:04b5': ('confirmed_puzzle_draw_field', T % ('1500', '', 'contracts/step35_effects.md') + '; supersedes the earlier Step 35 reach note; the board / input loop 14ce:0524 is still unread-by-test'),
    '112a:005a': ('inferred_place_date_caption', T % ('1500', '', 'contracts/step35_effects.md') + '; string table 2 entry 0x24 = "ILLSMOUTH 1910"'),
    '168f:23cf': ('confirmed_game_tick', T % ('3000', '', 'contracts/step35_tick_main.md') + '; all callees stand-ins'),
    '168f:179a': ('confirmed_scene_change', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:1849': ('confirmed_chapter_change', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:1438': ('confirmed_step_all_anims', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:0c0b': ('confirmed_patch_chapter_digits', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:0cb3': ('confirmed_set_chapter_files', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:09a9': ('inferred_clear_story_variable_tables', T % ('3000', '', 'contracts/step35_tick_main.md')),
    '168f:1f9f': ('confirmed_dismiss_text', T % ('3000', '', 'contracts/step35_tick_main.md') + '; busy-waits for key / button release'),
    '1062:09d4': ('confirmed_main_loop', T % ('2000', '', 'contracts/step35_tick_main.md') + '; whole routine, all 25 callees stand-ins (start-up checks / resources / puzzle not run here)'),
}
ORDER = ['per-frame (game tick)', 'script command (through the command tables)', 'main loop only', 'puzzle minigame', 'debug / code-word display', 'intro / title screens', 'start-up / shut-down / drivers', 'other']


def main():
    what = sys.argv[1]
    L = led()
    if what == 'verified':
        skip = {x[5:] for x in sys.argv[2:] if x.startswith('skip=')}
        for a, (name, note) in VERIFIED.items():
            if 'Step 35 emu-compared' in L[a]['notes'] or 'Step 35 emu-compared' in L[a]['notes'] or a in skip: continue
            mark(a, 'emu-compared', note, name=name)
        return
    d = json.loads((R / 'reach_result.json').read_text())['funcs']
    unread = [v for v in d.values() if v['cls'] == 'reachable, not yet verified']
    vc = lambda v: sum(1 for s in v['callers_status'].values() if s in ('emu-compared', 'original-compared'))
    rank = {}
    k = 0
    for fl in ORDER:
        for v in sorted([v for v in unread if v['flow'] == fl], key=lambda v: (-vc(v), -v['size'])):
            k += 1; rank[v['addr']] = k
    groups = collections.defaultdict(list)
    for a, v in d.items():
        if a in VERIFIED or 'Step 35' in L[a]['notes']: continue
        how = ''
        if v['reachable'] and v['path'] and len(v['path']) > 1: how = f'reached from {v["path"][-2][0]} ({v["path"][-1][1]})'
        c = v['cls']
        if c.startswith('runtime'):
            note = f'Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), {"reachable: " + how if v["reachable"] else "never called"}'
            tier = 'runtime'
        elif c.startswith('dead'):
            note = 'Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine'
            tier = None
        elif c.startswith('ran for real'):
            note = f'Step 35 reach: reachable ({how}); ran for real inside verified harness(es): {", ".join(v["exercised"][:4])} (covered by their whole-memory comparisons; no own contract)'
            tier = None
        elif c.startswith('read and run'):
            continue
        else:
            note = f'Step 35 reach: REACHABLE, not yet verified; flow: {v["flow"]}; unread priority {rank[a]} of {len(unread)}; {how}'
            tier = None
        groups[(L[a]['status'], tier, note)].append(a)
    for (status, tier, note), addrs in groups.items():
        cmd = [sys.executable, MARK] + addrs + [status, '--note', note] + (['--tier', tier] if tier else [])
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    print('notes written for', sum(len(v) for v in groups.values()), 'functions in', len(groups), 'mark.py calls')


main()
