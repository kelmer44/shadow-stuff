#!/usr/bin/env python3
"""H2 mutant protection_clamp: the selection can leave the grid at the bottom. Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if ((bits & kKeyDirDown) && row < 2)''', '''	if ((bits & kKeyDirDown) && row < 3)''', 'protection_clamp', "comet_gui.cpp")
