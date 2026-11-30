#!/usr/bin/env python3
"""H2 mutant cm_gap: one pixel more between the rows. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\t\ty += 8;\n\t\t} else if', '\t\t\ty += 9;\n\t\t} else if', 'cm_gap', "dialog.cpp")
