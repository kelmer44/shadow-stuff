#!/usr/bin/env python3
"""H2 mutant bubble_round: width rounded up one pixel less (a width that is already a multiple of 8 grows no more). Mutation check of kind=bubble."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('x2 += (x2 - x1 + 8) / 8 * 8 - (x2 - x1);', 'x2 += (x2 - x1 + 7) / 8 * 8 - (x2 - x1);', 'bubble_round', "shadow.cpp")
