#!/usr/bin/env python3
"""H2 mutant playerin_f_arrowclause: the floppy click flag counts any unblocked arrow state (the engine before F011). Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('return _spaceDown && !isCurrentArrowKeyDirectionBlocked() && !_vm->_dialog->isRunning();', 'return !isCurrentArrowKeyDirectionBlocked() && !_vm->_dialog->isRunning();', 'playerin_f_arrowclause', "input.cpp")
