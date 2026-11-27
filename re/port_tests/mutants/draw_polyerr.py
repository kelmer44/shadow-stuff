#!/usr/bin/env python3
"""Mutant 'draw_polyerr': the polygon edge walker starts with error 0 instead of half the height. Mutation check of kind=draw, polygon cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("err = currY / 2;\n\t\t\tfor (int y = 0; y < currY; y++) {\n\t\t\t\terr += newX;", "err = 0;\n\t\t\tfor (int y = 0; y < currY; y++) {\n\t\t\t\terr += newX;", 'polygon edge error')
