#!/usr/bin/env python3
"""H2 mutant options_speed: the speed row stops at 14. Mutation check of kind=options."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tcase kRowGameSpeed: if (o.speed < 15) o.speed++; break;', '\t\tcase kRowGameSpeed: if (o.speed < 14) o.speed++; break;', 'options_speed', 'comet_gui.cpp')
