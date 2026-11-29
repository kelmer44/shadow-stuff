#!/usr/bin/env python3
"""H2 mutant quitcd_italian: Italian uses the floppy's yes key (O). Mutation check of kind=quitcd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''Common::KEYCODE_j, Common::KEYCODE_s };''', '''Common::KEYCODE_j, Common::KEYCODE_o };''', 'quitcd_italian', "comet_gui.cpp")
