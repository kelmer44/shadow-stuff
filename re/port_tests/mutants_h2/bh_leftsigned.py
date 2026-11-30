#!/usr/bin/env python3
"""H2 mutant bh_leftsigned: the left edge keeps its sign (the old behaviour: a negative edge blocks). Mutation check of kind=blockhit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''rect.left = (blockingRect.left & 0xFF) * 2;''', '''rect.left = blockingRect.left * 2;''', 'bh_leftsigned', "scene.cpp")
