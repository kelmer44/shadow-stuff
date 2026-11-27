#!/usr/bin/env python3
"""H2 mutant playerin_click: the arrow clause also on the CD (before the P036 fix). Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""(_vm->isFloppy() && !isCurrentArrowKeyDirectionBlocked()""", """(!isCurrentArrowKeyDirectionBlocked()""", "playerin_click", "input.cpp")
