# Resource slots, script-record rebasing, the exit wipe and the exit routine (Step 33, 27 Nov 2026)

Method: every routine read from the disassembly (`tools/disasm.py`; Ghidra had most of them unnamed), a Python model written from the assembly, the REAL routine run in Unicorn (`tools/emu_step33_a.py`, rig `tools/input_rig.py` + `tools/step33_common.py`)
from random data segments, the whole data segment (0xF000 bytes), the ordered log of outside calls and of DOS frees, and the return value compared. 3 seeds x 200 runs per routine (the wipe and the exit routine 10 runs per seed: 6,000 rows each),
**all identical** (`re/emu_step33_slots_exit_result.txt`). 18 wrong models were each caught (`re/emu_step33_mutation_result.txt`).
Real in the runs: all routines named here, `238f:0067` (DOS free, INT 21h AH=49h hooked and logged), `168f:0762` + `27b5:0011` (random), `2768:0001` (abs), the C long multiply / divide `1000:0411` / `0451`, `2690:000b` (strcpy).
Stand-ins (arguments logged, compared; results scripted and shared with the model): `1ecd:000a` (PAK loader, Steps 11-12), drawing (`24d5:000a` line, `2529:0014` string, `1b34:0324` colour), `112a:00c0` message box, sound / voice / EMS / keyboard / music-driver shutdown leaves, and `168f:0263` where another routine calls it (it stops the run).
comet was read only afterwards (end of this file).

## Resource slots (module 168f, 20 slots at DS:3286, 6 bytes each)
`+0` kind (0 = a buffer this program loaded and may free; 1, 2, 3 = a fixed buffer owned by someone else), `+1` id (PAK entry number), `+2` far pointer offset, `+4` far pointer segment (0:0 = empty slot). Actors keep a slot number in `+0xB` (0xFF = none) and a busy word in `+0x1A`.
| routine | role | exact behaviour (all run) |
|---|---|---|
| `168f:0045 (kind, id)` | find | index of the first slot whose kind and id equal the arguments, else 0xFFFF. Kind and id are compared as **sign-extended bytes**: a slot id >= 0x80 never matches a 0x00xx argument (every request for it allocates a new slot; no such id is requested by the original scripts that were checked, but the rule is real) |
| `168f:0089 (slot)` | in use? | 1 if any of the 11 actors has `+0xB == slot` (low byte) and `+0x1A != 0` |
| `168f:00c9 (slot)` | unlink | actors 1..10 (not the hero) with `+0xB == slot`: `+0xB := 0xFF`, `+0x1A := 0` |
| `168f:0106 ()` | free all unused | for every slot with a pointer and kind 0 except the slot named by the byte DS:2E5F (sign-extended): unlink actors, DOS free, pointer := 0. **Does not look whether an actor still uses it** |
| `168f:01f2 ()` | free unused | the same but skips a slot that `0089` says an actor is using (no DS:2E5F exception) |
| `168f:0173 (actor far)` | free this actor's slot | slot = actor `+0xB`; if it is not 0xFF, has a pointer, is kind 0 and is not in use: unlink, free, clear |
| `168f:038b ()` | first empty | first slot with a null pointer, else 0xFFFF |
| `168f:03c6 (kind)` | fixed buffer | kind 1 -> far pointer at DS:609E, 2 -> DS:4212 (the vector file), 3 -> DS:421A, anything else null |
| `168f:0410 (file far, id)` | load with retries | PAK load (`1ecd:000a`); if null: free unused slots (`01f2`) and retry; if null: **free everything and reload everything** (`1dbc:065e`) and retry; if still null: `0332(1)` = message box "OUT OF MEMORY", wait for a key, `168f:0263(7)` (exit) |
| `168f:0484 (kind, id)` | get or load | `find`; if none: first empty; if none: `01f2` then first empty again. Stores kind and id into that slot; kind != 0: pointer := fixed buffer of that kind; kind 0 without a pointer: load through `0410(DS:422E file name, id)`. Returns the index as a **char** (AH is stale). **Quirk (run):** if no slot is free even after freeing, the index is 0xFFFF and the stores land at DS:3280..3285 (index x 6 wraps to 0xFFFA, + 0x3286): the six bytes in front of slot 0 are overwritten |
| `168f:0c66 ()` | free tail | `0106`, then DOS free of the segment at DS:4214 (the vector file buffer) unconditionally |
| `168f:0c7b ()` | free tail | `1b34:077c`, `0106`, free DS:4214 only if DS:4212/4214 is not null |
| `168f:0332 (which)` | fatal | font colour 0x9F; 0: "NO SLOT FREE !!" drawn at (100,100) on the display (**never called with 0**: the only caller passes 1); 1: message box "OUT OF MEMORY"; then spins until a key is released and pressed and calls the exit routine with 7 |
| `1dbc:065e ()` | free everything and reload | for every slot with a pointer and kind 0: DOS free (the pointer is **kept**); then `1dbc:05e8` (Step 32): every kind-0 slot with a pointer is loaded again through `0410` (id sign-extended), every other slot gets `03c6(kind)`. A compaction of the heap. If the reload fails it calls `0410` which can call `065e` again: unbounded recursion (the tests bound the failures) |
| `168f:0e85 (far)` | free far pointer | DOS free of the segment; its two stores of 0 go to its **own stack copy** of the argument (the caller's variable is not cleared) |
| `168f:0ea1 ()` | free session buffers | frees, in this order, the segments DS:5E84, 4218, **the data segment itself** (argument built as DS:34DE), 60A4, 60C2, 5E60, 5E78, 60CA, 5E8E, 5E80; only used at exit |
Free memory is DOS function 49h (`238f:0067`, returns 0xFFFF on success, 0 on failure; the result is never checked).

## `1dbc:056d` rebasing the script records (after loading a saved game)
`18dd:01f5` (scene script load) reads the scene record from `R0n.CC4` into the buffer DS:4216:4218 (3000 bytes through `18dd:000b`). If DS:3D30 == 0 it starts all scripts afresh (`18dd:01ac`). If DS:3D30 != 0 (set by the game-state read `1dbc:08f6` while the state block is being restored, Step 32) it calls this routine instead:
for every script i below DS:2E02: `new start = DS:4216 + (word i of the record's offset table)`; `delta = old IP offset - old start offset` (16-bit); `IP := new start + delta`, `start := new start`, both segment words := DS:4218. So **the save file stores raw far pointers of the old buffer and this routine moves them into the new buffer keeping the position inside the script**; the script's flags, counter and owner come straight from the save file. Run: random records and offsets, 200/200 x 3 seeds, and inside the full `01f5` test (`re/emu_step33_scene_result.txt`).
The engine does not need this: it can save the script position as an offset inside the script.

## `1dbc:06e0 (colour, modulus)` the exit wipe
Called once from the exit routine with (0, 0). The draw target pointer DS:59F0 is pointed at the display screen (DS:59F4) for the duration and restored at the end: **everything is drawn straight onto the display, nothing is presented and nothing waits** (the speed is the speed of the CPU).
Two random numbers A and B in 70..249 (`rand(180) + 70` each). 30 passes (i = 0..29) over 200 rows (y = 0..199):
```
centre = A + y*(B-A)/200            (long arithmetic: (A*200 + y*(B-A)) / 200, truncating)
t      = (|y-100|/10)^2 + i^2 + rand(20)     (16-bit)
x1 = max(0, centre - t/2)    x2 = min(320, centre + t/2)
if x2 > x1:   line (x1,y)-(x2,y) in colour `colour`   (or colour + (y mod modulus) when modulus != 0)
              line (x1-2,y)-(x1-1,y) and line (x2+1,y)-(x2,y) in colour 0x87    (a 2-pixel and a 1-pixel border)
```
With colour 0 the spans are black: around a random slanted column they widen pass by pass (the half width t/2 is at most (100 + i^2 + 19)/2, so about 250 from pass 21 on, enough to reach both screen edges from any centre), leaving a ragged border of colour 0x87 at the span ends of each pass (which the next pass overwrites). Per exit: 6,000 rows, each with up to three lines, and 6,002 random numbers. The modulus branch is never used by the program (only the call with (0, 0) exists).
Run: 10/10 per seed identical (data segment and every line call with its arguments, in order; up to 18,000 calls per run).

## `168f:0263 (code)` the exit routine
The code argument is **ignored** (Step 32). Sequence (run, all calls compared): `1f8c:0063()`; sample stop; close the voice file handle DS:427A/427C; release the EMS handle DS:5E16; text id 0x11 (language texts, "thank you") copied to a local buffer (`strcpy`); DS:59F8/59FA := 0 (the file-error hook is switched off); display cursor `1062:01a1(0, 0x40)`; **the exit wipe `1dbc:06e0(0, 0)`**; voice file close; sample driver detach (`1fb1:006e`); `0c66` (free all unused + the vector file); `0ea1` (free the ten session buffers); `230e:0033()`; music driver shutdown (`234f:0111`); keyboard hook removal (`223e:0365`); `15d7:0034()`; `printf("%s\n", text)` on the DOS screen; `2216:00e5()`; `system("cd..>NUL")`; `exit(0)` (`25a8:0006`).
## Not certain
- The exit wipe was compared against a model of its own assembly with the drawing as a stand-in (arguments compared); the pixel result of the real line routine `24d5:000a` was verified in Step 16. The look on a real display was not seen.
- The slot routines were run with a stand-in PAK loader (`1ecd:000a`, verified in Steps 11-12); the failure ladder (all failures, up to 5) was exercised with scripted failures; a real out-of-memory situation was not.
- `1f8c:0063`, `230e:0033`, `15d7:0034`, `2216:00e5` (exit-time leaves) are stand-ins and were not read in detail.
- Nothing was seen in the running original.
## comet
comet has no slot manager and no exit wipe (its memory is ScummVM's; its quit path is ScummVM's). Nothing to compare; the engine needs neither the slot manager nor the rebasing, only (optionally) the wipe as a visual effect: 30 passes, one per frame is a reasonable pace.
