// kind=protection : the floppy copy protection's rules in the REAL engine (GuiProtection::makeGrid, applyDirectionBits, answered, playing), frame by frame.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

namespace {
struct Feed {
	std::vector<unsigned> values;
	size_t next;
};
uint32 feedNext(void *context) {
	Feed *f = (Feed *)context;
	if (f->next >= f->values.size()) throw std::runtime_error("ran out of random values");
	return f->values[f->next++];
}
std::vector<int> ints(const std::string &s) {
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
}

static void kindProtection(const Case &c, Result &r) {
	using Comet::GuiProtection;
	Feed feed;
	feed.next = 0;
	for (int v : ints(c.str("rands"))) feed.values.push_back((unsigned)v);
	std::vector<int> presses = ints(c.str("presses"));	// per frame: bits 1 up, 2 down, 4 left, 8 right, 16 Enter
	size_t frame = 0;
	int round = 0, wrong = 0;
	std::string out;
	while (GuiProtection::playing(round, wrong)) {
		GuiProtection::Grid grid;
		GuiProtection::makeGrid(feedNext, &feed, grid);
		char buf[64];
		snprintf(buf, sizeof buf, "%s%d,%d;", out.empty() ? "" : "|", grid.letter, grid.number);
		out += buf;
		for (int row = 0; row < 3; row++)
			for (int col = 0; col < 3; col++) {
				snprintf(buf, sizeof buf, "%s%d.%d", row + col ? "," : "", grid.cellLetter[col][row], grid.cellNumber[col][row]);
				out += buf;
			}
		int row = 0, col = 0;
		for (;;) {
			if (frame >= presses.size()) throw std::runtime_error("ran out of key presses");
			int p = presses[frame++];
			GuiProtection::applyDirectionBits(row, col, p & 15);
			if (p & 16) break;
		}
		GuiProtection::answered(col == grid.answerColumn && row == grid.answerRow, round, wrong);
	}
	r.setNum("ret", wrong == 0 ? 1 : 0);
	r.set("grids", out);
}

static struct Reg { Reg() { registerKind("protection", kindProtection); } } reg;
