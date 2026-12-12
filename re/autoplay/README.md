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
`engines/comet/`, apply `hooks.patch`, make the engine's members reachable for the tool (in the copy
only), then `make`:

```bash
sed -i '' -E 's/^([[:space:]]*)(private|protected):([[:space:]]*)$/\1public:\3/' build/engines/comet/*.h
```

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
| `seed N` | restart the random numbers, so creatures behave the same however the room was reached |
| `room C/R` | wait for chapter C, room R |
| `walk X Y` | find a way to the point (or the nearest place within a few pixels) and walk it; also ends if the room changes |
| `trigger X Y` | walk towards a point until a script takes control away |
| `slide X` | hold left or right until Parker passes column X (ledges the path search cannot handle) |
| `exit C/R` | walk to the exit to that room and leave by it |
| `take N` | walk to where item N is in sight and pick it up |
| `zone X1 Y1 X2 Y2` | walk until Parker stands in a script's rectangle (`flagE2 in ...` = look, `flagE4 in ...` = talk) |
| `near N` | walk close to actor N |
| `include NAME` | as a route line: run the commands of `routes/NAME.route` first (not in a live session) |
| `look`, `get`, `talk`, `button` | act on what Parker faces |
| `hold N`, `use N` | take inventory item N in hand, or use it |
| `choose N` | answer a dialogue choice (first is 0) |
| `key K`, `click X Y`, `move X Y` | real input events, for menus, map, journal and puzzle (`key` works on the map screen; `click` and `move` not yet tried) |
| `expect item N V`, `expect var N V` | fail unless the game holds that value (values are signed: 65534 reads as -2) |
| `state` | print room, position, exits, things lying there, inventory |
| `shot FILE.bmp` | save the game screen (no macOS permission needed) |
| `save N`, `load N` | saved games (`load` is what checkpoints use) |
| `goto C/R`, `cheatitem N V`, `cheatvar N V` | cheats, for reaching a part under test (not yet tried) |
| `quit` | end; a route must end with it to count as passed |
| `# nosave` | as a line before `quit`: do not save a checkpoint (for a route that ends where the story goes straight on) |

Speech is skipped automatically, so lines are not checked.

`extract_events.py` writes, from the CD scripts, what each room does (exits, items, choices, speech,
room changes) to `events/`, which is not tracked because it holds the game's text:

```bash
python3 -I extract_events.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW events
```

**Path finding:** a search over a 2 pixel grid that asks the engine's own tests (room boundary,
blocking boxes, other characters) where Parker's feet fit, and replans if he stops moving. It does not
avoid areas that only trigger scripts, so a walk can start a scene on the way.

**Checked (3 Dec 2026):** `routes/day1_16_ceremony.route`, which includes routes 01 to 15, plays Day 1
to the morning of Day 2: arrival, errands, forest, fishery and rifle, the gypsies, the clue under
Boleskine's drawing, the map cross, Nathan Tyler, Webster, the night walk, the photographs and the
ceremony. One walkthrough step is skipped: talking to Gloria Tilton at the store. Do not force
`--gfx-mode=surfacesdl`: it often failed at start-up with a fatal error box. A live session (`-l`) leaves
the window waiting when its commands run out; prefer normal routes, which quit by themselves.

While a scene has taken control away, `idle` waits for it to come back; if the scene itself expects a key
(the ceremony), use `ticks` and `key` instead, or the run only ends at the time limit.

**Floppy:** the same routes run on the Spanish floppy with `-t comet-es`. Day 1 passes. One route
had to change for it: Tobias Jugg answers on the floppy only from a fixed spot in front of his desk
(on the CD, anywhere near him), so the town hall route stands where both work.

**Day 2 (3 Dec 2026):** `routes/day2_22_crypt.route` plays on from there to the start of the maze under
the crypt: pharmacy, darkroom, Jugg's statues and study, the Necronomicon, post office, safe, lighthouse
and candle, flight, the gypsies' flashback, cemetery. `routes/day2_28_maze.route` continues
through the maze to the cemetery with the four statues, on the CD and the Spanish floppy (4 Dec 2026). It
needs `random_seed=1` in `test.ini` and puts `seed 1` before each room with creatures. Not yet written: the houses of the cult
members and the end of the day. Narrated scenes play at real speed, so a full run takes a long time;
use `-q` and give `-s` room. `path.py 2/16 6/13` prints the chain of exits between two rooms.

**Checkpoints:** a passing route leaves a saved game in `checkpoints/` (not tracked). `-q` starts an
`include` from it, so only the new part is played (5 seconds to get going instead of minutes). Run
without `-q` now and then: a checkpoint can be older than the route that made it.

A screenshot taken straight after changing rooms can show the previous room: put `ticks 60` before it.

Village rooms: chapter 0 rooms 0 to 29 are Day 1 (0/17 outside Dr. Cobble's, 0/13 outside the
pharmacy), chapter 1 holds interiors (1/2 Parker's room, 1/8 general store, 1/6 and 1/7 town hall).

**Lovecraft Museum (4 Dec 2026):** `./drive.sh -t comet-museum routes/museum_01_tour.route` visits the 8 rooms and 30
exhibits and saves a picture of each; `comet-museum-de`, `-it`, `-es`, `-fr` for the other languages. All five pass.
`python3 -I museum_gen.py > routes/museum_01_tour.route` rewrites the route.
