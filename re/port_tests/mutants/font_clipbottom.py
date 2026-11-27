#!/usr/bin/env python3
"""Mutant 'font_clipbottom': FontResource clips the bottom edge one row too late (row 200 is written). Mutation check of kind=font."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("py < 200", "py <= 200", 'font_clipbottom', 'resource.cpp')
