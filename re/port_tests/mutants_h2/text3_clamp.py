#!/usr/bin/env python3
"""H2 mutant text3_clamp: the right clamp of centred text is 317 instead of 316. Mutation check of kind=text3."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("if (tw > 316)", "if (tw > 317)", "text3_clamp", "screen.cpp")
