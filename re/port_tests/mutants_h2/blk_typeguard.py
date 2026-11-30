#!/usr/bin/env python3
"""H2 mutant blk_typeguard: every piece type gets a width from the element table (the old behaviour). Mutation check of kind=blockrects."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	byte elemWidth = 0, elemHeight = 0;
	if (_cmd == 0) {''', '''	byte elemWidth = 0, elemHeight = 0;
	if (true) {''', 'blk_typeguard', "resource.cpp")
