#!/usr/bin/env python3
"""H2 mutant pcd_clampx: the pointer clamp starts at x 104. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''pointerX = CLIP(mouseX, 103, 231);''', '''pointerX = CLIP(mouseX, 104, 231);''', 'pcd_clampx', "comet_gui.cpp")
