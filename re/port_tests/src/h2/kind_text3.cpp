// kind=text3 : the engine's Screen::drawText3 (screen.cpp, unchanged) on the real engine: a text block of up to three lines, centred (flag 0)
// or left (flag 1), drawn with the real font that the engine's own resource manager loads from RES.PAK. Reports the screen and the returned y.
// Expected (original routine 1b34:03c2 in Unicorn): sparse screen + returned y.
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/resourcemgr.h"
#include "comet/screen.h"
#include <stdexcept>

static void kindText3(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_res = new Comet::ResourceManager();
	vm->_screen = new Comet::Screen(vm);
	vm->_screen->loadFont("RES.PAK", 0);          // the engine's own path: PakResourceLoader through the search set, then FontResource::internalLoad
	vm->_screen->clear();

	std::string hex = c.str("text");
	std::vector<uint8_t> text;
	for (size_t i = 0; i + 1 < hex.size(); i += 2) text.push_back((uint8_t)strtol(hex.substr(i, 2).c_str(), 0, 16));
	text.push_back(0);
	int y = vm->_screen->drawText3((int)c.num("x"), (int)c.num("y"), &text[0], (byte)c.num("colour"), (int)c.num("flag"));
	r.setNum("y", y);

	std::vector<uint8_t> &exp = fileBytes(c.str("exp_file"));
	size_t eo = (size_t)c.num("exp_off"), el = (size_t)c.num("exp_len");
	if (eo + el > exp.size()) throw std::runtime_error("expected range beyond blob");
	std::vector<uint8_t> want(320 * 200, 0);
	for (size_t i = 0; i + 4 <= el; i += 4) {
		uint32_t v = exp[eo + i] | (exp[eo + i + 1] << 8) | (exp[eo + i + 2] << 16) | ((uint32_t)exp[eo + i + 3] << 24);
		want[v >> 8] = v & 255;
	}
	const uint8_t *got = (const uint8_t *)vm->_screen->getPixels();
	long long ndiff = 0, nwant = 0, ngot = 0;
	for (size_t i = 0; i < 320 * 200; i++) {
		if (want[i]) nwant++;
		if (got[i]) ngot++;
		if (want[i] != got[i]) ndiff++;
	}
	// where the pixels are (bounding boxes), to see at a glance whether a difference is a shift
	int gx0 = 999, gx1 = -1, gy0 = 999, gy1 = -1, wx0 = 999, wx1 = -1, wy0 = 999, wy1 = -1;
	for (int yy = 0; yy < 200; yy++)
		for (int xx = 0; xx < 320; xx++) {
			if (got[yy * 320 + xx]) { gx0 = MIN(gx0, xx); gx1 = MAX(gx1, xx); gy0 = MIN(gy0, yy); gy1 = MAX(gy1, yy); }
			if (want[yy * 320 + xx]) { wx0 = MIN(wx0, xx); wx1 = MAX(wx1, xx); wy0 = MIN(wy0, yy); wy1 = MAX(wy1, yy); }
		}
	char box[96];
	snprintf(box, sizeof(box), "%d,%d-%d,%d|%d,%d-%d,%d", gx0, gy0, gx1, gy1, wx0, wy0, wx1, wy1);
	r.set("box", box);
	r.setNum("ndiff", ndiff);
	r.setNum("nwant", nwant);
	r.setNum("ngot", ngot);
}

static struct Reg { Reg() { registerKind("text3", kindText3); } } reg;
