"""Shared helper of the graphics mutants: patch one line of a COPY of an engine file (graphics.cpp by default) (the engine file is never touched)."""
import sys
from pathlib import Path

def patch(old, new, doc, file='graphics.cpp', sub='', needs=None):
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    if needs and not (src / file).exists():
        print('mutant %s skipped: %s is not in the engine checkout (%s is not applied)' % (doc, file, needs), file=sys.stderr)
        sys.exit(3)
    t = (src / file).read_text()
    if needs and t.count(old) == 0:
        # a mutant of code that only exists with a parked engine patch: skip it (build.sh sees exit status 3)
        print('mutant %s skipped: the engine does not contain the code it changes (%s is not applied)' % (doc, needs), file=sys.stderr)
        sys.exit(3)
    assert t.count(old) == 1, 'engine line not found (%s): the engine changed, update this mutant' % doc
    (out / sub).mkdir(parents=True, exist_ok=True)
    (out / sub / file).write_text(t.replace(old, new))


def patch_pacing(old, new, doc):
    """A header-only mutant (pacing.h): the patched header goes to <out>/comet/pacing.h and a copy of the kind that includes it is
    compiled next to it, so build.sh (which puts the mutant folder first on the include path) uses the patched header."""
    import shutil
    patch(old, new, doc, 'pacing.h', 'comet', needs='the pacing set')
    shutil.copy(Path(__file__).resolve().parents[1] / 'src' / 'kind_pace.cpp', Path(sys.argv[2]) / 'kind_pace.cpp')
