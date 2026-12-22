# Opcode reference

[Index](README.md) · [Glossary](glossary.md) · previous: [Scripts and the engine](02-scripts.md) · next: [Subsystems](04-subsystems.md)

Handler names are the engine's (`o1_` + name). "Uses" counts reachable instructions in the CD's 1,835 scripts; 0 means the handler exists but no CD script reaches it.
"Yields" means the script gives up its turn. Coordinates named x are stored halved. Evidence for the original's behaviour is in [`re/contracts/scripts.md`](../re/contracts/scripts.md).

## Flow

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `02` | `break` | none | Halt this script. | yes | 1400 |
| `03` | `jump` | offset | Jump. |  | 1851 |
| `06` | `loop` | offset, count | Jump back until run `count` times, then fall through. |  | 125 |
| `48` | `breakLoop` | offset | Reset the loop counter and jump. |  | 46 |
| `09` | `sleep` | n | Sleep n turns. | yes | 2355 |
| `0A` | `if` | var, operator, value, offset | Fall through if true, else jump. |  | 3599 |
| `08` | `synchronize` | script | Wait until that script synchronises with this one. | yes | 10 |
| `1B` | `startScript` | script | Restart a script from its beginning. |  | 1956 |
| `1D` | `startMultipleScripts` | script..., 255 | Restart several. |  | 4 |
| `1C` | `stopScript` | script | Halt a script. |  | 322 |

## Variables

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `1F` | `setVar` | var, value | var = value |  | 1385 |
| `20` | `incVar` | var, value | var += value |  | 170 |
| `21` | `subVar` | var, value | var -= value |  | 106 |
| `38` | `orVar` | var, value | var \|= value |  | 139 |
| `39` | `andVar` | var, value | var &= value |  | 20 |
| `4F` | `setRandomValue` | max | random = 0 to max-1 |  | 348 |

## Tests on the hero and verbs

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `0E` | `ifHeroInZone` | x1 y1 x2 y2, offset | Jump unless the hero is in the rectangle. |  | 192 |
| `27` | `waitUntilHeroExitZone` | none | Wait until the hero leaves the last tested rectangle. | until true | 152 |
| `28` | `waitUntilHeroEnterZone` | x1 y1 x2 y2 | Wait until the hero enters the rectangle. | until true | 161 |
| `3D` | `ifSpeak` | offset | Jump unless talk was requested. |  | 1 |
| `3E` | `ifSpeakTo` | actor, offset | Talk requested and near that actor. |  | 48 |
| `3F` | `ifSpeakZone` | x1 y1 x2 y2, offset | Talk requested inside rectangle. |  | 45 |
| `40` | `ifLook` | offset | Jump unless look was requested. |  | 1 |
| `41` | `ifLookAt` | actor, offset | Look requested and near that actor. |  | 0 |
| `42` | `ifLookZone` | x1 y1 x2 y2, offset | Look requested inside rectangle. |  | 206 |
| `61` | `ifNearActor` | actor, dx, dy, offset | Jump unless this script\'s actor is near that one. |  | 22 |

## Actors: setting up

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `15` | `selectActor` | actor | Choose the actor later commands act on. |  | 4024 |
| `5A` | `initActor` | actor | Select, and reset it (the hero is not reset). |  | 1199 |
| `5B` | `loadActorSprite` | sprite file | Give the actor a sprite from the chapter\'s `aNN.pak`. |  | 1632 |
| `2F` | `setAnimationType` | type | For the next sprite load: 0 chapter file, 1 hero, 2 room decoration. |  | 166 |
| `29` | `actorDelete` | none | Remove the actor (never the hero). |  | 641 |
| `5C` | `setActorVisible` | 0/1 | Show or hide. |  | 154 |
| `07` | `actorSetPosition` | x y | Place the actor. |  | 1675 |
| `30` | `heroIncPositionY` | none | Place the actor just below the hero. |  | 2 |
| `01` | `actorSetDirection` | direction | Face 1 up, 2 right, 3 down, 4 left. |  | 548 |
| `14` | `actorSetDirectionToHero` | none | Face the hero. |  | 46 |
| `58` | `actorSetAnimNumber` | anim | Start an animation, keep going. |  | 801 |
| `57` | `playActorAnim` | anim | Start an animation and wait for its last frame. | yes | 3865 |
| `2D` | `setupActorAnim` | anim, frame | Show one chosen frame. |  | 55 |
| `22` | `actorDisableCollisions` | none | Walk through walls (for cut scenes). |  | 300 |
| `23` | `actorEnableCollisions` | none | Collide again. |  | 94 |
| `2A` | `actorSetClipX` | x1 x2 | Draw only between these columns. |  | 60 |
| `2B` | `actorSetClipY` | y1 y2 | Draw only between these rows. |  | 25 |
| `45` | `actorSetTextColor` | color | Speech colour. |  | 144 |
| `46` | `actorSetTextPosition` | x y | Where this actor\'s speech appears. |  | 37 |

## Actors: walking

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `04` | `actorWalkToX` | x | Walk horizontally and wait. | if moving | 579 |
| `05` | `actorWalkToY` | y | Walk vertically and wait. | if moving | 430 |
| `24` | `actorWalkTo` | x y | Walk to a point and wait. | if moving | 394 |
| `0F` | `actorWalkToMainActorX` | dx | Walk to hero x + dx. | if moving | 16 |
| `10` | `actorWalkToMainActorY` | dy | Walk to hero y + dy. | if moving | 10 |
| `11` | `actorWalkToMainActorXY` | dx dy (signed) | Walk to a point beside the hero. | if moving | 34 |

## Speech

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `52` | `actorTalk` | actor, text, anim | Say a line (anim 255: none). | yes | 1587 |
| `59` | `actorTalkPortrait` | speaker, text, anim, file | Say a line with a close-up portrait. | yes | 362 |
| `35` | `startDialog` | intro text, x, y, n, n x (text, offset) | Offer choices, then jump to the chosen branch. | yes | 198 |
| `60` | `setNarFileIndex` | n | Use text table n and voice file `D0n.NAR`. |  | 785 |

## Room

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `3A` | `loadScene` | background | Load the room picture and its decoration. |  | 342 |
| `16` | `initSceneBounds` | n, n x (x, y) | Define the floor outline. |  | 257 |
| `17` | `initSceneExits` | n, n x (dir, chapter, room, x1, x2) | Define the exits. |  | 287 |
| `3C` | `addBlockingRect` | x1 y1 x2 y2 | Add an invisible obstacle. |  | 521 |
| `44` | `removeBlockingRect` | x y | Remove the obstacle with that top left corner. |  | 24 |
| `19` | `addSceneObject` | item, x, y | Put a pick-up item in the room. |  | 105 |
| `54` | `addSceneItem2` | item, x (2 bytes), y | Other item kind. Not used by the game. |  | 0 |
| `62` | `removeSceneItem` | item | Remove an item. |  | 30 |
| `2C` | `setSceneNumber` | room (255: none) | Request a room change. |  | 274 |
| `50` | `gotoModule` | chapter | Request a chapter change. | yes | 215 |
| `1A` | `endIntroLoop` | none | End the intro loop. |  | 0 |

## Player control

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `12` | `blockInput` | n | 0: block all and stop the hero. 1 up, 2 right, 3 down, 4 left: block one. |  | 1409 |
| `13` | `unblockInput` | none | Give control back. |  | 866 |
| `56` | `waitForKeyPress` | none | Wait for a key (the engine stops here). |  | 1 |
| `53` | `loadSavegame` | none | Open the load screen (death). | yes | 1 |

## Picture

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `26` | `setPaletteBrightness` | level | Palette brightness. |  | 22 |
| `5D` | `paletteFadeIn` | step | Fade in at the next screen update. |  | 125 |
| `5E` | `paletteFadeOut` | step | Fade out at the next screen update. |  | 262 |
| `65` | `setRedPalette` | amount | Red tint. |  | 32 |
| `66` | `setWhitePalette` | amount | White flash. |  | 22 |
| `33` | `setZoom` | x y factor | Zoom on a point. |  | 2 |
| `34` | `setZoomByActor` | actor, factor | Zoom on an actor. |  | 28 |
| `37` | `clearScreen` | none | Clear the screen at the end of the tick. |  | 14 |
| `43` | `addBeam` | x1 y1 x2 y2 | Draw a lightning beam this tick. |  | 15 |
| `1E` | `playCutscene` | file, anim, background (2 bytes), loops, n, n x 3 bytes | Play a full-screen animation; the 3-byte rows time its sounds. | yes | 74 |

## Sound

| Code | Name | Operands | Effect | Yields | Uses |
|---|---|---|---|---|---|
| `4D` | `playMusic` | track (255: stop) | Music. |  | 641 |
| `63` | `playSample` | sample (255: stop) | Sound effect, if nothing else is playing. |  | 1005 |
| `64` | `playSampleLooping` | sample, loops | Looping effect. |  | 17 |

## Unused numbers

`00`, `0B`, `0C`, `0D`, `18`, `25`, `2E`, `31`, `32`, `36`, `3B`, `47`, `49`, `4A`, `4B`, `4C`, `4E`, `51`, `55`, `5F` are `o1_nop`.
