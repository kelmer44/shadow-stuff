#!/usr/bin/env python3
"""H2 mutant optrows_enter6: Enter only closes the screen on row 5, not on the OK button's row 6. Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('o.row >= kCdRowOk)\n\t\tstatus = kOptionsAccept;', 'o.row == kCdRowOk)\n\t\tstatus = kOptionsAccept;', 'optrows_enter6', "comet_gui.cpp")
