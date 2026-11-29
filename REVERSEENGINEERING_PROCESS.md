# How we reverse engineer Shadow of the Comet (a learning guide)

This document is for **learning the process of reverse engineering**, in broad strokes. It tells the
story of each step: what we were trying to find out, why that step comes when it does, what we did, and
what we learned. It is deliberately not a detailed log. Hashes, byte offsets, command lines and tables live in
the technical notes ([re/TRIAGE.md](re/TRIAGE.md), [re/README.md](re/README.md), `re/triage/`), and each
step links to them.

*Maintenance rule:* every new step of the work is added here, in the same change as the work, written
for a learner (plain words, terms explained the first time they appear, dead ends included). The rule is also in
[AGENTS.md](AGENTS.md).

---

## The big picture

**Goal.** Make Shadow of the Comet (a 1993 DOS game) run in ScummVM, behaving like the original.

**The core problem.** We have the game as a compiled program: machine code that no human wrote in that
form. ScummVM needs source code. Reverse engineering is recovering *what the program does* from the
compiled form, then writing new code that does the same.

**The usual shape of the work**, which this project follows:

1. **Survey**: what do we have, what is known already, what is the plan?
2. **Triage the files**: sort the game's files into *code* and *data*, and work out how each kind is stored.
3. **Get the code into an analysis tool** (here, Ghidra, a disassembler/decompiler).
4. **Find footholds**: places in the code whose meaning is obvious (for example "it reads a file").
5. **Work outward function by function**, writing down what each one does.
6. **Check against the real thing**: run the original and compare. Understanding that is not checked is a guess.
7. **Write the new code** and keep checking it against the original.

A few words you will see: a **function** is a unit of code that does one job. A **decompiler** turns machine code back into
C-like text (readable, but with invented names). A **ledger** is our list of every function and how far along it is.
A **contract** is a short note stating exactly what one function takes in, gives back and changes.

---

## Step 1: Decide how to work (23 Nov)

**Question.** The earlier project in this folder family (El Tesoro de Isla Alcachofa) was a Windows game. This one is
an MS-DOS game. What carries over, and what doesn't?

**What we did.** Read how the Tesoro project was organised and looked at the game's files.

**What we learned.**
- *The discipline carries over:* one note per function, a progress ladder, write down what a function does *before* writing code,
  and always verify against the original.
- *The technology doesn't.* Windows programs list the system functions they use by name, which makes them easy to
  navigate. DOS programs don't: they talk to the system through numbered "interrupts" (for example number 21h means "do a DOS thing:
  open a file, read, allocate memory"; 10h is the video card). Those numbers become our footholds instead.
- DOS programs of this era use **segments**: an address is two numbers (`segment:offset`), a leftover of 16-bit processors
  that could only see 64 KB at a time. It makes addresses look unfamiliar, and it hints at how the program was built (see Step 5).
- The floppy version's launcher looked small and odd: the real program seemed to be hidden behind a
  loader. Programs are often **packed** (compressed) and unpack themselves at start, so you cannot analyse them until unpacked.

**Not yet known.** Whether anything of this had been done before.

## Step 2: Look for prior work (24 Nov)

**Question.** Has someone already built part of this?

**What we did.** Looked at two branches of a ScummVM fork by "sev-" that contain an old engine for this game (the "comet" engine).

**What we learned.**
- It is a substantial engine from 2009-10, nearly a full game: it already knows how the data files are stored, how to decompress
  them, and how the game's scripts work.
- A key idea we adopted: **prior work is a reference, not evidence.** If we copied its conclusions we could not tell where it
  was wrong. So the rule is: work out each thing from the original *first*, then compare with the old engine. Where they
  agree we gain confidence; where they differ we have found something to investigate. This is how you "build on it but
  validate against the original".
- Two versions of it exist; we chose the one closer to the original program's structure, because we want to compare it function by function.

**A dead end worth knowing about.** The first attempts to read the repository failed with "not found": the tool was
pointed at the wrong server. Small environment problems like this are normal; the fix took one setting.

## Step 3: Find the version that is easiest to analyse (24 Nov)

**Question.** There are two copies of the game on disk: a floppy-style install and a CD release. Which one do we analyse?

**What we did.** Inspected the CD release's main program the way you identify any unknown file: read its header (the first bytes
describe the format), check that its stated size matches its real size, and search it for the fingerprints of known packers and
programming tools.

**What we learned.**
- The CD's main program is a plain, **unpacked** DOS executable, built with Borland's Turbo C compiler. We can analyse it directly.
  The floppy version's program is hidden behind its loader, so we keep that for later.
- The CD folder also contains a second game built on the same engine (the Lovecraft Museum) and a demo of a different game.
  The museum game's program has the same structure, which is further evidence that this is "the engine".

**Not certain.** "Not packed" is concluded from the file's structure, not yet from reading its code.

## Step 4: Set up the workspace (24 Nov)

**Question.** Where do the notes, tools and reference material live so the work stays organised and repeatable?

**What we did.** Created the project folder with: rules for how we work (what counts as evidence, never modify the originals),
a place for per-function notes, a Python environment with two tools for later (one that disassembles machine code, one that runs
it in a simulated CPU), and a copy of the old engine's key files as reference.

**What we learned.** Setting rules down early matters more than it looks. The most important one here: *the original files are
evidence and are never changed*, and *every claim must say how we know it*.

## Step 5: Triage the files (24 Nov)

**Question.** What are all these files, and how are they laid out?

**What we did.** Wrote a small tool that opens each kind of file and checks it against the layout we expect, reporting anything that does
not fit instead of quietly accepting it. Then ran it on both versions.

**What we learned.**
- **Data files.** The game keeps its pictures, animations, sounds and text in a few container formats (`.PAK`,
  `.CC4`, `.NAR`): think of each as a zip-like archive with an index at the front. Every file we checked fits
  the layout the old engine assumed, and only two kinds of storage appear (plain, or compressed with a known method). That is good
  news: no new compression scheme to invent.
- **The CD is a later revision** of the floppy: it has extra rooms, more languages and more sound, but the same structure.
  Neither version's files match the fingerprints in the old engine's detection list, so the new engine will
  need its own entries.
- **The program.** By scanning it for the numbered system calls from Step 1 we got a first map of what it does: it
  switches the screen to the VGA graphics mode, uses the mouse, uses extra memory (EMS), reads and writes files, and
  starts small external programs for sound (the game does not play sound itself: it asks sound-card drivers).
  This is the DOS equivalent of the footholds Windows programs give for free.
- **A useful hint about structure.** This compiler gives each source file its own code segment, so the number of distinct
  segments (about 111) suggests how many source files the game had. If true, each segment is a natural unit to study as a group.
  We treat this as a hypothesis until we see the code.

**Not certain.** The scans can give false positives (data that happens to look like an instruction). That the files
fit a layout shows they are *consistent*, not that we decoded their contents correctly: that needs a real decompression test.

**What is next.** Load the program into Ghidra so we can read its code. You do this part (it needs the Ghidra window);
after that we build the ledger, run a first decompression test of the data files, and start from the footholds above.

---

## Step 6: Tidy what goes into the repo (24 Nov)
**Question.**        which files in this folder are our work, and which are local tool leftovers?
**What we did.**     extended the ignore list to cover the Ghidra project (its database and lock files), the export
                     log, Python caches and editor/OS clutter, next to the entries for the export, captures and venv.
**What we learned.** only our notes, the reference material and the `re/` scripts and docs are left to track.
**Not certain.**     the Ghidra project is now ignored entirely; if we want to share analysis later, export it
                     (e.g. as an XML or gzf file) instead of tracking the live project.

## Step 7: Read the code in Ghidra and build the ledger (24 Nov)

**Question.** Now that the program is open in Ghidra, how many functions does it have, how are they connected, and
where do we start?

**What we did.**
- Confirmed Ghidra found the structure we predicted: 111 code segments plus one data segment (the data segment holds the
  compiler's banner and the game's error messages in five languages).
- Pulled every function out of Ghidra (556 of them: its readable C-like version, its raw instructions, and who calls it) into
  local files, so we can search and compare them without Ghidra open.
- Built the **ledger**: one row per function with its segment, size, who calls it, what it calls, and which system
  interrupts it uses. "Depth" says how far a function is from the bottom of the call tree: depth 0 calls nothing, so it can be understood on its own.
  We work from depth 0 upward, because a function is only readable once the ones it calls are known.

**What we learned.**
- **A real-mode trap.** My first ledger showed almost no calls between functions. The cause: in 16-bit mode one physical memory
  location has many names (`2000:3957` and `238f:0067` are the same byte), and Ghidra writes call targets under a
  different name than it lists the function under. Comparing names fails; comparing the physical address they both resolve
  to works. After that fix, all 1,514 calls land exactly on a function start Ghidra found, which is a good sign
  that its analysis is sound.
- **What the program looks like.** 210 functions call nothing (the bottom layer) and the deepest call chain is 16 levels, so the
  program is shallow and wide. Only 9 calls are indirect (through a pointer), which tells us the game does not lean on function
  tables for dispatch; its behaviour is mostly driven by data (the scripts), as the old engine suggested.
- **Footholds are visible.** A few small modules wrap the system interrupts in tiny functions with many callers: memory (EMS), mouse, video,
  files, and two modules using interrupts `F0h`/`F1h` that are not standard DOS calls. Those two are very likely the
  sound drivers' own interface (a service the external driver programs install).
- **Where Ghidra is wrong.** A few "functions" are really several glued together (the largest swallows code from 17 later segments
  and the data segment). Those are marked in the ledger and will need fixing by hand before we trust their decompilation.

**Not certain.** The "sound driver" reading of `F0h`/`F1h` is a guess from their position, not yet confirmed. The
segment-equals-source-file idea looks right (the segments are clean, small and cohesive) but we have not read enough code to be sure.
The ledger's sizes are approximate for the glued functions.

**What is next.** Decompress every data entry as a first real test of our format knowledge, then start reading the bottom layer
cluster by cluster, beginning with the system wrappers (files, memory, video, mouse), which anchor the rest.

*Corrections (24 Nov, see Step 8):* only **two** functions were really broken, not six; the program *does* use jump
tables (twenty `switch` statements and a few call tables), so "few indirect calls" only meant few *call* pointers; and the
**call count is 1,208, not 1,514** (the broken functions inflated it). The "all calls resolve" check still holds.

---

## Step 8: Repair what Ghidra got wrong (24 Nov)

**Question.** Six functions looked "glued" to code from many other places. Which are really broken, why, and how do we fix them?

**What we did.** Read the code of each one instead of trusting the summary number. Then checked the cause against the
executable's raw bytes, and wrote a repair script for Ghidra (the bridge we talk to can read the program but not edit it).

**What we learned.**
- **Four were false alarms.** A function's last few bytes can sit in the first bytes of the next block, because our "segments"
  come from addresses the code refers to, and those are not exactly where each source file ends. Lesson: a tidy-looking
  boundary is a clue, not a fact. (This also means "one segment = one source file" is only roughly right.)
- **Two were real, with one cause:** the compiler turns a C `switch` into a jump through a table of addresses. In 16-bit
  code that table is read relative to the *code segment*, and Ghidra read it relative to the wrong one. It treated ordinary
  program bytes as addresses and followed them across the whole program, so the function absorbed junk. One of them is the
  C library's `printf` engine (it reads a format string and branches on each character), the other a 25-case switch in
  the game's own code. Their real tables are short and sensible.
- **A general fix is possible.** There are twenty such switches, always built the same way: the table sits right after the
  jump and its length is the number in the comparison just before it, plus one. Checked against the file, all twenty tables
  are sane. The script reports all twenty first, repairs only those that disagree, and asks before changing anything.

- **The repair worked, and checking it corrected an earlier number.** After running the script and re-exporting, the two
  functions have sensible sizes (336 and 1,224 bytes), Ghidra found three more real functions through the proper tables
  (556 -> 559), and the four false alarms were correctly left alone. The number of calls between functions dropped from 1,514
  to **1,208**: the two broken functions had been "credited" with the calls of dozens of other places, inflating my count by about
  300. So Step 7's headline figure was wrong, and we only know because we compared before and after. Lesson: keep the "before"
  copy when you change something, so a repair can be measured instead of assumed.
- **Small practical lessons.** One export landed in the wrong folder because the tool's output path is relative to where you run it
  (fixed by moving the files, and noted in the README). A safety check also blocked a `rm -rf` I did not need: moving the old
  export aside was enough, and that is the habit to keep with original material.

**Not certain.** Other "call through a table" spots (a different pattern, in two segments) are not covered yet. The three
newly found functions have not been read.

**What is next.** Run a first test of the data formats (decompress every `.PAK` entry and compare sizes with the headers), then
begin reading the bottom layer: the system wrappers for memory, files, video and mouse.

---

## Step 9: Test that we really understand the data files (24 Nov)

**Question.** In Step 5 we only checked that the archives *look* the way the old engine assumed. Can we actually unpack every
compressed entry, and get exactly what the file claims to contain?

**What we did.** Wrote our own decompressor from the public description of the compression method (it is the same scheme ZIP
files call "imploding"), rather than copying the old engine's. Then ran it over every entry of both installs. Only after
we had a result did we read the old engine's decompressor and compare the two.

**What we learned.**
- **It works, on all 1,455 compressed entries.** Each unpacks to exactly the size its header promises, and the compressed data
  is used up to its very last byte, in every single case. That second check is the convincing one: a decoder that is even slightly wrong
  almost never stops on the last byte of 1,455 different streams.
- **We first got it wrong, and the failures taught us something.** At first only the big screen images (the 64,000-byte
  pictures) unpacked; the animations failed immediately. The failures all said "copy from before the start of the output".
  The answer: the decoder's working memory starts out **filled with zeros**, and many entries copy from that empty space. Once we did the same,
  everything passed. The decoded animation then began with a sensible table of numbers, which is further evidence the zeros are right.
- **A header byte, decoded by evidence.** One byte per entry says which variant is used. It is 0 for most entries and 6 for a few. We did
  not guess what it means: the first stored table has 64 symbols when it is 0 and 256 when it is 6, which tells us one bit means
  "also compress the raw bytes with a table" and another "use the larger window". That matches ZIP's convention.
- **The old engine agrees**, on every convention we could compare. We also looked for a place where it might misbehave (it can copy a few
  bytes past the end of its buffer) and checked: none of the real data triggers it.
- **What is inside.** Mostly animations (about 1,200), images (about 300) and sound samples (about 120).

**Not certain.** This proves the data agrees with *its own headers*, not that our decoder matches the one inside the game, and it says nothing yet
about what the unpacked animations, images and sounds mean. The 8 unexplained bytes in each entry header are still unexplained.
We did not run the old engine's table-building code, only compared its conventions.

**What is next.** Find the game's own unpacking routine in the program (it should be near the file-reading wrappers) and compare it
with ours by running the game's own code in an emulator on the same data. That is the first "checked against the original" result.

---

## Step 10: Find the game's own unpacker and make it prove us right (24 Nov)

**Question.** Step 9 showed our decompressor agrees with the data's headers. Does it agree with the decompressor
*inside the game*? That is the first real "checked against the original" result.

**What we did.**
- **Searched by fingerprint, not by name.** The program has no function names, so we scored every function on the habits a
  decompressor of this kind must have: splitting bytes into 4-bit halves, comparing against 63, shifting bits one at a time.
  Exactly one function stood out; its neighbours turned out to be the tree builder and the symbol decoder.
- **Read it and compared with what we had worked out on our own.** The structure matched point for point: same header flags, same
  three tables in the same order, same way of building the codes, same escape for long copies, and the same zero-filled start.
- **Ran the game's own machine code in an emulator** (a program that imitates the old processor), on real data, and compared the
  output byte by byte with ours. The emulator loads the game at the same address Ghidra uses, so every address in our notes is runnable as it is.
- Wrote a short note ("contract") for each of the three functions, named them in Ghidra, and marked them in the ledger.

**What we learned.**
- **The game's decoder and ours produce identical output on all 1,455 compressed entries** (778 on the CD, 677 on the floppy), with
  no differences. A tiny setup mistake (wrong register or address) would have broken it immediately, so the match also tells us the
  emulator setup is sound and can be reused for other functions.
- **The answer was hiding in plain sight.** This function was one of the four "false alarms" from Step 8, the ones whose last bytes
  spill into the next block. We did not need to fix it, only to understand that its tail was real.
- **A weakness in the original.** The decoder stops when its output count *equals* the declared size. If a damaged file made its last
  copy overshoot, it would keep running. Real files never do this, so it does not matter for us, but it is the kind of thing worth recording
  because a port should decide how to handle it on purpose.
- **Naming rule.** We named the functions `confirmed_...` because we have two independent proofs (our own decoder and the emulated original). A
  function we only suspect would get `inferred_...`.

**Not certain.** "Compared in an emulator" is not the same as "seen working in the real game": the next level up is watching the original
run in DOSBox-X. Behaviour on damaged input is untested. The two loader functions that call the decoder have not been read yet.
The Ghidra names exist only until the project is saved.

**What is next.** Read the two loaders that call it (`1ecd:000a`, `2436:000c`) and the file-reading wrapper they use, to learn how
the game finds an entry in a PAK, which gives us the *index* side of the format and ties the data files to the code.

## Step 11: Read the loaders: how the game finds and loads a resource (24 Nov)

**Question.** The decompressor is only the last step. How does the game get from "a file name and a number" to usable data in memory?

**What we did.**
- Followed the decompressor's two callers upward. Before reading them, we read the tiny functions *they* call (open a file, move
  within it, read, close, allocate memory, free it), because a long function is only readable once its small parts are known.
  These all turned out to be thin wrappers around the DOS system calls we had spotted in Step 5.
- Read the main loader's assembly instruction by instruction. The decompiler's version was muddled by 16-bit pointer arithmetic, so we trusted
  the instructions and used the decompiler only as a cross-check. The second loader turned out to be a variant of the first.
- Tested our reading by **running the loader itself** on every real data entry. Because it makes DOS calls, we wrote a tiny stand-in for
  DOS inside the emulator (files come from our folders, memory comes from a simple pool). Then we checked not just the result, but the *way* it
  works: where it puts the compressed data, where the decoder's workspace goes, how big the memory block ends up.

**What we learned.**
- **The recipe.** Find the entry's position in the index at the front of the file (four bytes per entry), jump there, read a small header, make
  room in memory, read or decompress the data, and hand back a pointer to it.
- **A clever memory trick.** The game takes the *largest free block of memory*, reads the compressed data into the **end** of it, and decompresses toward
  the front, so the output grows without ever overwriting data it has not read yet (a safety gap of 300 bytes). Then it gives back what it did not need. A port
  does not need this trick, but it explains the odd number `+0x10CC` that kept showing up.
- **The mystery number is solved.** The first four bytes of each entry's header were always zero except once. They are the length of an optional extra block, and when it
  is present the loader turns a table of *positions inside the data* into *real memory pointers*. That happens only for one 93 KB bundle on the floppy;
  the CD splits it into ten entries instead. It is a nice example of an unusual case being rare enough that you can only find it by checking every file.
- **The loader works on all 1,658 entries** (884 on the CD, 774 on the floppy): same data as our own decoder, and the memory behaves exactly as we had read it.
  The one unusual bundle was checked on its own.
- **A suspicious spot.** If the file cannot be opened, the code seems to carry on with uninitialised variables and could hand back garbage. There is a separate
  routine for "insert the disc" that probably makes this unreachable in practice, but we have not read it yet, so it stays a question, not a conclusion.

**Not certain.** We tested in an emulator with our own imitation of DOS, so anything about the *real* DOS behaving differently is untested; the next level up is watching the
real game under DOSBox-X. We read the second loader but did not run it. The "insert disc" routine is unread.

**What is next.** The game now has a way to load resources, but we do not know *what* it loads. The callers say which file and which entry number; the next step is to follow them
up to the code that decides (for example the startup code that loads entries 0, 1, 2... of one file), which leads from the loader toward the game's real structure.

## Step 12: Follow the callers up to `main` (24 Nov)

**Question.** We know *how* the game loads a resource. *What* does it load, when, and what is the program's overall shape?

**What we did.**
- Listed every place that calls either loader, and worked out what each passes: a file name, an entry number, and sometimes a destination. A short script did
  the sorting, but names and numbers were checked by hand against the program's data.
- Walked the call tree **upwards** from each of those places. This is the opposite direction from Steps 10 and 11 (down into the details); going up shows
  *context*. Every path ended at the same function, called directly by the compiler's startup code. That is `main`.
- Read the first function `main` calls (it loads the ten always-needed resources) and then `main` itself. Both turned out to decompile cleanly, which
  is not guaranteed in this kind of code, so we took the chance to read them whole.

**What we learned.**
- **The file names are built, not stored.** The program keeps templates such as `A00.PAK` and patches the digit (or the language letter in `T.CC4`) at run time.
  That is why searching the program for "A05.PAK" finds so little.
- **What stays in memory.** Ten resources from one archive: a font, a speech bubble, the walking animation, icons, objects, four colour palettes and the mouse
  cursor. We got their real names from the headers inside the archive, which made this much easier than guessing from sizes. It also explained the floppy puzzle from Step 11:
  its single bundle holds only the first seven; the CD adds three more.
- **A hard requirement.** The game needs expanded (EMS) memory and gives up with an error if there is not enough. That is a fact about the original, not about ScummVM,
  but it matters because a port has to supply the same resources some other way.
- **The shape of the game.** `main` first checks the environment, loads those resources, runs a first loop (likely the intro), then a loop that never ends: each
  pass loads a chapter's data when needed, calls one function per frame (the one we repaired in Step 8), and draws. Two variables look like "which chapter" and "which scene".
  This is the first real map of the whole program, and it is already enough to choose what to read next.
- **An observation worth distrusting.** The check that stops the game when there is no CD drive looks like it can never trigger, because the function it relies on cannot return the
  value it is compared to. We say "looks like": it is read from code, not tested, and a wrong reading of 16-bit code is easy to make.

**Not certain.** Every meaning given to a variable (chapter, scene, key, mouse) is a guess from how it is used, listed as such in `re/names/globals.md`. The biggest
function that uses both loaders (`14ce:0524`) could not be decompiled by Ghidra, so we have not read it. The "insert disc" routine is still unread.

**What is next.** Read `14ce:0524` from its assembly (it loads the chapter's data), since it explains which entries of which files make up a scene; then the per-frame update
and drawing functions `main` calls.

## Step 13: Keep score: the checklist (24 Nov)

**Question.** After a dozen steps, how do we see at a glance what is done, what is only read, and what is proven? (The earlier project had a checklist for this; we had not built one yet.)

**What we did.** Built the same thing here: one line per function, grouped by code segment, with an overall progress table, generated from the ledger by a small
script. A second script records every change ("this function is now understood", "this one is part of the C library") and regenerates the list. We also added a
rule to the project instructions so it is never edited by hand and never left stale.

**What we learned.**
- A progress ladder only works if it is cheap to climb and hard to fake. Ours is: untouched, decompiled, understood, ported, compared in the emulator, compared in the
  running original. A box is ticked only when something has been *compared* with the original code, not when we merely believe we understand it.
- Functions that belong to the compiler's own library (for instance the program's `exit`) are set aside in their own list. We do not port those one by one; the ScummVM
  already provides them.
- The first honest numbers: 555 functions of game code, 22 read, 7 compared with the original. That is about 1% compared, which is the right scale for where we are.

**Not certain.** The "library" label is tentative; only four functions are marked so far, all read in detail. The checklist counts functions, not their importance:
seven compared functions include the loader and the decompressor, which matter a lot, and not one of the 550 others yet.

---

## Step 14: Read the biggest loader caller: it is a puzzle (24 Nov)

**Question.** The largest function that calls the loaders (`14ce:0524`) could not be decompiled. What is it?

**What we did.**
- Read it from its assembly, after labelling every call and string so the 400 lines became readable. Its data told the story before its code did: a table of 21 rectangles,
  a 6-by-6 grid of numbers that is a shuffle of 0 to 15, and a jump table with 21 cases.
- Worked out each helper (check, draw, slide a row, slide a column).
- Tested what we could *run*: the "is it solved?" check and both slide routines, in the emulator with only the drawing calls switched off, against a small model of our own. Then
  read the old `comet` engine's version of the same minigame and compared.

**What we learned.**
- **It is a sliding-tile puzzle**: a 4-by-4 picture inside a ring of arrow buttons; each arrow slides its row or column one step and tiles wrap around. The game calls it from the main loop when
  a flag is set, and it answers "solved" or "gave up".
- **Our first model was wrong, and the emulator told us how.** We expected a plain wrap-around shift. The real code also leaves *copies* of the end tiles in the border cells (used, we think,
  to draw the tile that slides off one side and appears on the other). After we added that, the model matched the original on thousands of random boards. This is the whole point of
  running the original instead of trusting our reading.
- **The old engine got the logic exactly right** (same rectangles, same numbers, same wrap behaviour, even the starting board), which is a good sign for building on it. It differs in the
  details a player would notice: it ends the instant you solve it, whereas the original waits for your next click or key; it has no slide sound; its animation speed is a guess; and a "cheat" switch
  that starts the puzzle nearly solved was left on.
- **A correction to Step 12.** We had guessed this function "loads a chapter's data"; it does not. Guesses about big unread functions deserve a question mark until they are read.
- **Left and right buttons.** In the game's own convention the right mouse button acts like Escape and the left like Enter. The old engine agrees.

**Not certain.** We have not seen the puzzle run in the real game, only its logic in the emulator. Drawing, the animation speed, and the sound are unread. The helper that draws a tile and the
one that draws the pointer are only known from how they are called.

**What is next.** The pieces every screen needs: the frame flip that puts the picture on the screen (`2546:0109`), and the drawing routine behind both the puzzle and the main loop, which is where most of the game's look comes from.

## Step 15: How a picture reaches the screen: the frame flip and the vector renderer (24 Nov)

**Question.** Every screen, including the puzzle, ends with "draw, then flip". What do those two operations actually do, and in what format are the pictures stored?

**What we did.**
- Read the **frame flip** first: it is tiny, used 24 times, and everything else depends on it. Then followed what it calls (a wait routine, two hooks) and the video start-up code.
- Read the **drawing routine** the puzzle used, and its three siblings. Its data format showed up as we went: a sprite is a list of "elements", an element a list of commands, a command a
  shape type plus points.
- Found that **Ghidra had missed eight functions**: the code for each shape type is reached through a table of addresses, which Ghidra cannot follow (the same family of problem as the switch tables in
  Step 8). We read them straight from the file with a second tool (a disassembler library), and wrote a script so Ghidra can create them as well.
- Tested the format reading on the real data: write a parser from what we think the format is, and require it to consume *every byte* of *every element* of *every sprite file*. Also ran the rectangle hit-test routine
  in the emulator against a model.

**What we learned.**
- **The frame flip is as simple as possible.** Wait for the start of the monitor's vertical retrace, copy the whole 320-by-200 picture (64,000 bytes) to the screen in one instruction, and count a frame.
  There is no clever partial update. That also tells us **how fast the game runs**: one flip per loop means the display's refresh, about 70 times a second. This answers a question left open in Step 14 (the old engine had guessed 40 ms).
- **The mouse pointer is drawn by hooks.** Just before the copy a routine draws the cursor into the picture, just after it another removes it. That is a classic software cursor.
- **Pictures are vectors, not pixels.** The game's animations are lists of polygons, lines, rectangles, pixels and a few bitmaps, drawn at run time. One routine draws plainly; others scale, rotate, or blend between two
  frames. The program even **rewrites its own instructions** in the inner loop to flip a picture left-to-right: a trick from the days when saving a few cycles mattered, and something a port should not copy, only mimic.
- **The format check is the strongest evidence of the day.** After one correction (each element ends with a 2-byte word that no drawing routine reads, except on the last element of a file) the parser accounted for
  every byte of 10,110 elements on the CD and 9,459 on the floppy. A wrong reading would not do that. It also showed what is *not* used: three of the shape types never appear in the data.
- **Where a tool is blind, use a second tool.** Ghidra could not see the shape handlers; reading the file with another disassembler found them in minutes. No single tool is the source of truth.
- **The hit test matches on all 3,336 test points,** including every rectangle edge.

**Not certain.** The routines that actually put pixels down (polygon filling, lines, rectangles, bitmap copying, clipping) are not read, so we cannot yet draw anything ourselves. The "interpolate" routine's meaning is a guess from
its arithmetic. The tail word of each element and the other sections of the file are unexplained. We did not compare with the old engine's renderer yet, and nothing was seen running in the real game.

**What is next.** Read the pixel-level routines (polygon fill and line first), then write a small renderer of our own that draws a real sprite, such as the puzzle's, to an image we can look at. That would be the first visual confirmation of everything in
Steps 14 and 15, and the first piece of code we could hand to the ScummVM engine.

## Step 16: The pixel-level drawing routines, proved by running them (24 Nov)

**Question.** The renderer decides *what* to draw; the rasterisers decide *which pixels change*. Can we reproduce them exactly, so that a port draws the same picture, pixel for pixel?

**What we did.**
- Read the small routines first (one pixel, a horizontal line, a rectangle, a rectangle outline), then the line routine, then the polygon routine, which is the biggest at about a kilobyte and was one of the code
  blocks Ghidra had never turned into a function.
- For each, **wrote our own version in Python from what the instructions say, then ran the original instructions in the emulator on thousands of random inputs and compared the whole
  screen** after every call. The random inputs included shapes far outside the screen and random clipping windows, because clipping is where such code is subtle.
- Read the bitmap routine, and checked the bitmap *format* against all the sprite files the same way as the vector format.

**What we learned.**
- **Everything we modelled matched, with almost no revision.** Pixel, lines, horizontal lines, rectangles, outlines: 4,000 of 4,000 random cases each. Polygons: 3,995 of 3,995 convex and
  3,897 of 3,897 arbitrary shapes, with clipping. About 8 million pixels were compared in all.
- **One mistake, in the test, not the model.** Our first run failed even for a single pixel. The cause: the original assumes its stack lives inside the same memory block as its data and reads settings through the *stack* segment.
  Our test had given it a separate stack. The fix was to build the test environment as the original program builds it. Lesson: when a *simple* case fails, suspect the test setup before the theory.
- **Quirks worth keeping** (the kind a port would otherwise "fix"): a rectangle one pixel wide or tall draws nothing; a line that shrinks to a single point after clipping draws nothing; polygons are cut against each window edge only if their box
  crosses it, and the top and bottom cuts round differently from the left and right ones. A polygon with a self-crossing outline can leave a row covered by only one of its two edge tables, and the original then reads leftover numbers from the previous polygon.
  We left that case out rather than guess.
- **Bitmaps come in two encodings.** The common one is run-coded (skip, copy, skip, copy, per row) and its layout fits all 5,424 bitmaps in the 406 sprite files that use it. The 57 sprite files that use the other command type
  (type 10) fit none of it: a second encoding, read by a routine we have not opened. A clean split like that, 406 and 57 and nothing in between, is what a correct reading looks like.
- **We now have the rendering recipe.** Between the vector format (Step 15) and these routines, everything needed to draw most of the game's sprites is known and checked, except type-10 bitmaps, the colour palette and scaled bitmaps.

**Not certain.** The bitmap drawing itself (the clipped and mirrored variants) was read but not run. Type-10 bitmaps are unread. We have not compared with the old engine's renderer and nothing has been seen running in the real game.

**What is next.** Write a small renderer of our own that draws a real sprite, for instance the puzzle's, to an image we can look at. The primitives are proven, so any visible mistake would point at the format reading or the palette, which is exactly what a
first picture should tell us. After that, the type-10 bitmaps.

## Step 17: Draw the puzzle ourselves, and check it against the original (24 Nov)

**Question.** We now know the sprite format, the shape routines and the pixel routines, each checked on its own. Put together, do they actually produce the picture? A bug in how the pieces fit would not show up in any single test.

**What we did.**
- Wrote our own small renderer from only the verified pieces: the sprite reader (Step 15), the pixel routines we had modelled (Step 16), the bitmap format, and the palette from the game's resource file. Then read the two tiny routines
  that place the puzzle tiles and the pointing hand, so positions came from the original rather than from the old engine.
- Rendered the puzzle twice: in its starting (scrambled) state and in its solved state. Then **looked at the pictures.**
- Then ran the original drawing routine in the emulator, on the same sprite, and compared its output with ours pixel for pixel. First for every part of the puzzle sprite, then for hundreds of other sprites picked at random.

**What we learned.**
- **The solved picture is one continuous image**: a face carved in grey stone, with red studs at the four corners. The scrambled picture is the same tiles in the wrong places, with a hand on the top arrow. That confirms, in a way no
  number could, that we have the right tile numbering (the "solved" rule from Step 14 was only ever a calculation before), the right bitmap format, the right layout and the right palette.
- **One real gap showed up only in the wide test.** On the first big comparison, about 5% of draws differed, every one in sprites with a bitmap. The cause: a bit in each bitmap's number that means "draw this mirrored". We had treated it as part of the number. In the original,
  that bit is compared with a flag stored in the bitmap, and the routine **reverses the stored picture in memory** if they differ. After we modelled that, **all 12,118 comparisons were identical**, 8,227 of which put pixels on the screen.
  A single sprite would never have found it, because the puzzle sprite does not use mirroring. This is why wide tests matter.
- **The tools now work together**: a reader, a renderer and a checker that always uses the original's own code as the answer.
- **What a port gets from this.** Every sprite that does not use bitmap type 10 or flipped drawing can be drawn exactly as the original does. That is most of the game's graphics.

**Not certain.** Two features are not covered by any test: the second bitmap type (57 of 615 sprite files) and the flip flags (the code that negates coordinates, using self-modifying instructions). Scaled, rotated and blended drawing are untested. We looked at two pictures
but nothing yet has been compared with the real game running.

**What is next.** Cover what the renderer cannot yet draw: the second bitmap type, then the flip flags. After that, the colour palette handling (fades and palette swaps) and the first full-screen background.

## Step 18: The second bitmap format, and proving it with random inputs (24 Nov)

**Question.** Fifty-seven sprite files draw their pictures with a different kind of bitmap that we could not parse. What is that format, and can we be sure we have all of it right, not just the part the real files happen to use?

**What we did.**
- Read the routine from the file itself (Ghidra has no function there) and found that it is a **tiny virtual machine**. A table of 128 entries chooses one of 26 code fragments, depending on bits of a header byte and of each command byte. Each fragment writes a few rows of a picture, with every row's length
  given as a small change from the previous row's length.
- Wrote a decoder in Python from the fragments, 13 families that each exist in two copies. In one copy a run is *drawn*, in the other it only moves a cursor along, which is how the format makes holes. Then ran the original routine on every such bitmap in the game and compared the
  64 KB of screen memory with ours: **763 of 763 identical.**
- Real data only shows what the artists happened to produce, so we also made up **random commands** and ran both versions. That reaches every one of the 26 fragments: **2,680 of 2,680 identical** (320 random streams that run off the end of the screen were set aside).
- Added the format to our renderer and repeated the wide comparison over all 615 sprite files: **13,038 of 13,038 draws identical.** Rendered a character portrait to look at.

**What we learned.**
- **It works, and it is beautiful.** The portrait is a woman with a purple hat, dark hair and a red dress, built from several overlapping bitmaps. Three of the pieces are the same mouth in three shapes: closed, slightly open and wide open. That is how the game animates speech, and we can now see it.
- **Real data is not a test of the code.** The 763 real bitmaps did not need all 26 fragments; random commands did. Where a format has many unused corners, test the corners too.
- **We broke our own test twice, and each time the symptom pointed at the test.** First, 1,956 of the random cases "failed", yet re-running the first one alone passed: the test was not clearing the last 1,536 bytes of screen memory, so overflow from one run leaked into the next. Second, a wrong file path was hidden by a catch-all that quietly skipped
  affected draws, so the wide test looked fine while testing nothing new. Fix: clear everything between runs, and make skipped cases visible and counted. A skipped case that you cannot see is a test that is not testing.
- **A quirk to keep:** these bitmaps are never clipped. The original writes wherever the numbers say. A port must either clip, or only draw them where the original would be safe, and it should know the difference.
- **A good result for the whole renderer.** Between the two bitmap formats, the vector shapes and the pixel routines, we can now draw every sprite in the game except those that use the flip flags, with the original's own code as the judge.

*Correction (24 Nov, asked by the user):* in the portrait above the mouths looked misplaced. That was our test sheet, not the game: the mouth is a **separate layer** that shares one origin with the face, and I had drawn the mouth-only pieces on their own, 38 pixels apart. Drawing the game's own composed elements (a face element plus a mouth element, nested) puts the mouth correctly in all five shapes. Lesson: when a picture looks wrong, ask first whether we are drawing the same thing the game draws.

**Not certain.** The flip flags (mirroring a whole sprite) are untested, as are the scaled, rotated and blended drawing routines. Which palette goes with which sprite is a guess that happens to look right. The routine sits outside any Ghidra function until the script from earlier is run.

**What is next.** The flip flags, which is the only way left that a sprite can be drawn that we cannot yet reproduce. After that, the palette handling, and the first full-screen background picture.

---

## Step 19: Mirroring a whole sprite, and the code that rewrites itself (24 Nov)

**Question.** Our own renderer drew every sprite except those the game asks to flip (mirror left-right or top-bottom). Flipping is the last drawing feature we could not reproduce. How does the original do it, and can we match it exactly?

**What we did.**
- Read the two tiny routines that **rewrite the drawing loop while the game runs** (self-modifying code). The point loop that copies each corner of a shape into a buffer has two spare "do nothing" slots; to mirror, the game swaps them for "negate this number". Another swap makes the loop read one-byte instead of two-byte coordinates. A small memory byte remembers which version of the loop is currently in place, so the next sprite only fixes the difference.
- Read how flips travel: a sprite inside a sprite inherits the parent's flips (they are *combined*, not cancelled), and the bitmap handler shifts the picture by its own width or height so a flipped bitmap lands in the right place. Two small helper routines just report a bitmap's width and height.
- Taught our renderer the same rules, then ran the **original routine** against it on every sprite in the game, each drawn four ways (not flipped, mirrored sideways, upside down, both) and compared the whole screen: **34,641 of 34,641 identical** (about 17,000 more draws were set aside, see below). Scaled and rotated variants, same method: 4,268 of 4,268.
- Made up sprites with the element-level flags no real sprite uses (byte coordinates, nested flips): 2,824 of 2,824 identical. 

**What we learned.**
- **Mirroring negates the shape's own coordinates around the spot where it is placed.** It is not a mirror of the finished picture.
- **A flipped bitmap is not flipped vertically at all**: a vertical flip only moves it to hang below its anchor point. Only the left-right flip changes the pixels.
- **The rotated drawing routine ignores flips completely.** Its code has no swap slots; the flip routine edits the scaled routine instead. Reading the code predicted this and running it confirmed it. The scaled and rotated routines also read a "current flips" byte they never set, so nested pieces inside them depend on what the last ordinary draw left behind.
- **Real bug-like quirk 1:** the scaled and rotated routines crash on a sprite element with no commands (they have no "nothing to draw" check). The game must never do that.
- **Real bug-like quirk 2:** mirroring a bitmap sideways rewrites it in place through a work area of only about 400 bytes inside the program's own code. A bigger bitmap overruns it and tramples other code. A working game never mirrors those; a port should refuse or handle them.
- **Test mistakes, again our own.** The first big run showed about 2,000 "differences" that disappeared when each case was run alone. The cause was exactly quirk 2: my random flipping asked the original to mirror a huge bitmap, it wrecked its own memory, and every later draw was garbage. Fix: do not ask the original to mirror bitmaps of 300 bytes or more (counted as skipped, about 17,000 draws), and keep a guard that restores memory if damage still shows up. A second slip: the test harness packs numbers as signed, so a frame value with the top bit set had to be converted first. A third: the scaled run "crashed" until I understood it was quirk 1, not a harness bug.

**Not certain.** The fourth drawing routine (blending between two key frames) has no flip code and its data layout is not modelled. Element flag bits other than the three used (never in the data) are untested. The skipped cases (polygons where the original reads left-over data, bitmaps drawn off-screen) are counted but not proven.

**What is next.** The palette handling and the first full-screen background picture; then the interpolated routine if the game turns out to use it.

---

## Step 20: Colours, and the first full background (24 Nov)

**Question.** Our pictures were drawn with a palette (the table that says which number is which colour) that we only guessed was right. How does the real game turn the palette files into screen colours, which palette goes with which picture, and does a full background plus a sprite look right when we use it?

**What we did.**
- Followed the palette from the files to the screen. Palettes are loaded at start-up; one tiny routine writes them to the video card's colour registers, and every other palette routine (fades, tints) prepares a copy and then calls it. We read all of them, plus a handful that nobody calls.
- Ran the original routines in the emulator with a **hook on the port instructions** (the CPU commands that talk to the video card), wrote down every value they sent, and compared with small Python models of what we thought the routines do. Thousands of random palettes and levels, all identical. As a sanity check we broke a model on purpose and the test failed loudly, so the test really looks.
- Rendered the first picture of every chapter under all four palettes in one contact sheet, then put a real background and the walking sprite together.

**What we learned.**
- The palette files hold 8-bit values but the video card only keeps 6 bits, and the game simply **drops the lowest two bits** (shifts right by two). Our earlier guess (use the file values as they are) was off by a few steps at most, so the earlier pictures were fine.
- Fades are done by multiplying the palette by a level and rewriting it, step by step. They never wait for the screen refresh, so on a fast machine they would be quicker; a port must time them itself. The red tint (purpose not yet known) and the white flash are similar tricks. The white flash has a small quirk: at full strength some colours wrap round to black.
- Four palettes exist: the normal one, a sepia one for flashbacks, and two for the CD intro. The main loop swaps them at fixed chapter and scene numbers. The contact sheet confirms it: ordinary scenes look right in the normal palette, the flashback palette gives sepia, and the lighthouse picture only looks like a photograph in the intro palettes.
- **Sprites carry no palette.** They are just numbers, coloured by whichever palette is active. The "four palette files in the other archives" noted earlier were a miscount: they all live in the one resource archive.
- The beach background with the walking sprite looks right, and so does the sky, the grass and the character's jacket.
- Five palette routines are never called (one even writes to the wrong port): leftovers from an earlier version.

**Dead ends and slips.** The first section check of the sprite files read the wrong header slot and said "no data"; I fixed the indexing before trusting it. The renderer script imports the emulator package, so it needs the project's own Python, not the plain one.

**Not certain.** Which of the two intro palettes belongs to which picture inside chapter 9. Who asks for the fades and sets the fade speed (other than the puzzle). The brightness level used per scene. Nothing here was watched in the running original, only in the emulator. The old engine's screen code was not available to compare the maths.

**What is next.** Find the code that loads each background and decides when to fade (the scene loader), then the animation tables inside the sprite files.

---

## Step 21: How the game picks a background and starts a scene (24 Nov)

**Question.** We can draw a background and a sprite, but who tells the game *which* background, and when do the fades start? We want the chain from "the player walks off the screen" to "new picture appears".

**What we did.**
- Worked backwards from the palette code: who calls the fades, and who loads the 64,000-byte pictures. Followed the calls up to a routine that runs every frame.
- Found the **script interpreter**: a loop that reads one byte, uses it as a number into a table of 0x68 routines, and calls that routine. Most of those routines are not known to Ghidra (it only finds code that something calls directly, and here the calls go through a table), so I read the table straight out of the program file and looked at the handlers one by one.
- Searched the whole program for every place that writes into the two variables that should start a fade.

**What we learned.**
- Each frame the game compares "the chapter and scene we are in" with "the chapter and scene we want to go to". If they differ it changes the digits in three file names (sprites, backgrounds, scene scripts), loads the scene's script, starts every character's script, places the player and draws.
- A background in the picture archive is a **pair**: the full-screen picture and the sprite that is drawn over it. A script command picks the pair by number.
- The commands that change scene and chapter are tiny: they just store a number; the per-frame code does the real work.
- Surprise: **nothing in the program ever sets the variables that start a scripted fade**, except the sliding puzzle's own fade. So in this build the fade-in and fade-out requests look unreachable, even though the code and the old engine's command list suggest they once existed.

**Dead ends and slips.** My first attempt at the command table failed because I ran it from the wrong folder. The tool that tells which function a code address belongs to is wrong for code Ghidra has no function for (it blamed the neighbouring function), so I did not trust it and checked the code by hand.

**Not certain.** The "fades never start" result is from reading, not running: a command could write through a computed address I cannot see. Most script commands are still unread, as is the routine that places the player. Nothing was observed in the running original.

**What is next.** Run a scene change in the emulator, or read the remaining script commands, to see whether any fade ever happens; then the animation tables in the sprite files.

---

## Step 22: The black patches, and how a whole scene is stacked (24 Nov)

**Question.** The beach picture we drew had black patches (left edge, bottom corners). Is that a decoding mistake, a hidden second picture, or something the game paints on top? And how does the game stack background, foreground objects and the walking character so he can pass behind a crate?

**What we did.**
- Listed what is inside every picture archive. A suspicious file type (`.ADD`) turned out to be music, not graphics, so that lead was dead.
- Read the routine that loads a background: it loads the big picture *and* the small vector file stored right after it. Then read the routines that run every frame and found the list the game draws from.
- Drew the first vector element of that second file on top of the picture: the patches filled in with crates, nets and furniture.
- Ran the game's own routines in the emulator on all 155 backgrounds (copy, "paint the pieces onto the background", the sorted draw list, and a whole frame with random characters placed in it) and compared every pixel with a small Python model of what we think they do. Then broke the model on purpose twice to see the test complain (it did).
- Rendered a full scene with five characters standing at different heights and looked at it.

**What we learned.**
- The big picture is **not finished**: it has holes (colour 0) where foreground objects stand. The vector file next to it has, as its first element, a list of **pieces** that fill those holes. At scene load the game paints the pieces over the picture and stores the result as the real background.
- Every frame the game copies that background to the work screen, then draws a **depth list**: pieces and characters sorted by how low they stand on the screen (their y). Lower things are drawn later, so they cover higher things. A character whose feet are above a crate's base is hidden by it; below it, he is in front. This is the classic "painter's order".
- All 155 backgrounds, with random characters, match the model pixel for pixel; in 81 of 930 test frames a piece really hides part of a character. The beach, the interiors and the lighthouse look right; the patches are filled.
- Most of the remaining black in some scenes (lighthouse railing, dark rooms) is real black in the artwork.

**Dead ends and slips.** The first test run showed mismatches. Two were mistakes in *my test*, not in the game: the emulator kept an old copy of code that the game rewrites about itself, and a leftover shortcut from the puzzle tests silently ignored one of the clip edges. I only trusted the result after finding both. A third slip: my file-name reader cut names at ten characters, so the first run quietly covered only 101 of the 155 backgrounds; I noticed because the count did not match an earlier one.

**Not certain.** How a character's animation steps and where its position comes from (scripts). The other elements of the scene's vector file (the beach file has four; only the first is the foreground) are drawn by something else we have not found. How the old engine does it (not compared yet). Nothing was watched in the running original.

**What is next.** Compare with the old engine's scene drawing, then read the animation stepping and the actor records (walking, scripts).

---

## Step 23: The "morph" draw routine, and what the animation sections really are (24 Nov)

**Question.** One drawing routine was left that we had never run: the one that seems to blend between two shapes. Which part of the sprite file does it read, who calls it, and what is the number it blends with? The file header also has two sections we could not explain.

**What we did.**
- Read the routine and its only caller. A guess from the last step turned out wrong: the routine does **not** read the file at all. It reads a small temporary "blended shape" that another routine (1,612 bytes, never read before) builds from two normal shapes.
- Read that builder and wrote down its rules: it pairs up the drawing commands of shape A and shape B, point by point; if one has more points it repeats the last one; if the two commands are different kinds (say pixels versus polygon) it draws both, each collapsing to or growing from a single point.
- Found the "who": the actor drawing code looks up **section 2** of the file, which is an **animation table** (a list of steps, each saying which shape to show, how to draw it, and how far to move). A step marked "morph" blends towards the next step's shape; the blend number is the step counter divided by the step length.
- Wrote a parser for the animation table and checked it on all 615 CD files (and the 589 floppy files): every animation ends exactly where the next begins. Section 3 turned out to be empty everywhere.
- Wrote models of the builder and the draw routine and ran the game's own code in the emulator on the real data, then on thousands of random pairs of shapes. Drew a sequence of one real seagull shape at five blend values and looked at it.

**What we learned.**
- Only 23 steps in the whole game use morphing (seagulls, a few characters and objects); the rest are plain draws (22,940) or scaled draws (145). Nobody uses the rotated draw.
- The real morph pairs, the builder bytes, the drawn pictures and the whole actor routine match the models exactly on all 23 real morph steps (322 builder/draw cases, 224 whole-routine cases). Random pairs from all files were mostly unusable (bitmaps, empty shapes), so only 58 of 2,500 were compared, all identical. The seagull sequence shows a wing smoothly drooping: it does look like a morph.
- The blended-shape routine hands the **blended buffer** to the drawing handlers as if it were a sprite file. That is harmless for polygons and pixels (all real pairs) but would read garbage for bitmaps, so the game never morphs those.

**Dead ends and slips.** I first assumed the routine read the two unexplained sections and spent time on that. My first test run showed hundreds of "differences": they came from shapes containing bitmaps (the game never does that), from empty shapes (the routine loops forever on them), and from one over-long shape that overflowed the builder's small scratch space and then **poisoned the memory used by later test cases**; I only believed the results after restoring memory before every run. The first parser of the animation table also miscounted its entries by one (the table has two padding bytes).

**Not certain.** Who advances the step number and when (only the draw reads the counter). Shapes with more than 49 points in a command, bitmap shapes and unequal command counts are not game-relevant and were only tested where safe. Nothing was watched in the running original; the old engine has not been compared yet.

**What is next.** Compare with the old engine's animation code, then read who advances actor steps (the scripts).

---

## Step 24: Check the old engine against what we proved (24 Nov)

**Question.** The plan is to build the new engine on top of the old `comet` engine. Which parts of it already behave like the original, and which exactly do not? We need a list of what to change, not a feeling.

**What we did.**
- Downloaded the rest of comet's source (drawing, resources, screen, actors, scenes, the puzzle, the main loop) and read it only now, after our own results existed.
- For every topic (loading, sprite format, each drawing routine, palettes, the puzzle, timing) wrote a small Python copy of what comet does, then ran that copy and the **game's own routine in the emulator** on the same input and counted the pixels that differ. The original is the judge; comet is the one being tested.
- Where comet leans on a ScummVM library routine (lines, rectangles) we copied the current library version, because that is what a port will really use.
- Followed one odd lead: comet's script opcodes for fades are at the same numbers as ours, so we looked at what the original does at those numbers.

**What we learned.**
- Several parts are already right: the unpacker (all 1,455 packed files), the sprite file loader (all 1,204 sprite files), polygon filling, rectangle outlines, both bitmap kinds, and the palette swaps by scene (this also settled which of two intro palettes goes with which intro scene).
- Real differences: lines are drawn with a different rounding rule and are not cut to the actor's window (about one in six ordinary lines differs by a few pixels); one-pixel-wide rectangles draw in comet but not in the original; the "blend two shapes" animation never blends because comet passes the wrong number; scaled animation steps (145 of them) are not drawn at all; the puzzle's slide clipping is off by one pixel column for rows and missing for columns; and the whole game ticks at 10 times a second where the original (by the timer wait we found) ticks about 30 times a second by default.
- **A correction to Step 21:** the scripted fades *are* reachable. Their handlers are not known to Ghidra (they are only called through the opcode table), so the earlier search for stores into the fade variables missed them. The contracts carry dated corrections.
- The mysterious 2-byte "tail" after each sprite element is probably the width and height of the next element (that is how comet uses it); the data only half supports a simple rule.

**Dead ends and slips.** My first copy of comet's bitmap code read the run positions as gaps instead of absolute columns, which produced 753 "differences" that did not exist; a draw of the same sprite by hand showed missing pieces and exposed it. A first pacing test printed zeros because the routine resets the counter on exit; I counted the increments instead. A guess that zero-valued bytes inside bitmap runs would make comet differ turned out to be moot: no record in the game contains one.

**Not certain.** The 30 ticks per second assumes the timer chip runs at the rate stored in the data; no code writes that value, so it needs a look at the running original. The line result depends on the current ScummVM line routine. The software mouse cursor, the `.NAR` files and the original's text-file loading were not compared. Nothing was observed in DOSBox-X.

**What is next.** Start the engine from the priority list in `re/COMET_COMPARISON.md`: game speed, morph, scaled draw, lines, puzzle clips. In parallel, measure the real tick rate in DOSBox-X and read the cursor drawing hooks.

---

## Step 25: Sound and music: the game has no sound code (24 Nov)

**Question.** How does the game make sound and music, in which file formats is the data, and can we prove our reading against the original code instead of trusting it?

**What we did.**
- Followed the odd "software interrupts" the earlier steps had noted. A software interrupt is a numbered doorway: the program says "interrupt number F0" and whatever little resident program has claimed that number answers. The game uses two numbers that DOS itself does not use, so they had to be doors to something else.
- Read the game's seven tiny wrapper routines around those doors, then read the **driver programs themselves** (they sit as separate small files next to the game: one AdLib music program and a family of sample players for different sound cards). The wrappers tell what the game asks; the driver tells what the question means.
- Wrote our own reader for the sample files and for the music files, and ran **the real driver code in the emulator** on every song and every sample, comparing everything it did with a small Python copy of our understanding. For the digital side we ran the real sample driver's "play" routine over all samples. For the game's own wrappers we ran them in the emulator with a trap on the interrupt, to see the exact request they send.
- Only at the end read the old engine's music code, to compare.

**What we learned.**
- The game contains **no sound code at all**. Music is a resident AdLib program that plays the song file by itself; samples go to a second resident program. The game finds each by a four-letter signature and, if it is missing, every sound call quietly does nothing. The game never starts these programs, so the choice of sound card happens before the game even runs; the configuration file is only checked for existence.
- Who keeps time? **The game's own timer interrupt calls the music program 60 times a second** (the timer chip's divisor is a fixed number in the game's data). Every delay in a song is counted in those ticks.
- Music files: a header, eleven tracks (one per OPL voice slot), a short bank of 13-byte instruments, and tracks made of two-byte events (note, delay, change instrument, volume, detune, end). All 195 tracks fit the file exactly, all tracks of a song are the same length, songs last from 26 seconds to over four minutes. Samples: all 125 are ordinary Creative Voice files, one block of 8-bit sound, mostly at 8,000 samples per second, none longer than a 64 KB buffer.
- Checked against the real driver: all events of all songs, the frequency and instrument settings sent to the chip for the six main voices, the "is music still playing?" question the game asks before starting a song, the commands every wrapper sends, and what the real sample driver reads out of a voice file.
- **A surprise worth a listen:** the game always sends "reset the chip" right after "load song", and that reset erases the driver's note that the song is a normal (non-drum) one. As a result, in the real driver three of the nine tracks of most songs (the ones for chip voices 6 to 8) never produce a sound. This comes from reading the code and from running the real driver exactly as the game does, but nobody has heard the original yet, so it is a finding to confirm, not a fact.
- The old engine copied the same driver almost line by line, so most of it agrees. It differs in tempo (it counts audio samples, not 60 ticks a second), plays all nine tracks, and leaves the volume fade unfinished.

**Dead ends and slips.** I first assumed the music program ticks itself; it has no timer code, and the tick comes from the game, which I found by reading what the music start-up registers. My first comparison failed on note frequencies because I read a table of pointers as a table of numbers; the real driver's output made the shape obvious. The first run also disagreed on every delay: my trap only caught the first byte of a three-byte event. A longer test then crashed my model: the end-of-track event is only one byte and the driver reads a second byte that belongs to the next track. I also expected the sound-card names and driver file names inside the game to be used by some code, and the configuration file to hold the choice; neither is true in this program (no code uses them). A first look at the timer routine started at the wrong address and showed nonsense. Deliberately breaking the model (a wrong frequency, a wrong tempo) made the checks fail, so they do notice.

**Not certain.** Nothing was heard or recorded from the running original: the 60 ticks per second, the silent tracks and the sound-card handling need a run in DOSBox-X. Only one of the nine sample drivers was run; the Sound Blaster one was read. The drum voices (6 to 10) and the volume fade were not modelled. Sound-effect banks for the music chip exist in the driver but no data file uses them. Who starts the driver programs, and what reads the card name tables inside the game, is open.

**What is next.** Record the AdLib writes of the real game in DOSBox-X to settle the three silent tracks and the tempo; then decide with the user whether the engine should be faithful (silent) or complete. After that, build the music player on a 60 Hz tick and an exact copy of the driver's event handling (the Python model is the test).

**Update (24 Nov, later): the first recording from the running game.** The user recorded 13 seconds of the intro's music chip traffic in DOSBox-X. We found which song it was by comparing with our emulated driver, and **all 20 note starts agreed to within one thousandth of a second**: that settles the 60-ticks-per-second tempo and shows the song reading is right in the real game. It did not answer the silent-tracks question, because in that song the three tracks only start after a minute; a longer recording of the same intro is needed. A slip on the way: the recording starts with a dump of the chip's current state, so it began in the middle of the song, and my first guess at the song position (2.3 s in) matched only part of it until I let the computer search all positions.

**Update (24 Nov, evening): the silent tracks are confirmed in the real game.** A longer recording (87 seconds of the first interactive scene) was cut into five-second pieces and each piece was matched against every song run through our emulated driver. It turned out to contain the end of one song and the start of the next. In that time the song data asks for notes on the three tracks in question about six hundred times, and the recording shows the chip never plays a single one of them: only the six main voices ever sound, and the drum control register is written without the one bit that would switch drums on. So the original game really plays most songs with three of nine tracks missing. The user also found DOSBox-X sounds a bit distorted; the saved sound files show no clipping, so the cause is not overload and stays unexplained. Next decision for the user: should our engine be faithful (silent) or play them?

## Step 26: The script interpreter: the game's little programming language (25 Nov)

**Question.** Every scene of the game is driven by *scripts*: small programs that say "walk here, say this, wait, if the player has the key then...". Where is the program that runs them, how are the scripts stored, and can we read all of them? This is the heart of the game logic, so everything else (puzzles, dialogue, chapters) hangs on it.

**What we did.** Earlier steps had noticed that the game picks a one-byte command and jumps through a table of 104 small routines (a *jump table*). That table is the interpreter's dispatcher. Ghidra, our disassembler, does not follow jump tables, so almost none of those routines were known functions; I read them straight from the file with our own disassembler, one by one, writing down for each what bytes it reads after the command byte and what it changes. The small helper routines (read a byte, read a number, jump) come first, because every command is built from them. Then I wrote a program that takes the scene files (`R00` to `R09`) and splits each scene's script into commands using only those rules. The test was strict: every script must end exactly where the file says it ends, must finish with the "end" command, and every jump must land on the start of a command, never in the middle of one. Finally, the *real* interpreter was run inside our emulator on thousands of random little programs, and the whole data area it works on was compared with a small Python version I wrote from the assembly.

**What we learned.** Scene files hold, per scene, a list of scripts. Script 0 runs once when the scene loads and starts the others; the others each run a little every frame until they "yield" (wait, sleep, walk, talk, menu). Each script has a small record: where it is, which character it controls, and a set of waiting flags (sleeping, walking, rendezvous with another script, waiting for a menu choice...). There are 104 command slots; 80 are used by the real game data. Numbers ("variables") are 16 bit and come in three groups: the first few are windows onto the engine itself (the position of each character, the previous scene, the result of a random roll), the others are the story's yes/no and counter values. Result of the strict test: **all 1,835 scripts of the CD (and the 94 of the Museum game) split exactly, with all 6,895 jumps landing on command starts**. The emulator comparison matched **2,653 random programs out of 2,653** for 43 of the commands, the three variable groups and all eight comparisons. Then, only afterwards, I compared with the old engine's list: **it uses the same command numbers at every position**, which is a strong sign that engine was built from the same data. Its handful of unused commands are indeed never used by the game files.

**Dead ends and slips.** My first splitter failed on 50 scripts out of 1,835. Looking at the first failing script showed a "walk" command followed by nonsense; I had read one of its two coordinates as a 16-bit number when the code reads two single bytes (one of them stored halved). One more command had the same mistake. Both were found by the strict test, not by luck: a wrong length shifts everything after it, so a single error spoils the end of the script. The emulator test also first failed on every run for boring reasons: the real code keeps its working stack inside the data area I was comparing, and the "end" command deliberately does not move forward. Random programs sometimes looped forever or started themselves; those cases are skipped and counted in the result file, never hidden.

**Not certain.** 16 commands have a real routine but never appear in the game files, so their layout is only read, not confirmed by data. About half of the commands were read but not run (the ones that call walking, animation, speech, sound, palette or zoom code). The meaning of two "something was clicked" flags is not traced. The texts themselves (the speech and menu lines the scripts point to) are in the language files and were not decoded yet. Nothing was seen in the running game. Details: `re/contracts/scripts.md`, results `re/script_check_result.txt`, `re/emu_script_result.txt`, `re/comet_script_compare_result.txt`.

**What is next.** Decode the language files (the text each speech and menu command points at); read the commands that call other modules (walking and path-finding, the "player is in this box" tests, the zoom effect); find where the two click flags are set.

---

## Step 27: Words on the screen: the language files, the font and the speech bubble (25 Nov)

**Question.** When a character speaks, where does the sentence come from, how is it stored, and how does it end up as pixels? The script commands only carry a small number ("say string 17"); the words themselves had to be somewhere, and we had not looked yet.

**What we did.**
- Followed the speech command into the game and found the routine that fetches a string by two numbers (a *table* and an *id*). It opens a language file, jumps through two layers of small address lists (an *offset table*: a list of "this item starts at byte N"), reads the bytes and then runs them through a tiny decoder. The old engine's notes had mentioned a scrambling of the text ("subtract a number that grows with each position"); I treated that as a hint, read the decoder in the game, and found the same rule is really there.
- Wrote our own reader for the language files from that routine and checked it on every string of every language of both installs: every string must come out as clean text with the same start and end marks. Then went one step further and **ran the game's own loader inside the emulator on every string** and compared the bytes it produced with our reader.
- Found the font (a 1,120-byte file) and read the routine that sets it up and the one that draws a line of text. Our own copy of both was written from the code, then both were compared with the real routines **on the whole 64 KB screen memory** over thousands of random strings, positions and colours, also with two deliberately altered fonts to exercise the paths the real font never uses (blank glyphs, other storage of the row size). To be sure the test can fail, I broke our copy on purpose and watched it fail.
- Did the same for the routine that lays out up to three lines centred on a point, the one that measures a block of text (how wide, how tall, how long to keep it on screen) and the one that draws the speech-bubble frame out of eight small tiles.
- Rendered real lines on a real background (the beach, the forest) in four languages with the game's palette, and looked at them. The pictures are not committed (game art).
- Only then read the old engine's text code and compared it, again by running its rules (written out in Python) against the same real strings.

**What we learned.**
- The language files: one file per language (a letter in the file name: English, Spanish, German, Italian and, a small surprise, **French is the letter T**). Inside: a list of tables, each table a list of strings. Text is stored scrambled with the "position times a fixed number" rule, and every string is a star, then lines each ended with a zero byte, then the next string's star. Nothing else: **no colour codes, no style codes, no word wrapping**. The line breaks you see in the game are simply in the data, at most three lines per bubble; a longer text is shown in pages of three. The real loader and our reader agree on all 15,181 strings.
- Which table is used: the script command that selects "text table b" really chooses table b+3; the first three tables are menu messages, object names and interface text. All 2,625 references to text in all the CD scripts point to existing strings.
- The old floppy language file is an older layout (8 tables instead of 11) but the same scrambling and string format.
- The font is one long one-bit picture (592 by 9 pixels) of all letters side by side plus a small table of each letter's width and where it starts. Accented letters use the old PC character set (so Spanish, German, French and Italian letters sit where a DOS programmer would expect).
- **The game never clips text.** The drawing routine just writes pixels where it is told; the game simply never asks to draw outside the screen. (Our engine will have to be careful where the original did not need to be.)
- Speech: a frame of eight-pixel tiles around the text, centred above the speaker (fifty pixels above their feet), in the speaker's own colour; how long it stays is about a quarter tick per pixel of the widest line, at least 100 ticks, changed by the text-speed setting.
- The old engine agrees with all of this: same unscrambling, same widths, same centring, same timing, on thousands of real lines.

**Dead ends and slips.** My first reader flagged hundreds of "broken" strings: I had assumed every table is exactly as long as the next table starts and that a string never has zero length. The German file showed the error: a table's header can be longer than the list it really holds (stale bytes from an earlier build), and an empty string is just a lone star. Some Italian and Spanish tables have a made-up extra last string full of machine-code-looking bytes, leftovers from the tool that built the files; no script ever points to them. My first drawing test passed immediately, which made me suspicious: the real font has no blank-width letter, so one whole path of the real code was never exercised; the altered fonts fixed that (and the deliberately broken copy now fails). A quick first guess that the font file "PRO.TEK" in a chapter archive was a second font was wrong (it is something else). The first picture of the font sheet was drawn too low and crashed on screen rows that do not exist: a nice demonstration that the game really does no checking.

**Not certain.** Menus and the speech timer were read but not run; the voice-over files (.NAR) path is not read; the floppy game's own program was not run (only the CD loader on the floppy data); the table a script uses at each moment was not tracked per script; nothing was seen in the running original. The stale "garbage" word that decides whether left-aligned menu text is drawn was worked out from stack layout, not run. Details: `re/contracts/text.md`, results `re/emu_textload_result.txt`, `re/emu_text_result.txt`, `re/comet_text_compare_result.txt`.

**What is next.** Read the menu and inventory drawing (and the cursor/verb bar) that use these routines; read the voice-over path; decide how the engine should treat text at the screen edge; then turn to the walking and animation commands of the script interpreter that are still unread.

---

## Step 28: Walking, bumping and clicking: the actor layer (25 Nov)

**Question.** The script language says "walk to here". What really happens afterwards: how does a character move, how does the game keep him on the floor and out of crates, how does it decide a character is "standing in this box", and what do the click flags the scripts test actually mean?

**What we did.**
- Read the walking code from the disassembly: the routine that starts a walk, the one that runs every tick, the collision routines and the small helpers they use. The characters are *records* (one block of 52 bytes per character); I wrote down each field only where code proves what it means.
- Wrote a Python copy of all of it from the assembly and ran the **real** routines in the emulator against the copy. The first test was small pieces (is this rectangle inside that one, which way to face). The big test gave 11 random characters random positions inside the **real** floors, exits and crates of random scenes from the game files, ran a few ticks, and compared the *entire* working memory of the real code with the copy after every tick. I also made four deliberate mistakes in the copy to check that the test would notice (it did every time).
- Rendered a real walk: the hero on the first beach scene, following the real script (walk down, then left, then down), drawn with our own sprite drawing. The same ticks were also run on the real code and the character's record matched on every tick.
- Only then read the old engine's code and compared.

**What we learned.**
- A character never walks diagonally. A walk is an L: first along one direction (chosen at random if both are needed), and when that coordinate is reached it turns and walks the other. One step per tick is simply the "how far to move" numbers stored in the current picture of his walking animation, so speed comes from the animation, not from a speed setting.
- The floor of a scene is a polyline drawn from the left edge to the right edge; the game turns it into one number per column ("the ground starts here"). The target of a walk is pushed down to stay under it. Exits are zones along the edges; touching one ends the scene (the player keeps walking off the screen first).
- There is no real path-finding. If a character bumps into the edge of the floor or a crate, he picks a new target beside the obstacle (a random side for crates, below the next corner for the floor edge) and later goes back to the real target. That is all.
- "Is the player in this box" is a single small routine used everywhere: do two rectangles overlap, borders included.
- The "click flags" the scripts test are three keys (T, G, L) or the same three entries of a small verb menu opened with Tab or the right mouse button. They last exactly one tick. Roughly: one shows the name of the object in front of the player, one picks it up, one is for scripts only. The names are my guesses.
- The old engine agrees with all of it, with one measured difference: when the floor polyline ends with a vertical line (11 of the 257 floors), the original writes a junk number (62) for the last column and the old engine writes the last real height. A tiny effect near the right edge, but a real difference.

**Dead ends and slips.** My first copy of the floor routine failed on 11 floors; the whole-memory comparison pointed at one byte, and the cause was a leftover register value in the original that I had not noticed. My first "mutation" check changed nothing (the two comparisons were equivalent), so it proved nothing; I replaced it. A mouse-direction test failed on a few cases with negative coordinates: the original subtracts as unsigned numbers, my copy as plain numbers; the mouse is never negative, so I restricted the test and said so. A shell command that waited for input hung one background run for a while.

**Not certain.** The player's own controller (keyboard and mouse), the placing of the player after a scene change, the hot-spot and verb-menu code and the script tests that call them were read but not run. The zoom effect was not read at all. The sound played when characters bump is stubbed in the test. One field (the counter that the actor-bump rule needs to be 6) is never seen set, as in the old engine. Nothing was seen in the running original. Details: `re/contracts/actors.md`.

**What is next.** Run the player controller and the hot-spot code the same way, read the zoom effect, then use the verified walking in the engine port.

---

## Step 29: Who moves the hero? The player controller (25 Nov)

**Question.** When you press an arrow key or hold the mouse button, what exactly happens to the hero? Does the game turn a click into "walk to that spot", or something simpler? And three nearby questions: how is the hero put on the screen when a new scene starts, how does the talking portrait pick its mouth movements, and how does the game decide which object is "in front of" the hero?

**What we did.**
- Read the routine that runs first in every game tick (it is the "player controller") and the small routines it calls, then looked for every other place in the program that touches the same variables, so each name in my notes is backed by code.
- Wrote a Python copy from the assembly, then ran the **real** routine in the emulator thousands of times on random inputs: random key combinations, mouse buttons, mouse positions (also absurd ones), locked or unlocked input, menus open or closed, and a random state of the hero. After each run the *whole* working memory of the real code was compared with the copy. The two outside calls that change the mouse cursor were intercepted and their arguments compared too. I did the same for the rest of the group: placing the hero when a scene starts, the portrait animation, setting up a character, the "box in front of the hero", and the code that finds, highlights and picks up objects.
- To check the test could fail, I broke the copy on purpose in five (and five more) ways, and each time the test noticed.
- Only afterwards read the old engine's code and compared it, again with numbers.

**What we learned.**
- **There is no "walk to where I clicked" in the player controller.** The mouse is treated like a set of arrow keys: while the left button is held, the game looks at where the mouse is relative to the hero and picks the dominant direction (up, down, left, right, with a small dead zone), and from then on that is exactly the same as holding that arrow key. Walking to a point only ever happens when a *script* orders it.
- A key or click first *turns* the hero towards the wanted direction (opposite directions go through a side, for example north to south passes east) and only when he already faces that way does he walk, one animation step per tick.
- The mouse cursor shows an arrow in the current walking direction while the button is held, and a different picture when text is on screen, a menu is open or the player is locked.
- When a new scene starts, the game looks for the exit door of the new scene that leads back to where you came from, and puts the hero in the middle of that door; if there is none he appears at a fixed default spot at the bottom centre. Scenes entered from the sides slide in; from top or bottom a flag for the fade is set.
- The "box in front of the hero" that finds objects depends on which way he faces; the object-name text, the highlight and the pick-up all use this one box. Picking up sets the same game variable that scripts later test.
- The talking portrait picks a random mouth animation each time the previous one ends, and the same routine contains the **wait that paces the whole game tick** (a surprise: the heartbeat of the game lives inside the portrait routine).
- The old engine agrees on almost all of it. Two measured differences: the original measures the mouse direction from a point 14 pixels above the hero's feet (about the middle of his body), the old engine from his feet, so about 7% of mouse positions give a different direction; and in the voice-over mode the portrait picks one of three animations numbered 1 to 3, the old engine 0 to 2.

**Dead ends and slips.** My first copy swapped east and south for the cursor pictures: the jump table in the code is not in the order the code appears, and only the whole-memory comparison showed it. The second copy failed for mouse positions beyond the screen where the original mixes signed and unsigned comparisons; I wrote the exact mixture. I also first looked for the verb menu inside this routine; it is not called from here (the key handler opens it), so it stays for later.

**Not certain.** The keyboard interrupt that fills the key variables and the mouse reader were read only partly and not run. The routines called from the scene start (the scrolling transition and the draw helpers) and the cursor drawing were intercepted, not run, so their effect on memory is not covered. Nothing was seen in the running original. Details: `re/contracts/168f_2100.md`, results `re/emu_player_result.txt`, `re/emu_player_more_result.txt`, `re/comet_player_compare_result.txt`.

**What is next.** Read the verb popup and key handler, the keyboard interrupt, and the scene-start helpers; read the zoom effect; then use the verified input and placement in the engine port.

*Correction 25 Nov 2026 (Step 30):* the space bar is not an action key in the CD game; the key table the program file holds is overwritten at start-up by one with only the four arrow keys. The controller model is still exact, only the meaning of that bit was wrong. See Step 30.

---

## Step 30: Keys, mouse and the verb menu: the input layer (25 Nov)

**Question.** Step 29 showed what the hero does with a key or a mouse press, but not how the press gets there. Who reads the keyboard and the mouse, what exactly arrives in the variables the player controller reads, and what is the small "verb popup" (talk, take, look...) that opens with Tab or the right mouse button? And what happens when a new scene starts: the screen slide, the dissolve, the zoom?

**What we did.**
- Read the keyboard interrupt (a tiny routine the PC calls by itself whenever a key goes down or up) and the table it uses to turn a key into an action. The first reading of that table was done from the bytes stored in the program file, so I wrote it down as "this is the table". Then I looked for who fills it while the game runs and found that the game first wipes the table and installs a very small one from its own data. That reading therefore had to be corrected (see below).
- Read the mouse routine (a timer routine that asks the mouse driver for buttons and for "how far did you move since last time") and the older "keys move the cursor" routine that sits next to it.
- Wrote a Python copy of each routine, and ran the **real** routines in the emulator with pretend interrupts, a pretend mouse driver and pretend keyboard hardware, thousands of times on random states, comparing the *whole* working memory plus every call to the outside. A routine that waits for keys to be released was run for real too, with a script that "releases the keys" after a random time, and the number of loop turns had to match as well.
- Did the same for the key dispatcher (the routine that turns the last key into a game action), the verb popup (the pop-up bar of seven commands), the routines it uses, the screen slide, the zoom, the dissolve and the software mouse cursor. For the popup the "frame show" call is where my test slips in mouse moves and key presses, the same ones for the real code and for my copy.
- Broke my copies on purpose in 21 different ways to be sure the tests can fail; each break was caught.
- Only afterwards read the old engine's code and compared it, with numbers, using the real data of the game (the scripts, the tables).

**What we learned.**
- The game does **not** use the space bar as an action key (my earlier note said it did). The game installs exactly four keys in the table: the four arrows. Everything else is just "the last key pressed", and releasing *any* key clears it. The letters the game reacts to are chosen by their place on a French keyboard; on other keyboards the game translates the three keys that differ (A/Q, W/Z, M/;).
- The key dispatcher works one key at a time: T and G and L set the three "click flags" the scripts test (talk, take, look); U uses the selected inventory item; O, I, D and M open other screens (inventory, journal, main menu, map); Tab or the right mouse button opens the verb popup; P and Enter do something with the text or the pause. The map only opens in some chapters and scenes.
- **A hidden code word**: typing C T H U L H U one after the other and then waiting one tick makes the game print the words "Test OK" at the top left. Nothing else visible happens in that routine. It looks like a leftover from development.
- The verb popup has seven commands (talk, take, use, look, inventory, map, menu). The mouse chooses by pointing, the left and right arrows move the choice and move the mouse pointer along, a click or the matching letter runs the command, the right button or Tab or Esc closes it. It closes by itself when a command like the inventory or the map returns.
- A tiny thing in the original that never matters: the routine that redraws the verb bar would loop forever if the very first inventory slot were not "present". It never is, so the game never hangs.
- A new scene coming in from the left or right slides in in eight strips of 40 pixels; from above or below it dissolves in seven steps (every seventh pixel at a time). That settled the question from Step 29 about the "fade flag": the routine that ends every game tick looks at it and runs the dissolve. The zoom effect (used 30 times in the game's scripts) cuts a window out of the picture around a point and magnifies it two, three or four times.
- The mouse pointer on screen is drawn by the game itself (not by DOS): it saves the pixels under it, draws a small shape and puts the pixels back later. The routines that hide and show it are called around every direct drawing.
- The old engine agrees on the table that turns arrow keys into a walking direction (all 16 combinations), on the strip width of the slide and on which letters do what. It differs in measured ways: it remembers only one arrow key at a time, its hit test for the verb bar is one pixel stricter on every border, the popup moves the mouse to the middle of the chosen command instead of keeping its place, its zoom picks the wrong window (it forgets to subtract half the window) and writes the result in the wrong rows, and its dissolve steps by six instead of seven. It has no code word, and the command bar itself is not in the reference code at all.

**Dead ends and slips.**
- The first test of the keyboard routine "failed" on everything: not because of the routine, but because my test put the harness's own stack inside the memory area being compared. After that I only compared the area the game really owns. The same problem showed up once more later (one popup test wandered into the stack area through a random index) and I fixed the test, not the model.
- A test of the reset key combination crashed the emulator: jumping to the PC's restart address ran off into nothing. I put a stop instruction there.
- My first copy of the cursor routine forgot that one of its paths overwrites the returned value with the code segment; the comparison of returned values found it.
- The first version of the verb-bar test hit the endless loop above in a third of the runs; I counted those as "both hang" (the real code really hung each time) instead of leaving them out silently, and made the fuzzing produce fewer of them.
- A test of the slide primitives failed for positions where the source runs past the end of a 64 KB block; that never happens in the game (the largest use ends exactly at the edge), so the test only uses real ranges and says so.

**Not certain.** Which label is printed on the key for the map: I assume M, because all other action keys are letters and the old engine uses M. The screens behind inventory, journal, main menu, map and pause were not read; the popup test replaces them with pretend routines, so only the moment and the arguments of the calls are verified. The drawing of the mouse pointer (how its shape is stored and painted) was read but not run, and the tick-ending routine was read, not run, in its palette and fade branches. Nothing was seen in the running original. Details: `re/contracts/input_layer.md`, results `re/emu_input_result.txt`, `re/emu_verbs_result.txt`, `re/emu_scenestart_result.txt`, `re/emu_input_mutation_result.txt`, comparison `re/comet_input_compare_result.txt`.

**What is next.** Read the screens the dispatcher opens (inventory, journal, main menu, map, pause) and the pointer drawing, then run the end-of-tick routine with its palette branches; after that the engine port can take the input layer, the popup and the transitions as verified.

---

## Step 31: The screens behind the keys, the mouse pointer, and the end of every tick (26 Nov)

**Question.** Step 30 found the key that opens each screen (inventory, journal, main menu, map, pause) but replaced the screens themselves with pretend routines, left the drawing of the mouse pointer unrun, and left the routine that ends every game tick unrun in its palette and fade branches. Do those parts really do what we read, and what exactly do they do?

**What we did.**
- Started from the key handler and the verb popup of Step 30 to find where each screen begins, then read every screen and the little routines they share (the highlight on the main menu, a text routine that draws a dark outline around letters, the inventory list, the journal page, the page-turn animation).
- For each one wrote a Python copy from the assembly and ran the **real** routine in the emulator with scripted mouse moves, clicks and key presses (the same script for the real routine and for the copy). Everything outside the routine (drawing, the sound card, loading text) was replaced by recorders that note what was asked, and the lists of asked-for calls had to be identical, as did the whole working memory.
- Did the same for the pointer drawing: the routine that saves the pixels under the pointer, paints the shape, and puts the pixels back, plus the two hooks around the screen copy, comparing three whole screens pixel by pixel.
- Did the same for the end-of-tick routine, forcing every chapter and scene that has its own palette trick.
- Broke the copies on purpose (about twenty ways) to make sure the tests notice, then read the old engine afterwards.

**What we learned.**
- **The pause screen** just writes "Game Paused" in the middle near the bottom, with a dark outline made by drawing the text eight times around it, and waits for any key. Nothing restores the picture; the next frame does.
- **The inventory** lists the items you hold (the item flags), ten rows at a time with scroll arrows, a highlight frame that cycles colour, and the keys U or Enter or a click choose an item, Esc or the right button cancel. The arrow keys also move the mouse pointer along with the selection. A surprise: holding an arrow key makes the game count up to 400,000 in a loop as the repeat delay, so the speed depends on the computer; an engine should use a fixed time.
- **The journal** shows two pages at once; the text of both pages comes as one entry from the language file, thirteen lines per page, each line centred in its column. Clicking the left or right page, or using the arrow keys, turns the page: the text fades out, a page-turn picture sequence plays, the text fades in. In some voice modes the game plays a recording for the page.
- **The main menu** has four entries chosen by the letters S, L, T and X (or by clicking): from their data use they look like save game, load game, options and a confirmation (probably quit). Those four screens were only read, not run.
- **The map** moves the pointer to the place where the hero is, lets the player move it with the mouse or the arrow keys (eight pixels per step), shows a name for every unlocked place under the pointer, and a click writes the chosen place into the **"next chapter / next scene" variables** that the game tick compares with the current ones (Step 21): that is how the map teleports you. There is one hard-coded exception that sends you to scene 36 in a special story state.
- **The mouse pointer** is painted twice per frame: into the working screen before the screen is copied to the display, and, right after the copy, moved on the display itself if the mouse has moved since, so it never lags a frame. It is cut off at the right and bottom edge and never at the left or top. Its shape is stored as rows of "skip so many pixels, then copy so many".
- **The end-of-tick routine**: a few fade counters, then colour tricks at chapters 9, 5 and 0 (copies of palette buffers), then the dissolve, the frame pacing, and one of fade-in, fade-out, zoom or a plain screen copy. The tests walked through every branch and found no surprise.
- The old engine's tree has no code for these screens (only a header listing the same seven screens), so only the item list could be compared, and it agrees.

**Dead ends and slips.**
- My first model of the pointer shape copied four bytes where I had assumed two per "word" unit; the real routine ran off into the weeds and the emulator stopped on an impossible instruction, which is how I noticed.
- The first test of the journal never finished: a sound-stop helper waits while a sample is playing and my recorder happened to answer "yes" forever. I made the recorder answer "no".
- A map test overflowed a local buffer because my stand-in text was longer than the original's names; I made the map stand-in text short.
- One wrong-model test (a deliberately wrong pointer address) did not finish within two minutes and was stopped, so it does not count as caught; another wrong model of the map (the special scene) was at first not noticed because the test never reached that branch, so I forced it in half of the runs and then it was caught.
- Ghidra's connection was not running at first, so the names went into the checklist first and into Ghidra later the same day (17 functions).

**Not certain.** The four sub-screens of the main menu and their roles are guesses from the data they touch, and are not run. The text loader, string width, sound and voice routines were stand-ins (the real ones were checked in earlier steps). Input was scripted, not read from the keyboard interrupt (checked in Step 30). A pointer shape that is malformed was not tried. Nothing was seen in the running original. Details: `re/contracts/screens.md`, `re/contracts/pointer_draw.md`, `re/contracts/end_of_tick.md`; results `re/emu_screens_result.txt`, `re/emu_cursor_draw_result.txt`, `re/emu_tick_result.txt`.

**Note (26 Nov, Step 32):** the four sub-screens were read and run in Step 32; the save screen is not read-only, it writes a file. **What is next.** Read and run the four menu sub-screens (save, load, options, quit), the sound-stop and voice leaves, and `168f:0000` pacing; then start the engine port with the input layer, the screens and the pointer as verified, and use a fixed time for key repeat.

---

## Step 32: Save, load, options, quit, spoken text and the game clock (26 Nov)

**Question.** Step 31 left four menu screens (we had guessed "save, load, options, quit"), the code that stops sound and voice, and the routine that paces every frame as stand-ins or unread. What do they really do, what is inside a save file, and how fast does the game actually tick?

**What we did.**
- Read the four screens from the machine code and the little helpers they use: the list of ten save slots, the small text editor for the slot name, the message boxes, the code that reads and writes files, and the code that rebuilds the game after a load.
- Wrote a Python copy of each, and ran the **real** routines in the emulator with a tiny pretend DOS behind them (files, handles, disk drives, even "this file only appears after the third try"). Scripted mouse and keys were identical for the real code and the copy. We compared the whole working memory, every call to the outside, every DOS call, and the final state of the pretend disk, over three random seeds and hundreds of runs per routine.
- Did the same for the spoken-text code (the part that streams a recorded voice into expanded memory and starts it), for the timer interrupt that counts game time, and for the pacing routine.
- Checked the save format against the real starting-state file that ships on the CD: it has exactly the layout we found. Then saved with the real save screen and loaded with the real load screen in a different state: the saved game came back identical.
- Read the language files afterwards. The message texts ("RETURN TO DOS ?", "No files available!", "Game saved", "FILE ERROR") confirmed each role independently.
- Broke the copies on purpose in 26 ways; every one was caught (one of my first wrong versions did not differ on the path it was tested on, so I changed it to a form that does, and it was then caught).

**What we learned.**
- **Step 31 was wrong about "read only": the save screen writes a file.** Ten slots; you type a name (letters, digits, space, backspace; German swaps Y and Z), press Enter and the game creates the file, writes a 4-byte signature, the name, a 30-byte block of settings (language, voice mode, selected slot...) and then 3,902 bytes of the whole game state, lightly scrambled (each byte XOR-ed with 5, 10, 15... a trivial disguise). A full disk still shows "Game saved", because the result of the write is ignored.
- Load shows only slots that hold a valid file. At the title screen with no saves it loads the shipped starting-state file instead, and pressing Esc there opens the quit question instead of closing the screen. A bad signature shows "FILE ERROR" and never closes the file. After reading, the game rebuilds itself: file names for the chapter, scene script, background, palettes, music volume, and a reload of twenty resource records.
- **Options** are five rows: music volume, sample volume, game speed, voice mode and language, plus an OK button. The music volume is sent to the sound driver every frame, so cancelling does not undo the preview. The speed slider is the game clock setting (below). Two values are carried along but have no control (an unknown flag and the drive).
- The fourth screen is the **"Return to DOS ?"** question: yes keys differ per language (O, Y, S, J, S); yes ends the game with a thank-you text. The exit routine ignores whichever error code it is given: every fatal error ends with the same thank-you text.
- **The disc handler is the "file error" hook of the file-open code.** After a failed open the game tries drive A, then B, then calls the hook, which silently retries once, then shows "FILE ERROR" with the file name and waits for a key: you insert the disc and press a key, and the game retries for ever. Making a new file never calls the hook; the save screen switches it off while it probes the slots.
- **Spoken text:** voice files hold a table of offsets, then recorded sounds in the Creative Voice format whose first letter was replaced by a flag; big sounds are cut into up to four 64 KB pieces and mapped through expanded memory. The sound-stop leaves are small and exact.
- **Game clock:** the timer interrupt runs at 60.0011 times a second (the music tempo capture of Step 25 measured the same rate in the running game, so this is now more than an inference). The pacing routine waits for 35 / (speed + 8) of those ticks: speeds 0, 1 to 3, 4 to 9, 10 to 15 give 15, 20, 30 and 60 game ticks a second. The default speed is 30. Key repeat has no clock: it is empty counting loops whose speed depends on the computer.

**Dead ends and slips.**
- I first took the signature check for a full string compare; it only compares as many bytes as the text read has, which matters for short files.
- The first model of the name editor drew its background once; the real code redraws it every loop.
- My models disagreed with the real code on several drawing details (the order of the lines of a frame, which pair of pointers a picture call receives, a byte that is sign-extended before it is passed). Each time the test showed it and I fixed the model, never the test.
- Some random tests gave "wrong" results because they put impossible values into the language word; the real code then walked into the stack. I fixed the test data, not the models. Reading a voice header past the end of a file leaves an uninitialised local in the original, so I kept the tests inside the file.
- Some load-screen runs never end (28 of 200 in one seed): either Esc re-opens the quit question for ever at the title screen, or the file-error prompt waits for a key that the script never gives. Real code and model agree on those runs; I counted them as agreement.

**Not certain.** Nothing was seen in the running original; the texts only confirm the roles. The voice code ran with synthetic files of the documented shape, not with the huge real ones; what the first-byte values 1 to 3 mean and what the byte the voice tick peeks at really is (it may be a lip-sync signal) are not settled. The exit effect, a script-record rebasing routine and the resource-slot freeing routines were read, not run. The meaning of the CD request in the file-error code (probably "stop CD audio") comes from the standard CD-ROM driver list, not from a run. The slow-down of key repeat on a fast PC is unmeasured. Details: `re/contracts/menus.md`, `re/contracts/voice.md`, `re/contracts/pacing.md`; results `re/emu_menus_result.txt`, `re/emu_voice_result.txt`, `re/emu_pace_result.txt`, `re/emu_step32_mutation_result.txt`.

**What is next.** Start the engine port with the screens, input layer and pointer as verified; use fixed times for every busy-loop delay and a 60 Hz clock divided by the speed setting; read ScummVM's own save format for importing originals and use the starting-state file for new games; then decide how the voice files are streamed (ScummVM can play the pieces directly).

---

## Step 33: Closing the gaps: the exit effect, saved-game script positions, memory slots, and every script command (27 Nov)

**Question.** Four things were still only read, never run: what the screen does when the game ends (the "exit effect" Step 32 could not explain), the routine that fixes the script positions after a saved game is loaded, the routines that free the game's loaded pictures and sounds from memory, and about half of the script commands (the ones that call into other parts of the game: walking, speech, sound, colours, menus). Do they really do what we read, and which of them could still surprise an engine that copies them?

**What we did.**
- Started with the exit effect and the exit routine that calls it, then the rebasing routine and the memory ("slot") routines, because they are small and self-contained. For each one I wrote a Python copy from the machine code and ran the **real** routine in the emulator from hundreds of random starting states, comparing the whole working memory, the list of calls to the outside and, for the memory routines, every call that frees memory. Anything outside (the picture loader, drawing, the sound card) was a recorder that notes what it was asked and answers from a script shared with the Python copy.
- Then the script commands. I listed all 104 slots of the interpreter's table, read every handler that had not been run, and for each wrote the Python copy. The real interpreter was started on a one-command program and the result was compared: the whole working memory, the far buffer used for text, and the ordered list of calls to other parts. The program is built so that "went on", "jumped" and "stopped to wait" leave different traces. Small routines that only touch game state (the box-overlap test, the proximity test, text pointers, the random number generator, the walk-target clamp, the palette fade) ran for real inside these tests; routines that other steps had already checked (walking, animation, text loading, sound drivers) were recorders.
- Ran the waiting routines that the interpreter checks before every command (waiting for a walk, an animation, a menu choice, a speech, another script), the scene-script loader (reading a record from a container file through a pretend DOS) and the routine that runs all scripts once per tick.
- Made 54 deliberately wrong copies (one fault each, for example "the walk marks the wrong bit", "the menu remembers the wrong place to continue", "the effect skips two bytes per record instead of three") and checked that the tests fail for every one.
- Only after that read the old engine's script code and compared.

**What we learned.**
- **The exit effect** is a hand-made screen wipe that draws straight onto the display with no waiting: thirty passes over the 200 screen rows; each row gets a black stretch around a centre that slides from one random column at the top to another at the bottom, and the stretch gets wider with every pass (and a little ragged because of a random extra), with a one-pixel and a two-pixel brighter border at its ends. After the last pass the screen is black; then the game frees its memory, shuts down the sound and keyboard code, prints its goodbye line to DOS and returns. The pace is whatever the computer manages, so an engine should simply show one pass per frame.
- **Saved-game script positions.** A save file stores each script's current position as a raw memory address from the moment of saving. When a game is loaded the scene's script file is read again into a new place in memory, so the routine moves every script's start and position into the new buffer, keeping how far into the script it was. An engine that saves positions as "number of bytes into the script" does not need this at all.
- **Memory slots.** The game keeps up to twenty loaded resources in a small table. When it needs room it frees the slots no character is using; if that is not enough it frees *everything* and loads it all again to make one big hole; if that fails it shows "OUT OF MEMORY" and quits. Two real quirks surfaced: a request that finds no free slot even after freeing writes its bookkeeping six bytes in front of the table (harmless in practice, never seen needed), and one of the free routines does not check whether a character is still using the slot. The "NO SLOT FREE" message exists but nothing ever asks for it. None of this is needed in the engine; ScummVM does its own memory.
- **Script commands.** Every command of the table has now been run. Walking commands clear the character's state, remember which axis is walking, and wait for it to end; one of them clamps the target into the screen and below the floor line. The "is the player in this box / near this person" commands are all one inclusive overlap test with different boxes. Speech commands load the text into a shared buffer and colour it with the speaker's own colour; the dialogue-line command uses a spare character record (number ten) of its own. The choice menu builds a table of the choices and then lets a later tick jump to the one the player picked. The sound commands skip playing if a sample is already playing, and a sample only plays when the sample volume is not zero. The "wait for a click" command spins a random-number generator while it waits, which only matters for reproducing random sequences. The seven unused slots and one more are *infinite loops* if a script ever used them; they were run, they hang as predicted, and no data uses them. A debug screen about "overflow" and ".RUL files" exists but nothing calls it.
- **Old engine (read afterwards).** Its walking, proximity, zone-wait and sleep logic matches, including the exact rules for clamping the walk target. Two measured differences: the "walk to the player plus an offset" command takes the offsets as **signed** numbers in the original (7 of its 34 uses in the game data have a negative offset, such as four pixels up) while the old engine reads them unsigned (it would walk 252 pixels instead); and the "is this person near that person" command compares the script's own character, not always the hero. Both are listed in the comparison file. One more oddity that both share: two walk commands use an *unsigned* offset although their data (values like 252) clearly means negative: the original really walks far to the right there.

**Dead ends and slips.**
- My first program builder forgot to put the command byte in front of the operands, so the Python copy walked off the end of the program: the very first run of the very first test told me.
- Several first versions of my copies disagreed with the real code in small ways that the whole-memory comparison pinpointed: I had the arguments of a drawing call in the wrong order; the test's own "press a key" helper left a byte in the working memory that the copy did not know about; and one routine returns only a single byte as its result while I compared two (the other half of the register is leftover). I fixed the copies and the harness, never the real code or the comparison.
- The wait tests crashed once because my random state made the "partner script" number huge, which sent the copy off into unrelated memory; I limited the random choice to what the game can produce and made the copy wrap around the way the real arithmetic does.
- The first rectangle and proximity tests almost always came out "not overlapping", so they proved little. I made the test place rectangles around the player and characters next to each other until both outcomes happened about equally often, and the result files now show the counts.
- A long test run I started in the background was cut off when its shell ended; I noticed that only half the result file existed, and ran it again properly.
- I first thought the error screen and the "NO SLOT FREE" message were reachable. Searching the whole program for callers showed that nothing calls the first and nothing asks the second one; they are recorded as dead code.
- Ghidra lists a function in the middle of the effect-clip routine; the routine itself starts earlier and has no Ghidra function, which hid it from the earlier function lists.

**Not certain.**
- Nothing was seen in the running original. The exit effect was checked as a list of lines it draws, not as pixels on a screen.
- Five routines the script commands call have still **never been run**, only read: the effect clip player (used by 74 scripts: it is the cut-scene player), the menu drawing, the loading of a background picture as a whole, the "jingle" and "play music" wrappers, and the loader that puts a sound sample into memory. The commands themselves are verified; what these five do with the screen and the sound card is not.
- One detail of the clip player is unresolved: each clip carries three-byte records for sound; only the first record's first byte is used to load the sample, and I could not tell what the other bytes are for.
- Tests used actor numbers 0 to 10, up to six menu entries and ordinary operands; values outside that read neighbouring memory and never occur in the game data. Input for "wait for a click" was scripted.
Details: `re/contracts/script_commands.md` (with the complete table of the 104 commands), `re/contracts/slots_exit.md`; results `re/emu_script_cmds_result.txt`, `re/emu_step33_slots_exit_result.txt`, `re/emu_step33_scene_result.txt`, `re/emu_step33_mutation_result.txt`; the comparison is the Step 33 section of `re/COMET_COMPARISON.md`.

**What is next.** Read and run the cut-scene (effect clip) player and the menu drawing, then the speech-text tick and the background loader as a whole; after that nothing stands between the verified pieces and starting the engine port except the choices the port itself has to make (fixed times for the busy-loop delays, one wipe pass per frame, ScummVM saves).

---

## Step 34: Cut scenes, choice menus, the speech tick and the background loader (28 Nov)

**Question.** Step 33 left four things that had only been read: the cut-scene player (the "effect clip" that 74 script commands call), the drawing of the menus, the routine that shows speech bubbles tick by tick, and the loader that puts a scene's background on the screen. What does each really do, and can we reproduce the cut scenes picture for picture?

**What we did.**
- **Cut scenes first.** Found the player from the script command that starts it, read its machine code, and counted every use in the game's scripts (74, in 40 different animation files, all from the per-chapter sprite packs). Wrote a copy of the player's logic in Python and ran the **real** player in the emulator with a script of "key presses", "animation finished" answers and so on, comparing the whole working memory and the list of calls to outside routines over 900 random runs.
- **Then the pictures.** Wrote our own small cut-scene renderer from the drawing pieces verified in earlier steps, and ran the real player with the real drawing code on **every one of the 74 uses**, catching the picture of each frame the player shows. Each frame had to match our renderer pixel for pixel. Rendered contact sheets of all the clips to look at them with our own eyes.
- **Menus and speech.** The menu that the scripts open for a choice (a column of speech bubbles, or lettered buttons when the game plays voice only), the keys and the mouse that move the selection, the bubble that follows a speaker every tick, and three small drawing leftovers. Each got a Python copy and ran for real in the emulator against it, thousands of random starting situations.
- **The loader.** Ran the real background loader over all 155 scene backgrounds, twice each, through a pretend DOS that serves the real game files: it loads the picture, loads the foreground-pieces file that goes with it, draws the pieces onto the picture, and optionally recolours part of it. Checked the resulting pictures, memory use and tables.
- Made deliberately wrong copies (about 40 in all, one fault each) and checked that every one is noticed.

**What we learned.**
- **A cut scene is a short vector animation, not a film.** One animation step is drawn per game tick (about 30 a second), at the top-left corner of the screen, over a background that is black (13 uses) or **simply the picture already on the screen** (61 uses): a hand turning a key in a lock, someone taking the bat, a body falling, an octopus. Some steps blend smoothly into the next. The player lets the animation repeat as many times as the script says, and a sound can play at one chosen step. Pressing **Return skips** the whole thing; Esc asks "return to DOS?". At the end the scene's plain background is loaded again.
- The three-byte "sound records" that Step 33 could not explain are now clear: the first byte of the first record is the sound to load, the second byte of each record is the step at which it plays, and the third byte is read and thrown away. The sound is skipped if the sample volume is zero. Real data has at most one record, so nothing else ever matters.
- The cut-scene player can also give a clip its **own colours** (a palette stored in the file) and put the game's colours back afterwards. The code is there but **not one of the game's files has such a palette**: dead code.
- All 74 uses came out **identical, pixel for pixel**, in 2,558 frames. Six frames could not be judged (one drawing in one animation depends on leftover memory from an earlier drawing, so even our best copy cannot say what the original puts there) and four frames of one animation name a picture that does not exist; the original draws nothing there, and so do we.
- **The choice menu** is a stack of speech bubbles, one per answer, with a highlight colour that bounces up and down; moving with the keys also moves the mouse pointer to the middle of the chosen bubble, and the mouse can pick one directly. In voice-only mode the answers are replaced by lettered buttons and the game plays the voice of the answer you are on. The speech bubble routine has three rules for how long the text stays (text only; text with voice keeps the words up while the voice plays; voice only).
- **The loader does more than load.** It also builds the list of **blocking rectangles** from the foreground pieces of the scene (any piece with some width stops the walking hero), which is how most obstacles exist; and, in the "black screen" state, it recolours the lightest colour of the background into a gradient over the bottom part. Loading and memory use are clean: no memory is left over.
- A surprise: when the game draws a mirrored bitmap, it **reverses the bitmap's data in memory** and marks it as mirrored, so later draws give the same picture. The picture never changes, but the loaded file does. An engine that mirrors while drawing gets the same pictures.
- sev-'s old engine (read afterwards) has the same cut-scene structure but **does not take over the screen for the "keep the screen" background** (it has a to-do there), which is how most clips start; it also has no volume check and no sound yet. Its speech bubble rules match ours.

**Dead ends and slips.**
- My first copy of the player passed the previous animation state to the drawing routine instead of the current one: found at once because the lists of calls disagreed.
- Several copies of the menu code failed on the first run because of sign handling in my own Python (a number like minus one was treated as a large positive one). I fixed my copy, not the test.
- The first loader run showed a "different picture" on every scene: the emulator's drawing window was not set to the full screen like the game does before loading. After setting it, all matched.
- One scene seemed to load a damaged foreground file; it turned out to be the mirrored-bitmap rewriting above, which I then checked is harmless and stable.
- One wrong copy of the menu code was first **not** noticed because my tests never made the mouse state take its third value; I widened the tests and it was caught.
- Ghidra has no function at the start of the player (the one it lists begins in the middle of an instruction), so its name lives in the checklist only.

**Not certain.**
- The pictures behind a "keep the screen" clip were the scene background in the test; in the real game it is whatever was on screen (actors and pointer too). Timing is from the clock rule of Step 32, not measured in the original. Nothing was seen in the running original.
- The menu and speech tests used stand-ins for the text drawing (verified in Step 27), so the pixels of a bubble were not checked end to end here; positions, sizes and calls were.
- What the pointing line (colour 7 line near the hero) is for, what two of its variables mean, and the meaning of the gradient colours are inferred, not proven. The old engine was compared by reading only.
Details: `re/contracts/clip_player.md`, `re/contracts/menu_speech.md`, `re/contracts/background_loader.md`; results `re/emu_step34_clip_result.txt`, `re/emu_step34_clip_real_result.txt`, `re/emu_step34_menu_result.txt`, `re/emu_step34_loader_result.txt`, `re/emu_step34_mutation_result.txt`; pictures in `re/renders/clips/`; comparison in the Step 34 section of `re/COMET_COMPARISON.md`.

**What is next.** Two small unread leaves remain near this area (the clipped line routine and the screen-present routine), and the screen at the moment a clip starts should be checked in the real game. After that the engine port has everything it needs from the verified parts: take the cut-scene player, the loader and the menus from the contracts, using the game tick as the clock.

---

## Step 35: What is really left? Which unread code can the game reach, and can the port start? (29 Nov)

**Question.** After 34 steps the checklist still showed 220 functions as untouched and 52 more as only read, and the user asked, fairly, whether it makes sense to start the engine port with that many left. Not every function matters: some belong to the compiler's own library, some are never called, and some were already running inside tests of their callers. So: which of those 272 does the game ever reach, which of them are real game logic nobody has checked, and does that block the port?

**What we did.**
- **Built a reachability checker.** It starts at the program's first instruction and follows every way one piece of code can reach another: ordinary calls, jumps, the tables that choose a routine by number (the script command table, the drawing-shape tables, the keyboard tables, the 20 switch tables), the places where a routine's address is stored as a hook (keyboard, timer, mouse pointer, file errors), and the library's exit vectors. I did not trust the existing list of calls only: the checker reads every instruction of every function itself and the two lists were compared (they agree on all but one connection).
- **Counted the indirect calls properly.** The notes said 9 functions make an indirect call. A complete scan finds 50 such spots in 34 functions. Each was resolved by reading the table or the stored address it uses; the only ones that call no program code at all are two small pieces of code the C library builds on the stack to issue an interrupt, and the jump to the old BIOS handler at the end of two interrupt routines.
- **Checked the dead code twice.** A function with no caller was also searched for in the whole file with a raw byte scan (near calls, far calls, stored far addresses) in case it is reached from code Ghidra never listed.
- **Measured what the old tests already cover.** The test programs behind every earlier result file were run again unchanged, with a recorder that notes which routines of the game actually executed (and which were only replaced by stand-ins, which do not count).
- **Sorted the 272 and wrote it down** in a new file, `re/REACHABILITY.md`: a plain summary, a table per code segment, a priority list, every indirect call with how it was resolved, and a note for each function in the checklist (only notes and the runtime tag were set, never a status without a test).
- **Then read and ran the most important unread code, same method as before:** the two small leaves named in Step 34 (the screen-present routine and the clipped line routine), the game tick with the scene-change, chapter-change and animation-step routines, the whole main routine, the effects that run every frame (a spark rain, lightning, a flickering noise rectangle, a small counter, a place-and-date caption, an animation-frame helper), the three drawing helpers of the puzzle screen and the music wrappers behind two script commands. Each was read from the machine code, a Python copy was written, and the real routine was run in the emulator against it on thousands of random situations, comparing the whole data memory (and the screen where there is one) and the exact list of calls to outside routines. Then deliberately wrong copies (about 75 in all, one mistake each) were checked to be caught.

**What we learned.**
- **Of the 272 functions: 98 are compiler runtime or start-up code, 42 are dead, 41 already ran inside verified tests, 30 were read and run in this step, and 61 are reachable and still unverified.** Of those 61, **56 are start-up, shut-down and hardware glue** (CD-ROM check, expanded memory, timer and music-driver hooks, video mode, the start-up error message box, the file wrappers): the port replaces all of it with ScummVM. **Only 5 are real game logic**: the sliding-puzzle screen's main loop (one function, about 1.4 KB; its board logic was checked in Step 18 and its drawing helpers now too) and the secret code-word display (4 small functions that print "Test OK" after the code word).
- **The dead code is mostly what it looks like**: a second puzzle-style screen, the "insert the game disc" check, a set of file-wrapper variants, a debug "overflow" printer, and sound-driver leftovers. This confirms an old suspicion that the "no CD" message can never appear.
- **The tick is now fully pinned down.** Every game tick: count, change chapter or scene if asked, draw the background, handle the click flags, run the player controller and all scripts; **if the "open the main menu" flag is set the tick stops there** (nothing is drawn, the click flags are not cleared) and the main routine runs the menu screen; otherwise it draws exit boxes, steps animations, moves actors, draws the layers, runs the speech / menu / voice ticks depending on the mode, shows the place caption while a story counter is below 100, flips the frame and clears the click flags. The scene change is refused (only the player's y is reset) while the player is walking through an exit.
- **The main routine** has an intro loop (until a flag; Esc, or chapter 0 scene 0, ends it), then an endless loop with two palette swaps for specific scenes, the puzzle hook (a story variable equal to 1 starts the puzzle and stores its result), key handling, one tick, and the menu wait. The only way out is inside called routines (the quit question).
- **The pointing line is dotted**: the clipped line routine draws two pixels, skips two, and restarts the pattern at the clipped start. For huge coordinates it can crash the real machine (divide fault) or even loop forever; the game never does that, and the test predicted every such case.
- **Surprises the tests found in my first readings:** the music "effect start" routine **rewrites its own code** (its third argument becomes the immediate value of a later instruction, which is what the sound driver then receives); the loop in it reads its bit mask once, not on every pass; and the screen-present routine never clears the CPU's direction flag, so it relies on it already being clear. The "place caption" is the text "ILLSMOUTH 1910" in all five languages.
- **The effects**: the spark routine draws sparks that fall under gravity and, when they pass a height around 140-150, leave a permanent dot in the background picture and respawn; the lightning draws ten jagged segments in a band of seven palette colours and lasts one frame; the noise rectangle sprinkles single pixels and small plus shapes in colour 1. What they are *for* in the story is inferred from what they draw.

**Dead ends and slips.**
- My first reachability result called 22 drawing routines dead. The table that chooses them has 128 rows, not the 12 I had read, because the routine edits its own instruction; once the whole table was resolved they were all reachable.
- The first run said the dotted-line test failed 1 time in 3000. The failing case turned out to be my harness: a clip window extending above the screen made the routine read the test's own stack as a table. I changed the test, not the code.
- A divide fault in the emulator left it in a state where the next fault was silently ignored; the test now starts a fresh emulator after every fault.
- My first model of the music effect loop re-read the mask every pass; the real code jumps back to the test, not to the load. The comparison showed it at once.
- I first labelled the start-up error box "intro / title screens" before reading what it draws (a centred text box with a bevelled frame).
- Two small routines Ghidra never listed (one calls a dead function, one loads a sound bank) are unreferenced: they are also dead.

**Not certain.**
- All of this is static reading plus emulation. Nothing was observed in the running original. A function marked dead is dead as far as every call, jump, pointer and table in the file can say; code built at run time would not show, and the only such code found is the library's stack thunk.
- The 41 "ran inside verified tests" functions are covered by the whole-memory comparisons of their callers, not by their own contracts. The tick and main-routine tests use stand-ins for everything they call (all verified earlier, except the start-up routines and the puzzle screen).
- About 5 KB of the code area has no ledger row at all (tables, a few small routines). Nine entry points inside it that reachable code uses were scanned; the rest was not classified one by one.
- The meaning of the small counter (an energy-like value that counts up every 512 ticks) and what scripts trigger the spark rain are not known.
- The old engine (sev-'s comet) was not consulted this step: the new findings (tick order, dotted pointing line, the effects, the music wrapper's self-modifying code) have not been compared with it yet.
Details: `re/REACHABILITY.md`, `re/contracts/step35_present_and_dotted_line.md`, `step35_effects.md`, `step35_tick_main.md`, `step35_music_wrappers.md`; results `re/emu_step35_*_result.txt` and `emu_step35_*_mutation_result.txt`; tools `reach*.py`, `cov_*.py`, `emu_step35*.py`.

**What is next.** Nothing blocks starting the engine port. Port the verified parts using their contracts and use the game tick order from this step as the frame loop. The remaining real game logic is small: read and run the puzzle screen's main loop (1.4 KB) when the port reaches the puzzle, and the code-word display only if the code word is wanted. Decide for the port the fixed times for the busy-wait loops (key release, retrace) and an event-based replacement for them.

---

## Step 36: The last two game-logic gaps, and what was hiding in the unlisted code (30 Nov)

**Question.** Step 35 left five reachable game-logic functions unverified (the sliding-puzzle screen and the secret code-word text display) and said that about 5 KB of the code had no checklist row at all. Can all of that be closed, so that the engine port starts with no unknown game logic behind it?

**What we did.**
- **The puzzle screen's main loop.** Read it fresh from the machine code and wrote a Python copy. Then ran the real routine in the emulator, this time with the real helpers inside it (the board slides, the hit test, the drawing helpers, the memory copy) and stand-ins only for the things already verified elsewhere (sound, loading, frame flip, waiting for keys). The mouse, keys and buttons were scripted: random boards, random hot-spot tables, random input sequences, plus "directed" sequences that solve the board with one slide, so the win path is really exercised. Compared after every run: the whole data memory, the exact list of calls to the stand-ins, and the answer returned. A run where the player does nothing never ends in the original; the test stops such runs after a fixed number of frames and counts them openly.
- **The code-word display.** Found how it is reached (typing seven keys, which spell CTHULHU on a US keyboard) and ran the real text routine against a model: random text strings, every special `%` letter the routine knows (number, hex, string, colour, transparency), clip windows, positions that wrap around, and the real "Test OK" call. The two number-to-text helpers got their own random tests.
- **Wrong models on purpose.** 37 deliberately wrong copies of the puzzle model and 18 of the text model, one mistake each; every one was caught.
- **The unlisted code.** Listed every stretch of code that had no checklist row, looked for routines inside each one, and asked for every routine whether anything reachable refers to it (calls, jumps, stored far pointers, tables, hooks), and whether a verified test had already run it. Then wrote a row for each real routine and a classification of every stretch.
- **Compared with the old engine afterwards.** Its puzzle tables are identical to the original's. Its loop is not: it ends the screen right after the solving slide, the original only at the next key press.

**What we learned.**
- **The puzzle screen works differently from what the first contract said.** The win is noticed at the next input, not after the slide; Esc or the right button at that moment turns the win into a loss; Enter and a left click slide without waiting for the button to be released (holding it slides again); a player who does nothing keeps the screen forever; the puzzle always starts from the data board. The result goes back to the script as 2 (solved) or 0 (given up) through the main routine.
- **The code word prints "Test OK" in white on black at the top left of the stored background picture**, through a small general text printer that has number, hex and string codes nothing else in the game uses. All of it matches the model now.
- **No reachable game-logic function is left unverified.** What is still reachable and unverified is start-up, shut-down and hardware glue that ScummVM replaces.
- **The unlisted code is mostly not code.** Of the 65 stretches: tables and buffers inside code segments (key and mouse tables, the pointer save-under buffer, the bitmap handler table, zero-filled scratch areas), the tails of functions whose checklist size was too small (their code had in fact already run inside earlier tests), 14 reachable routines that simply had no row (most already verified inside other tests), 55 routines nothing refers to (now listed as dead), and the data segment itself.
- **Several of my first readings were wrong and the tests said so at once:** the text routine's `%B` takes only one byte of its argument; the "transparent" switch only skips background pixels, not set ones; my first puzzle model waited for the buttons after a slide, the original does not.

**Dead ends and slips.**
- I first believed the code-word text lands at a garbage place, because the table it uses to find the row looked like part of the compiler's copyright text. It is not: the video start-up fills that table at run time, and the test rig does the same. Lesson: before calling a value garbage, find who writes it.
- The first comparison with the old engine showed hundreds of "differences" that were my own test: the original reads the mouse position at the top of a frame and the buttons later, so a click was paired with the position of the frame before. I changed the scripts so the cursor rests before a click and after an arrow key moves it.
- Three of my wrong models turned out to be "equivalent" (the change could not show), and one crashed instead of being caught; I rewrote them so they change something observable.
- A stretch of "unlisted code" next to a function of size 1 was really that function's body: the checklist sizes come from Ghidra, which sometimes stops early. The test coverage recorded in Step 35 showed these pieces had run, which is how they were told apart from dead code.
- One text test hit the instruction budget: text far above the clip window makes the real routine draw about 32,000 rows. That case is counted and reported, not compared.

**Not certain.**
- Nothing was observed in the running original. In the real game the mouse and keys change on interrupts, so the test's one-input-per-frame model is an approximation of timing (not of logic).
- "Dead" means nothing refers to the code; something built at run time would not show.
- After a column slide the puzzle leaves the drawing window's bottom edge at 320 instead of 199; whether anything later depends on it was not traced.
- The 55 dead routines were not read.
- What a script does with the puzzle's answer is in the script data and was not read here.
Details: `re/contracts/puzzle_screen.md`, `re/contracts/code_word_display.md`, `re/GAPS.md`, `re/REACHABILITY.md`, `re/COMET_COMPARISON.md` (Step 36), results `re/emu_step36_*_result.txt`, `re/comet_puzzle_compare_result.txt`.

**What is next.** Nothing in the reverse engineering blocks the engine port. Port the puzzle with the original win and Esc order and the slide sound; the code word is optional. The open items are all about observation: the running original (DOSBox-X) has still not been used to confirm timing and the dead-code verdicts.

---

## Step 37: One list of what the engine still needs (30 Nov)

**Question.** The comparison with the old engine had grown into a log with one section per step, some of them correcting earlier ones, and nobody could say in one place what has to change for the new engine to behave like the original. Can we turn it into a single list we can trust, checked against the code the port really has today?

**What we did.** We read the whole comparison log, the project rules and every technical note it points to, and pulled out every finding that said "different", "missing", "unknown", or that was really a choice for the port (how fast the game runs, what to do with the silent music voices, what to do with saved games, and so on). Where a later step corrected an earlier one, the later one won, and the list says which. Then, for each finding, we opened the port's own source files, found the function that does that job and read it, and gave the finding one of four states: the engine already matches, it needs a change, the code is missing, or we cannot tell yet. Because the port is a newer copy than the files the earlier steps compared, we also compared the two copies file by file. Finally we grouped the findings into batches, gave each a size (small, medium, large), noted what depends on what, and wrote down how each batch will be tested: the engine's routines will be run on the same inputs as our Python models and as the original game in the emulator, without changing the engine itself.

**What we learned.** About three quarters of the 88 entries still need action; most are small. Most of the older files are word for word the same as the ones we measured, so those measurements carry over. The surprise was the other direction: the port does contain all the menus and screens (inventory, journal, map, options, puzzle, saving and loading), which the earlier steps believed were absent and so never compared. Reading them turned up new problems that were not in the log: the map can be opened in scenes where it should not, the options screen cannot change the voice mode and overwrites the text speed with the game speed, one script wait freezes the whole game, and the music speed depends on the sound card's sample rate. The big visible gaps are unchanged: the game runs three times too slow, most cut scenes are drawn over nothing, a few script rules read their numbers wrongly, and some drawing is not pixel exact. The list is in `re/PORT_WORKLIST.md`; its Status column (todo, done, verified) is meant to be updated as work proceeds, and the old comparison file is now only the evidence behind it.

**Not certain.**
- Nothing was run. Every state comes from reading code plus the measurements we already had; "already matches" means read, not tested.
- "Unknown" means nobody has compared that routine with the original, not that it is wrong.
- The sizes are rough, and some entries wait for decisions only the user can make (how fast the menus should be paced, how to treat the original's waiting loops, whether to ask before quitting).
- The floppy version and the museum disc are still outside what we can check, because the floppy program is packed and unread.
- The test plan has one part we have not tried yet: building the engine so that a test program can drive it frame by frame.

**What is next.** Build the small test harness, settle the three timing decisions, and start with the batch of safety fixes, which are small and need no decision. Each fix moves its entry to "done" and, once its test passes, to "verified".

---

## Step 38: Running the new engine's own code against the original's results (30 Nov)

**Question.** Step 37 gave us a list of 88 things to check or change in the ScummVM engine, and said nothing could count as "checked" until we could actually run the engine's C++ and compare it with the original. Can we do that without editing the engine at all, and does the engine's first routine, the one that unpacks the game's archives, really give the right bytes?

**What we did.** First we found out how much of the engine can be compiled on its own, outside ScummVM's big build. We tried fourteen of its source files one by one. All of them compile untouched, which was a pleasant surprise. Compiling is the easy part, though: the trouble is the next step, where the pieces are joined together. The archive unpacker needs almost nothing from the rest of ScummVM. The drawing code needs a few of ScummVM's graphics libraries and also joins up fine. The files that talk to the game's main object (the screen, scripts, actors, text, music) each ask for dozens of things we would have to fake, so they are left for later. A first dead end: joining against ScummVM's common library alone failed on a missing helper that lives in a neighbouring library, and the library's own error handler quits the whole program, so we gave the test a tiny replacement that turns an engine error into a result we can read.

Then we built the plumbing. A Python script writes a list of cases (which archive entry to unpack) together with the bytes the answer must be, taken from our own decoder that was already shown identical to the game's own code. A small C++ program runs the engine's real unpacker on each case, each in its own process so that a crash counts as a result, and writes what came out. A Python script compares and prints how many are identical and how many differ, like our older result files. Last, the rule from earlier steps: for the test to be trusted it has to notice mistakes, so we made two deliberately wrong copies of the unpacker (in our own test folder, never the engine) and checked that the test fails on them.

**What we learned.** The engine's unpacker, untouched, unpacks **all 1,455** compressed entries of the CD and floppy archives correctly. It reads exactly the bytes of each entry and writes nothing past the end of its buffer. Both wrong copies fail: swapping the order in which the two halves of a distance are read breaks all 1,455 entries (so the old note, "zero of 363 sampled entries decode", now holds for every entry), and a wrong minimum match length breaks nearly all. One subtle point: the C++ language does not say in which order that expression is evaluated, yet this compiler happened to choose the right one at every optimisation level we tried. So the engine works here, but its correctness leans on the compiler, and a two-line rewrite remains a good idea.

**Not certain.**
- Only one compiler was available, so we cannot say what a different one would do with that expression.
- Only one routine has been run through the harness; the other 87 entries have not moved. The drawing routines (lines, pixels, rectangles) are ready to be added but were deliberately left for the next step rather than half done.
- The correct answers come from our Python decoder, trusted because it matched the game's own code on exactly these entries earlier; the game itself was not run again.
- The files that need the game's main object are still untried, so how hard they will be to test is an estimate.

**What is next.** Add the drawing routines as the second kind of case (they need almost no faking), then the text drawing and the tile-based routines. Making the two-line fix to the unpacker is an engine change and stays on the list.

---

## Step 39: engine moved onto a history-preserving branch (26 Nov 2026)
**Question.**        the original comet history must be kept, so the engine work cannot sit on the flattened import in `scummvm-shadow` branch `shadow`.
**What we did.**     in `~/Desktop/source/scummvm-shadow`: `shadow-history` = current `scummvm/master` with all 333 of sev's comet commits replayed on top (authors and dates unchanged, no merges); `shadow-adapt` = that plus one commit removing `engines/comet/idb/*.idb` and `demo_sotc.zip`. The earlier API port (commit 2b68898 on `shadow`) was applied to `shadow-adapt` as an uncommitted working-tree change. The old `shadow` and `legacy/comet` branches are untouched. Nothing pushed. The harness in `re/port_tests/` now reads a durable out-of-tree ScummVM build, `~/Desktop/source/scummvm-shadow-build` (env `SCUMMVM_BUILD`; sources still from the checkout, which it never writes); re-run `run.sh` against it: 1,455/1,455 identical at -O0/-O2/-O3, both wrong variants still fail.
**What we learned.** a replay of a history that has names differing only by case cannot use a normal cherry-pick on macOS; it was done with git plumbing. The port applies unchanged because both trees hold the same comet sources. An interleaved-by-date log is not possible without rewriting all ScummVM history, so it was not done.
**Not certain.**     build result is recorded in the session summary; the Spanish floppy md5s are still not in the detection table.

---

## Step 40: harness gets its drawing kind (row P001, 26 Nov 2026)
**Question.**        can the engine's own drawing code be run against the original's, the way the implode decoder was in Step 38?
**What we did.**     `re/port_tests/`: new case kind `draw` (C++ `src/kind_draw.cpp`, generator `gen/gen_draw.py`, judge in `gen/compare.py`), run through `run.sh` with the unchanged `graphics.cpp`. The expected screens are the original's routines run in Unicorn (the same `Real` harness as Step 19/24). 2,092 cases; three wrong variants of graphics.cpp as mutation check (`port_draw_mutation_result.txt`).
**What we learned.** engine vs original, whole screen compared: pixel, hline and rect outline identical with the full screen (100/100); polygon 589/592; line 32/100 full and 9/200 windowed; fill rect 27/100 and 12/200; every primitive except the polygon ignores the clip window. This confirms the Step 24 findings on the C++ itself (not on a transcription) and adds one: 3 of 200 windowed convex polygons draw one extra pixel. A first version of the kind had a dangling pointer (caught by the compiler warning, fixed).
**Not certain.**     results are for Apple clang on arm64; polygons with stale rows in the original (8 cases) are dropped; the stand-in `comet.h` for the files that need the engine class is not written (it comes with the first row that needs it); P012-P014 stay `todo` (numbers added to the P001 row).

---

## Step 41: first engine fix, P002 implode decoder (26 Nov 2026)
**Question.**        the decoder joined two bit reads in one expression whose evaluation order C++ leaves open; make it order-proof and prove nothing else changed.
**What we did.**     `scummvm-shadow/engines/comet/unpack.cpp`: the low distance bits are read into a variable, then the coded high part (two statements, comment in the code). The harness mutant `implode_order` now patches the new text. Full `run.sh` again.
**What we learned.** the changed engine decodes all 1,455 imploded PAK entries identically to the original-proven decoder at -O0/-O2/-O3; the wrong order still decodes 0/1,455 and the other 5 mutants are still caught. P002 -> verified. The change is staged in the engine checkout, not committed.
**Not certain.**     Apple clang only (no other compiler available here).

---

## Step 42: P003 PAK entry header, engine fix and the PAK case kind (26 Nov 2026)
**Question.**        the engine ignores the extension block the original skips before an entry's record; real data never has one longer than 0 bytes, so nothing shows the difference. Prove it, fix it, prove the fix.
**What we did.**     `re/port_tests/`: case kind `pak` (`src/kind_pak.cpp` runs the engine's `PakResourceLoader::load` unchanged, serving files through a tiny archive; `gen/gen_pak.py`). Cases: every entry of every PAK on the CD and the floppy (1,658) plus 14 synthetic stored entries in a synthetic PAK with extension blocks of 0, 4, 8, 12, 40, 100 and 400 bytes, whose expected data is what the ORIGINAL loader returns (Unicorn, `tools/emu_loader.py`; designed so its pointer fix-up has nothing to convert). Harness plumbing: stand-ins for the audio codec symbols (`src/codec_stubs.cpp`), `resourcemgr` and `resource` added to the compiled engine files, and a runner fix (flush after every case: forked children copied the output buffer and garbled result lines). Engine: `resourcemgr.cpp` skips `headerSize - 4` bytes when the first dword is above 4.
**What we learned.** before the fix the engine handled all 1,658 real entries and lost its place on all 10 synthetic ones with an extension of 8 bytes or more (crash); after it 1,672/1,672 are identical. Two mutants (skip X instead of X-4, no skip) are caught. P003 -> verified. Staged in the engine checkout, not committed.
**Not certain.**     no imploded synthetic entries (no real one decodes to a leading zero dword, which the original's own pointer fix-up needs to stay out of the way); the original's step 8 (leading offset table turned into far pointers) is not replicated or tested: the engine never did it; Apple clang only.

---

## Step 43: P004 font drawing clipped to the screen, engine fix and the font case kind (26 Nov 2026)
**Question.**        the engine's `FontResource::drawText` writes `(x+w) + (y+h)*320` with no bounds check into a 64,000-byte buffer; the original has no clipping either but draws into a 64 KB segment. How wrong is the engine at the edges, and does a clip fix it without touching anything inside the screen?
**What we did.**     `re/port_tests/`: case kind `font` (`src/kind_font.cpp`, `gen/gen_font.py`): the engine's real `FontResource` loaded from the real font (RES.PAK entry 0) draws 3,000 real strings (lines of the CD language files) into a 320x200 buffer between two guard areas of 16 KB, at positions inside the screen and across each edge and corner, and far outside. Expected: for the 429 `inside` cases the ORIGINAL routine 2529:0014 run in Unicorn (the same cases also proved the ideal drawing model equals the original); for the others the ideal drawing clipped to the screen. Engine: `resource.cpp` skips every pixel outside 0..319 x 0..199.
**What we learned.** before the fix only 576 of 3,000 cases were identical: all `inside` ones, nearly none across an edge (text running off the right or left edge reappeared on the neighbouring row, text over the top or bottom wrote outside the buffer: 1,064 cases wrote outside the 64,000 bytes); after it 3,000/3,000. Two mutants (row 200 written, column -1 written) are caught. P004 -> verified. This needed no stand-in `comet.h`: `FontResource` is self-contained.
**Not certain.**     it is a design decision, not a copy of the original: the original wraps and spills (undefined past its row table), the port drops. The callers `Screen::drawText` / `drawTextOutlined` are not run; Apple clang only.

---

## Step 44: P005 bounds in the bitmap and polygon drawing, engine fix and the rle case kind (26 Nov 2026)
**Question.**        `drawAnimationCelRle` keeps 200 raw row pointers and writes runs with no bounds; `drawFilledPolygonBody` indexes two 200-entry tables with the raw y and reads entries it never wrote. How far does that reach, and does bounding it change anything inside the screen?
**What we did.**     `re/port_tests/`: a guarded screen (`src/guarded.h`: the 64,000 pixel bytes inside a 128 KB marker arena on each side; the draw kind now reports writes outside too), case kind `rle` (`src/kind_rle.cpp`, `gen/gen_rle.py`) on all 794 type-10 records of the CD sprite files (centred: the original routine 210c:0678 in Unicorn is the oracle and the decoder model tools/type10.py is checked against it; edge positions: the model with writes outside the buffer dropped; tall records), and 150 polygons given to the engine with a clip window of -200..519 x -200..399 (`poly_big`; expected = the same edge walk without a clipping stage, screen-clipped). Engine: `graphics.cpp` as described in the worklist row.
**What we learned.** before: 639 of 1,588 edge placements wrote outside the screen (pixels inside the screen were already right), 119 of the 150 oversized-clip polygons crashed; after: 2,382/2,382 and 150/150. The 3 windowed convex polygons that drew one extra pixel in Step 40 were the same stale-table read: polygons are now 592/592. Four mutants (no upper bound, no lower bound, polygon table without the row bound, and the earlier ones) caught. P005 -> verified. Staged in the engine checkout, not committed.
**Status (same day).** parked by decision: the engine change was undone (saved as `re/patches/P005_bounds_graphics.patch`), P005 is back to `todo` and described in the 'Parked items' note at the end of the worklist; the harness kinds stay. Reason: with the real game files it is a robustness fix, not a crash fix (centred draws never wrote outside; whether the game places type-10 bitmaps off screen is not measured).
**Not certain.**     CD records only (the floppy executable is packed, no original to compare); a row beyond the 200 cursors is ignored where the original would read past its table; a row that only one polygon edge reaches draws nothing where the original draws stale data; Apple clang only.

---

## Step 45: P007 game tick and P008 screen presenting (decision D1 = 70 Hz) (26 Nov 2026)
**Question.**        the engine runs the game logic at a fixed 10 ticks a second and presents every screen at 10 frames a second; the original ticks 15 / 20 / 30 / 60 times a second by the game speed and presents at the vertical retrace. What exactly is the rule, and does the engine's arithmetic reproduce it?
**What we did.**     engine (staged, not committed): new `comet/pacing.h` (pure functions), `shadow.cpp` (`updateGame`, `syncUpdate`, three `delayMillis(20)` after `updateGame()` removed), `comet.h` / `comet.cpp` (`_gameSpeed` initialised from config `game_speed`, registered default 8; `_retraceBase`). Harness: case kind `pace` (`src/kind_pace.cpp`, `gen/gen_pace.py`): the ORIGINAL wait routine 168f:0000 run in Unicorn with the counter raised once per loop poll gives the interrupts per game tick for speed 0..40; milliseconds from the PIT divisor in the game's data; the 70 Hz retrace clock compared with an independent step-by-step definition; four mutants. Build change: `build.sh` handles header-only mutants and skips mutants of code that only exists with a parked patch.
**What we learned.** original: 4, 3, 3, 3, 2 (x6), 1 (x6) timer interrupts per game tick for speed 0..15, speed >= 28 does not wait; the engine's `pacing.h` agrees on 653/653 cases, the four wrong variants are caught. Two engine facts found on the way: `_gameSpeed` was never initialised and the config default `game_speed` was 2 (original default 8), and the game loop polled every 20 ms, which would have made a 30 Hz tick run at 25 Hz.
**Not certain.**     the loops themselves (`updateGame`, `syncUpdate`, `Screen::update`) are not run by the harness (they need the engine class and a real clock): P007 and P008 are `done`, not `verified`; tick length is rounded to whole milliseconds (33 instead of 33.3 ms at 30 Hz, 0.5 ms either way); the 70 Hz is a decision (D1), the original machine's retrace rate is not measured; `delayMillis` still sleeps in the ScummVM way (the host's timer granularity applies).

---

## Step 46: P062 song tick follows the 60.0011 Hz timer, not the mixer rate (26 Nov 2026)
**Question.**        after Step 45 the user heard the game and the music too fast. The music code was untouched by Step 45: is the music tick wrong on its own?
**What we did.**     read `music.cpp`: the song advances every `musicSync / 4 = 375` output samples, so its speed depends on the mixer rate (117.6 ticks a second at 44,100 Hz). Added `pacingMusicTickSamples` to `comet/pacing.h` and used it in `MusicPlayer::readBuffer`; harness `pace` cases for it (56, mixer rates 8,000 to 96,000 Hz, up to 3,600,000 ticks; expected = exact integer arithmetic with the game's PIT divisor) and two mutants. Also read the CD's own start state: `INIT.SAV` gives game speed 8 (DS:2E12), as the data image does.
**What we learned.** the music tempo was about 1.96x too fast at the usual 44,100 Hz output: P062, an old bug, not an effect of the speed change. The arithmetic is now exact for every mixer rate. The game speed default 8 (30 ticks a second) is what the original uses on a fast machine; whether that feels too fast on a modern machine is a judgement the user raised (open). Whether the floppy build has other timing is unknown: its executable is packed and unread (P064).
**Not certain.**     not heard on a real playback; the other half of the "too fast" complaint (the game tick, P007) is open: default speed 8 = 30 Hz is faithful for a machine that can keep up, a 1994 PC may well have run slower.

---

## Step 47: game speed default under discussion; the speed slider now saves (26 Nov 2026)
**Question.**        the user finds the game at the original's default speed (8 = 30 ticks a second) unnaturally fast, faster than in DOSBox, in both the CD and the floppy version.
**What we did.**     only one engine line, unstaged: the options screen stored the game speed under the config key `text_speed`; it now stores `game_speed` (part (b) of row P054). Nothing else; the default speed is open.
**What we learned.** the original's tick is a maximum (the wait never catches up), so a machine or DOSBox setting that cannot finish a frame in 33 ms plays slower; how slow DOSBox plays this game was never measured. Only four speeds exist: 0 = 15 ticks a second, 1..3 = 20, 4..9 = 30, 10..15 = 60.
**Result (same day).** the user: the far-left speed (0) feels like DOSBox. Measured: `dosbox/capture/tatou_001.avi` (DOSBox-X, `cycles=max`, 640x400 at 70.086 frames a second = the mode 13h retrace, 42.4 s of the intro) analysed with the new `tools/video_tick_rate.py` (ffmpeg frame hashes): the picture changes 562 times = 13.2 a second on average, 5 retraces (71.3 ms = 14.0 Hz) being by far the most common interval (348 of 562), range 10 to 16 a second by scene. So even without a CPU limit the game cannot reach its 30-tick ceiling: it is frame-time bound, and speed 0 (15 a second) is the nearest setting. Decision D11 closed: default speed 0, one constant `kPacingDefaultGameSpeed` (`pacing.h`) used by the constructor, the config default and the options screen's default button. Result in `re/dosbox_tick_rate_result.txt`.
**Lesson recorded.** Step 45 treated the wait routine's ceiling (30 ticks a second at speed 8) as the actual rate and said so; the routine itself says it never catches up, so the rate depends on how long a frame takes, which was only measured later (this step). The tick RULE stays verified; what the game really did per second was an assumption until the capture. Not yet checked: which speed the DOSBox session ran at (read DS:2E12 in the DOSBox-X debugger), other scenes (walking, cut scenes).
**Not certain.**     the DOSBox rate varies by scene (10 to 16 a second in this capture) while the port ticks at a fixed 15; only the intro was recorded; the original on a 1994 PC would be slower still; a scene-dependent rate was not attempted.

---

## Step 48: trust table (26 Nov 2026)
**Question.**        after the speed episode the user asked to feel confident in the decisions: what exactly is each change backed by?
**What we did.**     wrote `re/TRUST_TABLE.md`: for every row marked done or verified (P001 to P008, P062, the config key fix, the version names) what it was compared against (original in Unicorn, proven model, exact arithmetic, reading only, judgement), case and mutant counts, assumptions, what was never run, and what would raise confidence; the 15 rows marked `done` by reading since Step 37 are listed as unverified; five mistakes of this session are listed; the stale P001 row text was fixed. Checked on the way: the map-gate `&&` fix is in the committed engine.
**What we learned.** the rows with a real oracle (P002 to P004) are solid; the rows about timing and feel (P007, P008, P062 and the default speed) are only as good as their arithmetic plus judgement; the biggest gap is that eight engine files cannot be run by the harness yet.
**Not certain.**     the table is my own summary: a reader should check the numbers against the result files it names.

---

## Step 49: the harness runs the real engine (H2) and the first routine through it (26 Nov 2026)
**Question.**        eight engine files (script, actor, input, screen, scene, talktext, dialog, music) could not be run by the harness. How do we run them without writing a stand-in for the engine class?
**What we did.**     found that ScummVM's own headless backend (`backends/platform/null/null.cpp`, used by its unit tests) gives a working system, so the REAL, unchanged `CometEngine` can run in the harness: `re/port_tests/build_h2.sh` links all engine files and the ScummVM libraries into a second runner (`port_h2`); `src/h2/` holds the fixture and generated stand-ins for libraries no test calls (FreeType, libpng, libjpeg, fribidi, SDL_net, RetroWave, plugin managers); flags now include `-DHAVE_CONFIG_H` (the first attempt crashed because the system object had another layout without it) and both build scripts rebuild everything when flags change. First kind: `text3`, the engine's `Screen::drawText3` against the original block routine `1b34:03c2`, font loaded by the engine's own resource manager from `RES.PAK`, 1,500 cases.
**What we learned.** centred 600/600, left aligned 300/300, centred with width-0 glyphs 300/300 identical to the original; left aligned with the original's stale stack word 0: 0/300 (the original draws nothing, the engine always draws; the dialog choice list is the only caller: a design decision). Test-setup lessons: (1) the first expectation differed because the original's font routine patches its own code on first use, fixed by warming it up like the game does, and the generator now checks every expectation against the validated model; (2) one mutant (a space counts 2 in the text width) was NOT noticed, because the real text has no glyph of width 0: a dedicated group with control codes was added and the mutant is now caught. Nothing in the engine changed in this step; all H1 results are unchanged after the flag change.
**Not certain.**     one kind only; a test builds the parts of the engine it needs (screen, resource manager) itself, not the full `run()`; the null backend has no real graphics or sound; the harness still uses one compiler.

---

## Step 50: P027 and P028, script operand rules, run through the real engine (27 Nov 2026)
**Question.**        two script commands read their operands differently from the original (P027: op 0x11 offsets are signed bytes; P028: op 0x61 tests the script's owner, not the hero). Reproduce on the real engine, fix, prove.
**What we did.**     new H2 kind `scriptop` (`src/h2/kind_scriptop.cpp`, `gen/gen_scriptop.py`): random game states run by the original interpreter in Unicorn (Step 33 tools), the same state copied into the real engine's actors, scene floor table and a script object, and the engine's own handler called. 1,500 states per op. Engine: two one-line fixes in `script.cpp` (working tree, not staged: the music fix is still staged and waiting). Five mutants (unsigned x, unsigned y, hero instead of owner, left clamp, proximity box).
**What we learned.** before the fixes: op 0x11 473/1,500 identical, op 0x61 1,035/1,500; after: 3,000/3,000. The engine's clamp (`superFilterWalkDestXY`) and its rectangle test (`isActorNearActor`) also agree with the original on these states. All five mutants are caught. P027 and P028 -> verified.
**Not certain.**     states are random (not game replays); only the destination of op 0x11 and the branch of op 0x61 are compared, not the walk itself or the yield; the engine's `startWalking` early return when the actor is already at the target is not compared (those cases are dropped).

---

## Step 51: P012, P013, P014: lines, clip window and rectangles in the engine (27 Nov 2026)
**Question.**        the engine's lines, pixels, horizontal lines and rectangles differ from the original's (rounding of lines, the actor clip window ignored, one-pixel rectangles filled); fix them and prove the fix against the original.
**What we did.**     engine, in dependency order (working tree, not committed): P013 `putPixel` / `hLine` honour the window; P012 `drawLine` ported from the original routine (contract `rasterisers.md`); P014 strict `fillRect`, `frameRect` as the original's four lines, corner sorting moved into `drawRectangle`. Test: the H1 draw cases (original in Unicorn), with sorted corners for fills (the handler sorts), a new `edge` group at the window boundaries, 8 mutants (the old `draw_plot` script re-aimed at the new code; 5 new). The saved P005 patch was applied temporarily on top and reversed (file restored byte for byte): with it all 2,822 drawing and 2,382 bitmap cases are identical.
**What we learned.** before / after, fully on screen and windowed: lines 32/100, 9/200 -> 100/100, 200/200; pixel 86/200 windowed -> 200/200; horizontal line 61/200 -> 200/200; fill 27/100, 12/200 -> 100/100, 200/200; outline 15/200 windowed -> 200/200; all boundary cases identical. The question left open in P014 is answered by the original: degenerate rectangles draw nothing. Two test lessons: (1) a mutant on the window edge survived the random cases, so a boundary group was added; (2) in that group two cases shared an id, the results were matched to the wrong expectations and the first all-identical result was meaningless: found because the surviving mutant still had no explanation, generators now refuse duplicate ids. One side effect of the window-aware pixel / hline: a windowed polygon that reads stale edge-table rows (parked P005) now draws garbage inside the window instead of one pixel; with the P005 patch it is identical.
**Not certain.**     the journal book (the place the 'holes' comment is about) was not drawn and compared; the GUI uses of these primitives are not run; the polygon rows stay parked.

---

## Step 52: does the drawing fix change anything in the real game? (27 Nov 2026)
**Question.**        the user asked whether P012 to P014 are 'overly defensive' fixes that change nothing in the game. The worklist numbers were measured on random lines.
**What we did.**     `gen/gen_realdraw.py` walks all 615 sprite files of the CD, collects every line the draw commands ask for (polylines, polygon outlines) and every rectangle, runs each distinct line vector through the original routine in Unicorn, then through the committed engine (`mutants/graphics_head.py` writes the HEAD file as an alternative object, not a mutant) and the changed engine; `gen/compare_real.py` weights each shape by how often it occurs.
**What we learned.** the committed engine draws 19,771 of the 112,566 real line segments (17.6 %, 886 of 5,580 shapes) differently from the original; the changed engine 0. Of 3,012 rectangle commands only 10 are degenerate. So the line port changes real pixels in about one of six lines (a one-pixel difference along an edge, not gameplay); the rectangle change touches 0.3 % of rectangles. The window change (P013) is not measured on real data.
**Not certain.**     lines were drawn from the screen centre (rounding depends on the vector, not the position); lines longer than 150 x 90 were left out (1,045); the visual size of the differences was not looked at.

---

## Step 53: P034 to P037, the input and player fixes, run through the real engine (27 Nov 2026)
**Question.**        four rows of the worklist (the next ones in its recommended order) say the engine's input layer differs from the original's player controller: mouse direction from the player's y instead of y - 14 (P034), only the last arrow key counts (P035), the script click flag is true almost always (P036), the portrait mouth animation is 0..2 instead of 1..3 (P037). Reproduce on the real engine, fix, prove.
**What we did.**     two new H2 kinds. `playerin` (`gen/gen_playerin.py`, `src/h2/kind_playerin.cpp`): 3,000 game-tick states; the original side is the REAL controller `168f:2100` in Unicorn, the key bits come from the model of the real keyboard interrupt (key sequences of presses and releases, CD key table), the engine side gets the same sequence as key and mouse events and runs its three tick calls. `portrait` (`gen/gen_portrait.py`, `src/h2/kind_portrait.cpp`): 264 start states of the mouth-animation choice, real `168f:12f1` with 40 seeds each against 400 engine draws. Engine (working tree, not staged): `input.cpp` (arrow bits OR-ed; steering decided on the walk direction the keys give; mouse measured from y - 14; direction maths ported with the original's 16-bit signed / unsigned mix; `isButtonPressed` Enter or button on the CD), `talktext.cpp` (rand(3) + 1; pause counter ended by 1 in voice-over modes and by 10 in mode 0). Seven mutants for the first kind, five for the second.
**What we learned.** before: 1,279 of 3,000 states identical, after 3,000/3,000; portrait 240/264 before, 264/264 after; all 12 mutants caught. Two findings the rows did not list: (1) with the keys giving no direction (left + right, up + down, three keys) the original reads the mouse again; the engine tested the raw key bits and did not; (2) the original's direction test mixes signed differences with unsigned distances, so a player standing above y = 14 (two of the 257 real walk areas reach y = 0) gets a huge distance and no direction: 19 of the 3,000 states hit it, the first port of the simple formula missed them and the test found them. Also: in a voice-over mode the original's pause counter is never ended by the value 10 (the engine did), reachable only after switching the voice mode in the options while a pause runs.
**Not certain.**     the controller's actor part (turning, starting to walk) is not compared; the floppy keeps its old click clause because its executable is unread; the portrait test compares which outcomes are possible, not how often (the two random generators differ); the sprite used for the portrait test has one-frame mouth animations, set up so the decision always runs; no game play was replayed.

---

## Step 54: the floppy program unpacked (27 Nov 2026)
**Question.**        the floppy version's game program was never read: it sits behind `SHADOW.COM` / `TATOU.COM` / `CTUS.CC1`. The engine's floppy branches (what a click is without a mouse, timing, sound) rest on a guess until we can read it. Get the program out.
**What we did.**     (1) read the launcher chain: `SHADOW.COM` starts `TATOU.COM`, which reads `CONFIG.TAT`, then loads `INFO.CC1` (the menu program shown at start) and, for the game, `CTUS.CC1`. (2) ran `TATOU.COM` in Unicorn on a small DOS (`re/tools/emu_tatou.py`: files, memory blocks, child process records, keyboard and video calls logged) until it had loaded and unpacked `INFO.CC1`; profiling that run found the unpacking routine inside `TATOU.COM`. (3) read that routine and wrote an independent unpacker, `re/tools/cc1.py`, from the assembly. Format: a `.CC1` is an archive (u16 count, then offsets, then per entry two big-endian sizes and the data); the data is a series of blocks, each with a table of n symbol pairs (A = B + C) and coded bytes; a byte is expanded through the pair with the highest index below the one that called for it, so a pair can only use pairs numbered lower than itself. (4) unpacked everything: `INFO.CC1` entry 0 is a 34,668-byte program, `CTUS.CC1` entry 0 is a 96,828-byte MZ program (`re/floppy/SHADOW.EXE`, ignored by git: game code), entries 1 to 9 are the sound drivers.
**What we learned.** the decoder gives exactly the sizes the entry headers state for all 11 entries. Against the real loader: the unpacked `INFO` program in the emulator's memory equals the decoder's output byte for byte in the first 29,032 bytes (everything up to the program's own variables, which it has changed by then), except words the loader relocates. The floppy program is a proper MZ executable like the CD one (Turbo C start, 96 KB against 135 KB, 1,073 relocations against 1,661, same stack size). Eight of the nine drivers are byte-identical to the CD's `ADLIBM.COM`, `DRV_SB.COM`, `DRV_VM.COM`, `DRV_SS.COM`, `DRV_LP.COM`, `DRV_BZ.COM`, `DRV_SMP.COM`, `DRV_SBD.COM`; entry 1 (432 bytes) has no CD counterpart (not looked at). So the floppy sound drivers need no new reading.
**Not certain.**     the decoder was checked on `INFO.CC1` against the real loader and on all 11 entries by size and structure, not against the real loader for `CTUS.CC1` entry 0 (the game program was not run); `TATOU.COM`'s other jobs (install mode, disc-change prompts from `CONFIG.TAT`, the menu) are not read; the floppy program has not been loaded in Ghidra yet. Next: you load `re/floppy/SHADOW.EXE` in Ghidra (MZ loader, x86:LE:16:Real Mode), then match its functions to the CD ledger by byte patterns and read the player controller first.

---

## Step 55: matching the floppy program to the CD one, and what its controller really does (27 Nov 2026)
**Question.**        with the floppy program unpacked and open in Ghidra, what does its player controller do, and what should the engine's floppy branch (click flag, keys) be?
**What we did.**     `re/tools/floppy_match.py` compares every CD ledger function to the floppy image by SKELETON (instructions with all numbers replaced, so moved data and call targets do not matter): of 721 CD functions, 258 have an identical skeleton, 193 are similar, 270 found no candidate (`re/floppy_match.txt`, `.json`; floppy addresses there are linear image offsets, Ghidra's are segment:offset with the segments listed in Ghidra). The floppy build has the same modules in other segments (CD `168f` is `13f2`, CD `223e` is `1e23`, depth list, tick, keyboard ISR all recognised). Read in Ghidra (disassembly only, nothing run): the floppy game tick `13f2:2003` (same order as the CD tick), the floppy player controller `13f2:1e9c`, the floppy keyboard ISR `1e23:01ce` with its handler table, and the key table that sits in its code segment.
**What we learned.** (1) The floppy controller has NO mouse code at all (no cursor calls, no steering by mouse). It does: keys := DS:41C4; walk direction := table[keys & 15]; lock test as on the CD; the 'action' bit is keys & 0x80; the click flag (script variable 32) := 1 if the last key was Enter (scan 0x1C) OR the 0x80 bit is set, else 0. So on the floppy a script sees a click when Enter is pressed or the 0x80 key is held, never because an arrow is held (the engine's arrow clause for the floppy is not in the original). (2) Which key sets 0x80: the floppy's key table was never cleared (the CD clears it and installs four arrows; the floppy's install routine has no caller): type-2 entries set the game direction bits, so Up 1, Down 2, Left 4, Right 8, and the numpad diagonals Home 5, PgUp 9, End 6, PgDn 10 combine two bits; space (scan 0x39) is 0x5090 = direction word with the 0x80 bit; Ctrl, Shift, Alt are modifier flags; keypad Ins / Del (0x52 / 0x53) are type-4 'button' entries; a few odd entries (scans 0x29, 0x2B, 0x4A, 0x4E, 0x77, 0x79 to 0x7E) are also mapped. This is the table Step 30 found as 'stale bytes' in the CD exe: on the CD it is dead, on the floppy it is live. (3) So the Step 28 / 29 reading 'space = 0x80' was wrong for the CD and right for the floppy.
**Not certain.**     read, not run: the floppy controller and ISR have not been executed in Unicorn against a model; the table was read at an offset inferred from the CD module (entries line up for modifiers and arrows, which supports it); the floppy keyboard-cursor (keys moving the pointer in menus) and the numpad Ins / Del button entries were not followed further; no engine change made yet. Planned engine change for the floppy branch: click flag := Enter or space held; arrows, diagonals as above; keep no mouse. Next: run the floppy controller (`13f2:1e9c`) and ISR in Unicorn (the emu_raster Real class takes any MZ path) with a model, then change `input.cpp` and add a floppy group to kind `playerin`.

---

## Step 56: floppy against CD, a full comparison (27 Nov 2026)
**Question.**        before reading the floppy program routine by routine, what exactly differs from the CD (extra scenes, sound, code)?
**What we did.**     three tools. `tools/floppy_compare_data.py`: files, archive entries by decoded content, scene records, language files, saves (`floppy_compare_data.txt`). `tools/floppy_functions.py` + `tools/floppy_compare_code.py`: the floppy function list and sizes read from Ghidra over its local HTTP port (read-only), then CD and floppy functions paired by instruction skeleton, plus the all-offset search of Step 55 (`floppy_compare_code.txt/.json`). Script differences measured by parsing both installs' `R0n.CC4` with the CD parser. Strings of both executables compared. Result written as `re/FLOPPY_ANALYSIS.md`.
**What we learned.** the floppy is an earlier build of the same engine: nine chapters instead of ten (no chapter 9, the CD's added 10 scenes), same scene counts in chapters 0 to 8, one language (Spanish) in an older 8-table text layout, no spoken dialogue, 7 songs against 15, 30 samples against 94, a single-bundle `RES.PAK`, a different save file (`INIT` header, `c:ctu0.sav`). Of the 314 shared scene scripts 72 are identical; the CD adds about 870 sample plays, 570 music commands and 470 extra sleeps. Code: of the CD's game functions 229 match the floppy exactly (by skeleton), 150 nearly, 85 partly, 167 have no match (voice, EMS, CD audio, hardware detection, mouse, and the menu / puzzle / frame-flip code, which is built differently). Floppy-only: `PRO.TEK` sprite, one song, one sample, 41 functions, debug strings.
**Not certain.**     'no match' means missing or rewritten, not proven CD-only; Ghidra's floppy function list is auto-analysis (opcode handlers are not functions); the script comparison mixes real changes with moved jump targets, so only whole-opcode counts are quoted; walk areas, exits and hotspots were not compared separately; nothing floppy was run. Suggested reading order is in section 6 of the document.

---

## Step 57: first floppy reading: key dispatch, map gate, main menu, options, pacing (27 Nov 2026)
**Question.**        start the floppy reading of the screens the player touches and find where the floppy really differs.
**What we did.**     new tool `tools/dis_exe.py` (disassemble a stretch of either program by Ghidra-style address). Paired each floppy menu-module function with its closest CD function (`108b` = CD `112a`, same order), then read in Ghidra and by disassembly: key dispatcher `108b:2977`, map gate `108b:2547`, main menu `108b:13f5`, options screen `108b:113f` and its drawing `108b:0e2f`, pacing `13f2:1fa3` and the timer hook `1dcd:0001`. Results in section 8 of `re/FLOPPY_ANALYSIS.md`.
**What we learned.** same keys and same map-gate scene ranges as the CD (so the engine's range fix serves both); the floppy has no code word and no right-click-as-Tab; the main menu has the same four entries; the options screen has six rows (music, sample, a 3-position row, speed 0 to 15 with default 13, a save drive letter, language) and no voice mode. **The floppy's pacing is not the CD's:** an adaptive regulator that compares a measured frame rate with the speed row and lengthens or shortens a delay loop, so the CD's speed table (and the P007 / P008 numbers, decision D11) do not apply to the floppy.
**Not certain.**     everything here is read, nothing run; the unit of the measured frame rate and the floppy's timer rate are not settled (the hook copies a counter on every timer interrupt, the install site was not found); the 3-position row and the second counter written at `2084:000b` were not identified; the save and load screens, puzzle, frame flip and start-up are not read. Next: run the pacing routine and the timer hook in Unicorn to settle the speed, then the save and load screens and the file format.

---

## Step 58: the floppy pacing run and settled (27 Nov 2026)
**Question.**        Step 57 found that the floppy paces differently from the CD (a regulator, not a fixed wait) and left the units open. What rate does the floppy actually run at?
**What we did.**     read the floppy timer module (`1e62`: timer divisor `DS:4192` = 19,886, the same 60.0011 Hz as the CD; its interrupt adds one to `DS:0190`), the frame-rate hook (`1dc6:000e`, installed with period 60 by the call `push 0x3c; lcall 1dc6:000e` at start-up; chains the timer interrupt and every 60th one copies the frame counter `DS:41E0` into `DS:4180` and clears it), the present routine `2071:0111` (waits for the start of one vertical retrace through `2071:00e8`, copies the screen, counts a frame) and the pacing routine `13f2:1fa3`. Wrote `tools/emu_floppy_pace.py`: the real `13f2:1fa3` in Unicorn (floppy program loaded with its relocations, the retrace wait stubbed and counted) against a model from the assembly on 3,000 random states, then a closed-loop simulation of the regulator for every speed row.
**What we learned.** the real routine equals the model on 3,000 of 3,000 states (compared: new delay, last measured value, number of retrace waits); a deliberately wrong model (delay never grows) differs on 532 of 1,500 states. The speed row is a TARGET FRAME RATE; with a retrace of 70.086 Hz and a fast machine the game ticks per second for rows 0 to 15 are 2.0, 2.8, 3.9, 4.7, 5.8, 6.4, 7.0, 7.8, 8.8, 8.8, 10.0, 11.7, 11.7, 13.9, 14.0, 14.0; the default 13 gives about 14 a second. That matches the roughly 14 a second measured on the CD in DOSBox (Step 47) and the CD speed 0 (15), so the port's default of about 14 to 15 ticks a second is right for both versions; the floppy simply has more slow settings and no fast ones.
**Not certain.**     the simulation assumes a machine fast enough that game logic takes no time and 70.086 Hz retraces (DOSBox-like); on a real 1992 PC logic time adds waits and the regulator adapts (the real routine is verified, the machine model is an assumption); that the present routine runs exactly once per game tick was read, not run; the 3-position options row and what `2084:000b`-area second counter increment is were not identified; where the speed row initial value 13 is overwritten (config, start-up) was not looked for.

---

## Step 59: the floppy save and load screens and the save file (27 Nov 2026)
**Question.**        how do the floppy's save and load screens and its save file differ from the CD's?
**What we did.**     read the floppy slot scan `108b:04c6`, save screen `108b:093f`, load screen `108b:0b48`, name editor `108b:06b4` (key table `DS:00B4`), state writer and reader `1a52:07c3` / `1a52:0696` and the scrambler `1a52:0458`, and compared them with the CD's `112a:0716`, `0cac`, `109f`, `1dbc:0a37`, `08f6`, `06ab`. Wrote `tools/floppy_sav.py` (decoder of the floppy layout) and decoded the real floppy `INIT.SAV` and compared its state with the CD's `INIT.SAV`. Results in section 9 of `re/FLOPPY_ANALYSIS.md`.
**What we learned.** the floppy save is name (30) + block (30) + state (3,900 bytes, scrambled the same way) = 3,960 bytes, with no `NED` signature (any existing file counts as a save); the drive letter is an option (default C) and the files are `ctu0.sav` to `ctu9.sav` in the current directory; `Init.sav` is the starting state, opened by the load screen when no save exists and the title flag is set; the language is part of the saved block. The floppy `INIT.SAV` decodes to chapter 0, scene 0, volumes 127, speed row 13: the layout reading holds. Against the CD's start state 3,651 of 3,900 bytes are equal at the same offsets (166 words differ, a few blocks shifted by 6 to 45 bytes). Screens behave like the CD's (10 slots, same keys), with a 26-letter name editor.
**Not certain.**     read, not run (the save and load routines were not executed in Unicorn); which game variables the 250 differing bytes and the shifted blocks are was not worked out; the name editor's special keys (backspace, space, length limit) were not followed in detail; the block's fields other than the language were not identified.

---

## Step 60: the floppy puzzle, and the copy protection it sits next to (27 Nov 2026)
**Question.**        how does the floppy's sliding puzzle differ from the CD's, and what is the floppy-only code (`139a`) the main loop calls?
**What we did.**     read the floppy puzzle screen `132c:0566`, its slide routines `132c:004f` / `132c:0290`, draw routines `132c:0005` / `132c:04d9`, the solved test `132c:0473`, the floppy main loop `1052:01a8` (where the puzzle and the other screen are called) and `139a:003c` / `139a:0284` / `139a:000b`; decoded the texts it shows (`S.CC4` table 2 entries 0x25 to 0x27); compared the two start boards byte for byte (`DS:0334` against the CD's `DS:09EC`). Results in section 10 of `re/FLOPPY_ANALYSIS.md`.
**What we learned.** the puzzle is the same game, keyboard-only, with the identical start board; the floppy notices the win in the frame after the last slide (the CD at the next input, row P055), has no slide sound, and no mouse. `139a:0284` is a **manual-based copy protection** ("Encuentra la plaza: <letter> <number>", two rounds of a 3 x 3 grid of constellation pictures from the floppy-only `PRO.TEK`, three wrong tries end the game), run by the main loop before play. The CD has the same code (`14ce:0aed`, `14ce:0d6a`) but never calls it: Step 35's 'second puzzle, dead' was this protection screen.
**Not certain.**     read, not run; what exactly the map reference selects (the pictures of the sheet against the manual's chart) was not worked out and cannot be without the manual; `13f2:0240` (the failure path) was assumed to end the program, not read.
**Port note.**       a floppy build should skip the protection; the engine's current puzzle ending (right after the slide) is the floppy's behaviour.

---

## Step 61: the floppy frame flip, and two corrections (27 Nov 2026)
**Question.**        how does the floppy's end-of-tick routine differ from the CD's `1b34:0003`?
**What we did.**     read the floppy flip `1829:0006` (found as the call just before the energy counter in the floppy tick `13f2:2003`) and compared it step by step with the CD contract (`contracts/end_of_tick.md`); checked which callees match the CD ones.
**What we learned.** same order and same effects (sparks, lightning, noise rectangle, black fill, dissolve, fades, 2x / 3x / 4x zoom); the floppy lacks the CD's special palette swaps for chapters 9, 5 and 0 and the cursor hide / show around dissolve, fade and zoom. The plain present (`1bc4:0159`) copies the screen and counts a frame **without waiting for a retrace**.
**Corrections.**    (1) **Step 58**: because the tick's present does not wait, a floppy game tick waits `delay` retraces, not `delay + 1`; `tools/emu_floppy_pace.py` corrected and rerun (real routine still 3,000 of 3,000; the speed table changed at rows 9 and 10 (10.0 instead of 8.8) and 13 (13.8): 2.0, 2.8, 3.9, 4.7, 5.8, 6.4, 7.0, 7.8, 8.8, 10.0, 10.0, 11.7, 11.7, 13.8, 14.0, 14.0; the default is still about 14 a second). (2) **Step 56**: the floppy was compiled for the 80186 and the CD for the 8086 (`push imm`, `leave`, `imul r,r,imm`, shifts by a count), which made many same-logic functions look different. New `tools/skel.py` normalises those forms; the counts for the CD's 631 game functions are now 360 same, 72 tweaked, 59 changed, 140 absent (before: 229, 150, 85, 167). `re/FLOPPY_ANALYSIS.md` updated; new `tools/floppy_merge.py` combines the two passes.
**Not certain.**     read, not run; where the floppy sets the chapter 5 and 0 palettes was not found; the fade routines were only seen to differ in instruction forms, not compared step by step.

---

## Step 62: floppy music and sound (27 Nov 2026)
**Question.**        how does the floppy play music and sound compared with the CD?
**What we did.**     paired the CD music and sound functions with the floppy's (`1d54` / `234f` / `1fb1` against `19f0` / `1e07` / `1b71`), read the floppy set-volume, stop, play and jingle routines (`19f0:0000`, `0018`, `0057`, `00dc`), diffed the driver init, shutdown and sample op, compared `MUS.PAK` and `SMP.PAK` entry by entry (hash, index), counted and compared the script music, sample and jingle ops (`R0n.CC4` parsed with the CD parser). Results in section 12 of `re/FLOPPY_ANALYSIS.md`.
**What we learned.** the sound machinery is the same (identical drivers and wrappers, same commands, same 60 Hz tick, hook slot written directly instead of through the timer module), so the faithful-music limit (voices 6 to 8) applies to the floppy too. The content differs: 7 songs against 15, and **song numbers 4 and 5 mean different music** (floppy 4 is floppy-only, floppy 5 is the CD's 13); scripts have 105 music commands in 81 scenes against 641 in 218, with the CD often issuing several in a row where the floppy plays one; 27 of the floppy's 30 samples are at the same index as identical CD samples (19, 20, 28 differ); sample plays 141 against 1,005.
**Not certain.**     read, not run; which floppy songs are melodic was not checked; the CD's multi-command music sequences were not decoded (probably conditional); the extra code in the CD's sample op was only seen as a diff.
**Port note.**       nothing to change for the floppy's music path; a floppy build must tolerate fewer songs and samples.

---

## Step 63: floppy start-up and main loop (27 Nov 2026)
**Question.**        what does the floppy do from the first instruction to the game loop, and what from the CD's much larger start-up is missing?
**What we did.**     read the floppy init `1052:000d`, resources `1052:00b2`, main routine `1052:01a8`, video init `2094:000b`, the shutdown `13f2:0240` and the default-drive routine `2132:0029`; looked for what writes the configuration pointer (`TATOU.COM` sets interrupt vector 0x97, byte layout checked against `CONFIG.TAT`); compared with the CD main-loop contract (`step35_tick_main.md`, `1062_09d4.md`). Results in section 13 of `re/FLOPPY_ANALYSIS.md`; section 6 now lists the reading status.
**What we learned.** configuration (language, sound flag) comes from the launcher through vector 0x97 instead of a config file and hardware menus; the floppy has no CD, EMS, video-card, joystick or memory-check code; the save drive is the current drive; the first scene is chapter 5 scene 0 (the CD starts at chapter 9); the intro loop is the CD's minus the chapter-0 exit rule; after the intro comes the copy protection and then next scene 2; the main loop is the CD's step for step (palette swaps included), and the "open menu" flag runs the load screen until a game loads.
**Not certain.**     read, not run; the only other writer of the intro-done flag and of the open-menu flag (script ops) was not located in the floppy; `DS:23CE` is written and never read; the installer `INFO.CC1` was not read; the exact meaning of the 3-position options row is still open.

---

## Step 64: the floppy verb popup (27 Nov 2026)
**Question.**        how does the floppy's verb popup differ from the CD's?
**What we did.**     read the floppy popup `108b:1e74` (disassembly; the decompiler failed), its two jump tables (keys `0x1C..0x26`, verbs 0 to 6) and the verb bar redraw `108b:0303`, and compared them with the CD contract (`contracts/input_layer.md`, `112a:2e01`, `112a:04c7`). Result in section 14 of `re/FLOPPY_ANALYSIS.md` (the closing section is now 15).
**What we learned.** same layout and logic, keyboard only: Tab opens it, left / right move the highlighted verb with wrap, Enter acts, Esc leaves, T / G / L set the flags and close, U / O / I / D act and close when the opened screen returns non-zero. **The seventh-but-one verb differs: the floppy has the journal (I) where the CD has the map (M).** No mouse, no cursor handling, no sample stop. The redraw of a no-longer-present item drops the selection (the CD reselects or hangs). The stale-argument quirk of the key branches is in both.
**Not certain.**     read, not run; the exact picture shown for verb 5 (journal or map icon) was not looked at; the return value of the popup (the last callee's AX) was not traced.

---

## Step 65: floppy script commands, dialogue text and choice menu (27 Nov 2026)
**Question.**        do the floppy's script commands, text and choice menu behave like the CD's?
**What we did.**     new `tools/floppy_opcodes.py`: read the 104-slot handler tables of both programs (CD `DS:43B8`, floppy `DS:38A6`, found from the floppy interpreter `15fe:21df`), cut each handler at the next known function start and compared the normalised skeletons slot by slot (`floppy_opcodes.txt`); looked at the few real differences. Read the floppy text tick `1829:07c5` / `06f6`, the choice-menu handler `15fe:0b52`, update `1829:06a5`, drawing `1829:0522` and the dismiss / accept routine `13f2:1de3`, against `contracts/menu_speech.md`. Results in section 15 of `re/FLOPPY_ANALYSIS.md` (the closing section is now 16).
**What we learned.** 73 of 104 slots are identical, 23 differ only in instruction forms, 7 are the same dead hang slots, so the command set and operand layouts are the same; real differences are the sample commands (CD adds voice checks) and small voice-related changes in the choice-menu, say and text-table commands. The floppy text and menu code is the CD's with voice and mouse removed: no voice-mode switch, keys only (up, down, Enter), the same colour animation and layout, no hit boxes, no lettered voice menu; Enter in text shortens the duration only after the first three ticks.
**Not certain.**     handlers compared by skeleton, not run; slot 0x05 showed a boundary artefact (checked by hand, same logic); the one-store difference in command 0x36 and the call missing in 0x60 were not followed to their targets.

---

## Step 66: floppy scene data against the CD (27 Nov 2026)
**Question.**        do the floppy's rooms (walk areas, exits, blocking rectangles, hot spots) and scene scripts match the CD's, beyond sound?
**What we did.**     new `tools/floppy_compare_scenes.py` (geometry per scene from `scene_geom.py`, script position ignored, `floppy_compare_scenes.txt`); compared the command sequences per scene with the sound, music, random, sleep, flow and owner commands removed; dumped scene (0,13) of both versions side by side. Results in section 16 of `re/FLOPPY_ANALYSIS.md` (closing section now 17).
**What we learned.** geometry is identical in 312 of the 314 shared scenes (the two exceptions are three floppy-only click rectangles in scenes (1,7) and (2,18)); the game logic is identical in 249 of 314 scenes and differs slightly in 65 (the CD adds actor housekeeping and fades; the floppy has a few more walk, exit and player-control commands). What the CD adds everywhere is sound effects and **a random music selector script per scene** (a started script that draws a random number and picks one of several tracks), which explains the CD's extra random / if / sleep / start-script commands and its several music commands in a row; the floppy plays one fixed track.
**Not certain.**     static scan (every conditional branch counts); the 65 differing scenes and the three floppy-only rectangles were not read in context; the full list of the 65 differing scenes with the commands that differ is `re/floppy_scene_logic_diff.txt`.
**Port note.**       the floppy build can share the CD's scene logic.

---

## Step 67: floppy-only functions, inventory, journal and the quit question (27 Nov 2026)
**Question.**        what are the 34 floppy functions with no CD counterpart, and how do the floppy inventory and journal behave?
**What we did.**     listed `floppy_only` from the code comparison and sorted them: 22 are the floppy's own versions of routines already read; decompiled the rest (`108b:1bb5` inventory, `108b:18b9` journal, `1a52:015e` quit question, `108b:2754` and `108b:266a`, `1e85:0005`, `1e76:0002`, `19f0:0122`, `1b83:036d`), checked who calls them and the unreferenced debug strings, and checked the exit routine matches (`1a52:048b` against `1dbc:06e0`). Results in section 17 of `re/FLOPPY_ANALYSIS.md`; section 6 now shows what is read; the closing section is 18.
**What we learned.** inventory and journal are the CD's screens without the mouse (the same 400,000-iteration key-repeat busy loop); the quit question's yes key depends on the language (O, Y, S, J, O for languages 0 to 4) and any other key cancels, then a clean shutdown with the same random wipe as the CD and **no thank-you text**; the floppy contains a **dead variable editor** (reads `..\freg\vardef.txt`, shows and edits the story variables) plus a dead jingle-with-repeat and unreferenced debug strings (`Perso:%d Life:%d`, `.Life1=%d`, `NO MEMORY FREE !!`). The CD functions with no floppy match are all CD-only features or screens whose floppy versions are different routines described earlier.
**Not certain.**     read, not run; the quit question was cut off by the decompiler, the key list was read from the disassembly; the variable editor's callers were looked for by cross-reference only (a call through a pointer would not show).

---

## Step 68: the floppy worklist (27 Nov 2026)
**Question.**        turn the floppy analysis into an actionable list for the engine.
**What we did.**     wrote `re/FLOPPY_WORKLIST.md`: 38 rows (F001 to F038) in the format of `PORT_WORKLIST.md`, each with the finding (and its section in `FLOPPY_ANALYSIS.md`), what the engine does now **with the file and line where I looked**, the action, how to verify and a size. Checked the engine's floppy branches first (`isFloppy()` uses in `comet.cpp`, `comet_gui.cpp`, `dialog.cpp`, `input.cpp`, `talktext.cpp`, `shadow.cpp`), the engine's use of the UI text tables, and measured one fact for the list: the floppy scripts only use sample indices 0 to 29 of the 30 samples the floppy has. Counts: 10 rows `matches`, 22 `todo`, 2 gated by a decision, 4 `design`, none verified. Five decisions are listed (protection, speed model, original saves, odd key-table entries, language row).
**What we learned.** the engine already has most of the floppy path from the old comet engine (start at chapter 5 scene 0, the one-bundle resource load, no mouse, no voice mode, options rows); real gaps are the click flag (still the CD's old arrow clause) and the key table (no diagonals, no space bit), the verb popup (journal in place of the map), the quit question, the tick rate model, the Enter debounce in text, and the chapter 9 shortcut in the boot path.
**Not certain.**     the "engine now" cells are from reading a few places, not the whole engine; rows marked `matches` are matches by reading only; the rows for the options screen, the verb popup, the map screen, the choice menu and the first-scene palettes say what to read, not what the engine does.

---

## Step 69: floppy rig and the floppy input group, rows F011 / F012 (27 Nov 2026)
**Question.**        build the oracle for the floppy (rows F036 / F037) and use it on the first floppy rows: the click flag and the key table.
**What we did.**     `tools/floppy_rig.py`: the floppy program loaded with its relocations in Unicorn, far calls with word arguments, hardware interrupts with a scripted port 0x60, stubbed callees. First runs: the real floppy keyboard interrupt (`1e23:01ce`: arrows 1 2 4 8, space adds 0x80 and a button bit, Enter sets the last key and its release clears it, arrow releases do not) and the real controller (`13f2:1e9c`). `gen/gen_playerin_floppy.py` writes 3,000 cases (key sequences, lock mask, menu flag); `kind_playerin.cpp` got a `floppy` flag and the floppy key tokens. Engine (`input.cpp`, `input.h`, working tree): keypad 8 / 2 / 4 / 6 count as arrows (both versions: same scan codes); on the floppy Home, PgUp, End, PgDn (and keypad 7, 9, 1, 3) are two-bit diagonals and space is the action bit; a new "last key" that direction keys (and on the floppy space and the modifiers) do not replace, as in the original; the floppy click flag is Enter or space (not blocked, no menu); wait loops count a held space. Eight floppy mutants.
**What we learned.** before: 253 of 3,000 floppy states identical; after: 3,000 of 3,000; all 8 floppy mutants and the 7 CD mutants caught; CD input cases still 3,000 of 3,000, portrait 264 and script ops 3,000 unchanged. The last-key rule also corrects the CD (Enter held while an arrow is pressed). **Harness bug found:** `build_h2.sh` tracked only each object's own `.cpp`, so after the header change `input.h` the other objects kept the old class layout and cases crashed or gave garbage; it now rebuilds on any engine header change. Generator note: the floppy controller reads a copy of the last key made by the key dispatcher each loop (`DS:4BF8`), made by hand in the generator.
**Not certain.**     the odd key-table scans (decision D-F4) and the Ins / Del button keys are not modelled; the ISR's translation flag (`DS:41E2`, letters only) is left at 0; the actor part of the controller is stubbed, not compared; the engine's handling of held space in the GUI screens beyond the wait loops was not read.

---

## Step 70: floppy dismiss text, quit question and verb popup (rows F027, F022, F019) (27 Nov 2026)
**Question.**        run the three floppy rows against the real floppy routines, fix what differs.
**What we did.**     rig: `stub` can leave a value in AX and call a function, new `on(seg, off, fn)` hook. Three new H2 kinds, each with the original from the real floppy routine in Unicorn and the engine's own code on the other side. **dismiss**: `13f2:1de3` against `TalkText::stopText` (2,000 states). **quitkey**: `1a52:015e` (drawing stubbed, the key arriving where it waits) against a new `GuiMainMenu::isQuitYesKey` (200 combinations). **popup**: `108b:1e74` (screens, redraw, present stubbed; one frame of input) against two new static functions `GuiCommandBar::moveSelection` and `keyAction`, into which the popup's decisions were moved (560 combinations). Engine (working tree, not committed): `talktext.cpp` (debounce `<`), `comet_gui.cpp` / `comet_gui.h` (floppy quit question with the language's yes key and the original's box colours; popup helpers; verb 5 is the journal with key I on the floppy and the map with M on the CD; Tab leaves the popup on the CD only; a verb key stays highlighted). 15 new mutants.
**What we learned.** the engine cut the text one tick early (192 of 2,000 states: `<=` where the original has `<`); the popup test would have caught the selection-persistence bug (the engine did not keep the pressed verb highlighted: the mutant for it differs on 168 of 560); the quit question's yes key is language-dependent and only that key answers yes. Results: dismiss 2,000/2,000, quitkey 200/200, popup 560/560, all mutants caught; regression: playerin CD 3,000, playerin floppy 3,000, portrait 264, script ops 3,000.
**Not certain.**     the question box and its flow, the popup loop and drawing, and the screens it opens were written from the disassembly and not run; the Italian floppy yes key (O) is as the floppy code has it, the CD's contract says S, so the helper is floppy-only; the CD popup gets the same persistence and key rules from its contract (read, not run); the CD still quits at once (row P053).

---

## Step 71: floppy puzzle (row F023) (27 Nov 2026)
**Question.**        does the engine's floppy puzzle behave like the floppy's own loop `132c:0566`?
**What we did.**     read the loop and its slides in the floppy program; the engine's board rules and the per-frame decisions were moved into static functions (`GuiPuzzle::slideRowTiles`, `slideColumnTiles`, `isSolvedBoard`, `applyDirectionBits`, `enterAction`, `floppyFrameStep`) and run against the real floppy routines in Unicorn (new H2 kind `puzzle`, generator `gen_puzzle.py`, 5 mutants). `Input` gained `getLastKey`, `getKeyDirection` and `waitForButtonRelease`. The H2 fixture got virtual time and scripted key events.
**What we learned.** the engine differed in three ways (one key per frame instead of every held direction bit, no repeat while a key is held, no wait for Enter's release); fixed; 403 of 403 games identical, 5 of 5 mutants caught; the other H2 kinds unchanged (popup 560, quitkey 200, dismiss 2,000, portrait 264, playerin 3,000 and floppy 3,000, script ops 3,000; text3 shows its known 300 left_zero differences).
**Not certain.**     the loop itself, the finger drawing and the frame timing of the floppy puzzle are not run; the CD puzzle path was only refactored (slides moved into static helpers), checked by reading.

---

## Step 72: engine changes parked, analysis first (27 Nov 2026)
**Question.**        the engine fixes of Steps 62-71 went into the working tree without being asked for; the plan is to finish the floppy analysis first.
**What we did.**     saved the uncommitted diff of `engines/comet` as `re/pending_engine/floppy_engine_changes.patch`, restored the engine tree to its committed state, listed the changes by row in a new section of `FLOPPY_WORKLIST.md`, and took the tests that need the new functions (`popup`, `quitkey`, `puzzle`) out of the H2 build.
**What we learned.** the patch mixes floppy-only changes, shared behaviour and a refactor of the CD puzzle in the same files; they have to be separated when it is applied.
**Not certain.**     the floppy/CD split of each hunk was listed from memory; the status cells of F011, F012, F019, F022, F023 and F027 still say "verified", meaning verified with the patch applied.

---

## Step 73: floppy options screen (row F018) (27 Nov 2026)
**Question.**        what are the six rows of the floppy options screen, and what does the unidentified 3-position row do?
**What we did.**     read the options routine, its drawing, the language apply and the key release wait in the floppy program, found the readers of `DS:23DC` (Ghidra references) and read `1829:023b`; compared with the CD's options and text duration code and with the engine's options code. Nothing was run and the engine was not changed.
**What we learned.** the 3-position row is the text speed, stored as 2 minus the shown value, so the engine's gauge is mirrored for both versions (new CD row P089); the floppy text minimum is 50, the CD's 100 (new floppy row F039); the floppy waits for key release after every frame (one step per press); the engine writes the game speed to the text speed key (P090); the language row only moves to available languages. Written up as section 19 of `FLOPPY_ANALYSIS.md`.
**Not certain.**     everything is from the disassembly; the message `108b:037d(9)`, the drawing routine's other branches and the language loading in `13f2:0946` were not read; the mirrored direction needs a run of the CD options routine or a play test.

---

## Step 74: floppy map screen (row F024) (27 Nov 2026)
**Question.**        how does the floppy's map screen differ from the CD's and from the engine's floppy branch?
**What we did.**     read `108b:21a1` in the floppy program, took its three tables and the five story-variable numbers from the data segment, compared them with the engine's tables and with the CD routine `112a:32e2` and the existing rows P006 / P052. Nothing was run, the engine was not changed.
**What we learned.** the tables and the screen's logic equal the CD's; the floppy reads the same story variables 2 to 6 as the CD, while the engine's floppy branch reads 89, 114, 61 and 92 (a real engine error for the chapter change, scene shift and the special scene); cursor movement is per frame with held bits and test-then-step limits; rectangles are strict. Section 20 of `FLOPPY_ANALYSIS.md`.
**Not certain.**     the drawing, the saved-background copy and the text routines were read only as calls; the contents of the story variables during play were not checked; whether the engine's 89 / 114 / 61 / 92 came from some other mapping is unknown (they match nothing in the floppy's own code).

---

## Step 75: floppy choice menu (row F026) (27 Nov 2026)
**Question.**        does the engine's floppy choice menu behave like the floppy's?
**What we did.**     read the menu start handler `15fe:0b52`, the tick `1829:06a5`, the drawing `1829:0522`, the Enter handling `13f2:1de3` with its two callers in the main loop, and compared with `Dialog::start/update/drawTextBubbles`; read the initial colour data from the program image; scanned every 0x35 command in all floppy and CD scenes (script parser) for the intro text rule. Nothing was run and the engine was not changed.
**What we learned.** the engine matches in layout, colours, Up / Down and the unused intro bubble (201 of 201 floppy menus, 199 of 199 CD menus have the intro text equal to the first entry); the only difference is that the floppy waits for the Enter key to be released when it accepts a choice. Section 21 of `FLOPPY_ANALYSIS.md`.
**Not certain.**     the drawing helper routines (bubble `1829:0319`, text `1829:017c`) were read only as calls; the colour sequence and the selection were not run against the engine; the effect of the missing wait on the next script (click flag) was not played.

---

## Step 76: floppy palettes and the palette swaps (row F031) (27 Nov 2026)
**Question.**        where does the floppy get its palettes for the first scenes, and do the CD-only swaps run on it in the engine?
**What we did.**     read the floppy start-up's bundle pointers and the main loop's two swaps and the palette routine, compared with the CD main loop and the engine's `initAndLoadGlobalData`, `updateGame` and `cometMainLoop`; decoded the game and flash-back palettes from the floppy bundle and from the CD's `RES.PAK` and compared them byte for byte. Nothing was run and the engine was not changed.
**What we learned.** the floppy's palettes (bundle entries 5 and 6) equal the CD's entries 5 and 6; the intro palettes (7, 8) and chapter 9 / 5 / 0 swaps are CD-only and the engine already keeps them off the floppy; the flash-back swap is the same in both except that the floppy does not clear the screen first. Section 22 of `FLOPPY_ANALYSIS.md`; the earlier "set elsewhere (not read)" note in section 11 is answered.
**Not certain.**     the status byte `DS:009E` was read only in the main loop; the effect of the missing clear on screen is a one-frame guess; palette use in the floppy's title and installer screens was not looked at.

---

## Step 77: small floppy checks (rows F001, F003, F004, F005, F006, F007) (27 Nov 2026)
**Question.**        close the small rows: detection, chapter 9 leftovers, the resident resources, the text file, the language row, the music files.
**What we did.**     ran `scummvm --detect` on the floppy folder and checked the table checksums (ScummVM hashes the first 5,000 bytes); grepped the engine for module 9; matched the floppy bundle pointers to their users with data references in Ghidra and to the engine's indices; wrote kind `text` (the real engine's text loader on all 63 tables of the floppy and CD language files against `tools/text_cc4.py`) with a mutant; read the engine's options language row; compared the floppy and CD music files and parsed the 7 floppy songs with `tools/adlm.py`. `build_h2.sh mutants` can now build named mutants only. Engine untouched.
**What we learned.** detection and checksums are right; nothing chapter-9 runs on the floppy except through a user-set option; the seven bundle pieces are used as the engine assumes; all 15,181 strings decode identically (63 of 63 tables, mutant caught); the engine's language row is inert and starts on the wrong flag; five of the floppy's seven songs are the CD's bytes, one is the CD's other entry, one (`SHADOW5`) is the floppy's own and parses.
**Not certain.**     the sprite and font contents of the bundle were not compared with the original's decoded copies; the engine's music player was not run on the floppy-only song; the earlier popup, quit and puzzle test kinds are out of the H2 build while their engine changes are parked.

---

## Step 78: decisions D-F1 to D-F5 (27 Nov 2026)
**Question.**        the five open floppy decisions, answered by the user.
**What we did.**     asked; for D-F4 first measured what the odd key-table scans do by running each through the real key interrupt in the Unicorn rig (the user did not understand the question as written), then asked again in plain terms. Recorded in section 3 of `FLOPPY_WORKLIST.md` and in the affected rows.
**What we learned.** D-F1: implement the protection screen with a GUI option to disable (not skip); D-F2: fixed tick table, default row 13; D-F3: never import original saves; D-F4: map the four real keys (`` ` ``, `\`, keypad minus, keypad plus as up, left, down, right) and skip the six scans no PC keyboard sends (0x77 action, 0x79 to 0x7C the four directions, 0x7D / 0x7E buttons); D-F5: keep the language row, Spanish only with the Spanish flag.
**Not certain.**     the default of the protection option (on or off) is not decided; the protection screen was read (section 10) but not run, and its answer rule must be read fully before it is built.

*Correction (27 Nov 2026).* The project rule in `AGENTS.md` (greatest practical fidelity to the original) already decides several of these questions, so they should not have been put to the user as open choices, and two of my "recommended" options (skip the protection, fixed speed table, ignore the keys) were departures from it. After the user pointed this out: D-F1 stays (implement the screen, with an option), D-F2 is changed to porting the original regulator (the fixed table is only its expected result on a fast host), D-F4 and D-F5 follow the original as far as a PC can reproduce it. D-F3 (never import original saves) is the user's own call, since the rule does not decide it.

*Second correction (27 Nov 2026).* On D-F2 the user clarified the intent: the game speed must not depend on the CPU, so it is a fixed tick rate per speed row (the original regulator adapts to the machine's measured frame rate, which is exactly what the port should not copy). D-F2 is back to the fixed table, now as the user's own decision; the rates are the regulator's steady state on a fast machine.

---

## Step 79: the copy protection, read in full and run (row F010) (27 Nov 2026)
**Question.**        the port is to implement the protection screen (decision D-F1), so what exactly does it do, and what data does it need?
**What we did.**     read the whole routine and its drawing helper in the floppy program, found where the main routine calls it (after the intro, before the first playable scene), decoded its data from the floppy files (the symbol sheet and the star sprite are two entries of `A05.PAK`) and its three texts, then wrote a model of the algorithm in Python (`tools/protection_model.py`) and ran the real routine in Unicorn on 200 random games with the random numbers and the key presses scripted, comparing the result and every generated grid.
**What we learned.** the answer is not hidden anywhere: the routine picks a letter and number, puts that sheet cell in one random square of a 3 x 3 grid and fills the other squares with other cells (never the same one); the player needs the paper manual only to know which picture belongs to the reference. The first version of the model was wrong in one detail (the answer square also re-rolls on a collision, using up random numbers), and the real routine showed it. Written up as section 23 of `FLOPPY_ANALYSIS.md`.
**Not certain.**     the drawing (positions, colours, text widths, the fade) was read but not run; the default of the on / off option is not decided; the original generator's exact sequence is not reproduced (only its range), which does not matter for the behaviour.

---

## Step 80: captures of the real floppy game (row F038) (27 Nov 2026)
**Question.**        do the real game's screens and timing agree with what we read from the code?
**What we did.**     tried to run DOSBox-X ourselves, but macOS had not given the assistant permission to see or press keys, so the user recorded the game instead (an intro video, a walking video, and screenshots of the protection screen, a choice menu and the options screen). We pulled frames out of the videos with ffmpeg, counted how often the picture changes (`tools/video_ticks.py`), and compared pixel positions and colours in the screenshots with the palette and with the numbers read from the program.
**What we learned.** at the default speed the game updates every 5 screen refreshes, 14.02 times a second, exactly as the analysis said; the protection screen's selection frame sits exactly where the code puts it and uses the colours the code uses; the choice menu's two text colours and the options screen's six rows match. The real game also catches up in short bursts after pauses, which a fixed rate will not reproduce. Section 24 of `FLOPPY_ANALYSIS.md`.
**Not certain.**     nothing from the port was compared yet; the map and the puzzle were not captured; the user thinks this copy of the game may be cracked (the protection screen appears, but we have not seen what happens after a wrong answer).

*Note to Step 80 (27 Nov 2026).* The user reports that the copy protection let them in after three asks with random squares. The code we read ends the program after three wrong answers, so either it was luck (about 2 %), this copy is changed at run time (our copy of the game program is our own decoding and was not compared with what DOS runs), or our reading has a hole. A deliberate test (always the same wrong square, several tries) was asked for; until then the protection's failure path is "read and model-checked, contradicted by one observation".

*Second note to Step 80 (27 Nov 2026).* The user confirmed it is always possible to get in with random squares after three attempts. We looked for the reason: the game file `CTUS.CC1` carries a 2021 date (the other launcher files 1992 and 1993), so this copy was modified; but the call site, the protection routine and the exit chain in our decoding all read as original and the routine is the same as the CD's unused copy. Where the change sits is not known. The launcher `TATOU.COM` reads the game's exit code after it ends and might restart something; that was not followed up. The protection's specification stays the code we read.

---

## Step 81: first engine slice, the floppy input (rows F011 / F012) (27 Nov 2026)
**Question.**        start putting the parked engine changes back, one reviewable slice at a time, beginning with the keys.
**What we did.**     re-applied only the `input.cpp` / `input.h` part of the parked patch, took out the three helpers that only the puzzle needs, and added the floppy's second set of arrow keys (the user's decision D-F4). Extended the floppy input test with those four keys, rebuilt, re-ran both input groups and all their deliberately broken variants.
**What we learned.** the floppy input group is 3,000 of 3,000 identical to the real keyboard interrupt and controller (the new keys included), the CD input group is still 3,000 of 3,000, and all 16 mutants (a new one for the second arrow set among them) are caught. The engine tree now has two modified files, nothing committed.
**Not certain.**     the held-key behaviour in the real menus and loops was not played; only the input layer is tested.

---

## Step 82: second engine slice, text and dialogue (rows F027, F039, F026) (27 Nov 2026)
**Question.**        put back the text and dialogue changes: the dismiss debounce, the floppy's shorter text time, and the wait after a choice.
**What we did.**     re-applied the one-line dismiss fix from the parked patch; moved the display time rules of a text block into one function (`TalkText::textDuration`) so they can be tested, with the floppy minimum of 50 (the CD keeps 100); added a small wait for the Enter key's release after a choice is accepted on the floppy (the original does this in its dismiss routine). A new test (`textdur`) runs the real floppy measuring routine with scripted line widths against the function, 2,000 cases with three broken variants; the dismiss test was re-run.
**What we learned.** the dismiss test is now 2,000 of 2,000 identical (192 differed before), the display time test is 2,000 of 2,000 identical and all seven variants are caught; the other tests are unchanged. The user had already committed slice 1.
**Not certain.**     the wait after a choice is read from the disassembly and not tested; the three-line loop inside the text setup is unchanged and only read; the CD's display time was not run against the CD routine in this step.

---

## Step 83: third engine slice, the town map (row F024, with P006 and P052) (27 Nov 2026)
**Question.**        put back the map fixes: the wrong story variables on the floppy, the cursor movement, the strict place test.
**What we did.**     rewrote the town map around small functions (start position, the floppy's cursor step, which place is under the cursor, where a place leads, which story variables are read) and a separate floppy loop; the CD path keeps its mouse logic but shares the functions. A new test (`map`) runs the real floppy map routine on 600 scripted visits, with random values in every story variable except the five the map uses, and compares the cursor, the module and the scene. Five broken variants check the test.
**What we learned.** 600 of 600 visits identical on the first run, all 5 variants caught; the other tests unchanged. Along the way: the place under the cursor was only found when the cursor had moved, so Enter or a click without moving went to place 0, a bug on the CD path too; fixed because the original finds it every frame.
**Not certain.**     the drawing, the text and the loop's timing were not run; the Esc / Enter wiring inside the loop is read only; the CD map routine was not run, only read.

---

## Step 84: fourth engine slice, popup, quit question and puzzle (rows F019, F022, F023) (28 Nov 2026)
**Question.**        put back the three menu changes that were parked at the start of the engine work.
**What we did.**     applied the menu part of the parked patch (the verb popup's rules, the floppy quit question with its language-dependent yes key, and the puzzle's board rules and floppy loop), added the one helper the puzzle needs (waiting for Enter or space to be released), and put the three tests back in the build.
**What we learned.** all three tests give 100 % identical results against the real floppy routines (popup 560, quit key 200, puzzle 403) and all 15 deliberately broken variants are caught; the other tests are unchanged. The parked patch is now used up.
**Not certain.**     the popup loop, the quit question's box and the puzzle's drawing and frame timing were read from the disassembly and not run; the popup's wrap rule and the kept highlight were applied to the CD too by contract, which was read, not run.

---

## Step 85: a detailed guide to the engine code (28 Nov 2026)
**Question.**        the engine changes were hard to follow without knowing the code base; the first overview explains what the parts do, but not where things are in the code. Why now: every remaining slice is an engine change that has to be reviewed.
**What we did.**     read the engine on `shadow-adapt` (headers in full, the main loops, the tick, scene change, script interpreter, actor movement, input, the GUI dispatcher, the recent commits and the uncommitted puzzle change) and wrote `re/ENGINE_GUIDE.html`: ScummVM basics the engine relies on, a vocabulary table (module = chapter and the like), a file map, the start-up and tick step by step with function names, how scripts wait and resume, the three ranges of variable numbers, actor fields and the collision order, the resource chain, the input fields that are easy to confuse, each GUI page, the recurring shapes of the recent changes (floppy branches, logic pulled into static helpers so the test harness can call it, ordering fixes) and a table of the recent commits.
**What we learned.** the helpers pulled out of the menu loops exist because files that use the engine class cannot be linked into the harness; many functions declared in `comet.h` have no body (leftovers from before the code moved into the actor, input and text classes); the bottom-edge exit marker is drawn every tick, not only in debug.
**Not certain.**     the guide is a reading, nothing was run; names that are still unexplained in the code (`_value6`, the music fields) stay unexplained in the guide.

---

## Step 85: fifth engine slice, the options screen (rows F018 / F006, with P089 and P090) (28 Nov 2026)
**Question.**        bring the floppy options screen in line with the original: how the keys move through the six rows, what is stored, and what the language row does.
**What we did.**     gave the floppy its own options loop in the engine, with the key rules as a small function, the text speed stored the way the original stores it (the position on the gauge subtracted from 2), the language row limited to the installed language, the drive letter shown, and one step per key press. A new test runs the real floppy options routine on 800 scripted visits (with random language flags) and compares what ends up stored. Also fixed a one-line bug in the shared code: accepting the options wrote the game speed over the text speed.
**What we learned.** 800 of 800 visits identical, all 5 broken variants caught, every other test unchanged. The CD half of the text-speed question (P089) stays open: the CD's options screen has no text-speed gauge in the engine and the CD routine was only read.
**Not certain.**     the loop around the key rules, the drawing (including the drive letter's position) and the live volume were read and not run; the speed row's effect waits for the fixed tick rate (slice 6).

---

## Step 86: sixth engine slice, game pacing for both versions (rows F016 / F017, P007 / P008 / P062) (28 Nov 2026)
**Question.**        how fast should the game run in the port, in each version, if we follow what the original really does?
**What we did.**     for the CD we reused the timing set that had been parked in a stash: a game tick is a number of timer interrupts that depends on the speed setting (15, 20, 30 or 60 ticks a second), frames wait for the screen's refresh, the music ticks with the same timer. For the floppy we ran the original's frame-rate regulator itself (the real routine, in an emulator) in a loop with the two clocks and read off the tick length it settles to for each of the 16 speed rows. Both versions now start at the original's own default speed. The test for the timing arithmetic was extended to the floppy table and the defaults, and the refresh clock was changed from 70 to the measured 70.086 Hz.
**What we learned.** the CD formula and the floppy table are both tested against the real original routines (732 of 732, 10 broken variants caught). The real floppy recording agrees with the table at the default speed (every steady stretch is 5 refreshes, 14 ticks a second). The earlier choice of a slower default for the CD came from a DOSBox recording that is limited by the emulated CPU, not by the game's own timing, so it no longer applies.
**Not certain.**     the floppy rows other than the default were not seen in the real game (the table is the regulator's result); nothing was play-tested; the CD default of 8 (30 ticks a second) replaces the user's earlier decision D11 and needs their confirmation; the real game's catch-up bursts are not reproduced by design.

*Note to Step 86 (28 Nov 2026).* The user played the CD in ScummVM and found it substantially faster than DOSBox at the same slider position. The recorded intro in DOSBox shows the picture changing every 5 screen refreshes (14 a second) for most of the time, which is far below the 30 ticks a second the game's timer rule allows at the default speed. Either that DOSBox run was limited by the emulated CPU, or the game itself spends several refreshes per tick; the data to tell the two apart (the CD while walking, at several speeds and with different CPU settings) does not exist yet. The CD default was put back to 0 (decision D11) until it does; the floppy's default and table are unaffected (its regulator is the same for every CPU speed and the recording agrees with it).

*Second note to Step 86 (28 Nov 2026).* Decision by the user: if the CD's real rate is not fixed, both versions should be aligned. The CD's lowest speed (its default in the port) now has the same tick as the floppy's default, 5 screen refreshes (14 a second); the CD's higher speeds still follow the timer rule, which is only a ceiling. The user also noticed that the original (in DOSBox and on an old PC) seems to move slower for a while when a scene starts. That fits a frame that costs more while a scene's pictures and scripts are being set up (the CD's wait never catches up; the floppy's regulator corrects with a burst afterwards, as seen in the recording), but it was not measured and the port does not reproduce it; the capture of a scene start (which version, how long) is needed.

## Step 87: why the CD runs at 15 ticks a second (28 Nov 2026)
**Question.**        the CD's own starting speed is 8, which by the timing rule we had verified allows 30 game ticks a second, yet in DOSBox the CD plays at about the floppy's pace (14 a second). Is DOSBox's emulated processor too slow, or does the game itself spend more time per tick?
**What we did.**     first we read the starting speed from the original disc: the CD's `INIT.SAV` and the program's own data both hold 8, so the game really starts there. Then the user recorded the CD in DOSBox (the CD-only intro, then play) and we measured when the picture changes. Finally, instead of reading the pacing routine again, we asked a different question of the program: who calls it? A small tool lists every place that calls the wait (`tools/pace_call_sites.py`). We also checked the floppy program the same way.
**What we learned.** the recording shows a strict rhythm of 5, 5, 4 screen refreshes between pictures, in quiet scenes and busy ones alike: that is exactly 4 timer interrupts per tick (15 a second). A machine that is merely slow gives an irregular rhythm that changes with the amount of work; a strict rhythm means a clock is in charge. The caller list explains it: an ordinary game tick reaches the wait twice, once at the end of the animation step and once at the end of the tick, and each wait is 2 interrupts at speed 8. The cut-scene player waits only once per frame. So the real CD rates are 7.5, 10, 15 (the default) and 30 ticks a second, and cut scenes twice those. The floppy waits once per tick, so its own table is right, and at their defaults the CD is about 7 % faster than the floppy: "roughly the same pace", as the user saw. The earlier conclusion (Step 86, "DOSBox was limited by its CPU") was wrong: we had verified the routine but not counted how often it is called. Lesson: a routine checked in isolation can still be misread if the number of calls per frame is assumed rather than counted.
**Not certain.**     only speed 8 was recorded; the other speeds follow from the rule and the double call but were not seen. The port's pacing code (parked in a stash) still uses one wait per tick and must be changed before it is restored. Notes: `re/contracts/pacing.md` (Step 87 section), rows P007 and D11 of `re/PORT_WORKLIST.md`, measurements in `re/dosbox_cd_shadow000_ticks_result.txt`.

## Step 88: a simpler pacing in the engine (28 Nov 2026)
**Question.**        now that we know how the original paces itself (Step 87), can the port's timing code be both faithful and much simpler than the version parked earlier?
**What we did.**     we started again from the facts instead of patching the old code. The timing file now answers four questions only: how long one wait of the original lasts (the CD counts timer interrupts, the floppy uses the rate its regulator settles to), how long a game tick lasts (two waits on the CD, one on the floppy), when the next screen refresh comes, and when the next music beat comes. In the engine one small helper decides whether the next tick or cut-scene frame is due, and the cut-scene player now waits once per frame like the original. The special case added earlier (the CD's lowest speed borrowing the floppy's tick) was removed, because Step 87 showed the CD needs no such patch. The test harness was rewritten to match: every expected value still comes from the original routines run in the emulator, and eleven deliberately broken versions of the file (one of them the old "one wait per tick" reading) were all caught.
**What we learned.** most of the earlier complexity came from not knowing the answer, which forced workarounds. Once the cause was known, the faithful version is also the short one. One small liberty remains and is written down: the original's two waits per tick are merged into one wait of the same total length, which only differs on a machine too slow to finish half a tick's work in time.
**Not certain.**     nothing was play-tested yet: the engine builds and the arithmetic is tested, but the game loop itself was not run. The change is in the engine's working tree, not committed. Notes: the Step 88 section of `re/contracts/pacing.md`, rows P007, P008, P044, P062 and D11 of `re/PORT_WORKLIST.md`, F016 and F017 of `re/FLOPPY_WORKLIST.md`.

## Step 89: measuring the port itself (28 Nov 2026)
**Question.**        the user found the CD in ScummVM still too fast after Step 88. Is the new timing wrong, or is something else going on?
**What we did.**     this time we measured the port instead of re-checking its arithmetic. ScummVM has no video recorder, so we wrote a tiny add-on that slips between ScummVM and its graphics library and writes down the time of every picture change (`tools/scummvm_frametap.c`); the same kind of list we get from a DOSBox video. We ran the CD intro twice: at the original's default speed 8, and at 15, the value we found saved in the user's ScummVM settings.
**What we learned.** at speed 8 the port's picture changes every 67 ms, with the slower animations at 134 and 200 ms and the first scene changes 3.4 and 5.5 seconds apart: the same numbers the DOSBox video gives. At 15 every interval is halved. So the timing code was right, and the "too fast" came from a speed saved in the settings at some earlier session; the user then confirmed the walking pace is right at 8. The measurement also showed something the arithmetic tests never could: in the original the speed belongs to the game itself (the starting file and each saved game carry it), while the port keeps it as a setting that sticks forever. The lesson, as in Step 87: a test of the parts does not replace a measurement of the whole thing, and every claim about "how fast it feels" needs the same kind of recording on both sides.
**Not certain.**     only the intro was measured in ScummVM, not walking; palette fades use a fixed step in the port (a decision still open). Notes: the "Validation" section of `re/contracts/pacing.md`, `re/scummvm_cd_frametap_result.txt`.

## Step 90: a plain guide to the timing (28 Nov 2026)
**Question.**        the pacing facts are spread over Steps 32 and 86 to 89 and the contract file; can someone new follow them in one sitting?
**What we did.**     wrote `re/TIMING_GUIDE.html`, a page in plain words with three diagrams drawn to scale from the measured clock rates (the two clocks, a CD tick made of two waits, and the 5, 5, 4 refresh rhythm), a table of every speed for both versions, where the speed is kept, and how the port's `pacing.h` maps onto it.
**What we learned.** nothing new about the game; writing it down showed the whole story fits in two clocks, one wait rule per version, and one counting fact (the CD tick waits twice).
**Not certain.**     the page repeats the open items of Step 89 (where the speed is kept, fade length, walking not timed in the port).

---

## Template for the next steps

```
## Step N: <title> (<date>)
**Question.**        what we were trying to find out, and why now
**What we did.**     in plain words; point to tool names, not command lines
**What we learned.** the result, with what it implies
**Not certain.**     what is assumed or unverified
```
