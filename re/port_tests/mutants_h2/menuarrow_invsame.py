#!/usr/bin/env python3
"""H2 mutant menuarrow_invsame: the inventory shift is the row distance in the key direction (not the original's pair of rows after the pointer's). Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	newY = y + (down ? rowDistance : -rowDistance);''', '''	newY = y + (down ? 12 : -12); (void)rowDistance;''', 'menuarrow_invsame', "comet_gui.cpp")
