#!/usr/bin/env python3
"""Step 35 part 3: Python models, written from the assembly (tools/disasm.py), of the game tick and its scene / chapter sequencing:
  168f:23cf game_tick          168f:179a scene_change      168f:1849 chapter_change      168f:1438 step_all_anims
Every callee is an outside call logged by name and arguments (they were verified in earlier steps).  MUT=n: deliberate faults (the test must fail)."""
import os
from step35_fx_model import DS, Ctx, s16, u16, MUT as _M

MUT = int(os.environ.get('MUT', '0'))


def step_all_anims(c):
    ds = c.ds; rec = 0x2E54; i = 0
    while s16(i) < (10 if MUT != 1 else 9):
        if ds.w(rec + 0x1A) != 0: c.call('actor_step_anim', rec, 0x27C4)
        rec += 0x34; i += 1
    c.call('portrait_step', rec, 0x27C4)


def chapter_change(c):
    ds = c.ds
    if s16(ds.w(0x2DF4)) != -1 or MUT == 2:
        c.call('slots_free_unused'); c.call('free_slots_vector')
        c.call('set_chapter_files', ds.w(0x2DF4), ds.w(0x2DFA))
        c.call('scene_change')


def scene_change(c):
    ds = c.ds
    c.call('cursor', 0, 0x40)
    skip = ds.w(0x2E76) != 0 and ((ds.w(0x2E5C) == 2 and s16(ds.w(0x2E54)) < 0x13F) or (ds.w(0x2E5C) == 4 and s16(ds.w(0x2E54)) > 0))
    if MUT == 3: skip = ds.w(0x2E76) != 0 and ((ds.w(0x2E5C) == 2 and s16(ds.w(0x2E54)) <= 0x13F) or (ds.w(0x2E5C) == 4 and s16(ds.w(0x2E54)) > 0))
    if skip:
        ds.sw(0x2E56, ds.w(0x2E7A)); return
    c.call('free_slots_if_set')
    ds.sw(0x2DF6, ds.w(0x2DF8)); ds.sw(0x2DF8, ds.w(0x2DFA)); ds.sw(0x2DF0, ds.w(0x2DF2)); ds.sw(0x2DF2, ds.w(0x2DF4))
    c.call('actor_stop', 0x2E54, 0x27C4)
    b = ds.b
    b[0x2E86] = 1; b[0x2E6B] = 0; b[0x2E6D] = 0 if MUT != 4 else 1; ds.sw(0x2E80, 0); b[0x2E84] = 0
    ds.sw(0x2E82, 0x13F); b[0x2E85] = 0xC7 if MUT != 5 else 0xC8; ds.sw(0x3D2E, 0)
    c.call('load_scene_script')
    c.call('find_entry_exit', ds.w(0x2DF6), ds.w(0x2DF0))
    c.call('cursor', 0, 0)


def game_tick(c):
    ds = c.ds; b = ds.b
    lo = ds.w(0x2E1A) + 1; ds.sw(0x2E1A, lo); ds.sw(0x2E1C, ds.w(0x2E1C) + (lo >> 16))
    ds.sw(0x3D48, ds.w(0x3D48) + 1)
    if ds.w(0x2DF4) != ds.w(0x2DF2): c.call('chapter_change')
    if ds.w(0x2DFA) != ds.w(0x2DF8): c.call('scene_change')
    c.call('copy_background')
    if ds.w(0x60E2) != 0: c.call('look_hotspot')
    if ds.w(0x60DA) != 0: c.call('take_hotspot')
    c.call('player_controller'); c.call('run_scripts')
    if ds.w(0x3D4A) != 0: return
    c.call('exit_boxes'); c.call('step_anims'); c.call('move_actors'); c.call('depth_seed'); c.call('depth_insert'); c.call('hover', 0); c.call('draw_layers')
    m = b[0x568]
    if m == 0: c.call('housekeeping')
    if m == 1:
        if ds.w(0x3D50) != 0 or b[0x3D62] != 0: c.call('speech_tick')
        if ds.w(0x3D54) != 0: c.call('menu_update')
        c.call('voice_tick')
    if m == 2:
        if b[0x3D62] != 0: c.call('speech_tick')
        if ds.w(0x3D54) != 0: c.call('menu_update')
        c.call('voice_tick')
    if s16(ds.w(0x3B2A + u16(ds.w(0x4278) << 1))) < (100 if MUT != 6 else 101) and ds.w(0x3B2A + u16(ds.w(0x4276) << 1)) == 1: c.call('hint')
    c.call('frame_flip'); c.call('energy')
    if ds.w(0x3D4A) != 0: ds.sw(0x3D4A, 0)
    ds.sw(0x60E4, 0); ds.sw(0x60DA, 0); ds.sw(0x60E0, 0)
    if MUT != 7: ds.sw(0x60E2, 0)


def patch_chapter_digits(c, ch):
    """168f:0c0b(ch): the chapter number as two ASCII digits into byte 1 and 2 of the three file-name templates (far pointers DS:422E, 4232, 4236); signed 16-bit idiv by 10"""
    ds = c.ds; v = s16(ch)
    q = abs(v) // 10 * (-1 if v < 0 else 1); r = v - q * 10
    if MUT == 8: q, r = v // 10, v % 10
    tens, units = (q + 0x30) & 0xFF, (r + 0x30) & 0xFF
    for cell in (0x422E, 0x4232, 0x4236):
        off, seg = ds.w(cell), ds.w(cell + 2)
        assert seg == 0x27C4
        ds.b[u16(off + 1)] = tens if MUT != 9 else units; ds.b[u16(off + 2)] = units


def set_chapter_files(c, ch, sc):
    ds = c.ds
    ds.sw(0x2DF4, ch); ds.sw(0x2DFA, sc if MUT != 10 else ch)
    patch_chapter_digits(c, ch)


def clear_story_tables(c):
    c.call('memset', 0x3B2A, 0x27C4, 0x100, 0); c.call('memset', 0x392A, 0x27C4, 0x100, 0)
    if MUT == 11: c.log.pop()


def dismiss_text(c):
    ds = c.ds
    ds.sw(0x60C4, 1); ds.sw(0x3D50, 0)
    c.call('voice_stop')
    if ds.b[0x5DA8] == 0: ds.b[0x5A06] = 0
    else: ds.sw(0x5A0C, 0)
