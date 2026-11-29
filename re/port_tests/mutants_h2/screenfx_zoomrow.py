#!/usr/bin/env python3
"""H2 mutant screenfx_zoomrow: the zoomed picture is written from row y, not from row 0. Mutation check of kind=screenfx."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''getBasePtr(0, 2 * yc + 0)''', '''getBasePtr(0, y + 2 * yc + 0)''', 'screenfx_zoomrow', "screen.cpp")
