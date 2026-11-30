#!/usr/bin/env python3
"""H2 mutant sl_hold: an actor in slot 0 never releases it. Mutation check of kind=slots."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_animationSlot != -1) {\n\t\t// TODO Refactor; Try not to access _vm->_actors', 'if (_animationSlot > 0) {\n\t\t// TODO Refactor; Try not to access _vm->_actors', 'sl_hold', 'actor.cpp')
