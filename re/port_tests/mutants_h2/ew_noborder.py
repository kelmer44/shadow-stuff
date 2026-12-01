#!/usr/bin/env python3
"""H2 mutant ew_noborder: no 0x87 borders. Mutation check of kind exitwipe."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''_screen->drawLine(x1 - 2, y, x1 - 1, y, 0x87);''', '''(void)0;''', 'ew_noborder', "shadow.cpp")
