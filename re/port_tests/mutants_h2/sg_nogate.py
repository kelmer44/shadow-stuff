#!/usr/bin/env python3
"""H2 mutant sg_nogate: the sample is started at volume 0 as well (the old behaviour). Mutation check of kind samplegate."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (ConfMan.getInt("sfx_volume") / 17 == 0)''', '''if (false)''', 'sg_nogate', "shadow.cpp")
