// kind=playerin : the REAL engine's input layer (Input, Dialog, TalkText, actor 0, all unchanged) for one game tick on a state taken from the original.
// The key / mouse events go through Input::handleEvent like ScummVM's event loop would deliver them; then the three calls the game tick makes
// (shadow.cpp:updateGame): updateArrowDirection(), isButtonPressed() (script variable 32), getWalkDirection().
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public          // the input layer keeps its state in protected members; the test sets them the way the game's own events would
#include "comet/input.h"
#include "comet/dialog.h"
#include "comet/talktext.h"
#undef protected
#include "comet/comet.h"
#include "comet/actor.h"

static void key(Comet::Input *in, bool down, Common::KeyCode code) {
	Common::Event e;
	e.type = down ? Common::EVENT_KEYDOWN : Common::EVENT_KEYUP;
	e.kbd.keycode = code;
	e.kbd.ascii = 0;
	e.kbd.flags = 0;
	in->handleEvent(e);
}

static void mouse(Comet::Input *in, Common::EventType t, int x, int y) {
	Common::Event e;
	e.type = t;
	e.mouse.x = x;
	e.mouse.y = y;
	in->handleEvent(e);
}

static void kindPlayerIn(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_input = new Comet::Input(vm);                              // built the way CometEngine::initialize does (the constructor alone leaves them null)
	vm->_dialog = new Comet::Dialog(vm);
	vm->_talkText = new Comet::TalkText(vm);
	Comet::Input *in = vm->_input;

	in->_blockedInput = (byte)c.num("blocked");                      // the constructor leaves it unset
	in->_mouseWalking = c.num("mwalk") != 0;
	in->_mouseCursorDirection = (int)c.num("mdir");
	vm->_dialog->_isRunning = c.num("dialog") != 0;
	vm->_talkText->_textActive = c.num("talk") != 0;
	Comet::Actor *hero = vm->_actors->getActor(0);
	hero->_x = (int16)c.num("px");
	hero->_y = (int16)c.num("py");

	// the events, in order: keys, Enter, mouse position, buttons
	std::string ev = c.str("ev");
	for (size_t i = 0; i + 1 < ev.size(); i += 3) {
		bool down = ev[i] == 'd';
		Common::KeyCode code = Common::KEYCODE_INVALID;
		switch (ev[i + 1]) {
		case 'U': code = Common::KEYCODE_UP; break;
		case 'D': code = Common::KEYCODE_DOWN; break;
		case 'L': code = Common::KEYCODE_LEFT; break;
		case 'R': code = Common::KEYCODE_RIGHT; break;
		case 'a': code = Common::KEYCODE_a; break;
		case 'b': code = Common::KEYCODE_b; break;
		default: throw std::runtime_error("bad key in event list");
		}
		key(in, down, code);
	}
	if (c.num("enter")) key(in, true, Common::KEYCODE_RETURN);
	mouse(in, Common::EVENT_MOUSEMOVE, (int)c.num("mx"), (int)c.num("my"));
	int btn = (int)c.num("btn");
	if (btn & 2) mouse(in, Common::EVENT_LBUTTONDOWN, (int)c.num("mx"), (int)c.num("my"));
	if (btn & 1) mouse(in, Common::EVENT_RBUTTONDOWN, (int)c.num("mx"), (int)c.num("my"));

	in->updateArrowDirection();
	r.setNum("arrow", in->_arrowDirection & 0xF);
	r.setNum("click", in->isButtonPressed() ? 1 : 0);
	r.setNum("walk", in->getWalkDirection());
	r.setNum("mdir", in->getMouseCursorDirection());
	r.setNum("mwalk", in->_mouseWalking ? 1 : 0);
}

static struct Reg { Reg() { registerKind("playerin", kindPlayerIn); } } reg;
