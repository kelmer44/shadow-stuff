#!/usr/bin/env python3
"""H2 mutant ew_width: span half width t instead of t/2. Mutation check of kind exitwipe."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''centre - t / 2''', '''centre - t''', 'ew_width', "shadow.cpp")
