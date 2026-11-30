#!/usr/bin/env python3
"""H2 mutant blk_narrow: pieces one or more pixels wide make a rectangle, not only two or more. Mutation check of kind=blockrects."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (elemWidth / 2 > 0) {''', '''if (elemWidth > 0) {''', 'blk_narrow', "resource.cpp")
