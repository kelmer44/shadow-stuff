// Shared setup of the loop-driver kinds (Step 128): a real engine with the parts a screen loop needs, scripted keys and mouse on the virtual clock.
// Step syntax (';' separated): K<keycode>,<ascii> key press and release; C<x>,<y> move + left click; R<x>,<y> move + right click; M<x>,<y> move only.
#pragma once
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdio.h>
#include <unistd.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/dialog.h"
#include "comet/comet_gui.h"
#undef protected
#include "comet/comet.h"
#include "common/config-manager.h"
#include "common/events.h"
#include "common/system.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "comet/actor.h"
#include "comet/scene.h"
#include "comet/script.h"
#include "comet/talktext.h"
#include "comet/graphics.h"
#include "common/textconsole.h"
#include "engines/util.h"

inline std::vector<std::string> uiSplit(const std::string &s, char sep) {
	std::vector<std::string> out;
	size_t i = 0;
	while (i <= s.size()) {
		size_t j = s.find(sep, i);
		if (j == std::string::npos) j = s.size();
		if (j > i) out.push_back(s.substr(i, j - i));
		i = j + 1;
	}
	return out;
}

inline bool uiErrorHandler(const char *msg) { fprintf(stderr, "ENGINE ERROR: %s\n", msg); _exit(97); return true; }

inline Comet::CometEngine *uiSetup(const Case &c) {
	Common::setErrorHandler(uiErrorHandler);
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, c.str("lang").c_str());
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename((c.str("lang") + ".cc4").c_str());
	vm->_script = new Comet::ScriptInterpreter(vm);
	vm->_scene = new Comet::Scene(vm);
	vm->_talkText = new Comet::TalkText(vm);
	vm->_dialog = new Comet::Dialog(vm);
	vm->_gui = new Comet::Gui(vm);	// saving asks it for the picture behind a menu
	vm->_globalStrings = vm->_textReader->loadTextResource(0);
	vm->_inventoryItemNames = vm->_textReader->loadTextResource(1);
	vm->_inventoryItemSprites = vm->_animationMan->loadAnimationResource("RES.PAK", 4);
	vm->_screen->loadFont("RES.PAK", 0);
	vm->_iconSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 3);
	initGraphics(320, 200);
	vm->_systemMouseCursor = new Comet::SystemMouseCursor();
	vm->_cursorSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 9);
	const int cels[7] = {1, 0, 4, 3, 2, 5, 6};
	for (int i = 0; i < 7; i++) vm->_mouseCursors[i] = vm->_cursorSprite->getCel(cels[i]);
	vm->_currCursorSprite = 0;
	vm->_soundResource = new Comet::SoundResource();
	return vm;
}

// returns the time of the first event minus 300 (step i happens at base + 300 + 600 * i)
inline unsigned uiScript(const std::string &stepsStr, unsigned keyHold = 120, unsigned gap = 600) {
	std::vector<FixtureEvent> ev;
	unsigned t0 = fixtureNow();
	unsigned t = t0 + 300;
	std::vector<std::string> steps = uiSplit(stepsStr, ';');
	for (size_t i = 0; i < steps.size(); i++) {
		int a = 0, b = 0, h = -1;
		sscanf(steps[i].c_str() + 1, "%d,%d,%d", &a, &b, &h);       // K<code>,<ascii>[,<hold in ms>]
		if (steps[i][0] == 'K') {
			FixtureEvent d = { t, 0, a, 0, 0, b }, u = { t + (h >= 0 ? (unsigned)h : keyHold), 1, a, 0, 0, 0 };
			ev.push_back(d); ev.push_back(u);
		} else if (steps[i][0] == 'M') {
			FixtureEvent m = { t, 2, 0, a, b, 0 };
			ev.push_back(m);
		} else {
			bool left = steps[i][0] == 'C';
			FixtureEvent m = { t, 2, 0, a, b, 0 }, d = { t + 40, left ? 3 : 5, 0, a, b, 0 }, u = { t + 160, left ? 4 : 6, 0, a, b, 0 };
			ev.push_back(m); ev.push_back(d); ev.push_back(u);
		}
		t += gap;
	}
	fixtureScriptEvents(ev);
	return t0;
}
