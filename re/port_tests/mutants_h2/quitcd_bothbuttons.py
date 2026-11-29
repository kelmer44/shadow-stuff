#!/usr/bin/env python3
"""H2 mutant quitcd_bothbuttons: with both buttons down the left one wins. Mutation check of kind=quitcd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (rightButton) {
		key = Common::KEYCODE_ESCAPE;
	} else if (leftButton) {''', '''	if (rightButton && !leftButton) {
		key = Common::KEYCODE_ESCAPE;
	} else if (leftButton) {''', 'quitcd_bothbuttons', "comet_gui.cpp")
