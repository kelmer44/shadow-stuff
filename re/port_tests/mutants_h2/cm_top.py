#!/usr/bin/env python3
"""H2 mutant cm_top: the row box starts one pixel lower. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('dialogItem.rect.y = y - 4 - _vm->_talkText->getTextMaxTextHeight();', 'dialogItem.rect.y = y - 3 - _vm->_talkText->getTextMaxTextHeight();', 'cm_top', "dialog.cpp")
