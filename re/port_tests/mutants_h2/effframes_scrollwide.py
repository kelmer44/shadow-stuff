#!/usr/bin/env python3
"""H2 mutant effframes_scrollwide: the scroll transition strips are 32 wide: 10 strips instead of 8. Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''const int kScrollStripWidth = 40;''', '''const int kScrollStripWidth = 32;''', 'effframes_scrollwide', "screen.cpp")
