// Local test tool: records a playthrough as game-level actions and replays it. Not for submission.
#ifndef COMET_AUTOPLAY_H
#define COMET_AUTOPLAY_H

namespace Comet {

class CometEngine;

namespace Autoplay {

bool replaying();
bool fast();
// Once per game tick, after input was turned into flags and before scripts run
void requestVerb(CometEngine *vm);
void tick(CometEngine *vm);
// Wherever input is read, menus included: runs the drive commands that work anywhere
void pump(CometEngine *vm);
// From the dialogue menu each tick; true when the replay confirms a choice
bool dialogChoice(int &selected, int count);
void dialogConfirmed(CometEngine *vm, int selected);
// An item was taken in hand (use = false) or used
void itemUsed(CometEngine *vm, bool use = true);

} // End of namespace Autoplay
} // End of namespace Comet

#endif
