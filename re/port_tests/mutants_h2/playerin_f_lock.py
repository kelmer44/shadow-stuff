#!/usr/bin/env python3
"""H2 mutant playerin_f_lock: the space bit ignores the input lock. Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('return _spaceDown && !isCurrentArrowKeyDirectionBlocked() && !_vm->_dialog->isRunning();', 'return _spaceDown && !_vm->_dialog->isRunning();', 'playerin_f_lock', "input.cpp")
