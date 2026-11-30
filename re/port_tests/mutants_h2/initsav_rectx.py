#!/usr/bin/env python3
"""H2 mutant initsav_rectx: blocking rectangle x bytes are not doubled. Mutation check of kind=initsav."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''addBlockingRect(row[0] * 2, row[1], row[2] * 2, row[3]);''', '''addBlockingRect(row[0], row[1], row[2], row[3]);''', 'initsav_rectx', "scene.cpp")
