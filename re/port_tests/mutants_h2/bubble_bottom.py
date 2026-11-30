#!/usr/bin/env python3
"""H2 mutant bubble_bottom: bottom limit 198 instead of 199. Mutation check of kind=bubble."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('y2 = 199;\n\t\ty1 = y2 - height;', 'y2 = 198;\n\t\ty1 = y2 - height;', 'bubble_bottom', "shadow.cpp")
