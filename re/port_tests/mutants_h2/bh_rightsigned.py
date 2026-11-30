#!/usr/bin/env python3
"""H2 mutant bh_rightsigned: the right edge keeps its sign. Mutation check of kind=blockhit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''rect.right = (blockingRect.right & 0xFF) * 2;''', '''rect.right = blockingRect.right * 2;''', 'bh_rightsigned', "scene.cpp")
