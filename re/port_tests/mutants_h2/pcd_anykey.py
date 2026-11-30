#!/usr/bin/env python3
"""H2 mutant pcd_anykey: any key slides, not only Enter. Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''lastKey == Common::KEYCODE_ESCAPE ? 1 : lastKey == Common::KEYCODE_RETURN ? 0x1C : 0;''', '''lastKey == Common::KEYCODE_ESCAPE ? 1 : lastKey != Common::KEYCODE_INVALID ? 0x1C : 0;''', 'pcd_anykey', "comet_gui.cpp")
