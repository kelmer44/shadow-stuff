#!/usr/bin/env python3
"""Step 35: run every verified harness once, small, in parallel, under cov_hook.py; results in re/reach_cov/<name>.json (+ .log with the harness output).
The harnesses are the ones behind the *_result.txt files; round counts here are small (the point is WHICH code runs, not how often).
Run: re/.venv/bin/python re/tools/cov_run.py [jobs]"""
import subprocess, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]
PY = str(R / '.venv/bin/python'); T = R / 'tools'
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'; ROOT = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
J = [
    ('actor', 'emu_actor.py', ['90']), ('cursor_draw', 'emu_cursor_draw.py', ['180']), ('draw', 'emu_draw.py', [ROOT, '--synthetic']), ('draw_flips', 'emu_draw.py', [ROOT, '--variants']),
    ('hittest', 'emu_hittest.py', [EXE]), ('input', 'emu_input.py', ['450']), ('interp', 'emu_interp.py', [ROOT, '--fuzz', '100']),
    ('menus', 'emu_menus.py', ['75']), ('pace', 'emu_pace.py', ['90']), ('palette', 'emu_palette.py', [EXE, '90']), ('player', 'emu_player.py', ['450']),
    ('player_more', 'emu_player_more.py', ['300']), ('puzzle', 'emu_puzzle.py', [EXE, '40']), ('raster', 'emu_raster.py', [EXE, '60']),
    ('scene', 'emu_scene.py', [ROOT, '1']), ('scenestart', 'emu_scenestart.py', ['300']), ('screens', 'emu_screens.py', ['75']), ('script', 'emu_script.py', [EXE, '150']),
    ('script_cmds', 'emu_script_cmds.py', ['60']), ('sound_api', 'emu_sound_api.py', []), ('step33_a', 'emu_step33_a.py', ['75']), ('step33_scene', 'emu_step33_scene.py', ['75']),
    ('step34_clip', 'emu_step34_clip.py', ['180']), ('step34_clip_real', 'emu_step34_clip_real.py', []), ('step34_loader', 'emu_step34_loader.py', ['--every', '12']),
    ('step34_menu', 'emu_step34_menu.py', ['120']), ('text', 'emu_text.py', [EXE, '40']), ('textload', 'emu_textload.py', [EXE, '40']), ('tick', 'emu_tick.py', ['120']),
    ('type10', 'emu_type10.py', [ROOT]), ('verbs', 'emu_verbs.py', ['300']), ('voc_driver', 'emu_voc_driver.py', []), ('voice', 'emu_voice.py', ['120']),
    ('adlib', 'emu_adlib.py', ['900']), ('loader', 'emu_loader.py', [EXE, ROOT, '25']), ('implode', 'emu_implode.py', [EXE, ROOT, '25']),
]
jobs = int(sys.argv[1]) if len(sys.argv) > 1 else 10
(R / 'reach_cov').mkdir(exist_ok=True)
running = []; todo = list(J); t0 = time.time(); status = {}
while todo or running:
    while todo and len(running) < jobs:
        name, script, args = todo.pop(0)
        log = open(R / 'reach_cov' / f'{name}.log', 'w')
        p = subprocess.Popen([PY, str(T / 'cov_hook.py'), str(R / 'reach_cov' / f'{name}.json'), str(T / script)] + args, stdout=log, stderr=subprocess.STDOUT, cwd=str(R.parent))
        running.append((name, p, time.time()))
    for item in list(running):
        name, p, t = item
        rc = p.poll()
        if rc is None and time.time() - t > 1500: p.kill(); rc = 'timeout'
        if rc is not None:
            running.remove(item); status[name] = rc; print(f'{time.time() - t0:7.0f}s {name}: {rc}', flush=True)
    time.sleep(1)
print('done', status)
