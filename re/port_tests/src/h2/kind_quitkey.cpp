// kind=quitkey : GuiMainMenu::isQuitYesKey of the REAL engine for one language and one key.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static Common::KeyCode keyOf(const std::string &n) {
	if (n == "ESC") return Common::KEYCODE_ESCAPE;
	if (n == "TAB") return Common::KEYCODE_TAB;
	if (n == "ENTER") return Common::KEYCODE_RETURN;
	if (n == "SPACE") return Common::KEYCODE_SPACE;
	if (n.size() == 1 && n[0] >= 'a' && n[0] <= 'z') return (Common::KeyCode)(Common::KEYCODE_a + (n[0] - 'a'));
	if (n.size() == 1 && n[0] >= '0' && n[0] <= '9') return (Common::KeyCode)(Common::KEYCODE_0 + (n[0] - '0'));
	throw std::runtime_error("unknown key name " + n);
}

static void kindQuitKey(const Case &c, Result &r) {
	static const Common::Language langs[5] = { Common::FR_FRA, Common::EN_ANY, Common::ES_ESP, Common::DE_DEU, Common::IT_ITA };
	long long l = c.num("lang");
	if (l < 0 || l > 4) throw std::runtime_error("bad language");
	r.setNum("yes", Comet::GuiMainMenu::isQuitYesKey(langs[l], keyOf(c.str("key"))) ? 1 : 0);
}

static struct Reg { Reg() { registerKind("quitkey", kindQuitKey); } } reg;
