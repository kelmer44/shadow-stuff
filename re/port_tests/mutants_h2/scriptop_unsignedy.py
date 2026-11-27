#!/usr/bin/env python3
"""H2 mutant scriptop_unsignedy: op 0x11 reads the y offset as an unsigned byte. Mutation check of kind=scriptop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("int16 deltaY = (int8)script->readByte();", "int16 deltaY = script->readByte();", "scriptop_unsignedy", "script.cpp")
