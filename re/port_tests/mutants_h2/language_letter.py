#!/usr/bin/env python3
"""H2 mutant language_letter: French uses F as the file letter. Mutation check of kind=language."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	case Common::FR_FRA:
		return 'T';''', '''	case Common::FR_FRA:
		return 'F';''', 'language_letter', "comet.cpp")
