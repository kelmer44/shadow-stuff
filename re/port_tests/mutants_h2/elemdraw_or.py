#!/usr/bin/env python3
"""H2 mutant elemdraw_or: a bitmap's own mirror request is ORed with the inherited flags (the engine before the fix). Mutation check of kind=elemdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''celX, celY, parentFlags ^ (_arg2 & 0xA0));''', '''celX, celY, parentFlags | (_arg2 & 0xA0));''', 'elemdraw_or', "resource.cpp")
