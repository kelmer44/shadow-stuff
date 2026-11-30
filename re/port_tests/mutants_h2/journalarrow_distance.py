#!/usr/bin/env python3
"""H2 mutant journalarrow_distance: the jump is 0x70 pixels. Mutation check of kind=journalarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		return 0x72;''', '''		return 0x70;''', 'journalarrow_distance', "comet_gui.cpp")
