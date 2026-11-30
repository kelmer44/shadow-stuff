#!/usr/bin/env python3
"""H2 mutant bh_topsigned: the top edge keeps its sign. Mutation check of kind=blockhit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''rect.top = blockingRect.top & 0xFF;''', '''rect.top = blockingRect.top;''', 'bh_topsigned', "scene.cpp")
