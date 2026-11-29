#!/usr/bin/env python3
"""H2 mutant quitcd_tab: Tab does not switch the button. Mutation check of kind=quitcd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (directionBits == 0 && key != Common::KEYCODE_TAB)''', '''	if (directionBits == 0)''', 'quitcd_tab', "comet_gui.cpp")
