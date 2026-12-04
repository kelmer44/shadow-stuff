#!/usr/bin/env python3
"""Per maze room (chapter 4): which scripts start under which condition, their areas and what they do.
python3 -I traps.py"""
import re
from pathlib import Path
rooms, room, script = {}, None, None
for line in (Path(__file__).resolve().parent / 'events/events_ch4.txt').read_text().splitlines():
    if line.startswith('########'):
        room = int(line.split('/')[-1]); rooms[room] = {}
    elif line.startswith('-- script'):
        script = int(line.split()[-1]); rooms[room][script] = []
    elif room is not None:
        rooms[room][script].append(line[7:])
for room, scripts in rooms.items():
    if room > 37: continue
    conditions = {}
    last = []
    for text in scripts[0]:
        m = re.match(r'if (v\d+ \S+ \d+|item\S+ \S+ \d+|prevRoom \S+ \d+)', text)
        if m: last = [m.group(1)]
        m = re.match(r'start_script (\d+)', text)
        if m: conditions[int(m.group(1))] = ' '.join(last); 
    out = []
    for n, body in scripts.items():
        if n == 0: continue
        areas = []
        for i, text in enumerate(body):
            m = re.match(r'(if|wait)_?(?:flag\w+ in|_player_in_rect| player_in_rect)\S* (\S+?)(?: else.*)?$', text) \
                or re.search(r'(?:player_in_rect|flagE\d in) ()?(\d+,\d+\.\.\d+,\d+)', text)
            if m: areas.append(('L:' if 'flagE2' in text else 'T:' if 'flagE4' in text else '') + m.group(2))
        what = [w for w in ('DEATH',) if any('GOTO CHAPTER 3' in t for t in body)]
        what += sorted({t.split(':')[0] for t in body if re.match(r'item\[\S+ = |v1\d{3} \S?= |GOTO SCENE', t)})
        if areas: out.append(f'  s{n} [{conditions.get(n, "")}] {" ".join(areas)} {"; ".join(what)}'[:260])
    base = [t for t in scripts[0] if re.match(r'(if v1(?!004)|exits|if item|hotspot)', t)]
    if out: print(f'4/{room}'); print('\n'.join(out))
