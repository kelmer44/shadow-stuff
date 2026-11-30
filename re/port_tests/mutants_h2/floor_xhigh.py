#!/usr/bin/env python3
"""H2 mutant floor_xhigh: the vertical segment's x is off by one in the final byte. Mutation check of kind=floor."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			errorY = x1;''', '''			errorY = x1 + 1;''', 'floor_xhigh', "scene.cpp")
