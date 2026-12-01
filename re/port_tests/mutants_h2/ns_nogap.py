#!/usr/bin/env python3
"""H2 mutant ns_nogap: the second and later pieces lose their last 100 samples. Mutation check of kind narstream."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('out += blockSize - 2;', 'out += blockSize - 2 - (piece ? 100 : 0);', 'ns_nogap', "resource.cpp")
