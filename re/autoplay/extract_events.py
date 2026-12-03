#!/usr/bin/env python3
"""Dump, per room, what the CD scene scripts do: exits, hot spots, items, choices, speech, room changes.

Usage: python3 -I re/autoplay/extract_events.py <CD game dir> <outdir> [language letter, default E]
Writes <outdir>/events_chN.txt (one block per room), items.txt and item_index.txt (which rooms give,
remove or test each item). Room N/M is chapter N, record M of R0N.CC4. Game text: keep the output local.
"""
import collections, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from script_parse import OPS, records, scripts_of, disasm
from text_cc4 import LangFile, lines_of

game, out = Path(sys.argv[1]), Path(sys.argv[2])
lang = LangFile((game / f'{sys.argv[3] if len(sys.argv) > 3 else "E"}.CC4').read_bytes())
out.mkdir(parents=True, exist_ok=True)

CMP = ['==', '!=', '>', '>=', '<', '<=', '&', 'or!=0']


def text(table, i):
    if table is None or not (0 <= table < len(lang.tables)) or i >= len(lang.tables[table]):
        return f'<text {i}>'
    return ' '.join(l.decode('cp437') for l in lines_of(lang.tables[table][i]))


def item(i):
    return f'{i}:{text(1, i)}'


def var(v):
    if v >= 2000:
        return f'item[{item(v - 2000)}]'
    if v >= 1000:
        return f'v{v}'
    if 1 <= v <= 30:
        return f'actor{(v - 1) // 3}.{["busy", "x", "y"][(v - 1) % 3]}'
    return {0: 'prevRoom', 31: 'arrows', 32: 'button', 33: 'random', 34: 'prevChapter'}.get(v, f'sys{v}')


def val(v):
    return var(v[1]) if v[0] == 'var' else str(v[1])


def signed(b):
    return -1 if b == 255 else b


def describe(op, a, table):
    """One readable line, or None for operations that only move or animate things."""
    name = OPS[op][0]
    if name == 'set_exits':
        rows = [a[1][i:i + 5] for i in range(0, len(a[1]), 5)]
        return 'exits: ' + ', '.join(f'to {r[1]}/{signed(r[2])} dir{r[0]} x={r[3] * 2}..{r[4] * 2}' for r in rows)
    if name in ('add_hotspot_b', 'add_hotspot_w'):
        return f'hotspot {item(a[0])} at {a[1] * 2},{a[2]}'
    if name == 'remove_hotspot':
        return f'remove hotspot {item(a[0])}'
    if name in ('set', 'add', 'sub', 'or', 'and'):
        sym = {'set': '=', 'add': '+=', 'sub': '-=', 'or': '|=', 'and': '&='}[name]
        return f'{var(a[0][1])} {sym} {val(a[1])}'
    if name == 'if':
        return f'if {var(a[0][1])} {CMP[a[1]] if a[1] < 8 else a[1]} {val(a[2])} else -> {a[3][2]:04x}'
    if name == 'choice_menu':
        return 'CHOICE: ' + ' / '.join(f'[{i}] {text(table, t)} -> {to:04x}' for i, (t, to) in enumerate(a[-1]))
    if name == 'say':
        return f'say: {text(table, a[0])}'
    if name == 'say_actor':
        return f'actor{a[0]}: {text(table, a[1])}'
    if name == 'dialogue_line':
        return f'portrait{a[0]}: {text(table, a[1])}'
    if name in ('if_player_in_rect', 'wait_player_in_rect'):
        return f'{name} {a[0] * 2},{a[1]}..{a[2] * 2},{a[3]}' + (f' else -> {a[4][2]:04x}' if len(a) > 4 else '')
    if name in ('if_flag_60e4_rect', 'if_flag_60e2_rect'):
        verb = 'flagE4' if '60e4' in name else 'flagE2'
        return f'if {verb} in {a[0] * 2},{a[1]}..{a[2] * 2},{a[3]} else -> {a[4][2]:04x}'
    if name in ('if_flag_60e4_near', 'if_flag_60e2_near'):
        verb = 'flagE4' if '60e4' in name else 'flagE2'
        return f'if {verb} near actor{a[0]} else -> {a[1][2]:04x}'
    if name in ('if_flag_60e4', 'if_flag_60e2'):
        return f'if {"flagE4" if "60e4" in name else "flagE2"} else -> {a[0][2]:04x}'
    if name == 'jump':
        return f'jump -> {a[0][2]:04x}'
    if name == 'next_scene':
        return f'GOTO SCENE {signed(a[0])}'
    if name == 'next_chapter':
        return f'GOTO CHAPTER {a[0]}'
    if name == 'end':
        return 'end'
    if name in ('start_script', 'stop_script'):
        return f'{name} {a[0]}'
    if name == 'start_scripts':
        return f'start_scripts {a[0]}'
    if name == 'set_owner_release' or name == 'set_owner':
        return f'owner = actor{a[0]}'
    return None


uses = collections.defaultdict(lambda: collections.defaultdict(set))
for chapter in range(10):
    path = game / f'R{chapter:02d}.CC4'
    if not path.exists():
        continue
    data, offs = records(str(path))
    lines = []
    for room in range(len(offs) - 1):
        rec = data[offs[room]:offs[room + 1]]
        if len(rec) < 2:
            continue
        lines.append(f'\n######## room {chapter}/{room}')
        so = scripts_of(rec)
        # the text table is whatever was set last; a script without its own set uses the room's, else the first
        room_table = next((a[0] + 3 for _, op, a, _ in disasm(rec, so[0], so[1]) if OPS[op][0] == 'set_text_table'), 3)
        for s in range(len(so) - 1):
            ops = disasm(rec, so[s], so[s + 1])
            targets = {x[2] for _, _, a, _ in ops for x in a if isinstance(x, tuple) and x and x[0] == 'rel'}
            targets |= {t for _, op, a, _ in ops if OPS[op][0] == 'choice_menu' for _, t in a[-1]}
            lines.append(f'-- script {s}')
            table = room_table
            for pos, op, a, _ in ops:
                name = OPS[op][0]
                if name == 'set_text_table':
                    table = a[0] + 3
                d = describe(op, a, table)
                if d is None and pos in targets:
                    d = '.'
                if d is not None:
                    lines.append(f'  {pos:04x} {d}')
                if name in ('set', 'add', 'sub', 'or', 'and') and a[0][1] >= 2000:
                    v = a[1][1] if a[1][0] != 'var' else None
                    kind = 'gives' if name == 'set' and v == 1 else 'removes' if name == 'set' and v in (0, 0xffff, -1) else 'changes'
                    uses[a[0][1] - 2000][kind].add(f'{chapter}/{room}')
                if name == 'if' and a[0][1] >= 2000:
                    uses[a[0][1] - 2000]['tests'].add(f'{chapter}/{room}')
    (out / f'events_ch{chapter}.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')

(out / 'items.txt').write_text(''.join(item(i) + '\n' for i in range(len(lang.tables[1]))), encoding='utf-8')
with open(out / 'item_index.txt', 'w', encoding='utf-8') as f:
    for i in sorted(uses):
        f.write(item(i) + '\n')
        for kind, rooms in sorted(uses[i].items()):
            f.write(f'  {kind}: {" ".join(sorted(rooms, key=lambda r: tuple(map(int, r.split("/")))))}\n')
print(f'rooms and items written to {out}; items touched by scripts: {len(uses)}')
