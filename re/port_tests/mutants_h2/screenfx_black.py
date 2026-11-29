#!/usr/bin/env python3
"""H2 mutant screenfx_black: the two last rows of the 3x zoom are not blanked. Mutation check of kind=screenfx."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''memset(destRow, 0, 320);''', '''(void)destRow;''', 'screenfx_black', "screen.cpp")
