#!/usr/bin/env python3
"""H2 mutant blk_leftround: the left edge is (x - width) / 2 (the old rounding). Mutation check of kind=blockrects."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''_cmd == 0 ? _points[0].x / 2 - elemWidth / 2 : _points[0].x / 2;''', '''_cmd == 0 ? (_points[0].x - elemWidth) / 2 : _points[0].x / 2;''', 'blk_leftround', "resource.cpp")
