#!/usr/bin/env python3
"""H2 mutant quitkey_enter: Enter also answers yes. Mutation check of kind=quitkey."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::ES_ESP:\n\t\treturn keyCode == Common::KEYCODE_s;', '\tcase Common::ES_ESP:\n\t\treturn keyCode == Common::KEYCODE_s || keyCode == Common::KEYCODE_RETURN;', 'quitkey_enter', "comet_gui.cpp")
