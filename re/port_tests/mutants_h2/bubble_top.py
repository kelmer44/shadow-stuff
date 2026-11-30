#!/usr/bin/env python3
"""H2 mutant bubble_top: a box above the screen is only clipped at the top, not moved down whole. Mutation check of kind=bubble."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('height = y2 - y1;\n\t\ty1 = 0;\n\t\ty2 = height + y1;', 'y1 = 0;', 'bubble_top', "shadow.cpp")
