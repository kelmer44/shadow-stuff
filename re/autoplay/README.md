# Autoplay: record a playthrough once, replay it on either version

A local test tool. It lives in a copy of the engine checkout (`build/`, not tracked); the engine you
work on is unchanged and nothing here is meant for submission.

Record while you play the CD (Esc skips the intro), then quit:

```bash
./play.sh record cd chapter1.route
```

Replay it on the floppy, at normal speed or as fast as the machine goes:

```bash
./play.sh replay floppy chapter1.route
```

```bash
./play.sh replay floppy chapter1.route fast
```

The replay holds your walk directions until the hero passes the recorded spot, waits for rooms and
speech instead of counting time, and skips text itself. When it cannot go on it says why in the
terminal and hands you the controls. Saves made here go to `saves/`.

**Recorded:** walking (keys or mouse), the action button, look/get/talk, using or taking an item in
hand, dialogue choices.

**Not recorded:** the town map, the journal, the puzzle screen, loading a save. Do those by hand
during a replay; it carries on when you reach the next recorded room (it gives up after about a minute).

**Checked (2 Dec 2026):** a short walking route in the first shared room, recorded and replayed, gave
identical positions on CD and floppy. **Not checked:** recording from real keyboard or mouse input,
verbs, items, dialogue choices, room changes during a replay, anything past the first room.

## Rebuilding `build/` from the current engine

Remove `build/`, copy the engine checkout there, copy `autoplay.cpp` and `autoplay.h` into
`engines/comet/`, apply `hooks.patch`, then `make`.

## Drive mode: play from a written route

`drive.sh` runs a list of commands in the harness build, muted, in a window, as fast as the machine
goes, and exits 0 only if every command worked. A failed command quits the game.

```bash
./drive.sh routes/day1_01_arrival.route
```

It prints the output folder (log, saves, screenshots). `-r` runs at the game's own speed, `-t` picks the
target in `test.ini` (default `comet-cd-en`), `-s` sets the time limit in seconds, and `-l` is a live
session: append commands to the route file while it runs.

| command | effect |
|---|---|
| `intro` | leave the intro |
| `idle` | wait until the player has had control for a moment |
| `ticks N`, `msleep N` | wait N game ticks, or N milliseconds |
| `room C/R` | wait for chapter C, room R |
| `walk X Y` | find a way to the point (or the nearest place within a few pixels) and walk it; also ends if the room changes |
| `exit C/R` | walk to the exit to that room and leave by it |
| `take N` | walk to where item N is in sight and pick it up |
| `look`, `get`, `talk`, `button` | act on what Parker faces |
| `hold N`, `use N` | take inventory item N in hand, or use it |
| `choose N` | answer a dialogue choice (first is 0) |
| `key K`, `click X Y`, `move X Y` | real input events, for menus, map, journal and puzzle (not yet tried) |
| `expect item N V`, `expect var N V` | fail unless the game holds that value |
| `state` | print room, position, exits, things lying there, inventory |
| `shot FILE.bmp` | save the game screen (no macOS permission needed) |
| `save N`, `load N` | saved games (`load` not yet tried) |
| `goto C/R`, `cheatitem N V`, `cheatvar N V` | cheats, for reaching a part under test (not yet tried) |
| `quit` | end; a route must end with it to count as passed |

Speech is skipped automatically, so lines are not checked.

`extract_events.py` writes, from the CD scripts, what each room does (exits, items, choices, speech,
room changes) to `events/`, which is not tracked because it holds the game's text:

```bash
python3 -I extract_events.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW events
```

**Path finding:** a search over a 2 pixel grid that asks the engine's own tests (room boundary,
blocking boxes, other characters) where Parker's feet fit, and replans if he stops moving. It does not
avoid areas that only trigger scripts, so a walk can start a scene on the way.

**Checked (3 Dec 2026):** both routes in `routes/` pass from a fresh start: the opening (meeting, ride,
two dialogue choices, diary and telegram), then reading them, leaving the house and walking out to the
village and back (exits in all four directions). Nothing after that is covered. The window sometimes
fails to draw at start-up (cause unknown; it has taken up to three attempts); `drive.sh` retries up to
four times.
