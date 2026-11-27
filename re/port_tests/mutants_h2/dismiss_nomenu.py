#!/usr/bin/env python3
"""H2 mutant dismiss_nomenu: Enter does not close a choice menu. Mutation check of kind=dismiss."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tif (_vm->_dialog->isRunning())\n\t\t\t_vm->_dialog->stop();\n\t} else {', '\t} else {', 'dismiss_nomenu', "talktext.cpp")
