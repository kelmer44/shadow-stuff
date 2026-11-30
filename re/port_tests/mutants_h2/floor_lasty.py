#!/usr/bin/env python3
"""H2 mutant floor_lasty: a vertical segment leaves the previous y for the final byte (the engine before the fix). Mutation check of kind=floor."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			errorY = x1;''', '''			errorY = errorY;''', 'floor_lasty', "scene.cpp")
