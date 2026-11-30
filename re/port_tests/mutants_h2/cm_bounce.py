#!/usr/bin/env python3
"""H2 mutant cm_bounce: the colour animation turns at 21 instead of 22. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('} else if (_textColor < 22) {', '} else if (_textColor < 21) {', 'cm_bounce', "dialog.cpp")
