#!/usr/bin/env python3
"""H2 mutant quitcd_enterno: Enter on the no button does not answer no. Mutation check of kind=quitcd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''(key == Common::KEYCODE_RETURN && selected == 1))
		return kNo;''', '''false)
		return kNo;''', 'quitcd_enterno', "comet_gui.cpp")
