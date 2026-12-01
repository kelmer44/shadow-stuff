// kind=exitwipe : the REAL engine's exit wipe (CometEngine::exitGame) on a screen filled by the case; the engine's random source is seeded by the case,
// the generator replays the same random numbers in the original's wipe. Reports the final screen and the time the wipe took on the virtual clock.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/screen.h"
#include "comet/input.h"
#include "common/random.h"
#include "common/system.h"
#include "engines/util.h"

static std::string g_frames;
static std::string g_frameDir;
static int g_frameNo;
static void onFrame(const unsigned char *px) {
	if (!g_frameDir.empty()) {
		char name[512];
		snprintf(name, sizeof(name), "%s/w_%02d.bin", g_frameDir.c_str(), g_frameNo++);
		FILE *f = fopen(name, "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
	}
 if (!g_frames.empty()) g_frames += ','; g_frames += hex64(fnv1a64(px, 64000)); }

static void kindExitWipe(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	initGraphics(320, 200);
	vm->_screen = new Comet::Screen(vm);
	vm->_input = new Comet::Input(vm);
	byte *px = (byte *)vm->_screen->getPixels();
	uint32 s = (uint32)c.num("fill");
	for (int i = 0; i < 64000; i++) { s = s * 1103515245u + 12345u; px[i] = (byte)(s >> 16); }
	if (c.has("load")) {
		FILE *f = fopen(c.str("load").c_str(), "rb");
		if (f) { if (fread(px, 1, 64000, f) != 64000) memset(px, 0, 64000); fclose(f); }
	}
	g_frameDir = c.has("framedir") ? c.str("framedir") : std::string();
	g_frameNo = 0;
	vm->_rnd->setSeed((uint32)c.num("seed"));
	g_frames.clear();
	fixtureFrameHook(onFrame);
	const uint32 t0 = g_system->getMillis();
	vm->exitGame();
	fixtureFrameHook(nullptr);
	r.set("out", hex64(fnv1a64(px, 64000)));
	r.set("frames", g_frames);
	r.setNum("millis", (int)(g_system->getMillis() - t0));
	r.setNum("quit", vm->shouldQuit() ? 1 : 0);
	if (c.has("dump")) {
		FILE *f = fopen(c.str("dump").c_str(), "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
	}
}

static struct Reg { Reg() { registerKind("exitwipe", kindExitWipe); } } reg;
