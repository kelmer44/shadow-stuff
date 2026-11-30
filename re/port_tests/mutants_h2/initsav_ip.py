#!/usr/bin/env python3
"""H2 mutant initsav_ip: the instruction pointer is not rebased to the script start. Mutation check of kind=initsav."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''script->ip = READ_LE_UINT16(r + 4) - READ_LE_UINT16(r + 0);''', '''script->ip = READ_LE_UINT16(r + 4);''', 'initsav_ip', "saveload.cpp")
