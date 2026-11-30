// kind=optionsrows : the REAL engine's handling of one input on the CD's options screen (GuiOptionsMenu::applyCdInput).
#include <stdio.h>
#include <string>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindOptionsRows(const Case &c, Result &r) {
	Comet::GuiOptionsMenu::CdOptions o;
	o.row = (int)c.num("row");
	o.music = (int)c.num("music");
	o.sample = (int)c.num("sample");
	o.speed = (int)c.num("speed");
	o.voice = (int)c.num("voice");
	o.language = (int)c.num("lang");
	const std::string avail = c.str("avail"), inp = c.str("inp");
	bool available[5];
	for (int i = 0; i < 5; i++)
		available[i] = avail[i] == '1';
	Common::KeyCode key = Common::KEYCODE_INVALID;
	bool left = false, right = false;
	if (inp == "down") key = Common::KEYCODE_DOWN;
	else if (inp == "up") key = Common::KEYCODE_UP;
	else if (inp == "left") key = Common::KEYCODE_LEFT;
	else if (inp == "right") key = Common::KEYCODE_RIGHT;
	else if (inp == "enter") key = Common::KEYCODE_RETURN;
	else if (inp == "esc") key = Common::KEYCODE_ESCAPE;
	else if (inp == "click") left = true;
	else if (inp == "rclick") right = true;
	else throw std::runtime_error("unknown input " + inp);
	int px, py;
	bool moved, held;
	int status = Comet::GuiOptionsMenu::applyCdInput(o, key, left, right, (int)c.num("x"), (int)c.num("y"), available, px, py, moved, held);
	char b[96];
	snprintf(b, sizeof b, "%d;%d;%d;%d;%d;%d;%d;%d;%d", status, o.row, o.music, o.sample, o.speed, o.voice, o.language, moved ? px : (int)c.num("x"), moved ? py : (int)c.num("y"));
	r.set("out", b);
}

static struct Reg { Reg() { registerKind("optionsrows", kindOptionsRows); } } reg;
