#!/usr/bin/env python3
"""H2 mutant text3_left: the left clamp of centred text is 2 instead of 3. Mutation check of kind=text3."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("if (textX < 3)", "if (textX < 2)", "text3_left", "screen.cpp")
