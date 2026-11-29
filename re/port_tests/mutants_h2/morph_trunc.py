#!/usr/bin/env python3
"""H2 mutant morph_trunc: the point offsets are divided with truncation. Mutation check of kind=morph."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''x1 = x + pt1->x + (((pt2->x - pt1->x) * mulValue) >> 8);''', '''x1 = x + pt1->x + ((pt2->x - pt1->x) * mulValue) / 256;''', 'morph_trunc', "graphics.cpp")
