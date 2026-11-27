// kind=dismiss : TalkText::stopText() of the REAL floppy engine: Enter shortens the text duration after the first three ticks, and closes a choice menu.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/talktext.h"
#include "comet/dialog.h"
#include "comet/input.h"
#undef protected
#include "comet/comet.h"

static void kindDismiss(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(true, "S");
	vm->_input = new Comet::Input(vm);
	vm->_dialog = new Comet::Dialog(vm);
	vm->_talkText = new Comet::TalkText(vm);
	vm->_talkText->_textDuration = (int)c.num("dur");
	vm->_talkText->_textOriginalDuration = (int)c.num("total");
	vm->_dialog->_isRunning = c.num("menu") != 0;
	vm->_talkText->stopText();
	r.setNum("dur", vm->_talkText->_textDuration);
	r.setNum("menu", vm->_dialog->_isRunning ? 1 : 0);
}

static struct Reg { Reg() { registerKind("dismiss", kindDismiss); } } reg;
