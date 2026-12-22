# Glossary

[Index](README.md)

Plain meanings of the words used in these documents.

## The game

| Word | Meaning |
|---|---|
| **Actor** | A character the engine can move and draw. The hero is actor 0 |
| **Chapter** | A part of the story. The code calls it `module` |
| **Room** | One screen of the game. The code calls it `scene` |
| **Exit** | A strip of the floor that leads to another room |
| **Floor outline** | The line that limits how far up the screen a character can walk. The code says "scene bounds" |
| **Blocking box** | An invisible rectangle that characters cannot walk through |
| **Zone** | A rectangle that a script tests: "is the hero standing here?" |
| **Verb** | What the player asks for: look, talk or get |
| **Story variable** | A number that remembers something that happened, such as "we already talked" |

## Scripts

| Word | Meaning |
|---|---|
| **Script** | A short program stored in the game's data that says what happens in a room |
| **Byte** | One small number, 0 to 255. Listings show bytes in hexadecimal |
| **Hexadecimal (hex)** | Counting in sixteens: `0A` is 10, `10` is 16, `FF` is 255. Written `0x0A` in code |
| **Bytecode** | A program stored as bytes, read by the game and not by the computer's processor |
| **Opcode** | The byte that says which command comes next |
| **Operand** | The bytes after an opcode that give its details, such as where to walk |
| **Instruction** | One opcode with its operands |
| **Interpreter** | The part of the engine that reads bytecode and carries it out |
| **Handler** | The C++ function that carries out one opcode. Their names start with `o1_` |
| **ip (instruction pointer)** | The script's bookmark: where to read next |
| **Offset** | A distance in bytes from a starting point |
| **Jump** | Moving the bookmark somewhere else |
| **Yield** | A script ending its turn. It carries on at the next tick |
| **Halted** | A script that is switched off until another script starts it again |
| **Flag (bit)** | A yes/no switch. Several are packed into one number, such as `status` |
| **Disassemble** | Turn bytecode back into readable command names |

## The engine and the computer

| Word | Meaning |
|---|---|
| **Engine** | The program that plays the game's data. Here, `engines/comet` in ScummVM |
| **ScummVM** | A program that runs old adventure games on modern computers |
| **Tick** | One turn of the game loop: scripts run, actors move, one picture is drawn |
| **Sprite** | The drawing of a character or object |
| **Animation frame** | One still picture in a movement |
| **Palette** | The list of 256 colours currently on screen. Changing it recolours everything |
| **Fade** | Slowly darkening or brightening the palette |
| **Pointer** | In C++, a value that says where another value is kept. Writing through it changes the original |
| **16-bit signed** | A whole number from -32768 to 32767 |
| **PAK, CC4, NAR** | The game's own file types: pictures and sounds, scripts and text, voices |
| **AdLib / OPL** | The old sound card chip that plays the music |
| **Original** | The 1993 DOS program, which the port is checked against |
| **DOSBox-X** | A DOS emulator, used to run the original |
