#!/usr/bin/env python3
"""H2 mutant quitkey_italian: Italian answers yes with S (the CD's rule) instead of O. Mutation check of kind=quitkey."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::IT_ITA:\n\t\treturn keyCode == Common::KEYCODE_o;', '\tcase Common::IT_ITA:\n\t\treturn keyCode == Common::KEYCODE_s;', 'quitkey_italian', "comet_gui.cpp")
