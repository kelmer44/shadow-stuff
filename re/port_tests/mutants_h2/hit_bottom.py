#!/usr/bin/env python3
"""H2 mutant hit_bottom: the bottom edge does not count. Mutation check of kind=hit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''y >= rects[i].y && y <= rects[i].y2)''', '''y >= rects[i].y && y < rects[i].y2)''', 'hit_bottom', "shadow.cpp")
