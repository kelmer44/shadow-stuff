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
struct FixtureEvent { unsigned time; int type; int keycode; };
void fixtureScriptEvents(const std::vector<FixtureEvent> &events);

#endif
