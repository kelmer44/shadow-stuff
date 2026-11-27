#!/usr/bin/env python3
"""Mutant 'font_clipleft': FontResource clips the left edge one pixel too late (column -1 is written, into the previous row). Mutation check of kind=font."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("px >= 0 && px < 320", "px >= -1 && px < 320", 'font_clipleft', 'resource.cpp')
