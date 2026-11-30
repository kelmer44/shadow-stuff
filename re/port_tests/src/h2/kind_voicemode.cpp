// kind=voicemode : the REAL engine's voice-mode row of the CD options screen (GuiOptionsMenu::nextVoiceMode).
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindVoiceMode(const Case &c, Result &r) {
	r.setNum("out", Comet::GuiOptionsMenu::nextVoiceMode((int)c.num("mode")));
}

static struct Reg { Reg() { registerKind("voicemode", kindVoiceMode); } } reg;
