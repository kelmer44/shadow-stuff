#!/usr/bin/env python3
"""Mutant 'draw_hline_win': the horizontal line ignores the right edge of the clip window. Mutation check of kind=draw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('x2 = MIN(x2, WINDOW_X2);\n\tif (y < WINDOW_Y1', 'x2 = MIN(x2, 319);\n\tif (y < WINDOW_Y1', 'draw_hline_win')
