"""Writes temporary patched COPIES of engine files that follow the original at one point each, to attribute the differences kind=walk finds.
Usage: python3 -I mutants_walk.py <engine dir> <out dir> p106|p107|p108|end|all|no_<one of them>"""
import sys
from pathlib import Path
src, out, name = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
PATCH = {
    'p106': [('actor.cpp', 'findBoundsRight(x + _deltaX, y - _deltaY)', 'findBoundsRight(x + _deltaX, _y - _deltaY)'),
             ('actor.cpp', 'findBoundsLeft(x - _deltaX, y - _deltaY)', 'findBoundsLeft(x - _deltaX, _y - _deltaY)')],
    'p107': [('script.cpp', 'ARG_BYTE(y);\n\tif (script->actor()->startWalkToXY(x, y)) {',
              'ARG_BYTE(y);\n\tscript->actor()->_status = 0;\n\tif (script->actor()->startWalking(x, y)) {')],
    'p108': [('actor.cpp', 'Common::Rect obstacleRect;\n\t\tbool skipCollision', 'static Common::Rect obstacleRect;\n\t\tbool skipCollision')],
    'end': [('scene.cpp', 'sceneExitItem.sceneNumber = data[2];', 'sceneExitItem.sceneNumber = (int8)data[2];')],
}
names = list(PATCH) if name == 'all' else [n for n in PATCH if n != name[3:]] if name.startswith('no_') else [name]      # no_X = all but X
files = {}
for n in names:
    for f, old, new in PATCH[n]:
        text = files.get(f) or (src / f).read_text()
        if text.count(old) != 1: sys.exit(f'{n}: expected exactly one match in {f}, found {text.count(old)}')
        files[f] = text.replace(old, new)
out.mkdir(parents=True, exist_ok=True)
for f, text in files.items(): (out / f).write_text(text)
