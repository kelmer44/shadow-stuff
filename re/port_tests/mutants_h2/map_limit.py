#!/usr/bin/env python3
"""H2 mutant map_limit: the right limit is a clamp instead of test-then-step. Mutation check of kind=map."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tif ((bits & kKeyDirRight) && x < 268)\n\t\tx += 8;', '\tif ((bits & kKeyDirRight) && x + 8 <= 268)\n\t\tx += 8;', 'map_limit', "comet_gui.cpp")
