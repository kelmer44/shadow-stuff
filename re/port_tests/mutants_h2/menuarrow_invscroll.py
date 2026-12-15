#!/usr/bin/env python3
"""H2 mutant menuarrow_invscroll: the inventory moves the pointer even when the list scrolls instead. Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (!canMoveSelectionOnPage(down, selected, first, itemCount))
		return false;
	const int row''', '''	const int row''', 'menuarrow_invscroll', "comet_gui.cpp")
