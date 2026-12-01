#!/usr/bin/env python3
"""H2 mutant ew_clip: the old exclusive-clip mistake (319). Mutation check of kind exitwipe."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''setClipRect(0, 0, 320, 200);\n\tconst int a''', '''setClipRect(0, 0, 319, 199);\n\tconst int a''', 'ew_clip', "shadow.cpp")
