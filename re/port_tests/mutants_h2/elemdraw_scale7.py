#!/usr/bin/env python3
"""H2 mutant elemdraw_scale7: the scale keeps one bit too many (>> 7). Mutation check of kind=elemdraw (run on elemscaled.cases)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''ay = (int16)((ay * scale) >> 8);''', '''ay = (int16)((ay * scale) >> 7);''', 'elemdraw_scale7', "resource.cpp")
