// Local test tool: records a playthrough as game-level actions and replays it. Not for submission.
#define FORBIDDEN_SYMBOL_ALLOW_ALL

#include <stdio.h>
#include <stdlib.h>
#include <vector>

#include "comet/autoplay.h"
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/dialog.h"
#include "comet/input.h"
#include "comet/inventory.h"
#include "comet/talktext.h"

namespace Comet {
namespace Autoplay {

// K walk/button: a=direction bits, b=button, x, y=hero at the end, n=ticks, e=ended by leaving the room
// V verb: a=0 look, 1 get, 2 talk    U item: a=item, b=used (else only taken in hand)    C choice: a=index
struct Event {
	char type;
	int module, scene, a, b, x, y, n, e;
};

static const int kStuckTicks = 900;	// a minute at the default speed

static bool initialised;
static FILE *record;
static std::vector<Event> &events = *new std::vector<Event>();
static int room = -1;
static uint pos;
static bool playing, synced;
static int waited, held, cooldown, lastX, lastY, still;
static int fixing;
static int verb = -1;
static Event segment;
static bool lastVerb[3];

static void init() {
	if (initialised)
		return;
	initialised = true;
	const char *path = getenv("COMET_REPLAY");
	if (path) {
		FILE *f = fopen(path, "r");
		if (!f) {
			printf("autoplay: cannot open %s\n", path);
			return;
		}
		Event ev;
		while (fscanf(f, " %c %d %d %d %d %d %d %d %d", &ev.type, &ev.module, &ev.scene, &ev.a, &ev.b, &ev.x, &ev.y, &ev.n, &ev.e) == 9)
			events.push_back(ev);
		fclose(f);
		playing = !events.empty();
		printf("autoplay: replaying %u actions\n", (uint)events.size());
	}
	// with both set, what the replay does is recorded again
	if ((path = getenv("COMET_RECORD"))) {
		record = fopen(path, "w");
		printf("autoplay: %s %s\n", record ? "recording to" : "cannot write", path);
	}
	fflush(stdout);
}

bool replaying() {
	init();
	return playing;
}

bool fast() {
	return replaying() && getenv("COMET_FAST");
}

static void write(const Event &ev) {
	if (!record)
		return;
	fprintf(record, "%c %d %d %d %d %d %d %d %d\n", ev.type, ev.module, ev.scene, ev.a, ev.b, ev.x, ev.y, ev.n, ev.e);
	fflush(record);
}

static Event here(CometEngine *vm, char type, int a) {
	Actor *hero = vm->_actors->getActor(0);
	Event ev = { type, vm->_currentModuleNumber, vm->_currentSceneNumber, a, 0, hero->_x, hero->_y, 0, 0 };
	return ev;
}

static void closeSegment() {
	if (segment.n)
		write(segment);
	segment.n = 0;
}

static void recordTick(CometEngine *vm) {
	Actor *hero = vm->_actors->getActor(0);
	const int bits = vm->_input->getWalkDirection() ? vm->_input->_arrowDirection : 0;
	const int button = vm->_input->_scriptKeybFlag && vm->isKeyInputEnabled();
	const bool moved = segment.n && (segment.module != vm->_currentModuleNumber || segment.scene != vm->_currentSceneNumber);

	if (moved) {
		segment.e = 1;
		closeSegment();
	} else if (segment.n && (segment.a != bits || segment.b != button)) {
		closeSegment();
	}
	if (bits || button) {
		if (!segment.n) {
			segment = here(vm, 'K', bits);
			segment.b = button;
		}
		segment.x = hero->_x;
		segment.y = hero->_y;
		++segment.n;
	}

	const bool verb[3] = { vm->_verbs.isLookRequested(), vm->_verbs.isGetRequested(), vm->_verbs.isTalkRequested() };
	for (int i = 0; i < 3; i++) {
		if (verb[i] && !lastVerb[i]) {
			closeSegment();
			write(here(vm, 'V', i));
		}
		lastVerb[i] = verb[i];
	}
}

static void stop(const char *why) {
	playing = false;
	printf("autoplay: %s after %u of %u actions, you have control\n", why, pos, (uint)events.size());
	fflush(stdout);
}

static bool passedTarget(int bits, const Actor *hero, const Event &ev) {
	return ((bits & 1) && hero->_y <= ev.y) || ((bits & 2) && hero->_y >= ev.y) ||
		((bits & 4) && hero->_x <= ev.x) || ((bits & 8) && hero->_x >= ev.x);
}

static void next() {
	++pos;
	waited = held = still = fixing = 0;
	cooldown = 3;
	if (pos == events.size())
		stop("finished");
}

static void replayTick(CometEngine *vm) {
	Input *input = vm->_input;
	Actor *hero = vm->_actors->getActor(0);
	input->_arrowDirection = 0;
	input->_scriptKeybFlag = 0;

	// the recording may start with rooms this version does not have (the CD prologue)
	if (!synced) {
		for (uint i = 0; i < events.size(); i++) {
			if (events[i].module == vm->_currentModuleNumber && events[i].scene == vm->_currentSceneNumber) {
				pos = i;
				synced = true;
				printf("autoplay: starting at action %u, room %d/%d\n", i + 1, vm->_currentModuleNumber, vm->_currentSceneNumber);
				fflush(stdout);
				break;
			}
		}
		if (!synced)
			return;
	}

	const Event ev = events[pos];
	const bool rightRoom = ev.module == vm->_currentModuleNumber && ev.scene == vm->_currentSceneNumber;

	if (++waited > kStuckTicks) {
		printf("autoplay: waiting for '%c' in room %d/%d at %d,%d; now in %d/%d at %d,%d\n", ev.type, ev.module, ev.scene, ev.x, ev.y,
			vm->_currentModuleNumber, vm->_currentSceneNumber, hero->_x, hero->_y);
		stop("stuck");
		return;
	}

	// a walk that left the room is over once the room changed
	if (ev.type == 'K' && held && !rightRoom) {
		next();
		return;
	}

	if (vm->_talkText->isActive() && !vm->_dialog->isRunning()) {
		if (waited % 20 == 0)
			vm->_talkText->stopText();
		return;
	}
	if (cooldown) {
		--cooldown;
		return;
	}
	if (!rightRoom || ev.type == 'C' || vm->_dialog->isRunning())
		return;
	if (!held && (!vm->isKeyInputEnabled() || input->getBlockedInput() == 15 || (hero->_walkStatus & 3)))
		return;

	// a room may still be moving the hero into place: act where the recording did
	if (ev.type == 'V' || ev.type == 'U') {
		still = (hero->_x == lastX && hero->_y == lastY) ? still + 1 : 0;
		lastX = hero->_x;
		lastY = hero->_y;
		if ((ABS(hero->_x - ev.x) > 1 || ABS(hero->_y - ev.y) > 1) && still < 60) {
			++held;
			return;
		}
	}

	switch (ev.type) {
	case 'K': {
		input->_arrowDirection = fixing ? fixing : ev.a;
		input->_scriptKeybFlag = fixing ? 0 : ev.b;
		waited = 0;
		++held;
		still = (hero->_x == lastX && hero->_y == lastY) ? still + 1 : 0;
		lastX = hero->_x;
		lastY = hero->_y;
		bool done = false;
		if (!ev.e) {
			// walk until the recorded position is passed, not for a number of ticks
			done = ev.a ? passedTarget(ev.a, hero, ev) || still > 15 : held >= ev.n;
		}
		if (fixing) {
			done = passedTarget(fixing, hero, ev) || still > 15;
		} else if (done && !ev.e && ev.a) {
			// the walk can drift on the other axis: steer to where the recording ended
			if ((ev.a & 3) && ABS(hero->_x - ev.x) > 3)
				fixing = hero->_x > ev.x ? 4 : 8;
			else if ((ev.a & 12) && ABS(hero->_y - ev.y) > 3)
				fixing = hero->_y > ev.y ? 1 : 2;
			if (fixing) {
				still = 0;
				done = false;
			}
		}
		if (done) {
			next();
		} else if (held > ev.n + 150) {
			printf("autoplay: walk in room %d/%d towards %d,%d ends at %d,%d\n", ev.module, ev.scene, ev.x, ev.y, hero->_x, hero->_y);
			stop("walk did not end");
		}
		break;
	}
	case 'V':
		// the game acts on verbs earlier in the frame than this, so ask on the next one
		verb = ev.a;
		next();
		break;
	case 'U':
		// what gives the item may still be running
		if (vm->_inventory.getStatus(ev.a) != 1) {
			if (waited == kStuckTicks)
				printf("autoplay: item %d is not carried (status %d)\n", ev.a, vm->_inventory.getStatus(ev.a));
			break;
		}
		vm->_inventory.selectItem(ev.a);
		if (ev.b)
			vm->useCurrentInventoryItem();
		next();
		break;
	default:
		stop("unknown action");
		break;
	}
}

void requestVerb(CometEngine *vm) {
	if (verb == 0)
		vm->_verbs.requestLook();
	else if (verb == 1)
		vm->_verbs.requestGet();
	else if (verb == 2)
		vm->_verbs.requestTalk();
	verb = -1;
}

void tick(CometEngine *vm) {
	init();
	if ((playing || record) && room != vm->_currentModuleNumber * 1000 + vm->_currentSceneNumber) {
		room = vm->_currentModuleNumber * 1000 + vm->_currentSceneNumber;
		Actor *hero = vm->_actors->getActor(0);
		printf("autoplay: room %d/%d, hero at %d,%d\n", vm->_currentModuleNumber, vm->_currentSceneNumber, hero->_x, hero->_y);
		fflush(stdout);
	}
	if (playing)
		replayTick(vm);
	if (record)
		recordTick(vm);
}

bool dialogChoice(int &selected, int count) {
	if (!playing || !synced || events[pos].type != 'C' || ++held < 15)
		return false;
	if (events[pos].a >= count) {
		stop("dialogue has fewer choices");
		return false;
	}
	selected = events[pos].a;
	next();
	return true;
}

void dialogConfirmed(CometEngine *vm, int selected) {
	if (record) {
		closeSegment();
		write(here(vm, 'C', selected));
	}
}

void itemUsed(CometEngine *vm, bool use) {
	if (record) {
		closeSegment();
		Event ev = here(vm, 'U', vm->_inventory.getSelectedItem());
		ev.b = use;
		write(ev);
	}
}

} // End of namespace Autoplay
} // End of namespace Comet
