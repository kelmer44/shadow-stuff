#!/usr/bin/env python3
"""H2 mutant cm_grey: selected row without the colour flag drawn in 158 instead of 159. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('color2 = 159;', 'color2 = 158;', 'cm_grey', "dialog.cpp")
