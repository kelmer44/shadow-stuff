// kind=popup : the verb popup's decisions in the REAL floppy engine: GuiCommandBar::moveSelection and GuiCommandBar::keyAction for one frame of input.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static Common::KeyCode keyOf(const std::string &n) {
	if (n == "NONE") return Common::KEYCODE_INVALID;
	if (n == "ESC") return Common::KEYCODE_ESCAPE;
	if (n == "TAB") return Common::KEYCODE_TAB;
	if (n == "ENTER") return Common::KEYCODE_RETURN;
	if (n == "SPACE") return Common::KEYCODE_SPACE;
	if (n == "f1") return Common::KEYCODE_F1;
	if (n.size() == 1 && n[0] >= 'a' && n[0] <= 'z') return (Common::KeyCode)(Common::KEYCODE_a + (n[0] - 'a'));
	throw std::runtime_error("unknown key name " + n);
}

static void kindPopup(const Case &c, Result &r) {
	int sel = (int)c.num("sel0");
	const int bits = (int)c.num("bits");
	if (bits & 8) sel = Comet::GuiCommandBar::moveSelection(sel, +1);
	if (bits & 4) sel = Comet::GuiCommandBar::moveSelection(sel, -1);
	const int act = Comet::GuiCommandBar::keyAction(true, keyOf(c.str("key")), sel);
	r.setNum("sel", sel);
	r.setNum("act", act);
}

static struct Reg { Reg() { registerKind("popup", kindPopup); } } reg;
