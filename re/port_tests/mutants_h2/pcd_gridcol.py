#!/usr/bin/env python3
"""H2 mutant pcd_gridcol: the grid column is read from x - 120. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''column = (pointerX - 119) / 24 + 1;''', '''column = (pointerX - 120) / 24 + 1;''', 'pcd_gridcol', "comet_gui.cpp")
