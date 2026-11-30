#!/usr/bin/env python3
"""H2 mutant cap_nostar: the CD caption is centred on the text alone (the old behaviour). Mutation check of kind=caption."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (!isFloppy())
		width += _screen->getTextWidth((const byte *)"*");''', '''	if (false)
		width += _screen->getTextWidth((const byte *)"*");''', 'cap_nostar', "shadow.cpp")
