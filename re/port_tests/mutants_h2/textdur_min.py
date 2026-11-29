#!/usr/bin/env python3
"""H2 mutant textdur_min: the floppy's text time minimum is the CD's 100 (the engine before F039). Mutation check of kind=textdur."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('const int minimum = floppy ? 50 : 100;', 'const int minimum = 100;', 'textdur_min', "talktext.cpp")
