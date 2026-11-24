# How the parts fit together (plain language; updated 24 Nov 2026)

Legend: **checked** = compared with the running original code in the emulator; **read** = understood from the code only; **guess** = inferred from usage.

```mermaid
flowchart TD
    CRT["C startup (Turbo C)<br/>read"] --> MAIN["main<br/>read"]
    MAIN --> ENV["Check the CD-ROM drive (MSCDEX)<br/>and configuration<br/>read"]
    MAIN --> INIT["Load the always-needed resources<br/>from RES.PAK; requires EMS memory<br/>read"]
    INIT --> LOAD["PAK loader: file name + number -> data in memory<br/>checked"]
    LOAD --> UNPACK["Unpacker (PKWARE implode)<br/>checked"]
    LOAD --> FILES["Thin wrappers over DOS:<br/>open / seek / read / close / memory<br/>read"]
    MAIN --> INTRO["First loop: probably intro<br/>guess"]
    MAIN --> GAME["Game loop, every frame<br/>guess"]
    GAME --> SCENE["Sliding-tile puzzle minigame<br/>(14ce:0524), runs when a flag is set<br/>read; its board logic checked"]
    GAME --> FRAME["Per-frame update (112a:38f4)<br/>and drawing (168f:23cf)<br/>not read"]
    SCENE --> LOAD
    SCENE --> SOUND["Slide sound: SMP.PAK #75<br/>play routine not read"]
    GAME --> DRAW["Draw vector sprites into the work screen<br/>(207c: plain, scaled, rotated, interpolated)<br/>read; format checked on all files;<br/>real routine matches our renderer on all tested draws, flips included"]
    DRAW --> RAST["Shape handlers: polygon, rectangle, lines, pixels<br/>checked against the real code;<br/>both bitmap encodings checked"]
    GAME --> FLIP["Frame flip: wait for vertical retrace, copy the<br/>whole 320x200 screen to VGA<br/>read"]
    FLIP --> CURS["Software mouse cursor drawn by hooks<br/>around the flip<br/>read in part"]
    LOAD -. "if the file is missing" .-> DISC["'Insert disc' handler 1dbc:0490<br/>not read"]
```

**What is known so far**
- The game is one program with ten *chapters* (the file families `A00..A09`, `D00..D09`, `R00..R09`, plus shared `RES`, `SMP` (sound samples), `MUS` (music) and a language text file `x.CC4`). Names are built from templates with the digit or language letter patched in (guess for the exact patching code).
- At startup ten resources are loaded and kept: a font, a speech bubble, the walking animation, icons, objects, four palettes and the mouse cursor. The icons are then moved into expanded (EMS) memory. The game refuses to run without EMS (read).
- Resources come out of archives through a single loader: find the entry in the table at the front of the file, read a small header, make room in memory, read or unpack (checked, on every real entry).
- Memory is handled by grabbing the biggest free DOS block, filling it, then giving back what was not needed (checked).
- The CD version asks DOS for the CD-ROM drive at startup (read). The check that should stop the game when there is none looks unreachable (unverified observation).
- A **sliding-tile puzzle** (4x4 tiles inside a ring of arrow buttons; slide a row or column, tiles wrap around) is one self-contained screen the main loop can start. Its board logic is checked against the original code; its drawing, sound and pacing are not (read).
- **Drawing** is done with vector sprites (`.VA2`): lists of polygons, lines, rectangles, pixels, bitmaps, drawn into a 320x200 work screen in memory. One routine draws plainly (with mirroring), others scale, rotate or interpolate. The file format is checked on every sprite in the game; the pixel-level rasterisers are not read yet (read, format checked).
- **The frame flip** waits for the vertical retrace and then copies the **whole** work screen to the display in one go (no dirty rectangles). This also paces the game at the display refresh (about 70 Hz). The mouse cursor is a software sprite drawn by two hooks called just before and just after the copy (read).
- **Rasterisers**: the routines that put pixels on the screen (pixel, lines with clipping, rectangles, polygon fill with clipping and edge tables) have been **run in the emulator against our own models and match on thousands of random cases**, so they can be reimplemented exactly. Both bitmap encodings (run-coded, and the delta-coded scanline kind used by the 57 files with portraits and bodies) are read and verified (checked).
- **We can render most sprites ourselves.** A small renderer built from the verified pieces draws the game's vector sprites (every kind, including mirrored sprites and the scaled and rotated variants; only the interpolated routine is left) and matches the original routine pixel for pixel on tens of thousands of test draws. The puzzle picture, scrambled and solved, and a character portrait were rendered with it (checked). Its type-10 support matches the original on 800 draws.
- **Palette.** Palettes are 768-byte files with 8-bit values; the game programs the VGA DAC with each value shifted right by two (6-bit). Four palettes live in memory (the normal one, a sepia flashback, two for the CD intro); main swaps them at fixed chapter/scene numbers. Fades and the red or white tints are built in a working copy of the palette and written to the DAC, one 768-byte write per step, with no wait for the screen refresh. Checked by running the original routines with every port write recorded (contracts/palette.md). Sprites carry no palette: they are indices into whichever palette is active. Full-screen backgrounds (`.RAW`) plus a sprite rendered with the right palette look correct (checked by eye).
- **Scenes.** The game tick (every frame) compares *next* chapter and scene with the current ones; if they differ it patches the chapter digits into three file names (`A0n.PAK` sprites, `D0n.PAK` backgrounds, `R0n.CC4` scene scripts), loads the scene's script record and starts every actor's script, positions the player from the exit table, and draws. A background is a **pair** in the D file: a 64,000-byte picture and the sprite overlay that goes with it; a script command picks the pair by index. Scripts are byte-coded, one table of 0x68 command handlers. Palette swaps happen in the per-frame palette code at fixed chapter/scene numbers. Read from the code only (contracts/scene_loader.md); the fades that scripts would request appear never to be started in this build (open).
- **A scene is built in layers (Step 22, run against the original code).** A background in `D0n.PAK` is a pair: the 320x200 `.RAW` has **holes** (colour 0, the black patches) where foreground objects stand, and the paired `.VA2`'s first element is a list of **pieces** (vector sprites or bitmaps with an anchor point) that fill those holes. At scene load the game copies the RAW to the work screen, draws the pieces over it and keeps the result as the background buffer. Every frame it copies that buffer to the work screen, builds a **depth list** sorted by y (the pieces' anchors and the actors' feet), and draws the list in order, so whatever stands lower on the screen covers what stands higher; that is how the walking character goes behind a crate and in front of another. Checked pixel for pixel on all 155 backgrounds with random actors. The `.ADD` files are music, not layers. Details: `contracts/scene_layers.md`.


## Animation tables and morphing (Step 23)
Section 2 of every sprite (.VA2) file is an **animation table**: each animation is a list of 8-byte steps (which element, how to draw it, how far to move). The actor drawing code (`1b34:0f9c` -> `1b34:0d75`) walks it. A step can draw the element plainly, scaled, or **morph** it into the next step's element: `1e68:000d` builds a blended element from the two shapes and `207c:06ad` draws it at a blend factor `(step counter * 256) / step length`. Only 23 steps in the game morph (seagulls, a few characters/objects). Details: contracts/207c_drawing.md. Section 3 of the files is empty.
