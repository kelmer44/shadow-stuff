#!/usr/bin/env python3
"""Mutant 'draw_polyclip': the polygon is clipped on the right at the exclusive edge instead of the last pixel. Mutation check of kind=draw, polygon cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("clipPolygonRight(&workPoints, _clipX2 - 1);", "clipPolygonRight(&workPoints, _clipX2);", 'polygon right clip')
