#!/usr/bin/env python3
"""H2 mutant op_ret0: the CD options screen returns 0 after OK (the old behaviour). Mutation check of kind optloop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('return optionsMenuStatus == kOptionsAccept ? 1 : 0;', 'return 0;', 'op_ret0', "comet_gui.cpp")
