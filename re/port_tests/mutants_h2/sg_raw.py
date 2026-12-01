#!/usr/bin/env python3
"""H2 mutant sg_raw: the gate looks at the raw value, not the options step of 17. Mutation check of kind samplegate."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''if (ConfMan.getInt("sfx_volume") / 17 == 0)''', '''if (ConfMan.getInt("sfx_volume") == 0)''', 'sg_raw', "shadow.cpp")
