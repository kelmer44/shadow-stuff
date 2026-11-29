// kind=hit : CometEngine::findRect of the REAL engine over a table of rectangles.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"

static void kindHit(const Case &c, Result &r) {
	static Comet::CometEngine *vm = 0;
	if (!vm) {
		fixtureStart("/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW");
		vm = fixtureEngine(false, "S");
	}
	std::vector<Comet::GuiRectangle> rects;
	std::string s = c.str("rects");
	size_t i = 0;
	while (i < s.size()) {
		size_t j = s.find(';', i);
		if (j == std::string::npos) j = s.size();
		Comet::GuiRectangle g;
		if (sscanf(s.substr(i, j - i).c_str(), "%d,%d,%d,%d,%d", &g.x, &g.y, &g.x2, &g.y2, &g.id) != 5) throw std::runtime_error("bad rectangle");
		rects.push_back(g);
		i = j + 1;
	}
	r.setNum("hit", vm->findRect(&rects[0], (int)c.num("x"), (int)c.num("y"), (int)rects.size(), (int)c.num("default")));
}

static struct Reg { Reg() { registerKind("hit", kindHit); } } reg;
