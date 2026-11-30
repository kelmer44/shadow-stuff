#!/usr/bin/env python3
"""H2 mutant invdraw_oldtext: the item text is drawn the old way (main text one pixel right, shadow at the origin). Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		_vm->_screen->drawText(itemX + 1, itemY + 1, itemName);
		_vm->_screen->setFontColor(119);
		_vm->_screen->drawText(itemX, itemY, itemName);''', '''		_vm->_screen->drawText(itemX, itemY - 1, itemName);
		_vm->_screen->setFontColor(119);
		_vm->_screen->drawText(itemX + 1, itemY, itemName);''', 'invdraw_oldtext', "comet_gui.cpp")
