// kind=puzzle : the floppy puzzle loop's frame rules in the REAL engine (GuiPuzzle::floppyFrameStep plus the board slides), frame by frame.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static std::vector<int> ints(const std::string &s) {
	std::vector<int> v;
	size_t i = 0;
	while (i < s.size()) {
		size_t j = s.find(',', i);
		if (j == std::string::npos) j = s.size();
		v.push_back(atoi(s.substr(i, j - i).c_str()));
		i = j + 1;
	}
	return v;
}

static void kindPuzzle(const Case &c, Result &r) {
	using Comet::GuiPuzzle;
	std::vector<int> flat = ints(c.str("board"));
	if (flat.size() != 36) throw std::runtime_error("board needs 36 numbers");
	uint16 t[6][6];
	for (int i = 0; i < 36; i++) t[i / 6][i % 6] = (uint16)flat[i];
	std::vector<int> bits = ints(c.str("bits"));
	const std::string keys = c.str("keys");
	int row = 0, col = 0, status = 0;
	// frames past the script press Esc, like the original side
	for (size_t f = 0; status == 0 && f < 200; f++) {
		int b = f < bits.size() ? bits[f] : 0;
		char k = f < keys.size() ? keys[f] : 'E';
		Common::KeyCode last = k == 'E' ? Common::KEYCODE_ESCAPE : k == 'R' ? Common::KEYCODE_RETURN : Common::KEYCODE_INVALID;
		int kind, index, dir;
		GuiPuzzle::floppyFrameStep(t, row, col, b, last, status, kind, index, dir);
		if (kind == 1) GuiPuzzle::slideRowTiles(t, index, dir);
		else if (kind == 2) GuiPuzzle::slideColumnTiles(t, index, dir);
	}
	r.setNum("row", row);
	r.setNum("col", col);
	r.setNum("ret", status == 2 ? 2 : 0);
	std::string out;
	for (int i = 0; i < 36; i++) { char b[16]; snprintf(b, sizeof b, "%s%d", i ? "," : "", t[i / 6][i % 6]); out += b; }
	r.set("board", out);
}

static struct Reg { Reg() { registerKind("puzzle", kindPuzzle); } } reg;
