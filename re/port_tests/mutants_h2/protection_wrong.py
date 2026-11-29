#!/usr/bin/env python3
"""H2 mutant protection_wrong: a right answer does not clear the wrong count. Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		wrong = 0;
		round++;''', '''		round++;''', 'protection_wrong', "comet_gui.cpp")
