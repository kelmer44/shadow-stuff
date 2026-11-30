// kind=puzzleclip : the clip window the REAL engine's puzzle slides use (GuiPuzzle::slideClip).
#include <stdio.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindPuzzleClip(const Case &c, Result &r) {
	int first, last;
	Comet::GuiPuzzle::slideClip(c.num("row") != 0, c.num("moving") != 0, first, last);
	char b[32];
	snprintf(b, sizeof b, "%d,%d", first, last);
	r.set("out", b);
}

static struct Reg { Reg() { registerKind("puzzleclip", kindPuzzleClip); } } reg;
