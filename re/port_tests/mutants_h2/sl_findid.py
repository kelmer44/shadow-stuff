#!/usr/bin/env python3
"""H2 mutant sl_findid: a request matches a slot of the same kind whatever the file. Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_animationSlots[slotIndex].animationType == animationType && _animationSlots[slotIndex].fileIndex == fileIndex)', 'if (_animationSlots[slotIndex].animationType == animationType)', 'sl_findid', 'animationmgr.cpp')
