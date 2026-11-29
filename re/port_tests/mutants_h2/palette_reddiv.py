#!/usr/bin/env python3
"""H2 mutant palette_reddiv: the red channel is divided with truncation again. Mutation check of kind=palette."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''((((r + g + b + 100) >> 2) - r) * value >> 4) + r;''', '''((r + g + b + 100) / 4 - r) * value / 16 + r;''', 'palette_reddiv', "screen.cpp")
