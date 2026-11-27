#!/usr/bin/env python3
"""H2 mutant popup_enter: Enter does nothing. Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::KEYCODE_RETURN:\n\t\treturn selectedItem;', '\tcase Common::KEYCODE_RETURN:\n\t\treturn kCBANone;', 'popup_enter', "comet_gui.cpp")
