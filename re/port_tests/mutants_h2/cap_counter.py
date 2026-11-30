#!/usr/bin/env python3
"""H2 mutant cap_counter: the caption counts two ticks at a time. Mutation check of kind=caption."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''text, 7, 0);
	_scriptVars[11]++;''', '''text, 7, 0);
	_scriptVars[11] += 2;''', 'cap_counter', "shadow.cpp")
