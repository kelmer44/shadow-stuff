#!/usr/bin/env python3
"""H2 mutant hit_strict: the edges do not count (the engine before the fix). Mutation check of kind=hit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (x >= rects[i].x && x <= rects[i].x2 && y >= rects[i].y && y <= rects[i].y2)''', '''if (x > rects[i].x && x < rects[i].x2 && y > rects[i].y && y < rects[i].y2)''', 'hit_strict', "shadow.cpp")
