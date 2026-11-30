#!/usr/bin/env python3
"""H2 mutant invdraw_wrap: the frame colour wraps at 95. Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (_selectionColor >= 96)
			_selectionColor = 80;''', '''if (_selectionColor >= 95)
			_selectionColor = 80;''', 'invdraw_wrap', "comet_gui.cpp")
