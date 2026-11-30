#!/usr/bin/env python3
"""H2 mutant cap_shadow: the caption's shadow is colour 1. Mutation check of kind=caption."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''text, 7, 0);
	_scriptVars[11]++;''', '''text, 7, 1);
	_scriptVars[11]++;''', 'cap_shadow', "shadow.cpp")
