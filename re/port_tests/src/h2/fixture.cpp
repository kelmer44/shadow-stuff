// See fixture.h. The null backend is ScummVM's own file backends/platform/null/null.cpp, compiled here with the null driver switched on
// (this ScummVM build uses the SDL backend, so the null driver is not part of its libraries); its mixer comes from backends/mixer/null.
#include <stdio.h>
#include <stdlib.h>
#include <strings.h>
#include <dirent.h>
#include <string>
#include <stdexcept>
#define FORBIDDEN_SYMBOL_ALLOW_ALL   // the fixture reads plain files with libc, which ScummVM headers forbid otherwise
#define USE_NULL_DRIVER 1
#define main null_driver_main   // null.cpp has a main() of its own; the runner has the real one
#include "backends/platform/null/null.cpp"
#undef main
#include "backends/mixer/null/null-mixer.cpp"
#include "backends/modular-backend.cpp"
#include "common/archive.h"
#include "common/config-manager.h"
#include "common/memstream.h"
#include "common/system.h"
#include "comet/comet.h"
#include "comet/detection.h"
#include "fixture.h"

namespace {

// ScummVM's own file system layer needs a configured domain; the engine opens files by plain name, so a case-insensitive directory
// archive (the same idea as kind_pak's) is added to the search set.
class DirArchive : public Common::Archive {
public:
	explicit DirArchive(const std::string &dir) : _dir(dir) {}
	bool hasFile(const Common::Path &path) const override { return !find(path).empty(); }
	int listMembers(Common::ArchiveMemberList &) const override { return 0; }
	const Common::ArchiveMemberPtr getMember(const Common::Path &) const override { return Common::ArchiveMemberPtr(); }
	Common::SeekableReadStream *createReadStreamForMember(const Common::Path &path) const override {
		std::string real = find(path);
		if (real.empty()) return nullptr;
		FILE *f = fopen(real.c_str(), "rb");
		if (!f) return nullptr;
		fseek(f, 0, SEEK_END);
		long n = ftell(f);
		fseek(f, 0, SEEK_SET);
		byte *buf = (byte *)malloc(n ? n : 1);
		if (fread(buf, 1, n, f) != (size_t)n) { fclose(f); free(buf); return nullptr; }
		fclose(f);
		return new Common::MemoryReadStream(buf, n, DisposeAfterUse::YES);
	}
private:
	std::string find(const Common::Path &path) const {
		std::string want = path.toString().c_str();
		DIR *d = opendir(_dir.c_str());
		if (!d) return "";
		std::string hit;
		while (struct dirent *e = readdir(d))
			if (strcasecmp(e->d_name, want.c_str()) == 0) { hit = _dir + "/" + e->d_name; break; }
		closedir(d);
		return hit;
	}
	std::string _dir;
};

std::vector<FixtureEvent> scriptedEvents;
size_t nextScripted = 0;

class VirtualTimeSystem : public OSystem_NULL {
public:
	VirtualTimeSystem() : OSystem_NULL(true), _now(0) {}
	uint32 getMillis(bool skipRecord = false) override { return _now; }
	void delayMillis(uint msecs) override { _now += msecs; }
	bool pollEvent(Common::Event &event) override {
		if (nextScripted < scriptedEvents.size() && scriptedEvents[nextScripted].time <= _now) {
			const FixtureEvent &e = scriptedEvents[nextScripted++];
			event = Common::Event();
			event.type = e.type == 0 ? Common::EVENT_KEYDOWN : Common::EVENT_KEYUP;
			event.kbd.keycode = (Common::KeyCode)e.keycode;
			event.kbd.ascii = 0;
			event.kbd.flags = 0;
			return true;
		}
		return false;
	}
private:
	uint32 _now;
};

bool started = false;
Comet::CometGameDescription descriptions[2];

}

void fixtureScriptEvents(const std::vector<FixtureEvent> &events) {
	scriptedEvents = events;
	nextScripted = 0;
}

void fixtureStart(const std::string &gameDir) {
	if (!started) {
		g_system = new VirtualTimeSystem();
		g_system->initBackend();
		started = true;
	}
	SearchMan.add(Common::String(("h2-" + gameDir).c_str()), new DirArchive(gameDir), 0, true);
}

Comet::CometEngine *fixtureEngine(bool floppy, const char *language) {
	Comet::CometGameDescription &d = descriptions[floppy ? 1 : 0];
	memset(&d, 0, sizeof(d));
	d.desc.gameId = "comet";
	d.desc.platform = Common::kPlatformDOS;
	switch (language[0]) {
	case 'D': d.desc.language = Common::DE_DEU; break;
	case 'I': d.desc.language = Common::IT_ITA; break;
	case 'S': d.desc.language = Common::ES_ESP; break;
	case 'T': d.desc.language = Common::FR_FRA; break;
	default: d.desc.language = Common::EN_ANY; break;
	}
	d.gameID = Comet::GID_COMET;
	d.features = floppy ? Comet::GF_FLOPPY : 0;
	return new Comet::CometEngine(g_system, &d);
}
