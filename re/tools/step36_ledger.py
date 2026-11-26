#!/usr/bin/env python3
"""Step 36 ledger work, through tools/add_ledger_rows.py and tools/mark.py only (never edits ledger.json itself).
  re/.venv/bin/python re/tools/step36_ledger.py rows    add rows for (a) the nine routines reachable code uses and five hook handlers that had no row, (b) every routine found in the code-area gaps that no reachable code refers to
  re/.venv/bin/python re/tools/step36_ledger.py marks   record the verdicts: the Step 36 verified functions, the new rows, and notes on the functions whose ledger size is too small
Input: re/gap_routines.json (tools/gap_routines.py --json).  Safe to run twice."""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
PY = sys.executable
mark = lambda *a: subprocess.run([PY, str(R / 'tools' / 'mark.py'), *a], check=True, stdout=subprocess.DEVNULL)
led = lambda: {r['addr']: r for r in json.loads((R / 'ledger.json').read_text())}
lin = lambda a: int(a[:4], 16) * 16 + int(a[5:], 16)
pieces = json.loads((R / 'gap_routines.json').read_text())
merged = []
for x in sorted(pieces, key=lambda x: x['lin']):
    if merged and merged[-1]['lin'] + merged[-1]['size'] == x['lin']: merged[-1]['size'] += x['size']; merged[-1]['reachable'] |= x['reachable']; merged[-1]['via'] = merged[-1]['via'] or x['via']
    else: merged.append(dict(x))
REACHABLE_ROWS = {          # addr: (size, name, status, note)   routines reachable code uses that had no ledger row
    '18dd:029c': (135, 'confirmed_script_compare', 'emu-compared', 'Step 36: row added (Ghidra had no function). Verified earlier: ran inside the 2,653 identical interpreter runs (contracts/scripts.md, emu_script_result.txt)'),
    '1b34:036e': (20, 'confirmed_clip_reset_full_screen', 'emu-compared', 'Step 36: row added. Verified earlier: ran for real in the clip-player tests (contracts/clip_player.md): clip window x 0..319, y 0..199'),
    '2282:057f': (53, 'inferred_pointer_draw_on_display', 'emu-compared', 'Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md, emu_cursor_draw_result.txt)'),
    '2282:05b4': (156, 'inferred_pointer_hook_draw_work', 'emu-compared', 'Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)'),
    '2282:0689': (94, 'inferred_pointer_save_under', 'emu-compared', 'Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)'),
    '2282:0796': (188, 'inferred_pointer_draw_shape', 'emu-compared', 'Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)'),
    '256f:0148': (530, 'confirmed_text_format_letter_handlers', 'emu-compared', 'Step 36 emu-compared: the % letter handlers B C D F H I L N S U W and the no-op letters, table at DS:5A44 (contracts/code_word_display.md); nothing in the game uses them (the one call has no %)'),
    '256f:0058': (8, 'confirmed_text_transparent_on', 'emu-compared', 'Step 36 emu-compared: %I handler (patches the draw loop so background pixels are skipped)'),
    '256f:0050': (8, 'confirmed_text_opaque_on', 'emu-compared', 'Step 36 emu-compared: %N handler (draw loop writes background pixels again)'),
    '230e:004b': (43, 'inferred_fps_timer_hook', 'understood', 'Step 36: row added. INT 08h chain hook: calls the old handler, counts DS:59A8 down; start-up / platform glue (replaced by ScummVM). Not run'),
    '234f:0108': (9, 'inferred_music_tick_hook', 'understood', 'Step 36: row added. push ax,dx; xor ax,ax; int F0h (music driver tick, 60 Hz): contracts/sound.md. Platform glue'),
    '2546:00b7': (24, 'inferred_int24_critical_error_handler', 'understood', 'Step 36: row added. INT 24h handler returns failure to DOS. Platform glue, not run'),
    '2546:0005': (1, 'inferred_default_cursor_hook', 'understood', 'Step 36: row added. A bare RETF, the default of the cursor hooks DS:5A22 / 5A26'),
    '236a:0030': (1, 'inferred_default_tick_hook', 'understood', 'Step 36: row added. A bare RETF, the default per-tick hook in DS:59AC'),
}
VERIFIED = {
    '14ce:0524': ('confirmed_puzzle_screen', 'Step 36 emu-compared (Unicorn vs python model, 3 seeds x 1500 runs, whole data segment + outside-call log + return value; real callees: memmove, hit test, is_solved, both slides, draw helpers, clip setters): contracts/puzzle_screen.md; returns 2 only if the board was solved at an input event and no Esc / right button came with it'),
    '256f:0091': ('confirmed_text_format_draw', 'Step 36 emu-compared (3 seeds x 2000 random format strings + the real "Test OK" call, picture + data segment + code-segment scratch bytes + registers): contracts/code_word_display.md'),
    '256f:00f4': ('confirmed_text_draw_char_8x8', 'Step 36 emu-compared inside the 256f:0091 test: contracts/code_word_display.md'),
    '256f:000f': ('confirmed_text_clip_rows', 'Step 36 emu-compared inside the 256f:0091 test (signed flags model, 2 x font-row skip quirk): contracts/code_word_display.md'),
    '23ce:0056': ('confirmed_long_to_decimal_text', 'Step 36 emu-compared (3 seeds x 2000: pointer, text, whole data segment; "*Overflow*" above 655,359): contracts/code_word_display.md'),
    '23ce:0008': ('confirmed_int_to_decimal_text', 'Step 36 emu-compared (3 seeds x 2000): contracts/code_word_display.md'),
}
TAILS = {           # functions whose ledger size is too small: the gap pieces are their own code, executed inside the verified tests
    '112a:01f5': 'Step 36: the ledger size (1 byte) is far too small: the real body continues for about 300 bytes past it (gap pieces at 1149:0006 ran inside the Step 32 menu tests)',
    '112a:0979': 'Step 36: the ledger size is too small: the code continues for about 400 bytes (gap pieces at 11ce:0005 .. 11ef:0001 ran inside the Step 32 menu tests)',
    '223e:01d4': 'Step 36: a tail of this routine lies past the ledger size (gap piece at 2269:0003 ran in the input tests)',
    '23ce:00d7': 'Step 36: the digit helper is 21 bytes, not 8 (gap piece at 23db:000f ran in the screens tests)',
}


def rows():
    have = led(); args = []
    for a, (sz, *_r) in REACHABLE_ROWS.items():
        if a not in have: args.append(f'{a}:{sz}')
    dead = [m for m in merged if not m['reachable'] and m['size'] >= 2]
    for m in dead:
        a = m['addr']
        if a not in have: args.append(f'{a}:{m["size"]}')
    subprocess.run([PY, str(R / 'tools' / 'add_ledger_rows.py'), *args], check=True, stdout=subprocess.DEVNULL)
    print(len(args), 'rows requested;', len(dead), 'dead pieces')


def marks():
    have = led()
    for a, (sz, name, st, note) in REACHABLE_ROWS.items(): mark(a, st, '--name', name, '--note', note) if a in have and 'Step 36' not in have[a]['notes'] else None
    for a, (name, note) in VERIFIED.items():
        if a in have and 'Step 36 emu-compared' not in have[a]['notes']: mark(a, 'emu-compared', '--name', name, '--note', note)
    for a, note in TAILS.items():
        if a in have and 'Step 36' not in have[a]['notes']: mark(a, have[a]['status'], '--note', note)
    n = 0
    for m in merged:
        a = m['addr']
        if a in REACHABLE_ROWS or m['reachable'] or m['size'] < 2 or a not in have or 'Step 36' in have[a]['notes']: continue
        seg = int(a[:4], 16)
        mark(a, 'untouched', '--note', 'Step 36 gap scan: code with no ledger row before (%d bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.' % m['size'], *(['--tier', 'runtime'] if seg >= 0x25a4 or seg == 0x1000 else []))
        n += 1
    print('marked', n, 'dead rows')


{'rows': rows, 'marks': marks}[sys.argv[1]]()
