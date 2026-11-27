#!/usr/bin/env python3
"""H2 mutant portrait_range: voice-over animation 0..2 instead of 1..3 (the engine before the P037 fix). Mutation check of kind=portrait."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""randomValue(3) + 1;""", """randomValue(3);""", "portrait_range", "talktext.cpp")
