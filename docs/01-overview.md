# Overview

[Index](README.md) · [Glossary](glossary.md) · next: [Scripts and the engine](02-scripts.md)

## The idea in one picture

![Architecture](img/architecture.svg)

The game's behaviour is **not** in the C++. Which door leads where, who says what, when a character
walks off: all of that is in small programs, called **room scripts**, stored in the game's data.
The engine is a player for them. It loads a room, runs its scripts, and provides the things scripts
cannot do themselves: walking, drawing, speech, menus, sound.

So there are two kinds of question:

| Question | Where the answer lives |
|---|---|
| "Why does the old man leave after I talk to him?" | a room script |
| "Why does he walk in that L-shaped path?" | the engine (`actor.cpp`) |

## Vocabulary

| Word | Meaning |
|---|---|
| **chapter** (`module` in code) | A part of the story, 0 to 9. Picks three files: `rNN.cc4`, `aNN.pak`, `dNN.pak` |
| **room** (`scene` in code) | One screen: background, floor, exits, actors, up to 17 scripts |
| **actor** | A moving character. 11 slots: 0 is the hero, 10 is the talking portrait |
| **script** | One of a room's programs. All of a room's scripts run "at once", taking turns |
| **opcode** | One command byte, handled by one `o1_...` function |
| **tick** | One turn of the game loop, about 15 a second |
| **yield** | A script giving up its turn until the next tick |

## One tick

![One tick](img/tick.svg)

The order matters: scripts run **before** actors move, so a walk started by a script takes its first step
in the same tick, and a script sees that a walk has ended one tick after it did.

## Life of a room

1. Something *requests* a change by setting `_moduleNumber` / `_sceneNumber` (an exit the hero walked
   into, or a script).
2. The next tick notices, frees the old room's sprites, and loads the new room's script record.
3. **Script 0** runs once. It paints the background, declares the floor and exits, places actors and
   starts the other scripts.
4. The hero is put at the exit that matches where they came from, with a fade, wipe or scroll.
5. From then on scripts 1 and up get one turn each, every tick.

Script 0 runs *before* step 4, so it places everyone else, while the hero's position is usually decided
by the exit (a script can override it for cut scenes).

## Loops inside loops

The engine does not use ScummVM's one-frame-at-a-time style everywhere. Menus, cut scenes, palette fades,
pause and "wait for a key" run their own loop and do not return until done, as the DOS program did. While
one is active, the tick above is frozen. This is why saving is blocked at those moments (`_saveBlocked`).
