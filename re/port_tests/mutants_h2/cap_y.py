#!/usr/bin/env python3
"""H2 mutant cap_y: the caption is one row lower. Mutation check of kind=caption."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''180, text, 7, 0);''', '''181, text, 7, 0);''', 'cap_y', "shadow.cpp")
