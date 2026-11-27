// A CometSurface whose 64,000 pixel bytes sit in the middle of a larger arena filled with a marker, so that any write outside the
// screen is seen afterwards. Used by the drawing kinds. The arena is 128 KB larger on each side: more than any routine can spill
// (200 rows of 320 bytes = 64,000 bytes, plus the clip window of the polygon tests).
#ifndef PORT_GUARDED_H
#define PORT_GUARDED_H

#include "comet/graphics.h"
#include "graphics/pixelformat.h"
#include <string.h>
#include <vector>

struct GuardedScreen {
	static const size_t kGuard = 131072, kScreen = 320 * 200;
	std::vector<uint8_t> arena;
	Comet::CometSurface s;

	GuardedScreen() : arena(kGuard + kScreen + kGuard, 0xA5) {
		memset(&arena[kGuard], 0, kScreen);
		s.free();                                           // drop the surface the constructor made, use our arena instead
		s.init(320, 200, 320, &arena[kGuard], Graphics::PixelFormat::createFormatCLUT8());
		s.setClipRect(0, 0, 320, 200);
	}
	~GuardedScreen() {
		s.init(0, 0, 0, 0, Graphics::PixelFormat::createFormatCLUT8());   // detach, so ~CometSurface does not free the arena
	}
	const uint8_t *pixels() const { return &arena[kGuard]; }
	long long outside() const {                              // bytes outside the screen that are no longer the marker
		long long n = 0;
		for (size_t i = 0; i < kGuard; i++) {
			if (arena[i] != 0xA5) n++;
			if (arena[kGuard + kScreen + i] != 0xA5) n++;
		}
		return n;
	}
};

#endif
