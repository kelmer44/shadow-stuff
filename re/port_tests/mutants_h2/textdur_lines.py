#!/usr/bin/env python3
"""H2 mutant textdur_lines: the minimum is applied once at the end instead of after every line. Mutation check of kind=textdur."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('		if (duration < minimum)\n			duration = minimum;\n	}\n', '	}\n	if (duration < minimum)\n		duration = minimum;\n', 'textdur_lines', "talktext.cpp")
