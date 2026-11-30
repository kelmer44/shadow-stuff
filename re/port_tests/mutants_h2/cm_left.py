#!/usr/bin/env python3
"""H2 mutant cm_left: the row box starts one pixel to the right. Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('dialogItem.rect.x = _textX - 4;', 'dialogItem.rect.x = _textX - 3;', 'cm_left', "dialog.cpp")
