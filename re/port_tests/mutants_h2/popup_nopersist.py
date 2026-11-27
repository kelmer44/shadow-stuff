#!/usr/bin/env python3
"""H2 mutant popup_nopersist: a verb key does not become the highlighted verb (the engine before F019). Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tif (verb != kCBANone)\n\t\tselectedItem = verb;', '', 'popup_nopersist', "comet_gui.cpp")
