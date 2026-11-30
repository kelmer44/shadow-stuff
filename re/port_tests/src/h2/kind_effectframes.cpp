// kind=effectframes : how many presents (retrace waits) the REAL engine's screen effects take, on the CD data, counted on the virtual clock.
#define FORBIDDEN_SYMBOL_ALLOW_ALL   // the demo sub writes plain files
// Each effect is run from a moment just after a retrace; the number of retraces of the 70 Hz clock that passed until it returned is the frame count.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/comet_gui.h"
#undef protected
#include "comet/comet.h"
#include "comet/pacing.h"
#include "common/system.h"
#include "common/events.h"
#include "comet/screen.h"
#include "comet/graphics.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "engines/util.h"

static Comet::CometEngine *buildEngine(const std::string &dir, const char *language = "E") {
	fixtureStart(dir);
	Comet::CometEngine *vm = fixtureEngine(false, language);
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename((std::string(language) + ".cc4").c_str());
	vm->_screen->loadFont("RES.PAK", 0);
	vm->_iconSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 3);
	return vm;
}

// retraces that passed in (from, to]
static int retracesBetween(Comet::CometEngine *vm, uint32 from, uint32 to) {
	int n = 0;
	uint32 t = from;
	while (t < to) {
		t = Comet::pacingNextRetraceMillis(t, vm->_retraceBase);
		n++;
	}
	return n;
}

static uint64 screenHash(Comet::CometEngine *vm) {
	return fnv1a64((const uint8_t *)vm->_screen->getPixels(), 64000);
}

static void kindEffectFrames(const Case &c, Result &r) {
	Comet::CometEngine *vm = buildEngine(c.str("dir"), c.has("lang") ? c.str("lang").c_str() : "E");
	std::string sub = c.str("sub");
	initGraphics(320, 200);
	vm->syncUpdate(false);                       // start just after a retrace
	uint32 t0 = vm->_system->getMillis();
	int same = 1;
	if (sub == "scroll") {
		byte *next = new byte[64000];
		memset(next, 7, 64000);
		memset(vm->_screen->getPixels(), 3, 64000);
		vm->_screen->screenScrollEffect(next, (int)c.num("way"));
		delete[] next;
	} else if (sub == "dissolve") {
		memset(vm->_screen->getPixels(), 9, 64000);
		vm->_screen->screenTransitionEffect();
	} else if (sub == "slide") {
		Comet::GuiPuzzle puzzle(vm);
		puzzle._puzzleSprite = vm->_animationMan->loadAnimationResource("A07.PAK", 24);
		puzzle._fingerBackground = 0;
		for (int col = 0; col < 6; col++)
			for (int row = 0; row < 6; row++)
				puzzle._puzzleTiles[col][row] = (uint16)(((row + 3 * col) % 16) + 1);
		puzzle._puzzleTableRow = 1;
		puzzle._puzzleTableColumn = 1;
		int index = (int)c.num("index"), dir = (int)c.num("way");
		t0 = vm->_system->getMillis();
		if (c.str("axis") == "row") puzzle.moveTileRow(index, dir);
		else puzzle.moveTileColumn(index, dir);
	} else if (sub == "turn") {
		Comet::GuiJournal journal(vm);
		journal.bookTurnPage(c.num("fwd") != 0);
	} else if (sub == "fade") {
		Comet::GuiJournal journal(vm);
		int page = (int)c.num("page"), up = (int)c.num("up");
		journal.bookTurnPageTextEffect(up != 0, page, 5);
		// the last frame must be the picture of the page in the colour the original ends on
		uint64 after = screenHash(vm);
		journal.drawBookPage(page, 5, (byte)c.num("endcolor"));
		same = screenHash(vm) == after ? 1 : 0;
	} else if (sub == "puzzledump") {
		// demo: a board one slide from solved, drawn by the real puzzle code, then the solving slide, then the next frame (what the player sees until an input)
		std::vector<std::vector<unsigned char> > frames;
		Comet::GuiPuzzle puzzle(vm);
		puzzle._puzzleSprite = vm->_animationMan->loadAnimationResource("A07.PAK", 24);
		puzzle._fingerBackground = 0;
		for (int col = 0; col < 6; col++)
			for (int row = 0; row < 6; row++)
				puzzle._puzzleTiles[col][row] = (col >= 1 && col <= 4 && row >= 1 && row <= 4) ? (uint16)((row - 1) * 4 + (col - 1)) : 0;
		// scramble row 2 by one step left, so that sliding it right solves the board
		uint16 first = puzzle._puzzleTiles[1][2];
		for (int col = 1; col < 4; col++) puzzle._puzzleTiles[col][2] = puzzle._puzzleTiles[col + 1][2];
		puzzle._puzzleTiles[4][2] = first;
		puzzle._puzzleTableRow = 2;
		puzzle._puzzleTableColumn = 5;
		fixtureCaptureFrames(&frames);
		puzzle.drawField();
		vm->syncUpdate();
		puzzle.moveTileRow(2, 1);
		puzzle.drawField();
		vm->syncUpdate();
		fixtureCaptureFrames(0);
		std::string folder = c.str("out");
		for (size_t i = 0; i < frames.size(); i++) {
			FILE *f = fopen((folder + "/frame" + std::to_string(i) + ".raw").c_str(), "wb");
			fwrite(&frames[i][0], 1, 64000, f);
			fclose(f);
		}
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		FILE *f = fopen((folder + "/palette.raw").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
		r.setNum("frames", (int)frames.size());
		r.setNum("same", 1);
		return;
	} else if (sub == "quitdump") {
		// demo: the CD's quit question as the real GuiQuitQuestion::ask() draws it (first frame), over a puzzle picture; Esc answers no at 200 ms
		std::vector<std::vector<unsigned char> > frames;
		vm->_systemMouseCursor = new Comet::SystemMouseCursor();
		vm->_globalStrings = vm->_textReader->loadTextResource(0);
		Comet::AnimationResource *back = vm->_animationMan->loadAnimationResource("A07.PAK", 24);
		vm->_screen->drawAnimationElement(back, 17, 0, 0);
		std::vector<FixtureEvent> keys;
		const unsigned now = g_system->getMillis();
		FixtureEvent down = { now + 200, 0, Common::KEYCODE_ESCAPE }, up = { now + 400, 1, Common::KEYCODE_ESCAPE };
		keys.push_back(down);
		keys.push_back(up);
		fixtureScriptEvents(keys);
		Comet::GuiQuitQuestion quit(vm);
		fixtureCaptureFrames(&frames);
		bool yes = quit.ask();
		fixtureCaptureFrames(0);
		std::string folder = c.str("out");
		for (size_t i = 0; i < frames.size() && i < 3; i++) {
			FILE *f = fopen((folder + "/frame" + std::to_string(i) + ".raw").c_str(), "wb");
			fwrite(&frames[i][0], 1, 64000, f);
			fclose(f);
		}
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		FILE *f = fopen((folder + "/palette.raw").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
		r.setNum("frames", (int)frames.size());
		r.setNum("same", yes ? 0 : 1);
		return;
	} else if (sub == "fadedump") {
		// demo: write every presented frame of the fade (raw 320 x 200) and the game palette into the folder given
		std::vector<std::vector<unsigned char> > frames;
		Comet::GuiJournal journal(vm);
		fixtureCaptureFrames(&frames);
		journal.bookTurnPageTextEffect(c.num("up") != 0, (int)c.num("page"), 5);
		fixtureCaptureFrames(0);
		std::string folder = c.str("out");
		for (size_t i = 0; i < frames.size(); i++) {
			FILE *f = fopen((folder + "/frame" + std::to_string(i) + ".raw").c_str(), "wb");
			fwrite(&frames[i][0], 1, 64000, f);
			fclose(f);
		}
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		FILE *f = fopen((folder + "/palette.raw").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
		r.setNum("frames", (int)frames.size());
		r.setNum("same", 1);
		return;
	} else {
		throw std::runtime_error("unknown sub " + sub);
	}
	uint32 t1 = vm->_system->getMillis();
	r.setNum("frames", retracesBetween(vm, t0, t1));
	r.setNum("same", same);
}

static struct Reg { Reg() { registerKind("effectframes", kindEffectFrames); } } reg;
