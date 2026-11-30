#!/usr/bin/env python3
"""H2 mutant optrows_hitrow: the second column's rectangle selects its own id as the row (the engine before the fix: ids used as rows). Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\to.row = hit >= 30 ? hit - 30 : hit;', '\t\to.row = hit;', 'optrows_hitrow', "comet_gui.cpp")
