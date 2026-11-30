#!/usr/bin/env python3
"""H2 mutant cm_unsel: unselected rows animated-colour base 23 instead of 22. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('color1 = _vm->_actors->getActor(0)->_textColor == 25 ? 22 : _vm->_actors->getActor(0)->_textColor;', 'color1 = _vm->_actors->getActor(0)->_textColor == 25 ? 23 : _vm->_actors->getActor(0)->_textColor;', 'cm_unsel', "dialog.cpp")
