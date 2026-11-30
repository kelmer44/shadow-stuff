// kind=choicemenu : the REAL engine's choice menu (Dialog::start, then Dialog::drawTextBubbles as many times as the case says, selection changes in between like
// Dialog::update makes them) on the real font, bubble sprite and language file. Reports the whole screen, the hit boxes of the rows and the colour animation state.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/dialog.h"
#include "comet/talktext.h"
#undef protected
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "engines/util.h"

static std::vector<int> ints(const std::string &s) {
	std::vector<int> v;
	size_t i = 0;
	while (i < s.size()) {
		size_t j = s.find(',', i);
		if (j == std::string::npos) j = s.size();
		v.push_back(atoi(s.substr(i, j - i).c_str()));
		i = j + 1;
	}
	return v;
}

static void kindChoiceMenu(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	std::string lang = c.str("lang");
	Comet::CometEngine *vm = fixtureEngine(false, lang.c_str());
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename((lang + ".cc4").c_str());
	vm->_talkText = new Comet::TalkText(vm);
	vm->_dialog = new Comet::Dialog(vm);
	vm->_screen->loadFont("RES.PAK", 0);
	vm->_bubbleSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 1);
	memset(vm->_screen->getPixels(), 0, 64000);
	vm->_talkText->setTalkieMode((int)c.num("voice"));
	vm->_talkText->setTextTableIndex((uint)c.num("table") - 3);      // the menu texts are table + 3 of the language file
	vm->_actors->getActor(0)->_textColor = (byte)c.num("tcolour");
	vm->_textColorFlag = (int)c.num("tflag");

	std::vector<int> ids = ints(c.str("ids"));
	std::vector<byte> prog;
	prog.push_back(0xFF); prog.push_back(0xFF);                       // no title text
	prog.push_back((byte)c.num("x2")); prog.push_back((byte)c.num("y"));
	prog.push_back((byte)ids.size());
	for (size_t i = 0; i < ids.size(); i++) {
		prog.push_back(ids[i] & 255); prog.push_back(ids[i] >> 8);
		prog.push_back(0); prog.push_back(0);
	}
	Comet::ScriptInterpreter *inter = 0;
	Comet::Script script(inter);
	script.code = &prog[0];
	script.ip = 0;
	vm->_dialog->start(&script);

	std::vector<int> sels;
	if (c.str("sels") != "-") sels = ints(c.str("sels"));                      // one entry per further drawing: the new selection, or -1 for no change
	for (size_t i = 0; i < sels.size(); i++) {
		if (sels[i] >= 0 && sels[i] != vm->_dialog->_selectedItemIndex) {
			vm->_dialog->_selectedItemIndex = sels[i];
			vm->_dialog->_textColor = 79;
		}
		vm->_dialog->drawTextBubbles();
	}

	byte *px = (byte *)vm->_screen->getPixels();
	if (c.has("out")) {
		FILE *f = fopen(c.str("out").c_str(), "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		f = fopen((c.str("out") + ".pal").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
	}
	r.set("out", hex64(fnv1a64(px, 64000)));
	std::string boxes;
	char buf[64];
	for (uint i = 0; i < vm->_dialog->_items.size(); i++) {
		const Comet::GuiRectangle &q = vm->_dialog->_items[i].rect;
		snprintf(buf, sizeof(buf), "%s%d,%d,%d,%d,%d", i ? ";" : "", q.x, q.y, q.x2, q.y2, q.id);
		boxes += buf;
	}
	r.set("boxes", boxes);
	r.setNum("anim", vm->_dialog->_textColor);
	r.setNum("step", vm->_dialog->_textColorInc);
}

static struct Reg { Reg() { registerKind("choicemenu", kindChoiceMenu); } } reg;
