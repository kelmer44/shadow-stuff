#!/usr/bin/env python3
"""H2 mutant language_anyavail: unavailable languages are not skipped. Mutation check of kind=language."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		if (available[next])''', '''		if (true)''', 'language_anyavail', "comet_gui.cpp")
