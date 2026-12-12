// See fixture.h. The null backend is ScummVM's own file backends/platform/null/null.cpp, compiled here with the null driver switched on
// (this ScummVM build uses the SDL backend, so the null driver is not part of its libraries); its mixer comes from backends/mixer/null.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <strings.h>
#include <dirent.h>
#include <sys/stat.h>
#include <string>
#include <stdexcept>
#define FORBIDDEN_SYMBOL_ALLOW_ALL   // the fixture reads plain files with libc, which ScummVM headers forbid otherwise
#define USE_NULL_DRIVER 1
#define main null_driver_main   // null.cpp has a main() of its own; the runner has the real one
#include "backends/saves/default/default-saves.h"
#include "backends/platform/null/null.cpp"
#undef main
#include "backends/mixer/null/null-mixer.cpp"
#include "backends/modular-backend.cpp"
#include "common/archive.h"
#include "common/config-manager.h"
#include "common/memstream.h"
#include "common/system.h"
#include "graphics/surface.h"
#include "backends/graphics/null/null-graphics.h"
#include "comet/comet.h"
#include "comet/metaengine.h"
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

std::vector<std::vector<unsigned char> > *captureSink = nullptr;
void (*frameHook)(const unsigned char *) = nullptr;

// The null backend has no screen (lockScreen() returns nothing); effects that read the displayed picture need one, so it keeps a real buffer.
static unsigned char g_pal[768];

class BufferGraphics : public NullGraphicsManager {
public:
	void setPalette(const byte *colors, uint start, uint num) override { memcpy(g_pal + start * 3, colors, num * 3); }
	void grabPalette(byte *colors, uint start, uint num) const override { memcpy(colors, g_pal + start * 3, num * 3); }
	BufferGraphics() { memset(&_screen, 0, sizeof(_screen)); }
	void warpMouse(int x, int y) override {
		// a real backend moves the pointer and reports it as a motion event: queue one now, ahead of the remaining scripted events
		FixtureEvent m = { g_system->getMillis(), 2, 0, x, y, 0 };
		scriptedEvents.insert(scriptedEvents.begin() + nextScripted, m);
	}
	~BufferGraphics() { _screen.free(); }
	void initSize(uint width, uint height, const Graphics::PixelFormat *format = NULL) override {
		NullGraphicsManager::initSize(width, height, format);
		_screen.free();
		_screen.create(width, height, format ? *format : Graphics::PixelFormat::createFormatCLUT8());
		memset(_screen.getPixels(), 0, (size_t)_screen.pitch * height);
	}
	void copyRectToScreen(const void *buf, int pitch, int x, int y, int w, int h) override {
		if (!_screen.getPixels()) return;
		if (getenv("CORUN_TRACE")) fprintf(stderr, "copyRect %d,%d %dx%d pitch %d t=%u\n", x, y, w, h, pitch, (unsigned)g_system->getMillis());
		if (frameHook && x == 0 && y == 0 && w == 320 && h == 200 && pitch == 320)
			frameHook((const unsigned char *)buf);
		if (captureSink && x == 0 && y == 0 && w == 320 && h == 200 && pitch == 320)
			captureSink->push_back(std::vector<unsigned char>((const unsigned char *)buf, (const unsigned char *)buf + 64000));
		for (int row = 0; row < h; row++)
			memcpy((byte *)_screen.getBasePtr(x, y + row), (const byte *)buf + row * pitch, w * _screen.format.bytesPerPixel);
	}
	Graphics::Surface *lockScreen() override { return _screen.getPixels() ? &_screen : NULL; }
private:
	Graphics::Surface _screen;
};

// Save manager that counts openForLoading calls: calls beyond the limit are load requests of the game (the screen's own listing opens each file once); they are logged and
// end the case with FixtureLoad, so that a load screen can be driven up to its choice without restoring a whole game.
static int saveOpens = 0, saveOpenLimit = 1000000;
static std::vector<std::string> loadRequests;
class RecordingSaves : public DefaultSaveFileManager {
public:
	Common::InSaveFile *openForLoading(const Common::String &filename) override {
		if (++saveOpens > saveOpenLimit) { loadRequests.push_back(filename.c_str()); throw FixtureLoad(); }
		return DefaultSaveFileManager::openForLoading(filename);
	}
};

class VirtualTimeSystem : public OSystem_NULL {
public:
	VirtualTimeSystem() : OSystem_NULL(true), _now(0) {}
	void hookSaves() { delete _savefileManager; _savefileManager = new RecordingSaves(); }
	void useBufferScreen() { delete _graphicsManager; _graphicsManager = new BufferGraphics(); }
	uint32 getMillis(bool skipRecord = false) override { if (autoAdvance) _now += autoAdvance; return _now; }
	// the null mixer only plays when it is asked to mix: one block per 'chunk' of virtual time (voice samples then end, as the original's sample driver reports them not playing / done)
	uint32 mixedUntil = 0;
	void pumpMixer() {
		if (getenv("CORUN_NOMIX")) return;
		NullMixerManager *m = dynamic_cast<NullMixerManager *>(_mixerManager);
		if (!m) return;
		while (mixedUntil + 40 <= _now) { m->update(1); mixedUntil += 40; }
	}
	unsigned autoAdvance = 0;       // milliseconds that pass at every reading of the clock (for engine code that busy-waits on getMillis)
	uint32 now() const { return _now; }
	void delayMillis(uint msecs) override {
		_now += msecs;
		if (autoAdvance) pumpMixer();
		if (!scriptedEvents.empty() && nextScripted >= scriptedEvents.size() && _now > scriptedEvents.back().time + 8000)
			throw FixtureHang();		// every scripted input was delivered long ago and the screen still waits: report a hang instead of waiting for the timeout
	}
	bool pollEvent(Common::Event &event) override {
		if (nextScripted < scriptedEvents.size() && scriptedEvents[nextScripted].time <= _now) {
			const FixtureEvent &e = scriptedEvents[nextScripted++];
			event = Common::Event();
			switch (e.type) {
			case 0: case 1:
				event.type = e.type == 0 ? Common::EVENT_KEYDOWN : Common::EVENT_KEYUP;
				event.kbd.keycode = (Common::KeyCode)e.keycode;
				event.kbd.ascii = e.ascii;
				event.kbd.flags = 0;
				break;
			case 2: event.type = Common::EVENT_MOUSEMOVE; break;
			case 3: event.type = Common::EVENT_LBUTTONDOWN; break;
			case 4: event.type = Common::EVENT_LBUTTONUP; break;
			case 5: event.type = Common::EVENT_RBUTTONDOWN; break;
			default: event.type = Common::EVENT_RBUTTONUP; break;
			}
			// a real backend reports the pointer's position with every mouse event: a button event takes it from the last motion (a script's or a warp's)
			if (e.type == 2) {
				pointerX = e.x;
				pointerY = e.y;
			}
			if (e.type >= 2) {
				event.mouse.x = pointerX;
				event.mouse.y = pointerY;
			}
			return true;
		}
		return false;
	}
private:
	uint32 _now;
	int pointerX = 0, pointerY = 0;
};

bool started = false;
Comet::CometGameDescription descriptions[2];

}

void fixtureSaveDir(const std::string &dir) {
	mkdir(dir.c_str(), 0755);
	ConfMan.set("savepath", dir.c_str());
}

void fixtureSaveOpenLimit(int limit) { saveOpens = 0; saveOpenLimit = limit; loadRequests.clear(); }
std::vector<std::string> fixtureLoadRequests() { return loadRequests; }

unsigned fixtureNow() {
	return g_system->getMillis();
}

void fixtureClockAutoAdvance(unsigned ms) {
	dynamic_cast<VirtualTimeSystem *>(g_system)->autoAdvance = ms;
}

const unsigned char *fixturePalette() {
	return g_pal;
}

void fixtureFrameHook(void (*hook)(const unsigned char *)) {
	frameHook = hook;
}

void fixtureCaptureFrames(std::vector<std::vector<unsigned char> > *sink) {
	captureSink = sink;
}

void fixtureScriptEvents(const std::vector<FixtureEvent> &events) {
	scriptedEvents = events;
	nextScripted = 0;
}

void fixtureStart(const std::string &gameDir) {
	if (!started) {
		VirtualTimeSystem *system = new VirtualTimeSystem();
		g_system = system;
		g_system->initBackend();
		system->hookSaves();
		system->useBufferScreen();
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
	// The screen tests drive the game's own save / load screens, not ScummVM's dialogs
	ConfMan.setBool("originalsaveload", true);
	Comet::CometEngine *vm = new Comet::CometEngine(g_system, &d);
	// ScummVM's save header, save list and thumbnail go through the engine's meta engine
	static CometMetaEngine metaEngine;
	vm->setMetaEngine(&metaEngine);
	return vm;
}
