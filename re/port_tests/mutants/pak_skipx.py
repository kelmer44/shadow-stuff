#!/usr/bin/env python3
"""Mutant 'pak_skipx': the extension block is skipped by X bytes instead of X-4 (the dword itself is already read). Mutation check of kind=pak."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch("fd.seek(headerSize - 4, SEEK_CUR);", "fd.seek(headerSize, SEEK_CUR);", 'extension skip', 'resourcemgr.cpp')
