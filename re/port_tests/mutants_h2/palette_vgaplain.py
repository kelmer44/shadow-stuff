#!/usr/bin/env python3
"""H2 mutant palette_vgaplain: the 6 bits are not expanded to 8 (the low bits stay 0). Mutation check of kind=palette."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''dest[i] = (value << 2) | (value >> 4);''', '''dest[i] = value << 2;''', 'palette_vgaplain', "screen.cpp")
