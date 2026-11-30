#!/usr/bin/env python3
"""H1 mutant dotted_noswap: the dotted line keeps its ends in the given order. Mutation check of kind=draw, primitive dotted."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('''void CometSurface::drawDottedLine(int x1, int y1, int x2, int y2, int color) {
	if (x1 > x2) {''', '''void CometSurface::drawDottedLine(int x1, int y1, int x2, int y2, int color) {
	if (false) {''', 'dotted_noswap', needs='the parked dotted-line patch (re/pending_engine/dotted_line_P022.patch)')
