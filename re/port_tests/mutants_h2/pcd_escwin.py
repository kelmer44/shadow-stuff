#!/usr/bin/env python3
"""H2 mutant pcd_escwin: Esc / the right button does not turn a noticed win into 0. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (key == 1)
		status = 1;
	// A slide''', '''	if (key == 1 && status != 2)
		status = 1;
	// A slide''', 'pcd_escwin', "comet_gui.cpp")
