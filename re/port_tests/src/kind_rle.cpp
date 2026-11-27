// kind=rle : run the engine's CometSurface::drawAnimationCelRle (graphics.cpp, unchanged) on one run-coded ("type 10") bitmap record
// at (x, y) on a guarded 320x200 screen; report a hash of the screen, its non-zero count and the bytes written outside it.
#include "harness.h"
#include "guarded.h"
#include "common/memstream.h"
#include <stdexcept>

static void kindRle(const Case &c, Result &r) {
	std::vector<uint8_t> &dat = fileBytes(c.str("dat"));
	size_t recOff = (size_t)c.num("rec_off"), recLen = (size_t)c.num("rec_len");
	if (recOff + 2 + recLen > dat.size()) throw std::runtime_error("record beyond the data file");

	// AnimationCel::loadFromStream reads: u16 flags, u8 width (in 16 pixel units), u8 height, then dataSize bytes
	std::vector<uint8_t> raw;
	raw.push_back(0); raw.push_back(0);
	raw.insert(raw.end(), dat.begin() + recOff, dat.begin() + recOff + 2 + recLen);
	Common::MemoryReadStream stream(&raw[0], raw.size());
	Comet::AnimationCel cel((uint32)recLen);
	cel.loadFromStream(stream);

	GuardedScreen g;
	g.s.drawAnimationCelRle(cel, (int16)c.num("x"), (int16)c.num("y"));

	const uint8_t *px = g.pixels();
	long long nz = 0;
	for (size_t i = 0; i < GuardedScreen::kScreen; i++) if (px[i]) nz++;
	r.set("fnv", hex64(fnv1a64(px, GuardedScreen::kScreen)));
	r.setNum("nz", nz);
	r.setNum("outside", g.outside());
}

static struct Reg { Reg() { registerKind("rle", kindRle); } } reg;
