// kind=quitcd : the CD's quit question in the REAL engine (GuiQuitQuestion::buttonAt / answer), replayed through the input script the original routine was
// given: the button outlined in every frame and the end of the question. The loop around the two functions is the same as GuiQuitQuestion::ask(), written out.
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
struct Ev { int t, b, k, d, x, y; };
struct Inputs {
	std::vector<Ev> events;
	int b, k, d, x, y, t;
	void poll() {
		for (size_t i = 0; i < events.size(); i++) {
			if (events[i].t != t) continue;
			if (events[i].b != -1) b = events[i].b;
			if (events[i].k != -1) k = events[i].k;
			if (events[i].d != -1) d = events[i].d;
			if (events[i].x != -1) x = events[i].x;
			if (events[i].y != -1) y = events[i].y;
		}
		t++;
		if (t > 5000) throw std::runtime_error("the question never ended");
	}
	void waitReleased() {
		for (int which = 0; which < 3; which++) {
			for (;;) {
				poll();
				if ((which == 0 ? b : which == 1 ? k : d) == 0) break;
			}
		}
	}
};
Common::KeyCode keyOf(int scan) {
	switch (scan) {
	case 0: return Common::KEYCODE_INVALID;
	case 0x01: return Common::KEYCODE_ESCAPE;
	case 0x0F: return Common::KEYCODE_TAB;
	case 0x1C: return Common::KEYCODE_RETURN;
	case 0x18: return Common::KEYCODE_o;
	case 0x15: return Common::KEYCODE_y;
	case 0x1F: return Common::KEYCODE_s;
	case 0x24: return Common::KEYCODE_j;
	case 0x31: return Common::KEYCODE_n;
	default: return Common::KEYCODE_F1;		// a key that means nothing to the question
	}
}
}

static void kindQuitCd(const Case &c, Result &r) {
	using Comet::GuiQuitQuestion;
	static const Common::Language langs[5] = { Common::FR_FRA, Common::EN_ANY, Common::ES_ESP, Common::DE_DEU, Common::IT_ITA };
	const Common::Language language = langs[c.num("lang")];
	const bool pointer = c.num("ptr") != 0;
	Inputs in;
	in.b = in.k = in.d = 0;
	in.x = (int)c.num("px");
	in.y = (int)c.num("py");
	in.t = 0;
	std::string ev = c.str("events");
	size_t i = 0;
	while (i < ev.size()) {
		size_t j = ev.find(';', i);
		if (j == std::string::npos) j = ev.size();
		Ev e;
		if (sscanf(ev.substr(i, j - i).c_str(), "%d,%d,%d,%d,%d,%d", &e.t, &e.b, &e.k, &e.d, &e.x, &e.y) != 6) throw std::runtime_error("bad event");
		in.events.push_back(e);
		i = j + 1;
	}
	// the three rectangles' centres, as the question moves the pointer onto the button it switched to
	static const int centreX[2] = { (68 + 114) >> 1, (201 + 247) >> 1 };
	static const int centreY[2] = { (132 + 145) >> 1, (63 + 76) >> 1 };

	std::string seq, end;
	int selected = 1, hit = -1;
	bool waitRelease = false;
	in.waitReleased();
	for (;;) {
		if (pointer)
			hit = GuiQuitQuestion::buttonAt(in.x, in.y);
		if (hit != -1)
			selected = hit;
		seq += (char)('0' + selected);
		in.poll();
		if (waitRelease) {
			in.waitReleased();
			waitRelease = false;
		}
		if (in.b == 0 && in.k == 0 && in.d == 0)
			continue;
		bool toggled;
		GuiQuitQuestion::Answer a = GuiQuitQuestion::answer(language, selected, keyOf(in.k), (in.b & 2) != 0, (in.b & 1) != 0, in.d & 0xF, toggled);
		if (a == GuiQuitQuestion::kYes) { end = "yes"; break; }
		if (a == GuiQuitQuestion::kNo) { end = "no"; break; }
		if (toggled) {
			waitRelease = true;
			if (pointer && hit != -1) {
				in.x = centreX[selected];
				in.y = centreY[selected];
			}
		}
	}
	r.set("seq", seq);
	r.set("end", end);
}

static struct Reg { Reg() { registerKind("quitcd", kindQuitCd); } } reg;
