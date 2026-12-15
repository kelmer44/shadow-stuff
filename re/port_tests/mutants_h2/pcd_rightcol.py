#!/usr/bin/env python3
"""H2 mutant pcd_rightcol: the selection cannot move right into column 5. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if ((bits & kKeyDirRight) && column < 5) {''', '''if ((bits & kKeyDirRight) && column < 4) {''', 'pcd_rightcol', "comet_gui.cpp")
