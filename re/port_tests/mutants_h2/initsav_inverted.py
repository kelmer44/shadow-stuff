#!/usr/bin/env python3
"""H2 mutant initsav_inverted: inverted blocking rows are not disabled (kept unsigned x2). Mutation check of kind=initsav."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (row[0] > row[2] || row[1] > row[3])''', '''if (false)''', 'initsav_inverted', "scene.cpp")
