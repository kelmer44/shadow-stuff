#!/usr/bin/env python3
"""H2 mutant scriptop_near: the proximity box of an actor is one pixel wider on the right. Mutation check of kind=scriptop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("_x + areaWidth / 2", "_x + areaWidth / 2 + 1", "scriptop_near", "actor.cpp")
