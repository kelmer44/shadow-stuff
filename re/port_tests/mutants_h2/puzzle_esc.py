#!/usr/bin/env python3
"""H2 mutant puzzle_esc: a solved board survives Esc (the original lets Esc win). Mutation check of kind=puzzle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tif (lastKey == Common::KEYCODE_ESCAPE)\n\t\tstatus = 1;', '\tif (lastKey == Common::KEYCODE_ESCAPE && status == 0)\n\t\tstatus = 1;', 'puzzle_esc', "comet_gui.cpp")
