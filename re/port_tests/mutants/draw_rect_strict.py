#!/usr/bin/env python3
"""Mutant 'draw_rect_strict': a rectangle one pixel wide or tall is filled (the rule is not strict). Mutation check of kind=draw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('if (x2 > x1 && y2 > y1) {', 'if (x2 >= x1 && y2 >= y1) {', 'draw_rect_strict')
