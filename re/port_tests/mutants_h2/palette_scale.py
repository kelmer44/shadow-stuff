#!/usr/bin/env python3
"""H2 mutant palette_scale: the brightness scale shifts by 7. Mutation check of kind=palette."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''destPal[i] = (sourcePal[i] * value) >> 8;''', '''destPal[i] = (sourcePal[i] * value) >> 7;''', 'palette_scale', "screen.cpp")
