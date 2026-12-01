#!/usr/bin/env python3
"""H2 mutant ew_pass29: 29 passes instead of 30. Mutation check of kind exitwipe."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''pass < 30''', '''pass < 29''', 'ew_pass29', "shadow.cpp")
