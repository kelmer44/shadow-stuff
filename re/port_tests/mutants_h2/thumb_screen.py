#!/usr/bin/env python3
"""H2 mutant thumb_screen: the save thumbnail is taken from the screen even while the game's menus are open (the engine before the Step 186 fix). Check: the thumbnail of a save made from the menu in kind=corun shows the menu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("if (gameScreen) {", "if (false && gameScreen) {", "thumb_screen", "saveload.cpp")
