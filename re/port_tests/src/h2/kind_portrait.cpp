// kind=portrait : TalkText::getPortraitTalkAnimNumber of the REAL engine, called 400 times from one start state; reports the set of (animation, counter) pairs seen.
#include <stdlib.h>
#include <string>
#include <set>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/talktext.h"
#undef protected
#include "comet/comet.h"

static void kindPortrait(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_talkText = new Comet::TalkText(vm);
	Comet::TalkText *t = vm->_talkText;
	std::set<std::pair<int, int> > seen;
	for (int i = 0; i < 400; i++) {
		t->_talkieMode = (int)c.num("mode");
		t->_talkieSpeechPlaying = c.num("speech") != 0;
		t->_portraitTalkAnimNumber = (int)c.num("prev");
		t->_portraitTalkCounter = (int)c.num("cnt");
		int a = t->getPortraitTalkAnimNumber();
		seen.insert(std::make_pair(a, t->_portraitTalkCounter));
	}
	std::string s;
	for (std::set<std::pair<int, int> >::iterator i = seen.begin(); i != seen.end(); ++i) {
		char b[32];
		snprintf(b, sizeof(b), "%s%d:%d", s.empty() ? "" : ";", i->first, i->second);
		s += b;
	}
	r.set("seen", s);
}

static struct Reg { Reg() { registerKind("portrait", kindPortrait); } } reg;
