#!/usr/bin/env python3
"""H2 mutant screenfx_dissolvecount: the dissolve copies one byte too few per phase. Mutation check of kind=screenfx."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''for (int i = 0; i < 9142; i++)''', '''for (int i = 0; i < 9141; i++)''', 'screenfx_dissolvecount', "screen.cpp")
