# Using Volumes (Amstrad CPC 464, Science & Vie Micro BASIC listing, 1986)

[![A ninepin](pictures/cpc-volumes.png)](https://youtu.be/yENIOqxKckA)

Volumes, by Hervé Masson, is a short French BASIC program printed in the magazine *Science & Vie Micro* (SVM), issue 9/86. You draw half the outline of an object, it spins the outline round a vertical axis, and it paints the result as a shaded solid with hidden surfaces removed: vases, glasses, rings, tubes. (Magazine and issue: CPCWiki. Author: CPC-POWER, entry 6224.)

It saves a **picture** of the screen. It does **not** save the object: write down your points if you want to make it again.

There's a [film of drawing a ninepin](https://youtu.be/yENIOqxKckA) in it.

## What you need

- An **Amstrad CPC 464 with no disc drive ROM (no AMSDOS)**, real or emulated, and the tape `VOLUMES.BAS` (the usual image is `volumes.cdt`).
- It will not run with AMSDOS (it takes memory from &A900 upward, which AMSDOS occupies). A 664 or 6128 is no good even without AMSDOS, because the program's machine code jumps to a fixed address in the 464's ROM.

## Starting

1. Type `RUN"` and press Return. At `Press PLAY then any key:` start the tape and press a key.
2. Loading shows `Loading VOLUMES.BAS block 1` to 5 and takes about a minute and a half. The program starts by itself.

Emulators:

- **MAME:** `mame cpc464 -cass volumes.cdt`. Start the tape from MAME's Tape Control menu (menu name from MAME; we pressed play by script).
- **Caprice32:** `cap32 -O system.model=0 -O system.ram_size=64 volumes.cdt`. F4 is "play tape", but in our build it made the emulator quit; adding `-a 'run"' -a CAP32_TAPEPLAY` to the command loaded the program without it.

## A first drawing: a vase

The cursor is a **single dot**, above and just right of the O. It starts at `X= 10`, `Y= 30`. Hold SHIFT with an arrow to move in big steps (10 across, 20 up or down). Press keys one at a time.

| Keys | Cursor | Then |
|---|---|---|
| SHIFT+Down 6 times | X=10, Y=-90 | SPACE (first point) |
| SHIFT+Right 5 times | X=60, Y=-90 | SPACE |
| SHIFT+Right 4 times, SHIFT+Up 3 times | X=100, Y=-30 | SPACE |
| SHIFT+Left 6 times, SHIFT+Up 4 times | X=40, Y=50 | SPACE |
| SHIFT+Right 2 times, SHIFT+Up 2 times | X=60, Y=90 | SPACE |

A line now joins the five points and `np= 5`. Press **RETURN**, then answer each question, pressing Return after each number:

| Question | Meaning | Type |
|---|---|---|
| `VOULEZ-VOUS CHOISIR LES ANGLES DE ROTATION ? (O/N)` | choose the viewing angles? | `n` (no Return needed) |
| `angle?` | how far round to sweep, degrees | `360` |
| `meridiens?` | number of meridian lines | `13` (gives 12 sides) |
| `facteur d'echelle?` | scale factor | `1` |
| `intensite de la lumiere ambiante (0-16)?` | general light | `4` |
| `intensite de la source ponctuelle (2-16)?` | strength of the lamp | `12` |
| `coordonnees de la source (x,y et z)?` | where the lamp is | `500,300,300` |

`TRAITEMENT EN COURS` (working) appears, then the vase is painted face by face, the far faces first. It is finished when `sauvegarde de l'image ?` (save the picture?) appears at the bottom. At the CPC's real speed this vase (48 faces) took about five minutes. Answer `n`, then `n` to `un autre trace?` (another drawing?). `RUN` starts again.

## The drawing screen

Title: `ENTREZ LA SECTION DE L'OBJET PAR LE PLAN YOZ` (enter the object's cross-section in the YOZ plane). The vertical axis **Z** is the axis the outline will be spun round; the horizontal axis is **Y**, the distance from that axis.

**The readout uses other letters:** `X=` is the distance across (the Y axis), `Y=` is the height (the Z axis). `np=` is the number of points entered.

On screen help: `[SHIFT]+fleches:mvts rapides` (SHIFT+arrows: fast moves), `[ESPACE]:validation d'un point` (Space: enter a point), `[RETURN]:fin du dessin` (Return: drawing finished).

| Key | Does |
|---|---|
| Left / Right | 1 unit across (10 with SHIFT), from 0 to 299 |
| Up / Down | 2 units of height (20 with SHIFT), from -178 to 178 |
| SPACE | enter a point; a line joins it to the previous one |
| RETURN | finish the outline and go on |

- A move that would pass a limit is ignored: SHIFT+Left at X=5 does nothing.
- There is no undo, delete or "new line". The outline is one unbroken line, in the order you enter the points. To start again, stop the program (ESC twice) and type `RUN`.
- A point at X=0 is on the axis. Start and end there to close the bottom or top.
- A hollow object needs no wall thickness: each line of the outline becomes a band of flat faces, seen from both sides.
- On some emulator settings the one-pixel Z axis does not show. The program does draw it.

**Trap: only about 80 presses of Left in one outline.** After somewhere between 80 and 90 presses (SHIFT+Left counts as one, and pressing at X=0 counts too) the program stops with `Memory full in 540`, and the outline is lost. The cause is line 350, which says `GOSUB 210` where it should say `GOTO 210`. Plan outlines that move mostly rightwards, or use SHIFT. Typing `350 GOSUB 600:GOTO 210` before `RUN` should cure it (from the listing, not tried).

## Viewing angles

Answer `O` (oui) to choose them: `Donnez les angles de rotation x, y, et z?` Type three numbers in degrees with commas, for example `0,-30,0`. Any other key at the yes/no question keeps **20, -35, 5**.

You look along the X axis (towards you), with Y to the right and Z up. The object is turned about X, then Y, then Z:

- **x** leans it in the plane of the screen (positive: top to the right);
- **y** tips it towards you or away (negative: you look down into the top);
- **z** turns it about the screen's vertical.

**Avoid `0,0,0`** and other exactly head-on views: large black holes appear (see Faults).

The angles can only be chosen once for each outline.

## Sweep and meridians

- `angle` is the total sweep. `360` is a whole body; `270` leaves a quarter open.
- `meridiens` counts the lines down the surface **including both ends**, so the number of sides is one less. 360 with `13` = 12 sides; 360 with `5` = a square column; 360 with `9` = 8 sides.
- At least 2. With `1` the program stops: `Division by zero`, `Improper argument in 770`.
- **Size limit:** points × (meridians + 1) must not exceed 1000, or it stops with `Subscript out of range in 770`. From the listing, keep to 99 points or fewer.
- More faces take much longer: the program searches all of them again before painting each one.

## Scale and light

- **Scale:** 1 draws one unit of your outline as one graphics unit on a screen 640 wide and 400 high, the axes' origin in the middle. Use a smaller number for a big outline.
- **Ambient light** is added to every face. 16 makes everything solid white.
- **Lamp strength** sets how much faces differ. The stated ranges are not checked.
- **Lamp position:** x towards you, y right, z up, in screen units. `500,300,300` is in front, upper right.
- Shades are 16 dot patterns; every face also gets a white outline.

From the listing: brightness = ROUND(strength × atn(c) / (95 × √(1 − c²))) + ambient, at most 15, where c is the cosine of the angle between the face and the direction to the lamp, with its sign dropped. So a face lit from behind is as bright as one lit from the front, there are no cast shadows, and a face turned exactly to the lamp divides by zero.

## After the picture: saving and redrawing

`sauvegarde de l'image ?`: `o` then Return saves the screen. Anything else moves on to `un autre trace?`: `o` draws the **same object from the same angles** again, asking for scale and light; anything else ends the program.

- **Do your redrawing first and save last.** Saving wipes the object from memory (`CLEAR` in line 1280). Answering `o` to `un autre trace?` after a save gives an empty screen.
- **Press REC and PLAY before answering `o`.** The program saves without any message or prompt. It takes about three minutes, and `un autre trace?` appears when it is done.

The file is called `IMAGE`: a binary file of 16384 bytes, the screen memory from &C000, in 8 tape blocks.

To see a saved picture, on a 464:

    MODE 2:INK 0,0:INK 1,26:BORDER 5:LOAD"!image",&C000

and play the tape. The `!` stops the loading messages from writing over the picture. It comes back one text line lower than you saw it, and without the question at the bottom, because the screen had scrolled when it was saved.

For programmers: it is a mode 2 screen (640 × 200, one bit a pixel, leftmost pixel in the high bit). Pixel row y starts at byte (y mod 8) × 2048 + (y div 8) × 80. To get the picture as it looked on screen, add 80 to the byte address within each 2048-byte bank (wrapping round).

## Faults in the program

These are in the listing; don't take them for emulator trouble.

- **Holes at head-on views.** At `0,0,0` parts of faces stay black. The triangle filler (lines 1620 to 1720) skips some triangles with a level top edge.
- **Missing faces.** Of two faces at exactly the same depth only one is painted (line 1210).
- **Painting order** uses three corners of each face, counting one twice (line 1100 has `r` where `3` was meant), so a face may now and then be painted out of order.
- `Memory full` after many Left presses, and the empty redraw after saving (both above).

## Menus and files

There are no menus and no other commands: the outline keys and the questions above are the whole program. It loads no data, reads no settings and has no printing. The only file it writes is `IMAGE`.
