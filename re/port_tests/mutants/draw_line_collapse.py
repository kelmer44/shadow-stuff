#!/usr/bin/env python3
"""Mutant 'draw_line_collapse': a line that the clipping collapses to one point is drawn as that point. Mutation check of kind=draw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('if (dx == 0 && dy == 0)\n\t\treturn;\n\tint stepY', 'if (false)\n\t\treturn;\n\tint stepY', 'draw_line_collapse')
