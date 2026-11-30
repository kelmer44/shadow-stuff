#!/usr/bin/env python3
"""H2 mutant bh_strict: the overlap test is strict on the left. Mutation check of kind=blockhit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''return (rect1.left <= rect2.right && rect1.top <= rect2.bottom''', '''return (rect1.left < rect2.right && rect1.top <= rect2.bottom''', 'bh_strict', "shadow.cpp")
