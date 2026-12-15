// kind=journalarrow : the REAL engine's pointer shift for the journal's Left / Right keys (GuiJournal::getPageTurnPointerShift).
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindJournalArrow(const Case &c, Result &r) {
	int x = (int)c.num("x"), y = (int)c.num("y");
	r.setNum("out", x + Comet::GuiJournal::getPageTurnPointerShift(c.str("key") == "right", x, y));
}

static struct Reg { Reg() { registerKind("journalarrow", kindJournalArrow); } } reg;
