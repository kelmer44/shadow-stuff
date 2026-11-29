// kind=textdur : TalkText::textDuration of the REAL engine (the display time of a text block from the widths of its lines).
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/talktext.h"

static void kindTextDur(const Case &c, Result &r) {
	const std::string w = c.str("widths");
	int widths[3], n = 0;
	size_t i = 0;
	while (i < w.size() && n < 3) {
		size_t j = w.find(',', i);
		if (j == std::string::npos) j = w.size();
		widths[n++] = atoi(w.substr(i, j - i).c_str());
		i = j + 1;
	}
	r.setNum("dur", Comet::TalkText::textDuration(widths, n, (int)c.num("speed"), c.num("floppy") != 0));
}

static struct Reg { Reg() { registerKind("textdur", kindTextDur); } } reg;
