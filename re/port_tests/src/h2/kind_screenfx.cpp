// kind=screenfx : the REAL engine's zoom effects (Screen::screenZoomEffect2x / 3x / 4x) and dissolve phases (Screen::dissolvePhase) on pseudo-random screens.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "graphics/surface.h"
#include "comet/comet.h"
#include "comet/screen.h"

static void fillBuffer(unsigned seed, byte *out, int n) {
	uint32 x = (uint32)(seed * 2654435761u + 12345u);
	if (x == 0) x = 1;
	for (int i = 0; i < n; i++) {
		x ^= x << 13;
		x ^= x >> 17;
		x ^= x << 5;
		out[i] = (byte)(x & 0xFF);
	}
}

static void kindScreenFx(const Case &c, Result &r) {
	std::string sub = c.str("sub");
	unsigned seed = (unsigned)c.num("seed");
	std::vector<byte> work(65536), display(65536);
	fillBuffer(seed, &work[0], 65536);
	fillBuffer(seed + 1, &display[0], 65536);
	if (sub == "dissolve") {
		std::string out;
		for (int phase = 0; phase < 7; phase++) {
			Comet::Screen::dissolvePhase(&display[0], &work[0], phase);
			if (phase) out += ",";
			out += hex64(fnv1a64(&display[0], 64000));
		}
		r.set("out", out);
		return;
	}
	Graphics::Surface src, dst;
	src.create(320, 200, Graphics::PixelFormat::createFormatCLUT8());
	dst.create(320, 200, Graphics::PixelFormat::createFormatCLUT8());
	memcpy(src.getPixels(), &work[0], 64000);
	memcpy(dst.getPixels(), &display[0], 64000);
	int x = (int)c.num("x"), y = (int)c.num("y");
	if (sub == "zoom2") Comet::Screen::screenZoomEffect2x(&dst, &src, x, y);
	else if (sub == "zoom3") Comet::Screen::screenZoomEffect3x(&dst, &src, x, y);
	else if (sub == "zoom4") Comet::Screen::screenZoomEffect4x(&dst, &src, x, y);
	else throw std::runtime_error("unknown sub " + sub);
	r.set("out", hex64(fnv1a64((const uint8_t *)dst.getPixels(), 64000)));
	src.free();
	dst.free();
}

static struct Reg { Reg() { registerKind("screenfx", kindScreenFx); } } reg;
