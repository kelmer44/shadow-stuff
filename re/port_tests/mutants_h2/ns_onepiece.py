#!/usr/bin/env python3
"""H2 mutant ns_onepiece: only the first VOC file of a spoken line is played (the old behaviour). Mutation check of kind narstream."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (pieces > 1) {', 'if (false) {', 'ns_onepiece', "resource.cpp")
