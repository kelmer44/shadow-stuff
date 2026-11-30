#!/usr/bin/env python3
"""H2 mutant optrows_nopointer: Down / Up never move the pointer. Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tif (hit != row && hit != row + 30)\n\t\treturn false;\n\tif (down) {', '\treturn false;\n\tif (down) {', 'optrows_nopointer', "comet_gui.cpp")
