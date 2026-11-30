#!/usr/bin/env python3
"""H2 mutant initsav_slotfree: an empty far pointer still counts as a used animation slot. Mutation check of kind=initsav."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''bool used = READ_LE_UINT32(r + 2) != 0;''', '''bool used = true;''', 'initsav_slotfree', "saveload.cpp")
