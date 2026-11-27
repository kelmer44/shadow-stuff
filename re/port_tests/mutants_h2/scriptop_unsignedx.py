#!/usr/bin/env python3
"""H2 mutant scriptop_unsignedx: op 0x11 reads the x offset as an unsigned byte (the engine before the P027 fix). Mutation check of kind=scriptop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("int16 deltaX = (int8)script->readByte();", "int16 deltaX = script->readByte();", "scriptop_unsignedx", "script.cpp")
