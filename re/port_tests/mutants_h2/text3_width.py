#!/usr/bin/env python3
"""H2 mutant text3_width: a space counts 2 in the text width instead of 3. Mutation check of kind=text3."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("textWidth += 3;", "textWidth += 2;", "text3_width", "resource.cpp")
