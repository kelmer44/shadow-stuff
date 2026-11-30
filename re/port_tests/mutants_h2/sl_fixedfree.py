#!/usr/bin/env python3
"""H2 mutant sl_fixedfree: releasing an actor can free a fixed (hero / scene) resource. Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (animationSlot->anim && animationSlot->animationType == 0 && !_vm->_actors->isAnimationSlotUsed(_animationSlot)) {', 'if (animationSlot->anim && !_vm->_actors->isAnimationSlotUsed(_animationSlot)) {', 'sl_fixedfree', 'actor.cpp')
