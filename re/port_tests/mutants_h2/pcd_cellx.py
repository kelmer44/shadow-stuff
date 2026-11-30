#!/usr/bin/env python3
"""H2 mutant pcd_cellx: the pointer goes one pixel left of the grid cell's place after a key. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''pointerX = (column - 1) * 24 + 130;''', '''pointerX = (column - 1) * 24 + 129;''', 'pcd_cellx', "comet_gui.cpp")
