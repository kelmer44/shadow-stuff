#!/usr/bin/env python3
"""H2 mutant puzzle_solved: transposed solved formula. Mutation check of kind=puzzle."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('tiles[columnIndex][rowIndex] == (rowIndex - 1) * 4 + (columnIndex - 1)', 'tiles[columnIndex][rowIndex] == (columnIndex - 1) * 4 + (rowIndex - 1)', 'puzzle_solved', "comet_gui.cpp")
