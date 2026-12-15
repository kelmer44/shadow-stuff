#!/usr/bin/env python3
"""H2 mutant options_wrap: Down does not wrap from the last row. Mutation check of kind=options."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tif (o.row < kRowLanguage)\n\t\t\to.row++;\n\t\telse\n\t\t\to.row = 0;', '\t\tif (o.row < kRowLanguage)\n\t\t\to.row++;', 'options_wrap', 'comet_gui.cpp')
