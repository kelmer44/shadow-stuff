#!/usr/bin/env python3
"""H2 mutant sl_purgeused: a full table frees the slots that actors are using. Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_animationSlots[slotIndex].anim && _animationSlots[slotIndex].animationType == 0 && !_vm->_actors->isAnimationSlotUsed(slotIndex)) {', 'if (_animationSlots[slotIndex].anim && _animationSlots[slotIndex].animationType == 0) {', 'sl_purgeused', 'animationmgr.cpp')
