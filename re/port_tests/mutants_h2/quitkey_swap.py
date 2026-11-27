#!/usr/bin/env python3
"""H2 mutant quitkey_swap: English uses the Spanish key. Mutation check of kind=quitkey."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::EN_ANY:\n\t\treturn keyCode == Common::KEYCODE_y;', '\tcase Common::EN_ANY:\n\t\treturn keyCode == Common::KEYCODE_s;', 'quitkey_swap', "comet_gui.cpp")
