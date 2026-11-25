#!/usr/bin/env python3
"""Step 33: deliberately wrong models must make the tests fail.  Runs each test program with MUT=n (a wrong model) and reports 'caught' when the program exits non-zero.
A mutation that is not caught is reported as NOT CAUGHT (and makes this script exit 1).  Usage: re/.venv/bin/python re/tools/mutation_step33.py [a|b|all]"""
import os, subprocess, sys
from pathlib import Path
T = Path(__file__).resolve().parent
PY = sys.executable
A = [(1, 'rebase', 'no delta (IP := start)'), (2, 'rebase', 'delta from the wrong word'), (3, 'rebase', 'IP segment left 0'),
     (11, 'wipe', 'rounding of the interpolated centre'), (12, 'wipe', 'left edge colour 0x88'), (13, 'wipe', 'right edge line missing'), (14, 'wipe', 'half rounded up'),
     (21, 'slots find', 'find ignores the id'), (22, 'slots in_use', 'in-use ignores the actor flag'), (23, 'slots unlink', 'unlink starts at actor 0'),
     (24, 'slots freeall', 'free-all ignores the protected slot DS:2E5F'), (25, 'slots freeunused', 'free-unused ignores in-use'), (26, 'slots get_full', 'get does not free when full'),
     (27, 'slots load_fail', 'retry ladder in the wrong order'), (28, 'slots freeall_reload', 'free-all-and-reload clears the pointers first'), (29, 'slots reload', 'reload ignores the fixed pointers'),
     (30, 'slots c66', 'tail frees the wrong far pointer'), (31, 'slots get', 'get stores id 0')]


C = [(41, 'op 04', 'walk marks the wrong axis bit'), (42, 'op 11', 'walk_rel without the clamp'), (43, 'op 3E', 'proximity tolerance 0x20 instead of 0x28'), (44, 'op 27', 'wait-out-of-rect yields when NOT overlapping'),
     (45, 'op 35', 'menu entry stores the IP after the offset word'), (46, 'op 63', 'sample ignores the voice-playing byte'), (47, 'op 5F', 'palette group offset x2 instead of x3'), (48, 'op 4F', 'random modulus b-1'),
     (49, 'op 59', 'dialogue line placed at y 0xC8'), (50, 'waits', 'speech wait restores the wrong animation word'), (51, 'waits', 'menu wait does not jump'), (52, 'op 1E', 'effect skips 2 bytes per triple'),
     (53, 'op 33', 'zoom flag rule inverted'), (54, 'op 5B', 'slot id zero-extended'), (61, 'op 52', 'say colour 0'), (62, 'op 16', 'walk-area command forgets the floor-line call'), (63, 'op 2D', 'animation start stores b2 in +0x12'),
     (64, 'op 29', 'actor release sets +0x1A to 1'), (65, 'op 12', 'player control replaces instead of OR'), (66, 'op 34', 'zoom centre x and y swapped'), (67, 'op 5D', 'fade-in sets mode 2'),
     (68, 'op 5A', 'owner release passes 0 not 0xFFFF'), (69, 'op 63', 'sample plays although the volume is 0'), (70, 'op 64', 'repeat-sample arguments in wrong order'), (71, 'waits', 'walk wait clears the wrong flag'),
     (72, 'waits', 'animation wait off by one'), (73, 'waits', 'rendezvous ignores the partner number'), (74, 'op 56', 'wait-click does not churn the random seed'), (75, 'op 11', 'walk_rel leaves +0x22'),
     (76, 'op 32', 'native call 2 sets 3D5C to 2')]


S = [(81, 'run all', 'run-all-scripts skips the last script'), (82, 'scene load', 'rebase without the IP delta'), (83, 'scene load', 'script 0 left halted at scene start'), (84, 'scene load', 'hot-spot clear misses the last entry'),
     (85, 'scene load', 'record index scaled by 2 instead of 4'), (86, 'scene load', 'actor busy flags not cleared')]


def run(mod, mut, only, rounds):
    env = dict(os.environ, MUT=str(mut), ONLY=only)
    r = subprocess.run([PY, '-I', str(T / mod), str(rounds), '33'], env=env, capture_output=True, text=True, timeout=900)
    if 'Traceback' in r.stderr: raise RuntimeError('the test crashed instead of reporting a difference:\n' + r.stderr[-600:])
    return r.returncode


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'; bad = 0
    if which in ('a', 'all'):
        for mut, only, what in A:
            rc = run('emu_step33_a.py', mut, only, 100 if not only.startswith('wipe') else 40)
            print(f'step33_a MUT={mut:2d} {what:48s} {"caught" if rc else "NOT CAUGHT"}'); bad += (rc == 0)
    if which in ('c', 'all'):
        for mut, only, what in C:
            rc = run('emu_script_cmds.py', mut, only, 150)
            print(f'step33_cmds MUT={mut:2d} {only:8s} {what:52s} {"caught" if rc else "NOT CAUGHT"}'); bad += (rc == 0)
    if which in ('s', 'all'):
        for mut, only, what in S:
            rc = run('emu_step33_scene.py', mut, only, 100)
            print(f'step33_scene MUT={mut:2d} {only:10s} {what:52s} {"caught" if rc else "NOT CAUGHT"}'); bad += (rc == 0)
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
