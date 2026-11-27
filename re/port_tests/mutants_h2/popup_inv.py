#!/usr/bin/env python3
"""H2 mutant popup_inv: O selects the use verb. Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::KEYCODE_o:\n\t\tverb = kCBAInventory;', '\tcase Common::KEYCODE_o:\n\t\tverb = kCBAUseItem;', 'popup_inv', "comet_gui.cpp")
