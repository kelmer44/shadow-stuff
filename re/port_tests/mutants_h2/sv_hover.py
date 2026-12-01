#!/usr/bin/env python3
"""H2 mutant sv_hover: the load screen reacts to the pointer over an empty row. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('mouseSelectedItem = (pointerRow != -1 && (_asSaveMenu || _savegames[pointerRow].description.size() > 0)) ? pointerRow : -1;', 'mouseSelectedItem = pointerRow;', 'sv_hover', "comet_gui.cpp")
