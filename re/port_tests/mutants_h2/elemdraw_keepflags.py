#!/usr/bin/env python3
"""H2 mutant elemdraw_keepflags: nested elements and bitmaps of a scaled draw keep the parent's flags. Mutation check of kind=elemdraw (run on elemscaled.cases)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (scaled)
		parentFlags = 0;''', '''	if (false)
		parentFlags = 0;''', 'elemdraw_keepflags', "resource.cpp")
