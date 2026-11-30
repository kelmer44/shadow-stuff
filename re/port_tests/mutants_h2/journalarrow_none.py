#!/usr/bin/env python3
"""H2 mutant journalarrow_none: the pointer is never moved (the engine before the fix). Mutation check of kind=journalarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (nextPage && page == kBAPrevPage)
		return 0x72;''', '''	if (false)
		return 0x72;''', 'journalarrow_none', "comet_gui.cpp")
