#!/usr/bin/env python3
"""H2 mutant optrows_down6: Down from the OK button goes to row 7 instead of round to row 0. Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\to.row = o.row < kCdRowOk ? o.row + 1 : 0;', '\t\to.row = o.row < kCdOkButton ? o.row + 1 : 0;', 'optrows_down6', "comet_gui.cpp")
