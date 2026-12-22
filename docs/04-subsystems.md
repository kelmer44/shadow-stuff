# Subsystems

[Index](README.md) · [Glossary](glossary.md) · previous: [Opcode reference](03-opcode-reference.md) · next: [Timing](05-timing.md)

What the script commands actually drive.

## Actors (`actor.cpp`)

Eleven fixed slots. The fields worth knowing:

| Field | Meaning |
|---|---|
| `_x`, `_y` | Position of the **feet**. Also script variables |
| `_life` | 0 = does not exist. Non-zero actors are updated and drawn |
| `_direction` | 1 up, 2 right, 3 down, 4 left |
| `_directionAdd` | 0 standing, 4 walking. Animation = `direction + directionAdd - 1`, so 0..3 stand, 4..7 walk |
| `_status` | 1: pick a new animation next update. 2: a script or speech animation is playing |
| `_walkStatus` | Bits: which axes remain (1, 2), detour in progress (4), walk on x only (8) or y only (0x10) |
| `_walkDestX/Y` | Where it is heading |
| `_deltaX`, `_deltaY` | Half width and height of the feet box (4 and 2) |
| `_clipX1..Y2` | Drawing window, used to make actors pass through doorways |
| `_animationSlot` | Which loaded sprite it uses |

The **feet box** is `(x - deltaX, y - deltaY)` to `(x + deltaX, y)`. All zone, collision and proximity
tests use it, never the drawn picture.

### Walking

There is no path finding (the optional point and click adds its own, in `pointandclick/`).

1. `startWalking(x, y)` first pulls the destination inside the floor (`filterWalkDestXY`).
2. If both axes differ, one is chosen **at random** to go first. The path is an L.
3. Each tick `updatePosition()` adds the offset stored in the current animation frame. So walking speed
   comes from the artwork.
4. `updateWalking()` notices an axis is done, switches to the other, or stops.

### Collisions

`Actor::checkCollision()` tests in this order:

```
floor outline ──hit──> is it also an exit? ──yes──> scene exit (hero only: change room)
      │
      no hit
      ▼
blocking rectangles ──> other actors
```

On a hit the actor first tries a detour (`moveAroundSceneBounds` or `moveAroundObstacle`, which again picks
a side at random); the original's own saved destination is resumed afterwards.

## Scene (`scene.cpp`)

Holds what script 0 declared: the floor outline (`_bounds`), exits, blocking rectangles and pick-up items.
The room's decoration picture can add blocking rectangles too. An exit stores direction, destination and
two x coordinates; its y range is derived from the floor outline (`getExitRect`). On arrival,
`findExitRect` looks for the exit leading back where you came from and puts the hero in its middle.

## Drawing

Every tick redraws the whole 320×200, 8-bit screen. No dirty rectangles.

```
background (dNN.pak)
  └─ draw list sorted by y:  scenery pieces  +  actors      <- painter's order gives depth
       └─ line of sight dots, speech bubbles, labels
            └─ updateScreen(): beams, clear request, palette switches
                 └─ Screen::update(): transition, fade or zoom
```

- `CometSurface` (`graphics.cpp`) copies the original's polygon and line rounding on purpose.
- Sprites have no palette. Palette swaps for the intro and flashback are **hard-coded by chapter and room**.
- Palette fades run their own loop inside the engine.

## Files and resources

| File | Contains |
|---|---|
| `RES.PAK` | Font, speech bubble, hero sprite, icons, palettes, cursors |
| `aNN.pak` | Actor sprites and cut scene animations for chapter NN |
| `dNN.pak` | Room backgrounds and their decoration (entry n and n+1) |
| `rNN.cc4` | Room scripts |
| `E/S/D/I/T.CC4` | Text per language |
| `D0n.NAR` | CD voice lines |
| `SMP.PAK`, `MUS.PAK` | Effects and music |

PAK entries are compressed with "implode" (`unpack.cpp`).

A sprite file (`AnimationResource`) is built in layers:

```
frame list (an animation)
  └─ frame: element number, timing flags, step offset (x, y)
       └─ element: list of drawing commands
            └─ filled polygon · polygon · rectangle · pixels · bitmap ("cel") · another element
```

Most characters are **vector polygons**, not bitmaps. `AnimationManager` keeps up to 20 loaded files in
numbered **slots**; an actor refers to a slot, and two actors can share one.

## Input (`input.cpp`)

One `Input` object, several views of "what is pressed":

| Member | Who reads it |
|---|---|
| `_keyCode` | menus and `handleKeyInput` |
| `_keyDirection` | held arrow keys |
| `_arrowDirection` | keys or mouse direction, per tick; also script variable 31 |
| `_scriptKeybFlag` | script variable 32 |
| `_blockedInput` | bit mask set by `blockInput` |

Keys in play: T talk, G get, L look, O inventory, U use, D menu, M map, I journal, P pause, Tab or right
button for the verb bar, Enter to skip speech. The whole handler is disabled while a dialogue or speech is
active, during a fade-out, during a side exit and in chapter 3 (`isKeyInputEnabled`).

## Speech (`talktext.cpp`, `dialog.cpp`)

- A string is up to three lines per bubble, ending with `*`; longer speech continues in further bubbles.
- Time on screen, in ticks: add a quarter of each line's pixel width, never below 100 (floppy 50), then
  halve or multiply by 1.5 according to the text speed setting.
- CD modes: 0 text, 1 text and voice, 2 voice only. In 2, dialogue choices are letters and highlighting one
  plays it.
- `actorTalk` can swap the actor's animation and restores it afterwards (`handleTalkFinished`).
- A portrait is actor 10; its mouth closes when the voice sample is silent.

## Menus (`comet_gui.cpp`)

`Gui::run(page)` opens a page: inventory, verb bar, main menu, options, map, journal, puzzle, save/load.
Each is a class with its own loop.

## Sound and saves

- Music: an AdLib player (`music.cpp`). Effects and voice share one channel, so one at a time.
- Saves: `CometEngine::sync()` in `saveload.cpp` lists everything: counters, chapter and room, actors,
  animation slots, input, scene tables, speech, scripts, palette levels, zoom, inventory, story variables.
  A new game restart is a load of the original's `INIT.SAV`.
