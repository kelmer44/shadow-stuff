// kind=language : the REAL engine's CD language row (GuiOptionsMenu::nextLanguage) and the text file letters (CometEngine::languageLetter).
#include <stdio.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindLanguage(const Case &c, Result &r) {
	using Comet::GuiOptionsMenu;
	int index = (int)c.num("index");
	if (c.str("sub") == "letter") {
		char b[2] = { Comet::CometEngine::languageLetter(GuiOptionsMenu::languageOfIndex(index)), 0 };
		r.set("out", b);
		return;
	}
	const std::string a = c.str("action");
	int action = a == "click" ? GuiOptionsMenu::kLanguageClick : a == "right" ? GuiOptionsMenu::kLanguageRight : GuiOptionsMenu::kLanguageLeft;
	bool available[5];
	const std::string mask = c.str("avail");
	for (int i = 0; i < 5; i++) available[i] = mask[i] == '1';
	r.setNum("out", GuiOptionsMenu::nextLanguage(index, action, available));
}

static struct Reg { Reg() { registerKind("language", kindLanguage); } } reg;
