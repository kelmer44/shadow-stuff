#!/usr/bin/env python3
"""H2 mutant menuarrow_anywhere: the main menu moves the pointer even when it is not on the selected entry. Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (rectIdAt(mainMenuRects, 4, x, y, -1) != selected)
		return false;''', '''	(void)selected;''', 'menuarrow_anywhere', "comet_gui.cpp")
