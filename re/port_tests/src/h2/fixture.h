// H2 fixture: the REAL, unchanged CometEngine running on ScummVM's own headless backend (the null backend, the one ScummVM's unit
// tests use): a working OSystem with timer, event, save-file managers, a null graphics manager and a null mixer, no window and no sound.
// Nothing of the engine is replaced; a kind builds the parts it needs the way CometEngine::run() does, from the real game files.
#ifndef PORT_H2_FIXTURE_H
#define PORT_H2_FIXTURE_H

#include <string>
#include <vector>

namespace Comet { class CometEngine; }

// Creates the system once (idempotent) and returns it ready; installs ScummVM's file search for `gameDir` (case-insensitive file names).
void fixtureStart(const std::string &gameDir);

// A real CometEngine for the Shadow of the Comet CD (isFloppy = false) or floppy description; only its constructor has run.
// Language: "E", "D", "I", "S" or "T" (the letter of the language file).
Comet::CometEngine *fixtureEngine(bool floppy, const char *language);

// Scripted input and virtual time (Step 71): the system's clock only moves when the engine waits (delayMillis), so frame pacing costs nothing, and key
// events are delivered when the virtual clock reaches their time. type 0 = key down, 1 = key up; keycode is a Common::KeyCode.
// Loop driver (Step 127): type 2 = mouse move to (x, y), 3 / 4 = left button down / up, 5 / 6 = right button down / up (the mouse events carry x, y);
// key events carry `ascii` (what the keyboard would type for the key, 0 if none). The trailing members default to 0 in brace initialisers.
struct FixtureHang {};
struct FixtureEvent { unsigned time; int type; int keycode; int x; int y; int ascii; };
void fixtureScriptEvents(const std::vector<FixtureEvent> &events);

// Every picture the engine presents (copyRectToScreen of the whole screen) is appended here while a sink is set (a demo / debugging aid).
// Directory the engine's save files go to (created if missing); the save-file manager of the null system reads it from the configuration.
void fixtureSaveDir(const std::string &dir);
void fixtureFrameHook(void (*hook)(const unsigned char *));
struct FixtureStop {};
// thrown when a screen asks for a saved game beyond the limit of fixtureSaveOpenLimit()
struct FixtureLoad {};
const unsigned char *fixturePalette();
void fixtureClockAutoAdvance(unsigned ms);
void fixtureSaveOpenLimit(int limit);
std::vector<std::string> fixtureLoadRequests();

// The virtual clock now, in milliseconds.
unsigned fixtureNow();

void fixtureCaptureFrames(std::vector<std::vector<unsigned char> > *sink);

#endif
