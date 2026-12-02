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
