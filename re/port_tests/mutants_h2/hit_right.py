#!/usr/bin/env python3
"""H2 mutant hit_right: the right edge does not count. Mutation check of kind=hit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''x >= rects[i].x && x <= rects[i].x2 &&''', '''x >= rects[i].x && x < rects[i].x2 &&''', 'hit_right', "shadow.cpp")
