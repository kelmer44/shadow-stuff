# Scripts and the engine

[Index](README.md) · [Glossary](glossary.md) · previous: [Overview](01-overview.md) · next: [Opcode reference](03-opcode-reference.md)

Code: `engines/comet/script.cpp` and `script.h`. All listings below are real, taken from the CD's scripts
with [`tools/scriptdis.py`](tools/scriptdis.py). Text numbers (`#199`) are lines in the language file; the
words themselves are not reproduced here.

## Words you need

A **script** is a small program in the game's data. It is stored as **bytes** (small numbers). The first
byte of each command, the **opcode**, says what to do; the bytes after it, the **operands**, give the
details. A script **yields** when it ends its turn, to carry on at the next **tick** (about 1/15 of a
second). **ip** is its bookmark. More words: [glossary](glossary.md).

Contents:
[1 Storage](#1-where-scripts-live) ·
[2 A script's state](#2-what-a-running-script-is) ·
[3 The interpreter](#3-the-interpreter-loop) ·
[4 Script to engine](#4-how-a-script-tells-the-engine-to-do-something) ·
[5 Waiting](#5-waiting-the-heart-of-it) ·
[6 Variables](#6-variables-the-shared-memory) ·
[7 Player actions](#7-how-the-players-actions-reach-a-script) ·
[8 Scripts and scripts](#8-how-scripts-talk-to-each-other) ·
[9 Walkthroughs](#9-walkthroughs) ·
[10 Traps](#10-traps)

---

## 1. Where scripts live

![Script file layout](img/script-format.svg)

- `R00.CC4` ... `R09.CC4`, one per chapter. A CC4 file is a table of 32-bit offsets followed by records.
- One record per room. It starts with a table of 16-bit offsets, one per script.
- A script is a plain byte stream: opcode, operands, opcode, operands. There are no names, no line
  numbers, no end marker the engine needs.

Loading is two calls:

```cpp
// shadow.cpp
_script->loadScript(_scriptFileName.c_str(), _currentSceneNumber);   // read the room's record
_script->initializeScript();                                         // reset all, run script 0
```

```cpp
// script.cpp
void ScriptInterpreter::initializeScript() {
	_scriptCount = MIN(_scriptResource->getCount(), kMaxScriptCount);
	for (int scriptNumber = 0; scriptNumber < _scriptCount; scriptNumber++)
		initScript(scriptNumber);        // ip = 0, actor 0, status = kScriptPaused
	_scripts[0]->status = 0;             // only script 0 is allowed to run
	runScript(0);
}
```

## 2. What a running script is

Each script is like a tiny program running beside the others. All it remembers is this (`class Script`):

| Field | Meaning |
|---|---|
| `code` | Start of this script's bytes |
| `ip` | "Instruction pointer": offset of the next byte to read, from `code` |
| `actorIndex` | Which actor the actor commands act on. Set by `selectActor`, **remembered per script** |
| `status` | Bit flags: halted, or waiting for something |
| `scriptNumber` | Reused as a scratch value: sleep count, or the script being synchronised with |
| `loopCounter` | For the `loop` opcode. One per script, so loops do not nest |
| `zoneX1..zoneY2` | The last rectangle tested, reused by `waitUntilHeroExitZone` |
| `debugOpcode` | The last opcode byte, for messages |

A script cannot call another piece of code and come back. It can only jump.

![Script states](img/script-states.svg)

## 3. The interpreter loop

```cpp
// script.cpp, runScript(), shortened
if (script->status & kScriptPaused)      return;                      // halted
if (script->status & kScriptSynchronize) processScriptSynchronize(script);
if (script->status & kScriptSleeping)    processScriptSleep(script);
if (script->status & kScriptWalking)     processScriptWalk(script);
// ... animation, dialogue, speech ...

while (!_yield) {
	byte opcode = script->readByte();
	(*_opcodes[opcode])(script);          // the handler reads its own operands
}
```

Each `process...` function either clears its bit (condition met) or sets `_yield`, in which case the
`while` loop never starts and the script skips this tick.

`runAllScripts()` calls this for scripts 1 to `_scriptCount - 1`, in order. There is no time limit: a
script runs until a command yields. A loop with no yielding command inside would hang the game, which is
why nearly every script loop begins with `sleep 1`.

**Opcode numbers are positions.** `setupOpcodes()` pushes handlers into a list; opcode 9 is simply the
tenth `RegisterOpcode` line. Never insert a line in the middle. Unused numbers hold `o1_nop`.

## 4. How a script tells the engine to do something

Every command follows the same pattern: read operands, call an engine object, maybe wait.

```cpp
void ScriptInterpreter::o1_actorWalkTo(Script *script) {
	ARG_BYTEX(x);                                   // 1. operands (x is stored halved)
	ARG_BYTE(y);
	if (script->actor()->startWalkToXY(x, y)) {     // 2. tell the engine
		script->status |= kScriptWalking;           // 3. wait for it
		_yield = true;
	}
}
```

The script does **not** move the actor. It sets a destination; `updateMovement()` does one step per tick.

Operand helpers (`script.h`):

| Macro | Reads | Used for |
|---|---|---|
| `ARG_BYTE` | 1 byte, unsigned | counts, indexes, y coordinates |
| `ARG_BYTEX` | 1 byte, times 2 | x coordinates (screen is 320 wide, a byte holds 255) |
| `ARG_INT16` | 2 bytes, signed, little endian | text numbers, variable numbers |
| `ARG_VAR` | a variable number, returns its contents | left side of `if` |
| `ARG_VALUE` | a type byte, then: 11 = variable, 12 = one-byte constant, anything else = two-byte constant | right side of `if`, and `setVar` |

The commands fall into groups:

| Group | Examples | Engine object | Effect is visible |
|---|---|---|---|
| Actors | `initActor`, `loadActorSprite`, `actorWalkTo`, `playActorAnim` | `Actors`, `AnimationManager` | over the following ticks |
| Room geometry | `initSceneBounds`, `initSceneExits`, `addBlockingRect` | `Scene` | immediately |
| Speech | `actorTalk`, `startDialog` | `TalkText`, `Dialog` | over the following ticks |
| Picture and sound | `loadScene`, `paletteFadeOut`, `playMusic`, `playSample` | `Screen`, `MusicPlayer`, mixer | at the end of the tick, or immediately |
| Flow | `jump`, `if`, `sleep`, `break`, `startScript` | the interpreter itself | immediately |
| Requests | `gotoModule`, `setSceneNumber`, `loadSavegame`, `clearScreen` | sets an engine field | later in the tick, or next tick |

## 5. Waiting, the heart of it

A script reads like a screenplay ("walk there, then say this, then leave") because every slow command
parks the script until the engine reports it is done.

| Status bit | Set by | Cleared when | Checked in |
|---|---|---|---|
| `kScriptWalking` 0x01 | the walk commands | actor's `_walkStatus & 3` is 0, or actor gone | `processScriptWalk` |
| `kScriptSleeping` 0x02 | `sleep n` | n turns have passed (0 and 1 both mean "next tick") | `processScriptSleep` |
| `kScriptAnimPlaying` 0x04 | `playActorAnim` | animation is on its last frame | `processScriptAnim` |
| `kScriptSynchronize` 0x08 | `synchronize n` | script n is synchronising with this one | `processScriptSynchronize` |
| `kScriptDialogRunning` 0x10 | `startDialog` | the player chose | `processScriptDialog` |
| `kScriptPaused` 0x20 | `break`, `stopScript` | only by `startScript`, from the beginning | `runScript` |
| `kScriptTalking` 0x40 | `actorTalk`, `actorTalkPortrait` | speech finished or skipped | `processScriptTalk` |

A walk, tick by tick:

![Walking](img/seq-walk.svg)

Some waits use no bit at all. `waitUntilHeroEnterZone` rewinds `ip` onto itself and yields, so the same
command runs again next tick:

```cpp
if (!_vm->isPlayerInZone(...)) {
	script->ip -= 5;      // back over 4 operand bytes + the opcode
	_yield = true;
}
```

## 6. Variables, the shared memory

Waiting bits are one channel between scripts and engine. **Numbered variables** are the other.
`getVarPointer()` turns a number into a pointer to a live 16-bit value:

| Number | In the listings | What it points at |
|---|---|---|
| 0 | `prevScene` | the room the hero came from |
| 1 + 3n, 2 + 3n, 3 + 3n (n = 0..9) | `actorN.life`, `.x`, `.y` | **the actor's own fields** |
| 31 | `arrowKeys` | held directions: 1 up, 2 down, 4 left, 8 right |
| 32 | `keyPressed` | non-zero while the action key or button is down |
| 33 | `random` | result of the last `setRandomValue` |
| 34 | `prevModule` | the chapter the hero came from |
| 1000..1255 | `story[0..255]` | story flags. Kept across rooms, saved |
| 2000..2255 | `item[0..255]` | inventory: 0 or less = not carried, 1 = carried, 2 = being used |

```cpp
// shadow.cpp, initSystemVars(): the table is filled once with pointers
_systemVars[0]  = &_prevSceneNumber;
_systemVars[31] = &_input->_arrowDirection;
_systemVars[33] = &_scriptRandomValue;
```

Because these are pointers, `setVar actor1.x 100` really moves actor 1.

The engine also **reads** some story variables, so scripts can drive engine features just by setting one:

| Story variable | Engine behaviour |
|---|---|
| `story[9] == 1` | open the stone puzzle; the result is written back |
| `story[10] == 1` and `story[11] < 100` | draw the "Illsmouth" caption, counting in `story[11]` |
| `story[7] == 1`, `story[8] == 1` or `2` | the map is not available |
| `story[0]` (demo only) | 0 while the slide show runs |

`story[4]` is read by room scripts themselves to pick the voice file (`setNarFileIndex`).

## 7. How the player's actions reach a script

The player never calls a script. Keys set **flags**, and scripts that care test them.

```
T key -> handleKeyInput() -> _verbs.requestTalk() -> a script runs ifSpeakZone -> consumed
                                                  -> nobody does -> cleared at end of tick
```

| Command | True when |
|---|---|
| `ifLook`, `ifSpeak` | the verb was requested this tick |
| `ifLookAt n`, `ifSpeakTo n` | requested, and the hero is near actor n (40 x 40 box) |
| `ifLookZone`, `ifSpeakZone` | requested, and the hero overlaps the rectangle |
| `ifHeroInZone` | the hero overlaps the rectangle, no key needed |
| `ifNearActor n dx dy` | this script's actor is near actor n |

A successful test **clears the flag**, so only the first script to claim an action gets it. Lower script
numbers have priority.

There are no hotspots in the data. A "clickable thing" is only a rectangle inside a script's test:

![Room geometry from the scripts](img/room-r00-0.svg)

*Chapter 0, room 0, drawn by [`tools/roommap.py`](tools/roommap.py) from the scripts alone. It shows every
declaration in any branch, so some boxes exist only on a first visit. The hero must stand in a zone; the
zones are tall because only the feet box is compared.*

**Get** is different: the engine handles it itself. `addSceneObject` puts an item in the room, and
`getItemInSight()` picks up whatever is in front of the hero, setting `item[n]` to 1. **Use** (U key) sets
the selected item's variable to 2, which a script then tests (walkthrough C).

## 8. How scripts talk to each other

**Start and stop.** `startScript n` resets script n to its first byte and un-halts it. `stopScript n`
halts it. If n is higher than the current script it runs later in the same tick, if lower, next tick.

**Flags.** Any script can read what another wrote to `story[]`.

**Rendezvous.** `synchronize n` waits until script n also says `synchronize` with us. Two real scripts
(chapter 1, room 3) make two characters turn and walk together:

```
; script 12                          ; script 13
synchronize 13                       synchronize 12
selectActor 3                        selectActor 2
actorWalkToX 124                     actorWalkToX 96
actorSetDirection 3                  actorSetDirection 3
break                                startScript 14
                                     break
```

## 9. Walkthroughs

### A. An idle loop with two things to look at (chapter 0, room 0, script 5)

```
L01B2:  09 01                 sleep 1
        42 5d 00 9f c7 07 ..  ifLookZone 186 0 318 199 else L01C0
        52 00 0b 00 ff        actorTalk 0 #11 255
L01C0:  42 2e 00 5d c7 07 ..  ifLookZone 92 0 186 199 else L01CC
        52 00 0a 00 ff        actorTalk 0 #10 255
L01CC:  03 e5 ff              jump L01B2
```

Byte by byte, the second line:

| Bytes | Meaning |
|---|---|
| `42` | opcode 0x42, `ifLookZone` |
| `5d 00 9f c7` | x1 = 0x5D×2 = 186, y1 = 0, x2 = 0x9F×2 = 318, y2 = 199 |
| `07 00` | if false, jump 7 bytes forward, counted from this offset word |

Most ticks: sleep, fail, fail, jump back, sleep. When the player presses L standing in the right half, the
hero says line 11 (`255` = no talking animation), the script waits on `kScriptTalking`, then carries on.

### B. A conversation with a choice (chapter 0, room 5, script 2)

```
L00D3:  sleep 1
        ifSpeakZone 124 170 144 187 else L011F
        blockInput 0                      ; player can no longer walk
        selectActor 2
        actorSetDirectionToHero           ; they turn to face you
        if story[24] == 0 else L011F
        setVar story[24] 1                ; remember we talked
        actorTalk 2 #199 255
        startDialog intro=#200 at=(10,10)
                              #200 -> L0103
                              #203 -> L0111
L0103:  actorTalkPortrait 2 #201 1 82     ; branch for the first choice
        actorTalk 0 #202 255
        jump L0122
L0111:  actorTalkPortrait 2 #204 1 82     ; branch for the second
        actorTalk 0 #205 255
        jump L0122
L011F:  jump L00D3
L0122:  unblockInput
        selectActor 2
        playActorAnim 2
        actorSetDirection 3
        startScript 3                     ; script 3 walks them off screen
        break                             ; and this conversation is over for good
```

Script 0 of that room only starts script 2 `if story[24] == 0`, so after leaving and coming back the
conversation does not exist any more. That is the usual way the game remembers things: **script 0 reads
story flags and decides which scripts and actors to set up.**

The choice works like this:

![Dialogue](img/seq-dialog.svg)

`startDialog` carries, for each choice, a text number and a jump offset. `Dialog::start()` remembers
*where* each offset is, and `processScriptDialog()` later does the jump:

```cpp
script->ip = _vm->_dialog->getChoiceScriptIp();   // points at the chosen offset word
script->jump();                                   // ip += that offset
```

### C. Using an item (chapter 0, room 46, script 5)

```
L0125:  sleep 1
        ifHeroInZone 0 162 318 199 else L0148
        if item[71] == 2 else L0148       ; player pressed U with item 71 selected
        selectActor 0
        blockInput 0
        actorTalk 0 #229 255
        setVar item[71] 1                 ; give it back
        unblockInput
        break
L0148:  jump L0125
```

## 10. Traps

- **`break` does not mean "leave the loop".** It halts the script permanently (until someone restarts it).
  To give up one tick, scripts use `sleep 1`.
- **`stopScript` does not yield**, even on itself: the commands after it still run this tick.
- **`startScript` always restarts from the top**, also for a script that is already running.
- **Verb flags last one tick.** A script that is busy talking or walking misses the key press.
- **`selectActor` is per script.** A new script acts on actor 0 (the hero) until it selects another.
- **`if` compares signed 16-bit values.** Operator 6 is `(a & b) != 0`, 7 is `(a | b) != 0`.
- **`gotoModule` and `setSceneNumber` only request** the change. The next tick performs it.
- **A few commands block the whole engine** inside the handler: `playCutscene`, `waitForKeyPress`.
- **The data is never patched.** If a script does something odd, check the original in DOSBox-X before
  "fixing" it in the engine.

## Saving

A save stores each script's `ip`, status, actor, counters and zone, not its code (`Script::sync`). On load
the room record is read again and `initializeScriptAfterLoadGame()` reattaches `code`. That is why a script
can resume in the middle of a walk or a sleep.
