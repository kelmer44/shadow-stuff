#!/usr/bin/env python3
"""H2 mutant bubble_right: right limit 320 instead of 319. Mutation check of kind=bubble."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('x1 -= x2 - 319;\n\t\tx2 = 319;', 'x1 -= x2 - 320;\n\t\tx2 = 320;', 'bubble_right', "shadow.cpp")
