#!/usr/bin/env python3
"""H2 mutant puzzle_onebit: one direction bit per frame (the engine before F023: a diagonal moves only vertically). Mutation check of kind=puzzle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tif ((bits & kKeyDirDown) && row < 5)\n\t\trow++;', '\tif (!(bits & kKeyDirUp) && (bits & kKeyDirDown) && row < 5)\n\t\trow++;', 'puzzle_onebit', "comet_gui.cpp")
