#!/usr/bin/env python3
"""H2 mutant invdraw_colour: the item text colour is 118. Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''_vm->_screen->setFontColor(119);
		_vm->_screen->drawText(itemX, itemY, itemName);''', '''_vm->_screen->setFontColor(118);
		_vm->_screen->drawText(itemX, itemY, itemName);''', 'invdraw_colour', "comet_gui.cpp")
