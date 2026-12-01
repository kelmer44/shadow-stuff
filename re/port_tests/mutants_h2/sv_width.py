#!/usr/bin/env python3
"""H2 mutant sv_width: letters are accepted up to a width of 130 instead of 128. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("if (description.size() < 29 && width < 128)\n\t\t\t\tdescription += (char)('A'", "if (description.size() < 29 && width < 130)\n\t\t\t\tdescription += (char)('A'", 'sv_width', "comet_gui.cpp")
