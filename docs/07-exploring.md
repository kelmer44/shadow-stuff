# Exploring and debugging

[Index](README.md) · [Glossary](glossary.md) · previous: [Maintainer's guide](06-maintainers-guide.md)

Run these from the `shadow-stuff` folder. Both tools only read the game files.

## Read a room's scripts

List the rooms of chapter 0:

```bash
python3 -I docs/tools/scriptdis.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R00.CC4 --list
```

Print all scripts of room 5 (add a second number for one script):

```bash
python3 -I docs/tools/scriptdis.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R00.CC4 5
```

Find every room that uses a command:

```bash
python3 -I docs/tools/scriptdis.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW --find synchronize
```

`Lxxxx` labels are offsets inside the room's record. Only reachable instructions are printed. The tool was
written for the CD data; the floppy's was not checked.

## Draw a room's geometry

```bash
python3 -I docs/tools/roommap.py /Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/R00.CC4 5 room5.svg
```

## Watch the scripts run

Start ScummVM with:

```text
--debugflags=script --debuglevel=2
```

Lines look like `[05:0000001C] 63 o1_ifSpeakZone`: script 5, then `ip`, then the opcode (**in decimal**: 63 is `0x3F`) and handler. That `ip`
is counted from the **start of the script** and is already past the opcode byte. To match a listing:

```text
record offset = script start (printed in the script's header) + ip - 1
```

Level 1 also prints every operand as it is read. Other channels: resource, animation, saveload, text,
collision, screen, sound.

## Debugger console (Ctrl+Alt+D)

| Command | Use |
|---|---|
| `module n`, `scene n` | Jump to a chapter or room |
| `var i [value]` | Read or set `story[i]` |
| `giveItem n`, `takeItem n` | Change the inventory |
| `walkBoxes`, `zones`, `hotspots`, `toggleRects` | Show geometry on screen |
| `showActorNum` | Label the actors |
| `voice file line` | Play a CD voice line |
| `testPuzzle`, `puzzleCheat`, `testBeamRoom` | Special cases |

## Trace a symptom to its cause

1. Note the chapter and room (`module`, `scene`).
2. Disassemble that room. Find the script that says the line or moves the actor.
3. Read what must be true to get there: `if` lines, and which script starts it.
4. Check those variables in the console (`var`).
5. Only if the script is right is the engine handler suspect. Compare with
   [`re/contracts/scripts.md`](../re/contracts/scripts.md).

## Change or add an opcode

The game's data is fixed, so this is only for implementing an existing number.

1. Declare `void o1_name(Script *script);` in `script.h`.
2. Write it in `script.cpp`. Read **exactly** the operand bytes the original reads, or every following
   command is misread.
3. Put `RegisterOpcode(o1_name);` **in place of** the `o1_nop` at that position.
4. To wait, set a status bit and `_yield`, and add its `process...` check. New state must be added to
   `Script::sync` and the save version raised.
5. Mirror the operand layout in `scriptdis.py`.
