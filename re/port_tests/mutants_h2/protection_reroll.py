#!/usr/bin/env python3
"""H2 mutant protection_reroll: the answer cell is not re-rolled when it equals the asked reference (the random stream goes out of step). Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			} while (letter == grid.letter && number == grid.number);''', '''			} while (false);''', 'protection_reroll', "comet_gui.cpp")
