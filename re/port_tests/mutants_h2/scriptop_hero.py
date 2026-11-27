#!/usr/bin/env python3
"""H2 mutant scriptop_hero: op 0x61 tests the hero instead of the script owner (the engine before the P028 fix). Mutation check of kind=scriptop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("isActorNearActor(script->actorIndex, actorIndex, deltaX, deltaY)", "isActorNearActor(0, actorIndex, deltaX, deltaY)", "scriptop_hero", "script.cpp")
