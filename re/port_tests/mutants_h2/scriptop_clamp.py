#!/usr/bin/env python3
"""H2 mutant scriptop_clamp: the left clamp of the walk destination (Scene::superFilterWalkDestXY) is deltaX instead of deltaX + 1. Mutation check of kind=scriptop."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("superFilterWalkDestXY(int &x, int &y, int deltaX, int deltaY) {\n\n\tif (x - deltaX < 0)\n\t\tx = deltaX + 1;",
      "superFilterWalkDestXY(int &x, int &y, int deltaX, int deltaY) {\n\n\tif (x - deltaX < 0)\n\t\tx = deltaX;", "scriptop_clamp", "scene.cpp")
