// kind=palette : the palette arithmetic of the REAL engine's Screen (buildRedPalette, buildPalette, vgaPalette) on 256-colour palettes.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/screen.h"

static std::vector<uint8_t> fromHex(const std::string &s) {
	std::vector<uint8_t> v;
	for (size_t i = 0; i + 1 < s.size(); i += 2) v.push_back((uint8_t)strtol(s.substr(i, 2).c_str(), 0, 16));
	return v;
}

static void kindPalette(const Case &c, Result &r) {
	std::vector<uint8_t> src = fromHex(c.str("pal"));
	if (src.size() != 768) throw std::runtime_error("palette is not 768 bytes");
	std::string sub = c.str("sub");
	int level = (int)c.num("level");
	byte dst[768];
	for (int i = 0; i < 768; i++) dst[i] = 0xEE;
	if (sub == "red") Comet::Screen::buildRedPalette(&src[0], dst, level);
	else if (sub == "scale") Comet::Screen::buildPalette(&src[0], dst, level);
	else if (sub == "vga") Comet::Screen::vgaPalette(&src[0], dst, 256);
	else throw std::runtime_error("unknown sub " + sub);
	std::string out;
	char b[4];
	for (int i = 0; i < 768; i++) { snprintf(b, sizeof b, "%02x", dst[i]); out += b; }
	r.set("out", out);
}

static struct Reg { Reg() { registerKind("palette", kindPalette); } } reg;
