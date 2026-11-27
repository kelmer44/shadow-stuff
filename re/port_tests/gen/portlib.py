"""Shared plumbing of the port harness (re/port_tests): case files, result files, and the hash both sides use.

Case file  : text, one case per line, tab-separated key=value tokens, '#' lines are comments.
             Every line has id= and kind=; the other keys belong to the kind (see the gen_*.py that writes them).
             Expected bytes of a case live in a blob file next to the case file and are named by exp_file= exp_off= exp_len=.
Result file: written by build/port_h1, one line per case: id=... status=ok|error|crash|timeout, then the kind's fields.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
BUILD = HERE / 'build'
CASES = BUILD / 'cases'
RESULTS = BUILD / 'results'
RE = HERE.parent


def fnv1a64(b):
    h = 1469598103934665603
    for x in b:
        h ^= x
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


try:                                    # a fast path for the big blobs: same function, C speed
    import numpy as _np                 # noqa
except Exception:
    _np = None


class CaseWriter:
    """Writes name.cases and name.exp (the blob of expected bytes)."""
    def __init__(self, name):
        CASES.mkdir(parents=True, exist_ok=True)
        self.path = CASES / f'{name}.cases'
        self.blob_path = CASES / f'{name}.exp'
        self.f = open(self.path, 'w')
        self.blob = open(self.blob_path, 'wb')
        self.off = 0
        self.n = 0
        self.ids = set()
        self.f.write('# port_tests case file v1: tab-separated key=value; expected bytes in ' + self.blob_path.name + '\n')

    def add(self, id, kind, expected=None, **kw):
        assert id not in self.ids, 'duplicate case id ' + str(id)     # results are matched to cases by id
        self.ids.add(id)
        fields = [('id', id), ('kind', kind)] + list(kw.items())
        if expected is not None:
            fields += [('exp_file', str(self.blob_path)), ('exp_off', self.off), ('exp_len', len(expected)),
                       ('exp_fnv', '%016x' % fnv1a64(expected))]
            self.blob.write(expected)
            self.off += len(expected)
        self.f.write('\t'.join(f'{k}={v}' for k, v in fields) + '\n')
        self.n += 1

    def close(self):
        self.f.close()
        self.blob.close()
        return self.path


def read_lines(path):
    out = []
    for l in Path(path).read_text().splitlines():
        if not l or l.startswith('#'):
            continue
        out.append(dict(t.split('=', 1) for t in l.split('\t') if '=' in t))
    return out
