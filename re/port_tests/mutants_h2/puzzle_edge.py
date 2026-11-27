#!/usr/bin/env python3
"""H2 mutant puzzle_edge: the top edge includes the corner. Mutation check of kind=puzzle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('} else if (row == 0 && column >= 1 && column <= 4) {', '} else if (row == 0 && column >= 0 && column <= 4) {', 'puzzle_edge', "comet_gui.cpp")
