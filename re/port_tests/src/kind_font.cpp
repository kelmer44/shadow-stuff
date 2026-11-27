// kind=font : run the engine's FontResource::drawText (resource.cpp, unchanged) into a 320x200 buffer that sits between two guard areas,
// then compare the screen with the expected one (sparse: u32 = offset << 8 | value) and report any write outside the 64,000 bytes.
#include "harness.h"
#include "common/memstream.h"
#include "comet/resource.h"
#include <stdlib.h>
#include <stdexcept>
#include <string.h>

static void kindFont(const Case &c, Result &r) {
	std::vector<uint8_t> &fontBytes = fileBytes(c.str("font"));
	Common::MemoryReadStream stream(&fontBytes[0], fontBytes.size());
	Comet::FontResource font;
	font.load(stream);

	std::string hex = c.str("text");
	std::vector<uint8_t> text;
	for (size_t i = 0; i + 1 < hex.size(); i += 2) text.push_back((uint8_t)strtol(hex.substr(i, 2).c_str(), 0, 16));
	text.push_back(0);

	const size_t guard = 16384, screen = 320 * 200;
	std::vector<uint8_t> arena(guard + screen + guard, 0xA5);
	memset(&arena[guard], 0, screen);
	font.drawText((int)c.num("x"), (int)c.num("y"), &arena[guard], &text[0], (uint8_t)c.num("colour"));

	long long outside = 0;
	for (size_t i = 0; i < guard; i++) {
		if (arena[i] != 0xA5) outside++;
		if (arena[guard + screen + i] != 0xA5) outside++;
	}

	std::vector<uint8_t> &exp = fileBytes(c.str("exp_file"));
	size_t eo = (size_t)c.num("exp_off"), el = (size_t)c.num("exp_len");
	if (eo + el > exp.size()) throw std::runtime_error("expected range beyond blob");
	std::vector<uint8_t> want(screen, 0);
	for (size_t i = 0; i + 4 <= el; i += 4) {
		uint32_t v = exp[eo + i] | (exp[eo + i + 1] << 8) | (exp[eo + i + 2] << 16) | ((uint32_t)exp[eo + i + 3] << 24);
		want[v >> 8] = v & 255;
	}
	long long ndiff = 0, nwant = 0, ngot = 0;
	for (size_t i = 0; i < screen; i++) {
		uint8_t got = arena[guard + i];
		if (want[i]) nwant++;
		if (got) ngot++;
		if (want[i] != got) ndiff++;
	}
	r.setNum("ndiff", ndiff);
	r.setNum("nwant", nwant);
	r.setNum("ngot", ngot);
	r.setNum("outside", outside);
}

static struct Reg { Reg() { registerKind("font", kindFont); } } reg;
