#!/usr/bin/env python3
"""H2 mutant blk_height: the rectangle is one row taller. Mutation check of kind=blockrects."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''blockingRect.top = _points[0].y - (elemHeight / 16 % 4 * 4 + 4);''', '''blockingRect.top = _points[0].y - (elemHeight / 16 % 4 * 4 + 5);''', 'blk_height', "resource.cpp")
