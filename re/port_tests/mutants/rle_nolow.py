#!/usr/bin/env python3
"""Mutant 'rle_nolow': the bitmap run fill has no lower bound (writes before the start of the screen). Mutation check of kind=rle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("if (o >= 0 && o < 320 * 200)", "if (o < 320 * 200)", 'rle_nolow', needs='P005')
