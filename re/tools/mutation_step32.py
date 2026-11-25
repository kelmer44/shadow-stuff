#!/usr/bin/env python3
"""Step 32: prove the tests can fail. Each line runs one harness with one deliberately wrong model (MUT=n) on the routine that should notice it;
'caught' = the harness reported differences (non-zero exit). Output: re/emu_step32_mutation_result.txt
Usage: python3 re/tools/mutation_step32.py"""
import os, subprocess, sys, concurrent.futures as cf
from pathlib import Path
R = Path(__file__).resolve().parents[2]; PY = str(R / 're/.venv/bin/python'); T = R / 're/tools'
CASES = [  # (tool, MUT, ONLY, rounds, description)
    ('emu_menus.py', 1, 'state write', 40, 'state write without the XOR scramble'),
    ('emu_menus.py', 2, 'state read', 40, 'XOR scramble step 4 instead of 5'),
    ('emu_menus.py', 3, 'save 112a', 150, 'save file signature written without its NUL'),
    ('emu_menus.py', 4, 'slot scan', 80, 'slot scan accepts any signature'),
    ('emu_menus.py', 5, 'load of a bad', 100, 'load: bad signature returns 2 instead of the real result'),
    ('emu_menus.py', 6, 'options 112a', 100, 'options: music volume stored as v << 2'),
    ('emu_menus.py', 7, 'options 112a', 100, 'options: game speed applied on cancel'),
    ('emu_menus.py', 8, 'quit by pointer', 150, 'quit: Italian yes key = German'),
    ('emu_menus.py', 9, 'name editor', 150, 'name editor: German Y/Z swap ignored'),
    ('emu_menus.py', 10, 'file open', 100, 'disc hook: first call returns 0 (no silent retry)'),
    ('emu_menus.py', 11, 'file open', 100, 'file open never probes drive B'),
    ('emu_menus.py', 12, 'save 112a', 150, 'save: mouse follows the arrow key one pixel off'),
    ('emu_menus.py', 13, 'language select', 80, 'language letter patched wrongly'),
    ('emu_menus.py', 14, 'message boxes', 80, 'message box one pixel wider'),
    ('emu_menus.py', 15, 'options 112a', 150, 'options: Enter on the 6th row does nothing'),
    ('emu_menus.py', 16, 'load 112a', 150, 'load: language not reselected'),
    ('emu_menus.py', 17, 'save 112a', 150, 'save: failed create does not close the screen'),
    ('emu_voice.py', 20, 'voice loader', 80, 'voice: piece header length off by one'),
    ('emu_voice.py', 21, 'voice tick', 80, 'voice: next-piece EMS pages computed without << 2'),
    ('emu_voice.py', 22, 'voice tick', 80, 'voice: mouth-closed range 0x7E..0x7F'),
    ('emu_voice.py', 23, 'voice play', 80, 'voice: table index n << 1'),
    ('emu_voice.py', 24, 'voice loader', 300, 'voice: piece count threshold off by one'),
    ('emu_pace.py', 1, '', 200, 'pace: wait while q >= counter'),
    ('emu_pace.py', 2, '', 200, 'pace: 36 instead of 35'),
    ('emu_pace.py', 3, '', 200, 'timer interrupt: chain every 3rd tick'),
    ('emu_pace.py', 4, '', 200, 'timer interrupt: hooks run while paused'),
]


def run(c):
    tool, mut, only, rounds, desc = c
    env = dict(os.environ, MUT=str(mut)); env.pop('ONLY', None)
    if only: env['ONLY'] = only
    try:
        p = subprocess.run([PY, '-u', str(T / tool), str(rounds), '7'], capture_output=True, text=True, env=env, cwd=R, timeout=1500)
        out = p.stdout + p.stderr
        ls = [l for l in out.splitlines() if 'identical' in l or 'Traceback' in l or 'Error' in l]
        bad = [l for l in ls if ', 0 different' not in l]
        return c, p.returncode, (bad or ls)[:3]
    except subprocess.TimeoutExpired:
        return c, 'timeout', []


if __name__ == '__main__':
    lines = []
    with cf.ThreadPoolExecutor(4) as ex:
        for c, rc, info in ex.map(run, CASES):
            tool, mut, only, rounds, desc = c
            verdict = 'CAUGHT' if rc == 1 else ('NOT CAUGHT' if rc == 0 else f'unclear ({rc})')
            lines.append(f'{verdict:10s} {tool} MUT={mut} [{only or "all"}] {desc}   | {info[0][:140] if info else ""}')
            print(lines[-1], flush=True)
    (R / 're/emu_step32_mutation_result.txt').write_text('\n'.join(lines) + '\n')
    print(sum(l.startswith('CAUGHT') for l in lines), 'of', len(lines), 'wrong models caught')
