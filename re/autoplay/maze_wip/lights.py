#!/usr/bin/env python3
"""Shortest walk over the 3x3 plates of maze room 4/29 that lights all nine (v1128 == 511)."""
import collections
# cells (column, row); toggled bits as the room's script 10 does; the middle has no plate
T = {(0,0):[1,2,4,5], (1,0):[0,1,2], (2,0):[1,0,3,4], (0,1):[2,5,8], (1,1):[], (2,1):[0,3,6],
     (0,2):[4,5,7,8], (1,2):[6,7,8], (2,2):[3,4,6,7]}
X, Y = (136, 159, 183), (136, 148, 166)
def enter(v, c):
    for b in T[c]:
        v ^= 1 << b
    return v
first = ((1,2), enter(16, (1,2)))   # in from the bottom door
queue, seen = collections.deque([(first, [first])]), {first}
while queue:
    (cell, v), path = queue.popleft()
    if v == 511:
        break
    for dx, dy in ((1,0), (-1,0), (0,1), (0,-1)):
        c = (cell[0] + dx, cell[1] + dy)
        if c in T:
            s = (c, enter(v, c))
            if s not in seen:
                seen.add(s)
                queue.append((s, path + [s]))
for (c, r), v in path:
    print(f'walk {X[c]} {Y[r]}\nstate\nexpect var 1128 {v}')
