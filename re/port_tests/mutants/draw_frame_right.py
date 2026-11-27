#!/usr/bin/env python3
"""Mutant 'draw_frame_right': the right side of the outline is drawn one pixel to the left. Mutation check of kind=draw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('drawLine(x2, y1, x2, y2, color);', 'drawLine(x2 - 1, y1, x2 - 1, y2, color);', 'draw_frame_right')
