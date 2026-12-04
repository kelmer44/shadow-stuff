# Lovecraft Museum (CD bonus): first analysis (3 December 2026)

Originals: `SHADOWCD/MUSEUM.EXE` (hash in `HASHES.txt`) and `SHADOWCD/MUSEE/`. Nothing here was run in an emulator or in DOSBox yet.
**Measured** = a tool compared files; **read** = decompiled / disassembled only.

## 1. Bottom line
The museum is the Shadow CD engine with its own data and a shorter set of controls. `reference/comet-sev` support is already in the port
(game id `musee`, `museumMainLoop`, start module 0 scene 43, NAR file 6, two-verb bar), so the work is validation and filling gaps, not a new port.

## 2. Code (measured: `tools/museum_match.py`, `museum/match.txt`; instruction skeletons, numbers ignored)
- 602 of 624 matched-tier game functions of the CD ledger have an identical skeleton in `MUSEUM.EXE`; 6 tweaked, 2 changed, 16 absent.
- Absent: journal, inventory, map, map gate, use item, in-game key dispatcher, verb-bar redraw, main loop (the last three are rewritten, see 3).
- Tweaked / changed: start-up checks, menu background restore, save-slot list, save name editor, options screen, main menu, verb popup, puzzle.
- Limits: skeletons ignore constants, so an identical function can still use other colours, offsets or rectangles (seen: menu colour numbers differ).
  Where two functions have the same skeleton the match can pick the wrong one, so per-function constant differences are not trustworthy yet.

## 3. Behaviour that differs (read)
- **Start**: next scene 43, chapter 0 (`1062:09d4`). No intro loop, no chapter 9, no chapter palette swaps, no puzzle call.
- **Main loop**: key dispatcher (`110d:24f0`) when no text / menu is active, otherwise Enter or click dismisses text; tick; then the menu if requested, music stop.
- **Keys**: Tab / right button (verb popup), T, G, L, D (menu), P (pause), Enter; the code word is still there. **No O, U, M, I.**
- **Verb popup** (`110d:20e0`): two entries only, look and menu; left / right arrow moves between them.
- **Saves**: `mus0.sav` to `mus9.sav` (CD: `ctuN.sav`), header `NED\0`, 3,966 bytes. `MUSEE/MUS0.SAV` differs from the CD `INIT.SAV` in 647 bytes. No `INIT.SAV` in `MUSEE`.
- **Puzzle** (`110d:2af3`): code present, no direct far call to it found.

## 4. Data (measured)
- `R00.CC4`: 44 scenes, 138 scripts, all parse with the CD parser. Only one chapter (`A00`, `D00`).
- Scenes 0 to 7: museum rooms. 10 to 40: exhibit close-ups (background, narrator `say_actor` from text table 3, wait for click, return). 41 to 43: street scenes, 43 -> 42 -> 41 -> 0.
- Languages `D E I S T.CC4`: 4 tables each (20, 1, 1, 34 strings).
- `D06.NAR`: 30 voice entries. `RES.PAK`: 10 entries, same layout as the CD (own walking sprite, icons, palettes, cursor). `MUS.PAK`: 2 songs. `SMP.PAK`: 1 sample (shared). Sound drivers identical to the CD's.

## 5. Port: current state and gaps
`scummvm --detect` finds **English only**; a 40 s start with dummy video and audio did not crash (nothing was looked at).

| Row | Gap | Status |
|---|---|---|
| M001 | Detection entries for German, Italian, Spanish, French (md5 of `r00.cc4` + language file) | done (committed; one exhibit and the quit question seen in each language) |
| M002 | Keys: the original takes only Tab / right button, T, G, L, D, P, Enter; the port's `handleKeyInput` also takes O, U, M, I. In the popup the original takes only L, D, Enter, Tab / Esc, arrows; the port's `keyAction` also takes T, G, U, O, M | done (committed; the removed keys not pressed in a test run) |
| M003 | Verb popup rectangles (141..176 and 276..311, y 4..34) and drawing (element 0, then selected + 1) | matches (read) |
| M004 | Main menu: same rectangles, keys S, L, T, X and the same four screens as the CD. Options, load, name editor: near-identical skeletons. Save-slot list draws with other colours and one text layer less: compare the port's colours | partly: slot list and colours todo |
| M005 | Save slots are read from `C:\INFOGRAM\SHADOW.CD\mus0..9.sav`, not from the game folder. `MUSEE/MUS0.SAV` ("INIT") sits in the game folder and nothing was found that installs it, so the port does not list it (corrected 3 Dec 2026: an earlier entry assumed it was listed) | no change |
| M006 | New game / restart: only the load request op or a death reaches it, and no museum script has the op (no combat either) | not needed (read) |
| M007 | Start sequence and street loop 43 -> 42 -> 41 -> 0: check against the original running | unknown |
| M008 | Exhibit narration: text + voice for all 30 entries in each language | first text page seen for all 30 in all five languages (Step 260); voice not heard |
| M009 | Quit path and options: the quit question, exit routine and wipe match Shadow's by skeleton, options differ only in its jump tables and the frame colour. Port run: language switched English to Spanish, quit "no" returns to the menu, quit "yes" ends the game (the wipe itself not captured) | matches |
| M010 | Play through every room and exhibit in the port | done: 8 rooms, 30 exhibits, five languages, `autoplay/routes/museum_01_tour.route` (Step 260) |

## 6. Second reading (3 December 2026)
Tool: `tools/museum_dis.py SEG:OFF LENGTH` (disassembly with calls named after the matching CD function; Ghidra does not decompile the main menu).
- Colour numbers differ throughout the menus because the museum has its own palette (`RES.PAK` entries 5 to 8, all `ICOSHAD.PA`). The port's menu colour constants are Shadow's: check each against the museum (row M011).
- `RES.PAK` order: font, bubble, walking sprite, icons, objects, four palettes, cursor. The same slots as the CD, so the port's loader needs no change.

| Row | Gap | Status |
|---|---|---|
| M011 | Menu colours differ from Shadow's and the port uses Shadow's: see section 7 | done (committed) |
| M012 | An earlier reading said Enter stops working in the popup after D. The user tried D then Enter in DOSBox and it works, so the claim is withdrawn; the exact steps (whether the disk menu was closed first, where the pointer was) are not established | no change |

Look hot-spot checked by hand: the real museum routine is at `1b57:00ab` and is the same as Shadow's; the reported difference (`1093:000b`) was a false match on a 10-byte function. Open reading: pause and sample routines; options screen read by skeleton only.

## 7. Menu colours (`tools/museum_colours.py`, `museum/constants.txt`; read, not seen on screen)
All four museum palettes in `RES.PAK` are identical.

| Where (port) | Shadow | Museum |
|---|---|---|
| Message boxes (quit prompt box, save / load message): light edge, dark edge, fill | 21, 17, 19 | 237, 237, 226 |
| Same, text shadow and text | 120, 119 | 64, 95 |
| Quit question: shadow, text, selection frame | 120, 119, 119 | 64, 95, 31 |
| Options selection frame | 119 | 31 |
| Save / load list: description text | 120 shadow + 119 | **31, one layer, no shadow** |
| Save / load list: selection frame | 119 | 31 |
| Name editor: fill, text | 19, two layers | 76, 31 one layer |

In the museum palette Shadow's 119 and 120 are two almost equal mustard yellows and 17 to 21 are greys, so the port's text would have next to no shadow contrast and grey boxes.

Not colour findings: the same scan lists differences for script ops `23` and `5E`, the sample routines and a few CD-audio bytes. The op `23` one is a **false match** (twin functions with one skeleton; the museum's op `23` at `17d2:002c` sets 0 like Shadow's); treat the others as unproven until checked the same way.
Not checked: the second (red) message box `14b6:0006`, the start-up box `14da:0004`, the drive-letter text of the options screen.

## 8. Changes made (3 December 2026)
Engine: `menuColors()` and the museum save-list style (`comet_gui.cpp`), key filtering (`shadow.cpp`, popup), four more detection entries,
and no "invert inventory arrows" option for the museum. The original does allow saving (ten named slots). Screens: `commit-images/pending_museum_menus.png`.
DOSBox-X shortcut: `dosbox/Lovecraft Museum.command` (`museum.conf`; not launched yet).
The port-test run was stopped part way (a draw mutant was still running), so no port tests are claimed.

## 9. Leaving an exhibit (reported by the user, 3 December 2026)
Original: dismissing the narration with Return leaves the exhibit at once; with a click it stays until a second click. Cause (read, `168f:1f9f`): with a mouse
present the dismiss routine waits only for the mouse buttons, so a Return still held reaches the key dispatcher next and becomes the script's action flag.
The port waited for all keys. Fixed in `stopText` (CD and museum; floppy untouched); intro and cut scenes keep the old wait. Verified in the port with
Return on one exhibit. Not run: the click case, Shadow CD (shares the code: a held Return after speech now also acts there).

**3 December 2026, later:** the commit with the section 9 change was removed from the branch at the user's request: it made one Enter skip several lines.
The difference described above is open again in the port.
