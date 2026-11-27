#!/usr/bin/env python3
"""H2 mutant popup_map: the floppy popup has no journal key (the CD's rule). Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tcase Common::KEYCODE_i:\n\t\tif (floppy)', '\tcase Common::KEYCODE_i:\n\t\tif (!floppy)', 'popup_map', "comet_gui.cpp")
