#!/usr/bin/env python3
"""H2 mutant effframes_dissolveone: the dissolve waits one retrace before each phase instead of two. Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		_vm->syncUpdate(false);
		_vm->syncUpdate(false);
		dissolvePhase''', '''		_vm->syncUpdate(false);
		dissolvePhase''', 'effframes_dissolveone', "screen.cpp")
