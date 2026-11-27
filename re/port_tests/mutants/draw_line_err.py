#!/usr/bin/env python3
"""Mutant 'draw_line_err': the line error starts at 0 instead of half the length (major axis x). Mutation check of kind=draw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('int err = dx >> 1;', 'int err = 0;', 'draw_line_err')
