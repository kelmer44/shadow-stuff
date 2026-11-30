#!/usr/bin/env python3
"""H2 mutant sl_order: the actor's old resource is released after the new one is requested (the engine before P096). Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tscript->actor()->unloadSprite();\n\tint animationSlot = _vm->_animationMan->getAnimationResource(_vm->_animationType, fileIndex);', '\tint animationSlot = _vm->_animationMan->getAnimationResource(_vm->_animationType, fileIndex);', 'sl_order', 'script.cpp')
