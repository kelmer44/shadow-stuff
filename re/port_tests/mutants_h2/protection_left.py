#!/usr/bin/env python3
"""H2 mutant protection_left: Left moves the column right. Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if ((bits & kKeyDirDown) && row < 2)
		row++;
	if ((bits & kKeyDirLeft) && column > 0)
		column--;''', '''	if ((bits & kKeyDirDown) && row < 2)
		row++;
	if ((bits & kKeyDirLeft) && column < 2)
		column++;''', 'protection_left', "comet_gui.cpp")
