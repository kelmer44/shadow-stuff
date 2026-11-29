// kind=options : the floppy options screen's key rules in the REAL engine (GuiOptionsMenu::applyFloppyKeys, textSpeedOfPosition), frame by frame.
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

static void kindOptions(const Case &c, Result &r) {
	using Comet::GuiOptionsMenu;
	GuiOptionsMenu::FloppyOptions init, o;
	init.row = (int)c.num("row");
	init.music = (int)c.num("music");
	init.sample = (int)c.num("sample");
	init.textPosition = 2 - (int)c.num("stored");          // the game's stored text speed is 2 - the shown position
	init.speed = (int)c.num("speed");
	init.drive = (int)c.num("drive");
	init.language = (int)c.num("lang");
	std::vector<int> flags = ints(c.str("flags"));
	bool available[5];
	for (int i = 0; i < 5; i++) available[i] = flags[i] != 0;
	std::vector<int> bits = ints(c.str("bits"));
	const std::string keys = c.str("keys");
	o = init;
	bool accepted = false;
	for (size_t f = 0; f < 300; f++) {
		int b = f < bits.size() ? bits[f] : 0;
		char k = f < keys.size() ? keys[f] : 'E';
		const bool enter = k == 'R', esc = k == 'E';
		GuiOptionsMenu::applyFloppyKeys(o, b, available);
		if (enter) { accepted = true; break; }
		if (esc) break;
	}
	// accepted: everything is stored; cancelled: only the selected row is remembered
	const GuiOptionsMenu::FloppyOptions &s = accepted ? o : init;
	r.setNum("row", o.row);
	r.setNum("music", s.music);
	r.setNum("sample", s.sample);
	r.setNum("stored", GuiOptionsMenu::textSpeedOfPosition(s.textPosition));
	r.setNum("speed", s.speed);
	r.setNum("drive", s.drive);
	r.setNum("lang", s.language);
}

static struct Reg { Reg() { registerKind("options", kindOptions); } } reg;
