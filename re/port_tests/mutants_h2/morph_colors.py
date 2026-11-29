#!/usr/bin/env python3
"""H2 mutant morph_colors: the second element's colours are never used. Mutation check of kind=morph."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''commandCount - commandIndex < threshold''', '''false''', 'morph_colors', "graphics.cpp")
