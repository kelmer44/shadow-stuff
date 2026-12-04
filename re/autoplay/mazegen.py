#!/usr/bin/env python3
"""Write the maze routes: python3 -I mazegen.py. Trap areas come from the room scripts (the ones set on
the way in) and are given as "avoid" lines on every visit to the room."""
from pathlib import Path
here = Path(__file__).resolve().parent
TRAPS = {
    # 4/2's spikes also come up at random; the strip clear of them is too narrow for the path search
    # 4/3 and 4/25 have swooping bats, which strike at random moments: nothing to steer round
    9: ['138,140..174,160'], 15: ['248,163..292,181', '46,146..76,176'],
    22: ['138,140..174,160'], 24: ['140,120..180,150'],
}

# Ways round traps that need exact walking, by (room left, room entered next): walked before that exit
SPIKES = ['walk 240 175', 'walk 110 175', 'walk 110 135', 'walk 130 124', 'walk 158 122']
WAYS = {(2, 7): SPIKES, (2, 3): SPIKES[::-1]}
here_room = 4	# the room the next leg starts in (set by route())

SPIDERS = {11, 18, 26, 34}

def visit(room):
    global here_room
    lines = WAYS.get((here_room, room), []) + [f'exit 4/{room}']
    # in the spider rooms the creatures come for Parker: no pause on the way in
    if room not in SPIDERS:
        lines += ['ticks 40', 'idle']
    here_room = room
    for area in TRAPS.get(room, []):
        a, b = area.split('..')
        x1, y1 = map(int, a.split(',')); x2, y2 = map(int, b.split(','))
        lines.append(f'avoid {x1} {y1} {x2} {y2}')
    return lines

def route(name, comment, include, steps, start=4):
    global here_room
    here_room = start
    lines = [f'# {comment}', f'include {include}']
    for step in steps:
        lines += visit(step) if isinstance(step, int) else step.split('\n')
    (here / 'routes' / f'{name}.route').write_text('\n'.join(lines + ['state', f'shot {name}.bmp', 'quit']) + '\n')

route('day2_23_skulls', 'Day 2, maze: fetch the two skulls and set them on the two columns.', 'day2_22_crypt',
      [5, 'take 44\nidle\nexpect item 44 1', 4, 3, 2, 7, 'take 45\nidle\nexpect item 45 1', 2, 3, 4, 0,
       'zone 118 118 134 128\nuse 44\nticks 150\nidle\nzone 188 118 204 128\nuse 45\nticks 150\nidle\nexpect var 1123 3'])

# the spiders march at Parker: step aside, then come down to the slab from the side
SLAB = 'dodge 163 172'
route('day2_24_slabs', 'Day 2, maze: the first floor slab and the room of four slabs.', 'day2_23_skulls',
      [9, 10, 11, SLAB, 'expect var 1126 1\ndodge 160 122', 10, 12,
       'state\nzone 178 166 182 172\nticks 30\nzone 146 148 150 150\nticks 30\nzone 172 148 176 150\nticks 30\nzone 140 168 144 172\nticks 30\nexpect var 1127 15'],
      start=0)

route('day2_25_statues', 'Day 2, maze: swap the two statues between their stands.', 'day2_24_slabs',
      [13, 14, 'take 46\nidle\nexpect item 46 1\ntake 47\nidle\nexpect item 47 1\n'
       'zone 90 134 104 146\nuse 47\nticks 100\nidle\nzone 208 134 222 146\nuse 46\nticks 100\nidle\nexpect var 1125 12\n# the far door opens once Parker steps off the stand\nwalk 160 170\nticks 40\nidle'],
      start=12)

route('day2_26_slab2', 'Day 2, maze: the second slab (spiders again) and out.', 'day2_25_statues',
      [15, 17, 18, 'dodge 163 174\nexpect var 1126 5\ndodge 284 170', 17], start=14)
route('day2_27_toslab3', 'Day 2, maze: on to the third slab room.', 'day2_26_slab2',
      [19, 20, 21, 22, 24, 25, 26], start=17)
