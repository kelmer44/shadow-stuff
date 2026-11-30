#!/usr/bin/env python3
"""H2 mutant sl_busy: a slot counts as used by any actor that points at it, busy or not. Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_actors[actorIndex]->_animationSlot == animationSlot && _actors[actorIndex]->_life != 0)', 'if (_actors[actorIndex]->_animationSlot == animationSlot)', 'sl_busy', 'actor.cpp')
