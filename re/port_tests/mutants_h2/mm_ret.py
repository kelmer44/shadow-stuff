#!/usr/bin/env python3
"""H2 mutant mm_ret: the main menu always returns 0 (the engine before P098). Mutation check of kind=mainmenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('return 2 - mainMenuStatus;', 'return 0;', 'mm_ret', "comet_gui.cpp")
