#!/usr/bin/env python3
"""H2 mutant bubble_noleft: a box left of the screen is clipped, not moved right whole. Mutation check of kind=bubble."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (x1 < 0) {\n\t\tx2 -= x1;\n\t\tx1 = 0;\n\t}', 'if (x1 < 0) {\n\t\tx1 = 0;\n\t}', 'bubble_noleft', "shadow.cpp")
