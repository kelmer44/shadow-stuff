#!/usr/bin/env python3
"""H2 mutant elemdraw_unmasked: the type-10 index is not masked to 14 bits. Mutation check of kind=elemdraw (run on elemscaled.cases)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''getCel(getArgAsInt16() & 0x3FFF)''', '''getCel(getArgAsInt16())''', 'elemdraw_unmasked', "resource.cpp")
