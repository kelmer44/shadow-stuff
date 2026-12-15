#!/usr/bin/env python3
"""H2 mutant puzzle_dir: the left edge slides the row the wrong way. Mutation check of kind=puzzle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tkind = kEnterSlideRow; index = row; direction = -1;', '\t\tkind = kEnterSlideRow; index = row; direction = 1;', 'puzzle_dir', "comet_gui.cpp")
