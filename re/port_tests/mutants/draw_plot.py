#!/usr/bin/env python3
"""Mutant 'draw_plot': putPixel accepts x == 320 (wraps to the start of the next row). Mutation check of kind=draw, plot cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("if (x >= 0 && x < 320 && y >= 0 && y < 200)\n\t\t*(byte*)getBasePtr(x, y) = color;", "if (x >= 0 && x <= 320 && y >= 0 && y < 200)\n\t\t*(byte*)getBasePtr(x, y) = color;", 'putPixel')
