#!/usr/bin/env python3
"""H2 mutant popup_tab: Tab leaves the popup on the floppy. Mutation check of kind=popup."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\treturn floppy ? kCBANone : kCBAExit;', '\t\treturn kCBAExit;', 'popup_tab', "comet_gui.cpp")
