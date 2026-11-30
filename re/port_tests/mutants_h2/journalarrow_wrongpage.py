#!/usr/bin/env python3
"""H2 mutant journalarrow_wrongpage: Left moves the pointer from the left page. Mutation check of kind=journalarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (!nextPage && page == kBANextPage)
		return -0x72;''', '''	if (!nextPage && page == kBAPrevPage)
		return -0x72;''', 'journalarrow_wrongpage', "comet_gui.cpp")
