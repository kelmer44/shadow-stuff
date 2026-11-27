#!/usr/bin/env python3
"""Mutant 'poly_noguard': the polygon edge walk writes its left/right edge table without the row bound (the engine before the P005 fix). Mutation check of kind=draw, poly_big cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("if (diRow >= 0 && diRow < 200)\n\t\t\t\tx2dst[diRow] = currX;\n\t\t\tdiRow += dir;\n\t\t\tnewX -= currX;",
      "x2dst[diRow] = currX;\n\t\t\tdiRow += dir;\n\t\t\tnewX -= currX;", 'polygon first edge write', needs='P005')
