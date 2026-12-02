// kind=music : the REAL engine's MusicPlayer driving a song, observed at the OPL chip: every write to the frequency / key-on registers (A0..A8, B0..B8)
// and to the rhythm register (BD), tick by tick. The chip itself is replaced by a recorder (the three functions below stand in for ScummVM's OPL
// emulator; build_h2.sh compiles this file and music.cpp with those four names prefixed h2_).
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/config-manager.h"
#include "comet/comet.h"
#include "comet/music.h"
#include "audio/softsynth/opl/mame.h"

namespace OPL {
namespace MAME {
static std::vector<std::pair<int, int> > g_writes;
FM_OPL *makeAdLibOPL(int rate) { return (FM_OPL *)calloc(1, sizeof(FM_OPL)); }
void OPLDestroy(FM_OPL *opl) { free(opl); }
void OPLWriteReg(FM_OPL *opl, int r, int v) { g_writes.push_back(std::make_pair(r & 0xFF, v & 0xFF)); }
void YM3812UpdateOne(FM_OPL *opl, int16 *buffer, int length) {}
}
}

namespace {
struct TestPlayer : Comet::MusicPlayer {
	TestPlayer(Comet::CometEngine *vm) : Comet::MusicPlayer(vm) {}
	using Comet::MusicPlayer::loadMusic;
	using Comet::MusicPlayer::fadeMusic;
	using Comet::MusicPlayer::update;
};
}

static void kindMusic(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(c.str("floppy") == "1", "S");
	std::vector<uint8_t> song = fileBytes(c.str("song"));
	int ticks = (int)c.num("ticks");
	ConfMan.registerDefault("music_all_voices", false);
	ConfMan.setBool("music_all_voices", c.num("all", 0) != 0);
	// `dump`: every chip write, "tick register value" per line (tick -1 = construction and load), for kind=musicwav
	FILE *dump = c.has("dump") ? fopen(c.str("dump").c_str(), "w") : nullptr;
	size_t dumped = 0;
	auto flush = [&](int t) {
		for (; dump && dumped < OPL::MAME::g_writes.size(); dumped++)
			fprintf(dump, "%d %d %d\n", t, OPL::MAME::g_writes[dumped].first, OPL::MAME::g_writes[dumped].second);
	};
	OPL::MAME::g_writes.clear();
	TestPlayer *player = new TestPlayer(vm);
	flush(-1);
	dumped = 0;
	OPL::MAME::g_writes.clear();
	player->loadMusic((char *)&song[0]);
	player->fadeMusic(0x7F, 0, 0x80);
	std::string out;
	{
		// the state the load leaves in these registers (the last value written to each), reported as tick -1
		std::map<int, int> last;
		for (size_t i = 0; i < OPL::MAME::g_writes.size(); i++) {
			int reg = OPL::MAME::g_writes[i].first;
			if ((reg >= 0xA0 && reg <= 0xA8) || (reg >= 0xB0 && reg <= 0xB8) || reg == 0xBD)
				last[reg] = OPL::MAME::g_writes[i].second;
		}
		out = "-1";
		for (std::map<int, int>::iterator it = last.begin(); it != last.end(); ++it) {
			char b[32];
			snprintf(b, sizeof b, ",%02x.%02x", it->first, it->second);
			out += b;
		}
	}
	flush(-1);
	size_t from = OPL::MAME::g_writes.size();
	for (int t = 0; t < ticks; t++) {
		player->update();
		flush(t);
		std::vector<std::pair<int, int> > tick;
		for (size_t i = from; i < OPL::MAME::g_writes.size(); i++) {
			int reg = OPL::MAME::g_writes[i].first;
			if ((reg >= 0xA0 && reg <= 0xA8) || (reg >= 0xB0 && reg <= 0xB8) || reg == 0xBD)
				tick.push_back(OPL::MAME::g_writes[i]);
		}
		from = OPL::MAME::g_writes.size();
		std::stable_sort(tick.begin(), tick.end(), [](const std::pair<int, int> &a, const std::pair<int, int> &b) { return a.first < b.first; });
		if (!tick.empty()) {
			char b[32];
			snprintf(b, sizeof b, "%s%d", out.empty() ? "" : ";", t);
			out += b;
			for (size_t i = 0; i < tick.size(); i++) {
				snprintf(b, sizeof b, ",%02x.%02x", tick[i].first, tick[i].second);
				out += b;
			}
		}
	}
	if (dump)
		fclose(dump);
	delete player;
	r.set("writes", out);
}

static struct Reg { Reg() { registerKind("music", kindMusic); } } reg;
