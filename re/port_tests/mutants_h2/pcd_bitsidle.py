#!/usr/bin/env python3
"""H2 mutant pcd_bitsidle: direction bits alone do not count as an input. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (!left && !right && lastKey == Common::KEYCODE_INVALID && bits == 0)
		return false;
	// The win''', '''if (!left && !right && lastKey == Common::KEYCODE_INVALID)
		return false;
	// The win''', 'pcd_bitsidle', "comet_gui.cpp")
