#!/usr/bin/env python3
"""Mutant 'draw_plot': putPixel accepts one column too many on the right (x == window edge + 1; on the full screen that wraps to the next row). Mutation check of kind=draw, plot cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("if (x >= WINDOW_X1 && x <= WINDOW_X2 && y >= WINDOW_Y1 && y <= WINDOW_Y2)\n\t\t*(byte*)getBasePtr(x, y) = color;", "if (x >= WINDOW_X1 && x <= WINDOW_X2 + 1 && y >= WINDOW_Y1 && y <= WINDOW_Y2)\n\t\t*(byte*)getBasePtr(x, y) = color;", 'putPixel')
