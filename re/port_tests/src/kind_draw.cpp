// kind=draw : run one rasteriser primitive of the engine (CometSurface in graphics.cpp, unchanged) on an empty 320x200 screen and
// compare the whole screen with the expected one (the original routine run in Unicorn; stored sparse: u32 = offset << 8 | value).
// The engine is called the way the game code calls it: putPixel, hLine, drawLine, fillRect, frameRect, drawFilledPolygon(.., 0xFF).
// PORT_DUMP=<dir>: also write the finished 320x200 screen of each case to <dir>/<case id>.raw (for looking at pictures; the tests do not use it)
#include <stdio.h>
#include <stdlib.h>
#include <string>
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "harness.h"
#include "guarded.h"
#include <stdlib.h>
#include <stdexcept>
#include <string.h>

using namespace Comet;

static void kindDraw(const Case &c, Result &r) {
	std::string prim = c.str("prim");
	int x1 = (int)c.num("x1"), y1 = (int)c.num("y1"), x2 = (int)c.num("x2"), y2 = (int)c.num("y2"), col = (int)c.num("colour");
	GuardedScreen guarded;
	CometSurface &s = guarded.s;
	// the engine's clip rectangle has an exclusive right / bottom edge, the original's window is inclusive
	s.setClipRect((int)c.num("cx1"), (int)c.num("cy1"), (int)c.num("cx2") + 1, (int)c.num("cy2") + 1);

	if (prim == "plot") s.putPixel(x1, y1, col);
	else if (prim == "hline") s.hLine(x1, y1, x2, col);
	else if (prim == "line") s.drawLine(x1, y1, x2, y2, col);
	else if (prim == "dotted") s.drawDottedLine(x1, y1, x2, y2, col);
	else if (prim == "fillrect") s.fillRect(x1, y1, x2, y2, col);
	else if (prim == "outline") s.frameRect(x1, y1, x2, y2, col);
	else if (prim == "poly_convex" || prim == "poly_any" || prim == "poly_big") {
		Common::Array<Common::Point> pts;
		std::string ptsText = c.str("pts");
		const char *p = ptsText.c_str();
		while (*p) {
			char *e;
			long x = strtol(p, &e, 10); p = e + 1;
			long y = strtol(p, &e, 10); p = *e ? e + 1 : e;
			pts.push_back(Common::Point((int16)x, (int16)y));
		}
		s.drawFilledPolygon(pts, col, 0xFF);
	} else throw std::runtime_error("unknown prim " + prim);

	std::vector<uint8_t> &exp = fileBytes(c.str("exp_file"));
	size_t eo = (size_t)c.num("exp_off"), el = (size_t)c.num("exp_len");
	if (eo + el > exp.size()) throw std::runtime_error("expected range beyond blob");
	std::vector<uint8_t> want(320 * 200, 0);
	for (size_t i = 0; i + 4 <= el; i += 4) {
		uint32_t v = exp[eo + i] | (exp[eo + i + 1] << 8) | (exp[eo + i + 2] << 16) | ((uint32_t)exp[eo + i + 3] << 24);
		want[v >> 8] = v & 255;
	}
	const uint8_t *got = guarded.pixels();
	if (const char *dumpDir = getenv("PORT_DUMP")) {
		std::string path = std::string(dumpDir) + "/" + c.str("id") + ".raw";
		for (size_t i = 0; i < path.size(); i++) if (path[i] == ':') path[i] = '_';
		if (FILE *f = fopen(path.c_str(), "wb")) { fwrite(got, 1, 320 * 200, f); fclose(f); }
	}
	long long ndiff = 0, nwant = 0, ngot = 0;
	for (int i = 0; i < 320 * 200; i++) {
		if (want[i]) nwant++;
		if (got[i]) ngot++;
		if (want[i] != got[i]) ndiff++;
	}
	r.setNum("ndiff", ndiff);
	r.setNum("nwant", nwant);
	r.setNum("ngot", ngot);
	r.setNum("outside", guarded.outside());
}

static struct Reg { Reg() { registerKind("draw", kindDraw); } } reg;
