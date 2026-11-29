#!/usr/bin/env python3
"""H2 mutant protection_answercell: the answer cell shows a random reference instead of the asked one. Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''				letter = grid.letter;
				number = grid.number;''', '''				letter = grid.letter ^ 0;
				number = grid.number == 0 ? 1 : grid.number - 1;''', 'protection_answercell', "comet_gui.cpp")
