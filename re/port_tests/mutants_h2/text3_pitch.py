#!/usr/bin/env python3
"""H2 mutant text3_pitch: the line advance of a text block is 9 instead of 8. Mutation check of kind=text3."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("textY += 8;", "textY += 9;", "text3_pitch", "screen.cpp")
