// kind=map : the town map's rules in the REAL engine (GuiTownMap::startCursor / moveCursorFloppy / findUnlockedPlace / destination), frame by frame, floppy.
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

static void kindMap(const Case &c, Result &r) {
	using Comet::GuiTownMap;
	const int scene = (int)c.num("scene");
	std::vector<int> vars = ints(c.str("vars"));
	int16 scriptVars[256] = {0};
	for (size_t i = 0; i < vars.size() && i < 256; i++) scriptVars[i] = (int16)vars[i];
	uint16 mask, v3, v4, v5, v6;
	GuiTownMap::readStatuses(scriptVars, mask, v3, v4, v5, v6);
	std::vector<int> bits = ints(c.str("bits"));
	const std::string keys = c.str("keys");
	int x, y;
	const int location = scene % 30;
	GuiTownMap::startCursor(location, x, y);
	int16 module = 0x7777, sceneOut = 0x7777;
	int status = 0;
	for (size_t f = 0; status == 0 && f < 300; f++) {
		int b = f < bits.size() ? bits[f] : 0;
		char k = f < keys.size() ? keys[f] : 'E';
		GuiTownMap::moveCursorFloppy(x, y, b);
		const int place = GuiTownMap::findUnlockedPlace(x, y, mask);
		if (k == 'E') status = 1;
		else if (k == 'R' && place != -1) {
			GuiTownMap::destination(place, location, v3, v4, v5, v6, module, sceneOut);
			status = 2;
		}
	}
	r.setNum("x", x);
	r.setNum("y", y);
	r.setNum("module", module);
	r.setNum("scene", sceneOut);
}

static struct Reg { Reg() { registerKind("map", kindMap); } } reg;
