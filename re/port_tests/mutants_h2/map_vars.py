#!/usr/bin/env python3
"""H2 mutant map_vars: the chapter change is read from a wrong story variable (the engine before F024). Mutation check of kind=map."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tchapterChange = scriptVars[3];', '\tchapterChange = scriptVars[89];', 'map_vars', "comet_gui.cpp")
