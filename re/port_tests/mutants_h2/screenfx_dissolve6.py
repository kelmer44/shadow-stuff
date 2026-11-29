#!/usr/bin/env python3
"""H2 mutant screenfx_dissolve6: the dissolve copies every 6th byte (the engine before the fix). Mutation check of kind=screenfx."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''display[phase + 7 * i] = work[phase + 7 * i];''', '''display[phase + 6 * i] = work[phase + 6 * i];''', 'screenfx_dissolve6', "screen.cpp")
