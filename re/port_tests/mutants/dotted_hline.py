#!/usr/bin/env python3
"""H1 mutant dotted_hline: a horizontal dotted line is drawn solid. Mutation check of kind=draw, primitive dotted."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('''	if (x1 > x2) {
		SWAP(x1, x2);
		SWAP(y1, y2);
	}
	const int wx1 = WINDOW_X1, wy1 = WINDOW_Y1, wx2 = WINDOW_X2, wy2 = WINDOW_Y2;
	int code1 = lineOutcode(x1, y1, wx1, wy1, wx2, wy2);
	int code2 = lineOutcode(x2, y2, wx1, wy1, wx2, wy2);
	while ((code1 | code2) != 0) {
		if (code1 & code2)
			return;
		const int code = code1 ? code1 : code2;
		const int dx = x2 - x1, dy = y2 - y1;
		int x, y;
		if (code & 8) {
			y = wy2;
			if (dy == 0) return;
			x = (y - y1) * dx / dy + x1;
		} else if (code & 4) {
			y = wy1;
			if (dy == 0) return;
			x = (y - y1) * dx / dy + x1;
		} else if (code & 2) {
			x = wx2;
			if (dx == 0) return;
			y = (x - x1) * dy / dx + y1;
		} else {
			x = wx1;
			if (dx == 0) return;
			y = (x - x1) * dy / dx + y1;
		}
		if (code == code1) {
			x1 = x;
			y1 = y;
			code1 = lineOutcode(x1, y1, wx1, wy1, wx2, wy2);
		} else {
			x2 = x;
			y2 = y;
			code2 = lineOutcode(x2, y2, wx1, wy1, wx2, wy2);
		}
	}
	if (x1 == x2 && y1 == y2)''', '''	if (x1 > x2) {
		SWAP(x1, x2);
		SWAP(y1, y2);
	}
	if (y1 == y2) {
		hLine(x1, y1, x2, color);
		return;
	}
	const int wx1 = WINDOW_X1, wy1 = WINDOW_Y1, wx2 = WINDOW_X2, wy2 = WINDOW_Y2;
	int code1 = lineOutcode(x1, y1, wx1, wy1, wx2, wy2);
	int code2 = lineOutcode(x2, y2, wx1, wy1, wx2, wy2);
	while ((code1 | code2) != 0) {
		if (code1 & code2)
			return;
		const int code = code1 ? code1 : code2;
		const int dx = x2 - x1, dy = y2 - y1;
		int x, y;
		if (code & 8) {
			y = wy2;
			if (dy == 0) return;
			x = (y - y1) * dx / dy + x1;
		} else if (code & 4) {
			y = wy1;
			if (dy == 0) return;
			x = (y - y1) * dx / dy + x1;
		} else if (code & 2) {
			x = wx2;
			if (dx == 0) return;
			y = (x - x1) * dy / dx + y1;
		} else {
			x = wx1;
			if (dx == 0) return;
			y = (x - x1) * dy / dx + y1;
		}
		if (code == code1) {
			x1 = x;
			y1 = y;
			code1 = lineOutcode(x1, y1, wx1, wy1, wx2, wy2);
		} else {
			x2 = x;
			y2 = y;
			code2 = lineOutcode(x2, y2, wx1, wy1, wx2, wy2);
		}
	}
	if (x1 == x2 && y1 == y2)''', 'dotted_hline', needs='the parked dotted-line patch (re/pending_engine/dotted_line_P022.patch)')
