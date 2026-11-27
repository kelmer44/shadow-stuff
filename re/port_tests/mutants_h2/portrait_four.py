#!/usr/bin/env python3
"""H2 mutant portrait_four: mode 0 picks among three animations. Mutation check of kind=portrait."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""_vm->randomValue(4);""", """_vm->randomValue(3);""", "portrait_four", "talktext.cpp")
