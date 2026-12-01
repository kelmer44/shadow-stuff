#!/usr/bin/env python3
"""H2 mutant inv_norepeat: the inventory waits for the key to be released after every action (no key repeat). Mutation check of kind inventory.
Works on the engine with and without the click quirk patch (P099): the line it changes differs."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
src = (Path(sys.argv[1]) / "comet_gui.cpp").read_text()
if "inventoryAction == kIANone) {" in src:
    patch('if (inventoryAction == kIANone) {', 'if (true) {', 'inv_norepeat', "comet_gui.cpp")
else:
    patch('if (key != Common::KEYCODE_DOWN && key != Common::KEYCODE_UP)\n\t\t\t_vm->_input->waitForKeys();', '_vm->_input->waitForKeys();', 'inv_norepeat', "comet_gui.cpp")
