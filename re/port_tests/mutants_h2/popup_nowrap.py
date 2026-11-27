#!/usr/bin/env python3
"""H2 mutant popup_nowrap: the highlight stops at the ends instead of wrapping. Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\treturn (selectedItem + direction + 7) % 7;', '\treturn selectedItem + direction < 0 ? 0 : selectedItem + direction > 6 ? 6 : selectedItem + direction;', 'popup_nowrap', "comet_gui.cpp")
