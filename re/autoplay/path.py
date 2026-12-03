#!/usr/bin/env python3
"""Shortest chain of exits between two rooms: python3 -I path.py 2/16 6/13 (reads events/)."""
import re, sys, collections
from pathlib import Path
graph = collections.defaultdict(set)
room = None
for f in sorted((Path(__file__).resolve().parent / 'events').glob('events_ch*.txt')):
    for line in f.read_text().splitlines():
        if line.startswith('########'):
            room = line.split()[-1]
        elif ' exits: ' in line:
            graph[room].update(re.findall(r'to (\d+/\d+)', line))
start, goal = sys.argv[1:3]
queue, seen = collections.deque([[start]]), {start}
while queue:
    path = queue.popleft()
    if path[-1] == goal:
        print(' '.join(path[1:]))
        break
    for nxt in sorted(graph[path[-1]] - seen):
        seen.add(nxt)
        queue.append(path + [nxt])
else:
    print('no path')
