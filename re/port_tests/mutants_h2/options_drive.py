#!/usr/bin/env python3
"""H2 mutant options_drive: the drive letter stops at Y. Mutation check of kind=options."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tcase kRowDrive: if (o.drive < 25) o.drive++; break;', '\t\tcase kRowDrive: if (o.drive < 24) o.drive++; break;', 'options_drive', 'comet_gui.cpp')
