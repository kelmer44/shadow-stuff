#!/usr/bin/env python3
"""H2 mutant palette_vgamask: the VGA keeps the low 6 bits instead of the top 6. Mutation check of kind=palette."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''const byte value = source[i] >> 2;''', '''const byte value = source[i] & 0x3F;''', 'palette_vgamask', "screen.cpp")
