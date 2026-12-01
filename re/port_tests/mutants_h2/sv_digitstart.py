#!/usr/bin/env python3
"""H2 mutant sv_digitstart: a digit, the space or a sign also opens the name editor. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('_vm->_input->getKeyCode() >= Common::KEYCODE_a && _vm->_input->getKeyCode() <= Common::KEYCODE_z) {\n\t\t\t\t\tif (handleEdit', '_vm->_input->getKeyCode() >= Common::KEYCODE_SPACE && _vm->_input->getKeyCode() <= Common::KEYCODE_z) {\n\t\t\t\t\tif (handleEdit', 'sv_digitstart', "comet_gui.cpp")
