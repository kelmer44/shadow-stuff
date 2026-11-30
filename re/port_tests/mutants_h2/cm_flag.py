#!/usr/bin/env python3
"""H2 mutant cm_flag: the colour flag tested on bit 1 instead of bit 0. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('} else if (_vm->_textColorFlag & 1) {', '} else if (_vm->_textColorFlag & 2) {', 'cm_flag', "dialog.cpp")
