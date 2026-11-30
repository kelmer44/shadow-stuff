#!/usr/bin/env python3
"""H2 mutant optrows_xclamp: Down does not pull the pointer x into the next row's rectangle. Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\t\tif (r[row + 1].x2 < newX) newX = r[row + 1].x2;\n', '', 'optrows_xclamp', "comet_gui.cpp")
