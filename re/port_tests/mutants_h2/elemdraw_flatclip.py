#!/usr/bin/env python3
"""H2 mutant elemdraw_flatclip: a polygon that clipping flattens onto one row is still filled (from stale edge-table values), the engine before the P093 fix. Mutation check of kind=elemdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		if (minY == maxY) {
			delete workPoints;
			return;
		}
	}

	x1dst = x1buffer;''', '''	}

	x1dst = x1buffer;''', 'elemdraw_flatclip', "graphics.cpp")
