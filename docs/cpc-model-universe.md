# Using Model Universe (Arnor, Amstrad CPC, 1986)

[![A bandstand](pictures/cpc-model-universe.png)](https://youtu.be/Z8chuf-5hs4)

Model Universe is a 3D wireframe editor and viewer for the Amstrad CPC. You build a model from straight lines in a
space with x, y and z, then turn it and move it about on screen. It was published by Arnor Ltd. It has no built-in
help; this page comes from using it, and from its BASIC loaders and on-screen texts.

There's a [film of drawing a bandstand](https://youtu.be/Z8chuf-5hs4) in it.

## Starting
Use a CPC 6128 (or an emulator of one, such as Caprice32), with side A of the disk in drive A.

1. Type `run"disc` and press Return.
2. `Colour screen (y/n)?` Press y, or n for a green monitor.
3. Press 1 for the program, or 2 for the demonstration of the sample models. The loader is written to go on to the
   demonstration if no key is pressed for a few seconds.
4. Wait while it loads (under a minute).
5. `Joystick, Keyboard or Mouse (J,K or M)`: press K, J or M.

`Not enough memory...turn off all roms` means that add-on ROMs take too much memory.
On a PC keyboard in an emulator, the CPC's f0-f9 keys are usually the numeric keypad.

## Menus
Move the highlight with cursor up and down, and choose with Return (joystick or mouse: up, down and fire). Allow a
moment between key presses; redrawing a large model takes a while. ESC leaves a prompt or a colour list without
entering anything.

**MAIN MENU:** DESIGN MENU, DISPLAY MENU, SAVE FILE, LOAD FILE, CATALOG, BACKGROUND, FOREGROUND, BORDER, DESTROY FILE.

## First model: a square, then a cube
Have an empty data disk in drive B.

1. MAIN MENU > DESIGN MENU > DESIGN MODE. The **arrow is the cursor**. The small cross under it marks the origin,
   x 0, y 0, z 0.
2. Press **f8** to set the start point here.
3. Move right with the cursor key until CURSOR x shows 40 (hold to travel, tap to finish), then press **f7**. A line
   is drawn and LINES shows 1.
4. Move up to y 40, press f7. Move left to x 0, press f7. Move down to y 0, press f7. LINES is 4, VERTS is 4. Check
   that LINES goes up after each f7; if it didn't, press f7 again.
5. Press **ESC** for the DESIGN MENU, choose EXTEND, type `40` and Return at `DIST. ?`, then `y` and Return at
   `JOIN ?`. You now have a cube: 12 lines, 8 vertices. It looks like a square until you turn it.
6. Choose MAIN MENU, then SAVE FILE, type `b:cube` and press Return.
7. To get it back later: MAIN MENU > LOAD FILE, type `b:cube`, then DESIGN MENU > DESIGN MODE.
8. To look round it: DISPLAY MENU > DISPLAY MODE, then use f4, f6, f8 and f2.

## Design mode
The bottom panel shows the mode (DESIGN-S or DESIGN-F), the cursor's x, y, z, and the number of LINES and VERTS.
The screen is a front view: x to the right, y up. z doesn't show here; watch the number, or look in display mode.

| Key | Does |
|---|---|
| cursor left / right | x down / up |
| cursor up / down | y up / down |
| SHIFT + cursor up / down | z down / up |
| f8 | set the start point at the cursor (move without drawing) |
| f7 | draw a line from the start point to the cursor; this point becomes the new start point |
| f9 | delete the last line (and vertices no longer used) |
| CTRL + C | undo: straight after an EXTEND it takes the model back to how it was before |
| TAB | go to display mode |
| ESC | DESIGN MENU |

The arrow is the cursor; the small cross stays at the origin. The start point has no mark of its own.
In **S** (slow) a tap moves a very short way, 1 or 2 units. Holding a cursor key switches to **F** (fast, 8 units a
step); letting go returns to S. Tap, and read the numbers, when you need an exact place.
The cursor goes no further than 250 either side of the origin on x, y and z. Lines that end at the same point share
one vertex. f7 without moving the cursor still adds a line, of no length. The program has the messages `TOO MANY LINES!` and
`TOO MANY VERTS!`.
At the start J chooses a joystick and M a mouse instead of the keyboard (K).

## DESIGN MENU
Each operation works on the whole model and returns to this menu.

- **DESIGN MODE** - back to drawing.
- **VIEWPOINT** - `AXIS ?` Type a number and Return. It turns the model itself by a quarter turn, so it changes what
  is saved. A point (x, y, z) goes to: 1: (-z, y, x); 2: (z, y, -x); 3: (x, z, -y); 4: (x, -z, y).
- **POSITION** - `AX.±FA.?` Type the axis letter and the distance together, e.g. `x20` or `y-10`, to shift the model. Shifts add up.
  The program has the message `ERROR: SHIFT EXCEEDS 250!`.
- **ENLARGE** - `FACTOR ? <÷10` The factor in tenths, two digits from 10 to 99: `20` is twice the size, `15` 1.5
  times. A minus sign divides instead: `-20` is half size. The factor counts from the model's unenlarged size, not from
  the size it has now: `20` twice still gives twice the size, and `20` followed by `-20` gives half size, not the
  original. A POSITION shift already made is enlarged with the model. `2`, `0.5` and `05` are not accepted.
- **CIRCLE** - `PLANE ?` two axis letters, e.g. `xy`; `RADIUS ?` e.g. `40`; `SECT. ?` the number of straight sides,
  e.g. `8`. The circle is added as that many lines around the cursor: leave the cursor at the origin for a circle there, or move it first
  (e.g. up to z 60) to put a ring somewhere else. The first corner is on the +x side of the centre for plane `xy` (`yx`
  gives the same circle) and on the +z side for `xz` and `yz`. So a 6-section circle in `xz` is turned 30 degrees
  against one in `xy`; for matching levels draw both in `xy` and turn the model afterwards.
- **EXTEND** - `DIST. ?` then `JOIN ?` Copies the drawing a distance along z, to make a solid shape from a flat one.
  With `y` the copies of the points are joined to the originals.
- **EXT. FLAG** - which part of the model the next EXTEND copies. At first it is the whole model. UPDATE: only what
  is added from now on (after UPDATE, an EXTEND with nothing newly drawn adds nothing). RESET: the whole model again.
  SAME: leaves the starting point where it was, so after UPDATE, draw, EXTEND, SAME, EXTEND copies everything added
  since the UPDATE once more, including the first copy of it.
- **MAIN MENU**.

A prompt that reappears empty didn't accept what you typed.
Error texts in the program also include `ERROR: ILLEGAL NO. OF LINES!` and `ERROR: ILLEGAL NO. OF VERTS!`.

## DISPLAY MENU
- **DISPLAY MODE** - view the model.
- **PARAMETERS** - asks `ANGLE:` and then `TRANS:`, for the turn and move steps. The angle is in degrees; it is 6°
  at the start.
- **RESET** - resets the view.
- **OUTPUT** - a submenu:
  - TA/DI (tape or disk).
  - EPSON: asks `Enter picture name:`, writes the name at the bottom left of the panel and prints the screen as
    graphics on an Epson-type printer. It takes minutes; keys pressed meanwhile are acted on afterwards.
  - BASIC: hands the drawing to the BASIC loader, which sends it to a plotter (see below).
  - D.MENU: back.
- **MAIN MENU**.

## Display mode
The panel shows ORIGIN, the model's place: at first x 0, y 0, z -336.

| Key | Does |
|---|---|
| f7 / f9 | turn in the plane of the screen |
| f4 / f6 | turn about the vertical axis |
| f8 / f2 | tip forwards or back |
| cursor keys | move the model left, right, up, down |
| SHIFT + cursor up / down | change its distance |
| S, D, V | choose how turning and moving work |
| TAB | back to design mode |
| ESC | DISPLAY MENU |

- **S** (the start): turning swings the model about your eye, so its place changes too. The panel keeps showing
  0, 0, -336; press D to see the real place.
- **D**: turning spins the model about its own centre; the panel shows its place.
- **V**: viewpoint. The keys move you instead of the model, so it goes the opposite way: cursor right sends it left.

## Files
- **SAVE FILE** asks `Enter output filename:`. Up to the usual 8 characters; put `b:` in front for drive B (without
  it the file goes to the current drive). No
  extension is added (the samples end in `.3D`). Saving over a file keeps the old one as `.BAK`. With no lines in the
  model, SAVE FILE goes back to the menu and writes nothing. Colours and the display view are not saved with a model.
- **LOAD FILE** asks `Enter input filename:`. Type the whole name, e.g. `disc.3d`. For other kinds of file the
  program has the message `ERROR: FILE WAS NOT PRODUCED BY THIS PROGRAM`.
- **CATALOG** lists the disk in the current drive and its free space; press any key to go back.
- The first time the program goes to drive B you may see the CPC's own `disc missing` message, with a disk in the drive. Press **R** (retry) and it carries on.
- **DESTROY FILE** is for deleting a file; its texts are `DESTROY` and `ARE YOU SURE ? (y OR n)`.
- There is no import or export of other 3D formats. Model files are the program's own and are scrambled on disk.
- Samples on side A: TRIA, JOYS, DSQU, HOUS, TIEF, HEXS, JETT, TXMU, BLOB, PYRA and DISC, all `.3D`.
- Don't save on your only copy of the program disk; it has only about 3K free.

## Colours
BACKGROUND, FOREGROUND (the lines) and BORDER each open a list showing one colour name and a patch of it, starting at
the colour in use. Cursor down steps to the next, Return takes it, ESC leaves it. For example, one step down from the
CYAN background gives SKY BLUE. The names, in order: BLACK, BLUE, BRT.BLUE, RED, MAGENTA, MAUVE, BRT.RED, PURPLE,
BRT.MAGENTA, GREEN, CYAN, SKY BLUE, YELLOW, GREY, PAS.BLUE, ORANGE, PINK, PAS.MAGENTA, BRT.GREEN, SEA GREEN,
BRT.CYAN, LIME GREEN, PAS.GREEN, PAS.CYAN, BRT.YELLOW, PAS.YELLOW, WHITE.

## Plotter and other output
OUTPUT > BASIC passes the lines of the current view to the loader program.
- With the normal loader (`run"disc`, choice 1) they go to the printer port as plotter commands, one per line:
  a few setup commands (`M0,-270`, `I`, `M2,36`, `D2,297,477,297,477,36,2,36`), then `M x , y` (move) and `D x , y`
  (draw) for each line of the model, then `H` and `A`. The loader multiplies the screen coordinates by 0.75. The setup
  commands are in lines 230-270 of `MODEL.BAS`, to change for another plotter.
- The other loader, `run"model2`, is written to save them as `image.bin` instead: four 16-bit numbers per line
  (x1, y1, x2, y2), ended by 65535. `READER.BAS` (`run"reader`) is written to draw such a file again.
