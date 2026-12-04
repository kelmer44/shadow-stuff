// Local test tool: records a playthrough as game-level actions and replays it. Not for submission.
#define FORBIDDEN_SYMBOL_ALLOW_ALL

#include <stdio.h>
#include <stdlib.h>
#include <vector>
#include <string>
#include <deque>
#include <functional>
#include <queue>
#include <set>

#include "common/events.h"
#include "common/system.h"
#include "graphics/paletteman.h"
#include "graphics/surface.h"

#include "comet/autoplay.h"
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/dialog.h"
#include "comet/input.h"
#include "comet/inventory.h"
#include "comet/resourcemgr.h"
#include "comet/scene.h"
#include "comet/script.h"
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
	return (replaying() || getenv("COMET_DRIVE")) && getenv("COMET_FAST");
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

// Drive mode (COMET_DRIVE=<command file>): runs one command per line, in order, and keeps reading as lines
// are appended, so the same file serves a prepared route and a live session. See README.md.
namespace Drive {

static FILE *file;
static std::string &partial = *new std::string();
static std::deque<std::string> &queue = *new std::deque<std::string>();
static bool on, started;
static int number, ticks, lastHeroX, lastHeroY, startRoom;
static uint32 sleepUntil;
static bool keyDown, mouseDown;
static Common::KeyState heldKey;
static Common::Point heldMouse;

static void say(const char *what, const char *detail) {
	printf("drive: %s %d %s\n", what, number, detail);
	fflush(stdout);
}

static void init() {
	static bool done;
	if (done)
		return;
	done = true;
	const char *path = getenv("COMET_DRIVE");
	if (!path)
		return;
	file = fopen(path, "r");
	on = file != nullptr;
	printf("drive: %s %s\n", on ? "reading" : "cannot open", path);
	fflush(stdout);
}

static void readMore() {
	char buf[256];
	clearerr(file);
	while (fgets(buf, sizeof(buf), file)) {
		partial += buf;
		if (partial[partial.size() - 1] != '\n')
			continue;
		partial.erase(partial.size() - 1);
		if (!partial.empty() && partial[0] != '#')
			queue.push_back(partial);
		partial.clear();
	}
}

static int room(CometEngine *vm) {
	return vm->_currentModuleNumber * 1000 + vm->_currentSceneNumber;
}

static void finish(const char *what, const std::string &detail) {
	say(what, detail.c_str());
	queue.pop_front();
	++number;
	ticks = 0;
	started = false;
}

// A failed step ends a route: what follows assumes it worked. A live session keeps going.
static void giveUp() {
	queue.clear();
	if (!getenv("COMET_DRIVE_LIVE"))
		Engine::quitGame();
}

static void ok() {
	finish("ok", queue.front());
}

static void dumpState(CometEngine *vm) {
	Actor *hero = vm->_actors->getActor(0);
	printf("state: room %d/%d hero %d,%d dir %d blocked %d input %d talk %d dialog %d\n", vm->_currentModuleNumber,
		vm->_currentSceneNumber, hero->_x, hero->_y, hero->_direction, vm->_input->getBlockedInput(),
		vm->isKeyInputEnabled(), vm->_talkText->isActive(), vm->_dialog->isRunning());
	for (int i = 1; i <= 4; i++) {
		const Actor *actor = vm->_actors->getActor(i);
		if (actor->_life > 0)
			printf("state: actor %d at %d,%d\n", i, actor->_x, actor->_y);
	}
	for (uint i = 0; i < vm->_scene->_exits.size(); i++) {
		int x1, y1, x2, y2;
		vm->_scene->getExitRect(i, x1, y1, x2, y2);
		printf("state: exit %d/%d dir %d at %d,%d..%d,%d\n", vm->_scene->_exits[i].moduleNumber,
			vm->_scene->_exits[i].sceneNumber, vm->_scene->_exits[i].directionIndex, x1, y1, x2, y2);
	}
	for (uint i = 0; i < vm->_scene->_sceneItems.size(); i++) {
		const SceneItem &item = vm->_scene->_sceneItems[i];
		if (item.active)
			printf("state: hotspot %d at %d,%d (%s)\n", item.itemIndex, item.x, item.y,
				item.paramType ? "?" : (const char *)vm->_inventoryItemNames->getString(item.itemIndex));
	}
	for (int i = 0; i < 256; i++)
		if (vm->_inventory.getStatus(i) > 0)
			printf("state: carrying %d (%s)%s\n", i, (const char *)vm->_inventoryItemNames->getString(i),
				vm->_inventory.getSelectedItem() == i ? " in hand" : "");
	fflush(stdout);
}

// The game screen as a 24-bit BMP, without needing any screen recording permission
static bool shot(const char *path) {
	Graphics::Surface *screen = g_system->lockScreen();
	if (!screen)
		return false;
	byte palette[768];
	g_system->getPaletteManager()->grabPalette(palette, 0, 256);
	FILE *f = screen->format.bytesPerPixel == 1 ? fopen(path, "wb") : nullptr;
	if (f) {
		const int w = screen->w, h = screen->h, row = (w * 3 + 3) & ~3;
		byte header[54] = { 'B', 'M' };
		const uint32 values[][2] = { { 2, 54 + (uint32)row * h }, { 10, 54 }, { 14, 40 }, { 18, (uint32)w }, { 22, (uint32)h }, { 26, 1 | (24 << 16) } };
		for (int i = 0; i < 6; i++)
			WRITE_LE_UINT32(header + values[i][0], values[i][1]);
		fwrite(header, 1, 54, f);
		std::vector<byte> line(row);
		for (int y = h - 1; y >= 0; y--) {
			const byte *src = (const byte *)screen->getBasePtr(0, y);
			for (int x = 0; x < w; x++)
				for (int c = 0; c < 3; c++)
					line[x * 3 + c] = palette[src[x] * 3 + 2 - c];
			fwrite(line.data(), 1, row, f);
		}
		fclose(f);
	}
	g_system->unlockScreen();
	return f != nullptr;
}

static void pushKey(Common::EventType type) {
	Common::Event event;
	event.type = type;
	event.kbd = heldKey;
	g_system->getEventManager()->pushEvent(event);
}

static void pushMouse(Common::EventType type) {
	Common::Event event;
	event.type = type;
	event.mouse = heldMouse;
	g_system->getEventManager()->pushEvent(event);
}

static bool parseKey(const char *name, Common::KeyState &key) {
	static const struct { const char *name; Common::KeyCode code; uint16 ascii; } kKeys[] = {
		{ "return", Common::KEYCODE_RETURN, 13 }, { "escape", Common::KEYCODE_ESCAPE, 27 }, { "space", Common::KEYCODE_SPACE, 32 },
		{ "up", Common::KEYCODE_UP, 0 }, { "down", Common::KEYCODE_DOWN, 0 }, { "left", Common::KEYCODE_LEFT, 0 },
		{ "right", Common::KEYCODE_RIGHT, 0 }, { "backspace", Common::KEYCODE_BACKSPACE, 8 }
	};
	for (uint i = 0; i < ARRAYSIZE(kKeys); i++)
		if (!strcmp(name, kKeys[i].name)) {
			key = Common::KeyState(kKeys[i].code, kKeys[i].ascii);
			return true;
		}
	if (strlen(name) != 1)
		return false;
	key = Common::KeyState((Common::KeyCode)name[0], name[0]);
	return true;
}

// Commands that make sense inside menus and puzzles too
static void pump(CometEngine *vm) {
	init();
	if (!on)
		return;
	readMore();
	if (g_system->getMillis() < sleepUntil)
		return;
	if (keyDown) {
		pushKey(Common::EVENT_KEYUP);
		keyDown = false;
		sleepUntil = g_system->getMillis() + 150;
		ok();
		return;
	}
	if (mouseDown) {
		pushMouse(Common::EVENT_LBUTTONUP);
		mouseDown = false;
		sleepUntil = g_system->getMillis() + 150;
		ok();
		return;
	}
	if (queue.empty())
		return;
	char cmd[32] = "", arg[200] = "";
	int a = 0, b = 0;
	sscanf(queue.front().c_str(), "%31s %199s", cmd, arg);
	sscanf(queue.front().c_str(), "%*s %d %d", &a, &b);
	if (!strcmp(cmd, "key")) {
		if (!parseKey(arg, heldKey)) {
			finish("FAIL", "unknown key: " + queue.front());
			return;
		}
		pushKey(Common::EVENT_KEYDOWN);
		keyDown = true;
		sleepUntil = g_system->getMillis() + 100;
	} else if (!strcmp(cmd, "click") || !strcmp(cmd, "move")) {
		heldMouse = Common::Point(a, b);
		g_system->warpMouse(a, b);
		pushMouse(Common::EVENT_MOUSEMOVE);
		if (cmd[0] == 'c') {
			pushMouse(Common::EVENT_LBUTTONDOWN);
			mouseDown = true;
			sleepUntil = g_system->getMillis() + 100;
		} else {
			ok();
		}
	} else if (!strcmp(cmd, "msleep")) {
		sleepUntil = g_system->getMillis() + a;
		ok();
	} else if (!strcmp(cmd, "shot")) {
		finish(shot(arg) ? "ok" : "FAIL", queue.front());
	} else if (!strcmp(cmd, "state")) {
		dumpState(vm);
		ok();
	} else if (!strcmp(cmd, "quit")) {
		ok();
		Engine::quitGame();
	}
}

// Path finding over a 2 pixel grid, asking the engine's own collision tests where the hero's feet fit.
// Directions are the game's: 1 up, 2 right, 3 down, 4 left.
static const int kStepX[] = { 0, 0, 2, 0, -2 }, kStepY[] = { 0, -2, 0, 2, 0 };
static const int kArrows[] = { 0, 1, 8, 2, 4 };
static const int kCols = 160, kRows = 100;

struct Goal {
	char type;	// 'p' point, 'e' exit, 'i' item in sight, 'z' feet in a script's rectangle, 'n' near an actor
	int x, y, exit, item, x2, y2;
};
struct Waypoint {
	int x, y, dir;
};

static std::vector<Waypoint> &route = *new std::vector<Waypoint>();
static std::set<int> &obstacles = *new std::set<int>();	// cells found blocked while walking
static uint leg;
static int stalled, replans, goalDir, faceDir;
static bool planned;

static Common::Rect feet(const Actor *hero, int x, int y) {
	return Common::Rect(x - hero->_deltaX, y - hero->_deltaY, x + hero->_deltaX, y);
}

// Floor the route says to keep off (traps), for the room it was given in
static std::vector<std::pair<int, Common::Rect> > &avoided = *new std::vector<std::pair<int, Common::Rect> >();

// Room kept from creatures (actors 1 and 2) by "dodge"; 0 otherwise
static int dodgeSpace;

static bool unobstructed(CometEngine *vm, Common::Rect rect) {
	Common::Rect other;
	for (int i = 1; dodgeSpace && i <= 2; i++)
		if (vm->_actors->getActor(i)->_life > 0 &&
			vm->rectCompare(rect, vm->_actors->getActor(i)->getProximityRect(dodgeSpace, dodgeSpace)))
			return false;
	for (uint i = 0; i < avoided.size(); i++)
		if (avoided[i].first == vm->_currentModuleNumber * 1000 + vm->_currentSceneNumber &&
			vm->rectCompare(avoided[i].second, rect))
			return false;
	return !vm->_scene->checkCollisionWithBlockingRects(rect, other) && !vm->_actors->checkCollisionWithActors(0, rect, other);
}

// What the engine would allow for a step in dir that ends here: its boundary test depends on the direction
static bool fits(CometEngine *vm, int x, int y, int dir) {
	const Common::Rect rect = feet(vm->_actors->getActor(0), x, y);
	return !vm->_scene->checkCollisionWithBounds(rect, dir) && unobstructed(vm, rect) &&
		!obstacles.count(y / 2 * kCols + x / 2);
}

// Whether pushing on in dir from here ends in the wanted exit
static bool leadsToExit(CometEngine *vm, int x, int y, int dir, int exit) {
	const Actor *hero = vm->_actors->getActor(0);
	for (int i = 0; i < 200; i++) {
		x += kStepX[dir];
		y += kStepY[dir];
		// in the engine's order: the boundary, with any exit there, comes before blocking boxes
		const Common::Rect rect = feet(hero, x, y);
		if (vm->_scene->checkCollisionWithBounds(rect, dir)) {
			const uint16 hit = vm->_scene->checkCollisionWithExits(rect, dir);
			return hit && COLLISION_INDEX(hit) == exit;
		}
		if (!unobstructed(vm, rect))
			return false;
		if (x < 0 || x > 319 || y < 0 || y > 199)
			return false;
	}
	return false;
}

static bool seesItem(CometEngine *vm, int x, int y, int dir, int item) {
	Actor *hero = vm->_actors->getActor(0);
	const int oldX = hero->_x, oldY = hero->_y, oldDir = hero->_direction;
	hero->_x = x;
	hero->_y = y;
	hero->_direction = dir;
	const SceneItem *found = vm->_scene->getSceneItemAt(hero->calcSightRect(0, 50));
	hero->_x = oldX;
	hero->_y = oldY;
	hero->_direction = oldDir;
	return found && found->itemIndex == item;
}

// The scripts' own tests: the feet overlap the rectangle, or are close to an actor
static bool inArea(CometEngine *vm, const Goal &goal, int x, int y) {
	const Common::Rect rect = feet(vm->_actors->getActor(0), x, y);
	if (goal.type == 'n')
		return vm->rectCompare(rect, vm->_actors->getActor(goal.item)->getProximityRect(40, 40));
	return vm->rectCompare(Common::Rect(goal.x, goal.y, goal.x2, goal.y2), rect);
}

static bool reached(CometEngine *vm, const Goal &goal, int x, int y, int dir) {
	if (goal.type == 'z' || goal.type == 'n')
		return inArea(vm, goal, x, y);
	if (goal.type == 'e')
		return leadsToExit(vm, x, y, goalDir, goal.exit) && dir == goalDir;
	if (goal.type == 'i')
		return seesItem(vm, x, y, dir, goal.item);
	return ABS(x - goal.x) <= 2 && ABS(y - goal.y) <= 2;
}

// Cheapest way to the goal, turns and walls being dear. A point that cannot be reached is
// replaced by the nearest place that can, if that is close.
static bool plan(CometEngine *vm, const Goal &goal) {
	const Actor *hero = vm->_actors->getActor(0);
	const int states = kCols * kRows * 4;
	std::vector<int> cost(states, 1 << 30), from(states, -1);
	typedef std::pair<int, int> Entry;
	std::priority_queue<Entry, std::vector<Entry>, std::greater<Entry> > open;
	const int startCell = CLIP(hero->_y / 2, 0, kRows - 1) * kCols + CLIP(hero->_x / 2, 0, kCols - 1);
	for (int dir = 1; dir <= 4; dir++) {
		const int state = startCell * 4 + dir - 1;
		cost[state] = dir == hero->_direction ? 0 : 10;
		open.push(Entry(cost[state], state));
	}
	int found = -1, closest = -1, closestDist = 1 << 30;
	while (!open.empty()) {
		const Entry entry = open.top();
		open.pop();
		const int state = entry.second;
		if (entry.first > cost[state])
			continue;
		const int cell = state / 4, dir = state % 4 + 1;
		const int x = cell % kCols * 2, y = cell / kCols * 2;
		if (reached(vm, goal, x, y, dir)) {
			found = state;
			break;
		}
		const int dist = ABS(x - goal.x) + ABS(y - goal.y);
		if (goal.type == 'p' && dist < closestDist) {
			closest = state;
			closestDist = dist;
		}
		// Parker can also turn where he stands, which may be all that picking something up needs
		for (int next = 1; goal.type == 'i' && next <= 4; next++) {
			const int to = cell * 4 + next - 1;
			if (entry.first + 8 < cost[to]) {
				cost[to] = entry.first + 8;
				from[to] = state;
				open.push(Entry(cost[to], to));
			}
		}
		for (int next = 1; next <= 4; next++) {
			const int nx = x + kStepX[next], ny = y + kStepY[next];
			if (nx < 0 || nx > 318 || ny < 0 || ny > 198 || !fits(vm, nx, ny, next))
				continue;
			const bool tight = !fits(vm, MAX(nx - 4, 0), ny, 4) || !fits(vm, MIN(nx + 4, 319), ny, 2) ||
				!fits(vm, nx, MAX(ny - 4, 0), 1) || !fits(vm, nx, ny + 4, 3);
			const int total = entry.first + 2 + (next != dir ? 12 : 0) + (tight ? 3 : 0);
			const int to = (ny / 2 * kCols + nx / 2) * 4 + next - 1;
			if (total < cost[to]) {
				cost[to] = total;
				from[to] = state;
				open.push(Entry(total, to));
			}
		}
	}
	if (found < 0 && goal.type == 'p' && closestDist <= 12)
		found = closest;
	route.clear();
	leg = 0;
	if (found < 0)
		return false;
	int lastDir = 0;
	faceDir = found % 4 + 1;
	for (int state = found; from[state] >= 0; state = from[state]) {
		if (from[state] / 4 == state / 4)
			continue;
		const int cell = state / 4, dir = state % 4 + 1;
		if (dir != lastDir) {
			const Waypoint point = { cell % kCols * 2, cell / kCols * 2, dir };
			route.insert(route.begin(), point);
			lastDir = dir;
		}
	}
	return true;
}

static void forgetPath() {
	obstacles.clear();
	route.clear();
	leg = stalled = replans = 0;
	planned = false;
}

// One tick towards the goal: the arrow bits to hold, 0 once there, -1 when there is no way
static int follow(CometEngine *vm, const Goal &goal) {
	const Actor *hero = vm->_actors->getActor(0);
	if (planned && hero->_x == lastHeroX && hero->_y == lastHeroY) {
		if (++stalled > 12) {
			// something is in the way that the search did not see
			const int dir = leg < route.size() ? route[leg].dir : goal.type == 'e' ? goalDir : hero->_direction;
			const int ax = CLIP(hero->_x + 3 * kStepX[dir], 0, 319), ay = CLIP(hero->_y + 3 * kStepY[dir], 0, 199);
			obstacles.insert(ay / 2 * kCols + ax / 2);
			planned = false;
			stalled = 0;
			if (++replans > 8)
				return -1;
		}
	} else {
		stalled = 0;
	}
	lastHeroX = hero->_x;
	lastHeroY = hero->_y;
	if (!planned) {
		if (!plan(vm, goal))
			return -1;
		planned = true;
	}
	while (leg < route.size()) {
		const Waypoint &point = route[leg];
		const bool passed = point.dir == 1 ? hero->_y <= point.y : point.dir == 2 ? hero->_x >= point.x :
			point.dir == 3 ? hero->_y >= point.y : hero->_x <= point.x;
		if (!passed)
			return kArrows[point.dir];
		++leg;
	}
	if (goal.type == 'e')
		return kArrows[goalDir];
	if (goal.type == 'p' && ABS(hero->_x - goal.x) <= 10 && ABS(hero->_y - goal.y) <= 10)
		return 0;
	if (goal.type == 'i' && seesItem(vm, hero->_x, hero->_y, hero->_direction, goal.item))
		return 0;
	if ((goal.type == 'z' || goal.type == 'n') && inArea(vm, goal, hero->_x, hero->_y))
		return 0;
	if (goal.type == 'i' && hero->_direction != faceDir && seesItem(vm, hero->_x, hero->_y, faceDir, goal.item))
		return kArrows[faceDir];
	// drifted off: search again from here
	planned = false;
	if (++replans > 8)
		return -1;
	return follow(vm, goal);
}

static void tick(CometEngine *vm) {
	if (!on)
		return;
	Input *input = vm->_input;
	Actor *hero = vm->_actors->getActor(0);

	// speech is skipped so that a route does not depend on how long it lasts
	if (vm->_talkText->isActive() && !vm->_dialog->isRunning()) {
		static int talkTicks;
		if (++talkTicks % 8 == 0)
			vm->_talkText->stopText();
	}
	if (queue.empty())
		return;

	const std::string line = queue.front();
	char cmd[32] = "", arg[200] = "";
	int a = 0, b = 0, c = 0;
	sscanf(line.c_str(), "%31s %199s", cmd, arg);
	if (!strcmp(cmd, "key") || !strcmp(cmd, "click") || !strcmp(cmd, "move") || !strcmp(cmd, "msleep") ||
		!strcmp(cmd, "shot") || !strcmp(cmd, "state") || !strcmp(cmd, "quit"))
		return;
	sscanf(line.c_str(), "%*s %d %d %d", &a, &b, &c);
	if (!started) {
		started = true;
		forgetPath();
		startRoom = room(vm);
	}
	++ticks;

	const bool free = vm->isKeyInputEnabled() && input->getBlockedInput() != 15 && !(hero->_walkStatus & 3);
	// chapter 3 is the death scene: stop at once instead of waiting for something that will not happen
	if (vm->_currentModuleNumber == 3) {
		finish("FAIL", "Parker died during: " + line);
		giveUp();
		return;
	}
	const std::string where = line + " (room " + std::to_string(vm->_currentModuleNumber) + "/" +
		std::to_string(vm->_currentSceneNumber) + " hero " + std::to_string(hero->_x) + "," + std::to_string(hero->_y) + ")";

	if (ticks > 900) {
		dumpState(vm);
		finish("FAIL", "timed out: " + where);
		giveUp();
		return;
	}

	if (!strcmp(cmd, "intro")) {
		vm->_endIntroLoop = true;
		ok();
	} else if (!strcmp(cmd, "ticks")) {
		if (ticks > a)
			ok();
	} else if (!strcmp(cmd, "idle")) {
		// control has been the player's for a moment: cut scenes hand it back and forth
		static int calm;
		calm = (free && !vm->_dialog->isRunning()) ? calm + 1 : 0;
		if (calm > 20) {
			calm = 0;
			ok();
		}
	} else if (!strcmp(cmd, "room")) {
		if (sscanf(line.c_str(), "%*s %d/%d", &a, &b) == 2 && room(vm) == a * 1000 + b)
			ok();
	} else if (!strcmp(cmd, "trigger")) {
		// walk towards a point until a script takes control away (it may carry the hero elsewhere)
		if (!free) {
			if (ticks > 1)
				ok();
			return;
		}
		const Goal goal = { 'p', a, b, 0, 0, 0, 0 };
		const int bits = follow(vm, goal);
		if (bits <= 0) {
			finish("FAIL", "nothing happened on the way: " + where);
			giveUp();
			return;
		}
		input->_arrowDirection = bits;
		input->_scriptKeybFlag = 0;
	} else if (!strcmp(cmd, "seed")) {
		// restart the random numbers here, so that creatures behave the same however this room was reached
		vm->_rnd->setSeed(a);
		ok();
	} else if (!strcmp(cmd, "avoid")) {
		int x1, y1, x2, y2;
		if (sscanf(line.c_str(), "%*s %d %d %d %d", &x1, &y1, &x2, &y2) != 4) {
			finish("FAIL", "avoid needs four numbers: " + line);
			giveUp();
			return;
		}
		avoided.push_back(std::make_pair(room(vm), Common::Rect(x1, y1, x2, y2)));
		ok();
	} else if (!strcmp(cmd, "dodge")) {
		// go to a point while keeping away from creatures that move: plan again every few ticks, keeping
		// less room if there is no way, and standing still if there is none at all
		static int bits;
		if (!free)
			return;
		if (ABS(hero->_x - a) <= 4 && ABS(hero->_y - b) <= 4) {
			ok();
			return;
		}
		if (ticks % 3 == 1) {
			const Goal goal = { 'p', a, b, 0, 0, 0, 0 };
			bits = -1;
			for (dodgeSpace = 36; dodgeSpace >= 20 && bits <= 0; dodgeSpace -= 8) {
				forgetPath();
				bits = follow(vm, goal);
			}
			dodgeSpace = 0;
		}
		input->_arrowDirection = MAX(bits, 0);
		input->_scriptKeybFlag = 0;
	} else if (!strcmp(cmd, "slide")) {
		// hold left or right until the hero passes column a: for ledges the path search cannot handle
		static int from;
		if (ticks == 1)
			from = hero->_x < a ? -1 : 1;
		const bool passed = from < 0 ? hero->_x >= a : hero->_x <= a;
		if (!free || passed) {
			if (ticks > 1)
				ok();
			return;
		}
		input->_arrowDirection = kArrows[from < 0 ? 2 : 4];
		input->_scriptKeybFlag = 0;
	} else if (!strcmp(cmd, "walk")) {
		// a cut scene may take the hero to another room, or someone may start a conversation, before
		// the target is reached
		if (room(vm) != startRoom || vm->_dialog->isRunning()) {
			ok();
			return;
		}
		if (!free)
			return;
		const Goal goal = { 'p', a, b, 0, 0, 0, 0 };
		const int bits = follow(vm, goal);
		if (bits < 0) {
			finish("FAIL", "no way: " + where);
			giveUp();
			return;
		}
		input->_arrowDirection = bits;
		input->_scriptKeybFlag = 0;
		if (!bits)
			ok();
	} else if (!strcmp(cmd, "exit")) {
		if (sscanf(line.c_str(), "%*s %d/%d", &a, &b) != 2) {
			finish("FAIL", "exit needs chapter/room: " + line);
			giveUp();
			return;
		}
		if (room(vm) == a * 1000 + b) {
			if (free)
				ok();
			return;
		}
		if (!free)
			return;
		for (uint i = 0; i < vm->_scene->_exits.size(); i++) {
			const SceneExitItem &item = vm->_scene->_exits[i];
			if (item.moduleNumber != a || item.sceneNumber != b || item.directionIndex < 1 || item.directionIndex > 4)
				continue;
			goalDir = item.directionIndex;
			int x1, y1, x2, y2;
			vm->_scene->getExitRect(i, x1, y1, x2, y2);
			const Goal goal = { 'e', (x1 + x2) / 2, (y1 + y2) / 2, (int)i, 0, 0, 0 };
			const int bits = follow(vm, goal);
			if (bits < 0) {
				finish("FAIL", "no way to the exit: " + where);
				giveUp();
				return;
			}
			input->_arrowDirection = bits;
			input->_scriptKeybFlag = 0;
			return;
		}
		finish("FAIL", "no such exit here: " + where);
		giveUp();
	} else if (!strcmp(cmd, "zone") || !strcmp(cmd, "near")) {
		if (!free)
			return;
		Goal goal = { cmd[0], 0, 0, 0, 0, 0, 0 };
		if (cmd[0] == 'z') {
			if (sscanf(line.c_str(), "%*s %d %d %d %d", &goal.x, &goal.y, &goal.x2, &goal.y2) != 4) {
				finish("FAIL", "zone needs four numbers: " + line);
				giveUp();
				return;
			}
		} else {
			goal.item = CLIP(a, 1, 10);
		}
		const int bits = follow(vm, goal);
		if (bits < 0) {
			finish("FAIL", "no way: " + where);
			giveUp();
			return;
		}
		input->_arrowDirection = bits;
		input->_scriptKeybFlag = 0;
		if (!bits)
			ok();
	} else if (!strcmp(cmd, "take")) {
		// walk to where item a is in sight, press get, wait until it is carried
		if (vm->_inventory.getStatus(a) > 0) {
			if (free)
				ok();
			return;
		}
		if (!free || verb >= 0)
			return;
		const Goal goal = { 'i', 0, 0, 0, a, 0, 0 };
		const int bits = follow(vm, goal);
		if (bits < 0) {
			finish("FAIL", "cannot get to the item: " + where);
			giveUp();
			return;
		}
		input->_arrowDirection = bits;
		input->_scriptKeybFlag = 0;
		if (!bits && ticks % 20 == 0)
			verb = 1;
	} else if (!strcmp(cmd, "look") || !strcmp(cmd, "get") || !strcmp(cmd, "talk")) {
		if (!free)
			return;
		verb = cmd[0] == 'l' ? 0 : cmd[0] == 'g' ? 1 : 2;
		ok();
	} else if (!strcmp(cmd, "button")) {
		input->_scriptKeybFlag = 1;
		if (ticks > 2)
			ok();
	} else if (!strcmp(cmd, "hold") || !strcmp(cmd, "use")) {
		if (!free || vm->_inventory.getStatus(a) < 1)
			return;
		vm->_inventory.selectItem(a);
		if (cmd[0] == 'u')
			vm->useCurrentInventoryItem();
		ok();
	} else if (!strcmp(cmd, "choose")) {
		// taken by the dialogue menu, see dialogChoice
	} else if (!strcmp(cmd, "expect")) {
		// expect item N VALUE | expect var N VALUE (script numbering: v1000.. are vars)
		if (sscanf(line.c_str(), "%*s %31s %d %d", arg, &a, &b) != 3) {
			finish("FAIL", "bad expect: " + line);
			return;
		}
		const int value = !strcmp(arg, "item") ? vm->_inventory.getStatus(a) : *vm->_script->getVarPointer(a);
		if (value == b) {
			ok();
		} else if (ticks > 60) {
			finish("FAIL", line + " is " + std::to_string(value));
			giveUp();
		}
	} else if (!strcmp(cmd, "save") || !strcmp(cmd, "load")) {
		if (!free)
			return;
		const bool done = (cmd[0] == 's' ? vm->saveGameState(a, "drive") : vm->loadGameState(a)).getCode() == Common::kNoError;
		finish(done ? "ok" : "FAIL", line);
	} else if (!strcmp(cmd, "cheatitem")) {
		vm->_inventory.setStatus(a, b);
		ok();
	} else if (!strcmp(cmd, "cheatvar")) {
		*vm->_script->getVarPointer(a) = b;
		ok();
	} else if (!strcmp(cmd, "goto")) {
		// cheat: jump to a room
		if (sscanf(line.c_str(), "%*s %d/%d", &a, &b) == 2) {
			vm->_moduleNumber = a;
			vm->_sceneNumber = b;
		}
		ok();
	} else {
		finish("FAIL", "unknown command: " + line);
		giveUp();
	}
}

static bool dialogChoice(int &selected, int count) {
	int a = 0;
	if (!on || queue.empty() || sscanf(queue.front().c_str(), "choose %d", &a) != 1)
		return false;
	static int wait;
	if (++wait < 15)
		return false;
	wait = 0;
	if (a >= count) {
		finish("FAIL", "only " + std::to_string(count) + " choices: " + queue.front());
		giveUp();
		return false;
	}
	selected = a;
	ok();
	return true;
}

} // End of namespace Drive

void pump(CometEngine *vm) {
	Drive::pump(vm);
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
	Drive::tick(vm);
}

bool dialogChoice(int &selected, int count) {
	if (Drive::dialogChoice(selected, count))
		return true;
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
