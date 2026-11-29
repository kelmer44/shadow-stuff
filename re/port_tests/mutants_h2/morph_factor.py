#!/usr/bin/env python3
"""H2 mutant morph_factor: the blend is the length of the morph, not its progress (the engine before the fix). Mutation check of kind=morph."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''((interpolationStep << 8) & 0xFFFF) / MAX<int>(maxInterpolationStep, 1)''', '''MAX<int>(maxInterpolationStep, 1)''', 'morph_factor', "screen.cpp")
