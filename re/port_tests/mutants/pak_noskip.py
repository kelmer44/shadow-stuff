#!/usr/bin/env python3
"""Mutant 'pak_noskip': the extension block is not skipped at all (the behaviour before the P003 fix). Mutation check of kind=pak."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("if (headerSize > 4)\n\t\tfd.seek(headerSize - 4, SEEK_CUR);", "", 'extension skip', 'resourcemgr.cpp')
