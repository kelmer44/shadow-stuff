#!/usr/bin/env python3
"""H2 mutant pcd_nowin: the win is never noticed (the solved test is gone). Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (isSolvedBoard(tiles))
		status = 2;
	int key = 0;''', '''	int key = 0;''', 'pcd_nowin', "comet_gui.cpp")
