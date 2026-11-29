// kind=elemdraw : the REAL engine drawing one element of a real vector sprite (AnimationResource::drawElement) onto a 320 x 200 screen.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/memstream.h"
#include "comet/comet.h"
#include "comet/graphics.h"
#include "comet/resource.h"

static void kindElemDraw(const Case &c, Result &r) {
	std::vector<uint8_t> &data = fileBytes(c.str("sprite"));
	Common::MemoryReadStream stream(&data[0], (uint32)data.size());
	Comet::AnimationResource animation;
	animation.load(stream);
	int x1, y1, x2, y2;
	if (sscanf(c.str("clip").c_str(), "%d,%d,%d,%d", &x1, &y1, &x2, &y2) != 4) throw std::runtime_error("bad clip");
	Comet::CometSurface surface;
	memset(surface.getPixels(), 0, 64000);
	// the original's window limits are inclusive, the engine's right and bottom limits are not
	surface.setClipRect(x1, y1, x2 + 1, y2 + 1);
	int flips = (int)c.num("flips");
	byte parentFlags = (byte)(((flips & 0x8000) ? 0x80 : 0) | ((flips & 0x2000) ? 0x20 : 0));
	std::string mode = c.str("mode");
	if (mode == "plain")
		animation.drawElement(&surface, (int)c.num("element"), (int16)c.num("x"), (int16)c.num("y"), parentFlags);
	else if (mode == "scaled")
		animation.getElement((int)c.num("element"))->draw(&surface, &animation, (int16)c.num("x"), (int16)c.num("y"), parentFlags, true, (int16)c.num("scale"));
	else
		throw std::runtime_error("unknown mode " + mode);
	r.set("out", hex64(fnv1a64((const uint8_t *)surface.getPixels(), 64000)));
	if (c.has("dump")) {
		std::string d;
		char b[4];
		for (int i = 0; i < 64000; i++) { snprintf(b, sizeof b, "%02x", ((const uint8_t *)surface.getPixels())[i]); d += b; }
		r.set("dump", d);
	}
}

static struct Reg { Reg() { registerKind("elemdraw", kindElemDraw); } } reg;
