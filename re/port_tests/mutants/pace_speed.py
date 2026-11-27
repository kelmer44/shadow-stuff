#!/usr/bin/env python3
"""Mutant 'pace_speed': the game tick length uses 35 / (gameSpeed + 7) timer interrupts. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("return 35 / (gameSpeed + 8);", "return 35 / (gameSpeed + 7);", 'pace_speed')
