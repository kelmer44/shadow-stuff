// kind=puzzlecd : the REAL engine's CD puzzle frame rules (GuiPuzzle::cdPuzzleSelectAtPointer, cdPuzzleApplyInput, the board slides) replayed over a scripted run, frame by frame.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static std::vector<int> ints(const std::string &s, char sep = ',') {
	std::vector<int> v;
	size_t i = 0;
	while (i < s.size()) {
		size_t j = s.find(sep, i);
		if (j == std::string::npos) j = s.size();
		v.push_back(atoi(s.substr(i, j - i).c_str()));
		i = j + 1;
	}
	return v;
}

static std::string num(int v) {
	char b[16];
	snprintf(b, sizeof b, "%d", v);
	return b;
}

struct Ev { int b, key, dirs; bool hasXY; int x, y; };

static void kindPuzzleCd(const Case &c, Result &r) {
	using Comet::GuiPuzzle;
	std::string sub = c.str("sub");
	if (sub == "table") {
		std::string ids;
		for (int x = 103; x <= 231; x++) {
			for (int y = 44; y <= 171; y++) {
				int px, py, row = 0, col = 0;
				int hit = GuiPuzzle::cdPuzzleSelectAtPointer(x, y, px, py, row, col);
				ids += (char)(hit < 0 ? 255 : hit);
			}
		}
		r.set("hash", hex64(fnv1a64((const uint8_t *)ids.data(), ids.size())));
		return;
	}
	std::vector<int> flat = ints(c.str("board"));
	if (flat.size() != 36) throw std::runtime_error("board needs 36 numbers");
	uint16 t[6][6];
	for (int i = 0; i < 36; i++) t[i / 6][i % 6] = (uint16)flat[i];
	// the events: b:key:dirs:x:y, x / y '-' = the pointer stays
	std::vector<Ev> events;
	std::string evs = c.str("ev");
	if (evs != "-") {
		size_t i = 0;
		while (i < evs.size()) {
			size_t j = evs.find(';', i);
			if (j == std::string::npos) j = evs.size();
			std::string one = evs.substr(i, j - i);
			std::vector<std::string> f;
			size_t a = 0;
			while (a <= one.size()) {
				size_t e = one.find(':', a);
				if (e == std::string::npos) e = one.size();
				f.push_back(one.substr(a, e - a));
				a = e + 1;
			}
			Ev ev;
			ev.b = atoi(f[0].c_str());
			ev.key = atoi(f[1].c_str());
			ev.dirs = atoi(f[2].c_str());
			ev.hasXY = f[3] != "-";
			ev.x = ev.hasXY ? atoi(f[3].c_str()) : 0;
			ev.y = ev.hasXY ? atoi(f[4].c_str()) : 0;
			events.push_back(ev);
			i = j + 1;
		}
	}
	const int limit = (int)c.num("limit");
	// the pointer words are 16-bit; the original compares them signed
	int px = (int16_t)(uint16_t)c.num("mx"), py = (int16_t)(uint16_t)c.num("my");
	int row = 0, col = 0, status = 0, presents = 0;
	size_t k = 0;
	std::string end = "ret";
	while (status == 0) {
		int hit = GuiPuzzle::cdPuzzleSelectAtPointer(px, py, px, py, row, col);
		presents++;
		int b = 0, key = 0, dirs = 0;
		if (k < events.size()) {
			const Ev &ev = events[k++];
			b = ev.b; key = ev.key; dirs = ev.dirs;
			if (ev.hasXY) { px = (int16_t)(uint16_t)ev.x; py = (int16_t)(uint16_t)ev.y; }
		}
		if (presents >= limit) { end = "limit"; break; }
		Common::KeyCode last = key == 0 ? Common::KEYCODE_INVALID : key == 1 ? Common::KEYCODE_ESCAPE : key == 0x1C ? Common::KEYCODE_RETURN : Common::KEYCODE_a;
		int kind, index, dir;
		bool waitRelease, pointerMoved;
		if (GuiPuzzle::cdPuzzleApplyInput(t, hit, (b & 2) != 0, (b & 1) != 0, last, dirs, row, col, status, kind, index, dir, waitRelease, pointerMoved, px, py)) {
			if (kind == 1) GuiPuzzle::slideRowTiles(t, index, dir);
			else if (kind == 2) GuiPuzzle::slideColumnTiles(t, index, dir);
			// waiting for the release: the next frame's input is read fresh (the original's wait stand-in clears the input; so does running out of events)
		}
	}
	r.set("end", end);
	r.setNum("ax", end == "ret" ? (status == 2 ? 2 : 0) : 0);
	std::string brd;
	for (int i = 0; i < 36; i++) brd += (i ? "," : "") + num(t[i / 6][i % 6]);
	r.set("board", brd);
	r.set("sel", num(col) + "," + num(row));
	r.set("mouse", num((uint16_t)px) + "," + num((uint16_t)py));
	r.setNum("presents", presents);
}

static struct Reg { Reg() { registerKind("puzzlecd", kindPuzzleCd); } } reg;
