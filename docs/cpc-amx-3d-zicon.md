# Using AMX 3D Zicon v1.1 (Amstrad CPC, 1986)

[![A Christmas barn for a store roof](pictures/cpc-amx-3d-zicon.png)](https://youtu.be/02fLrrjA84E)

AMX 3D Zicon is a small wireframe 3D modeller for the Amstrad CPC. You build an object from points joined by straight lines (with a tube generator, a freehand sketch tool that can extrude, and a point and line editor), turn and scale it on screen, and save it to disc. The pointer is driven by an AMX mouse or the joystick lines. The program calls itself "Zicon"; its copyright box reads "Copyright Zicon Computer Graphics, Vs 1.1 -1986-".

There's a [film of drawing a rooftop Christmas barn](https://youtu.be/02fLrrjA84E) in it.

## What you need

- A CPC with a disc drive and BASIC 1.1: a CPC 6128 (or 664), or an emulator set to one. It uses BASIC 1.1 commands (`GRAPHICS PEN`, `FRAME`), so a plain 464 will not do.
- The program disc. Work on a copy: saved files go to drive A unless you change drive, and a blank data disc in drive B is the safer place.
- A pointing device with **three buttons**, which the program calls **Execute**, **Move** and **Cancel**. They are read as joystick 0:

| Button | CPC key number | What it is | Typical joystick |
|---|---|---|---|
| Execute | 77 | "Fire 1" | the second fire button |
| Move | 78 | third fire line | only the AMX mouse has it |
| Cancel | 76 | "Fire 2" | the usual single fire button |

A one- or two-button joystick is not enough: several screens wait for **Move** and nothing else (disc catalogue, mirroring, "Are you sure?"). The program makes every one of these also type a character into the keyboard buffer: Cancel types RETURN, Move types DEL, Execute and the four directions type CHR$(0). That causes the trap described under "Leftover button presses". No key on the CPC keyboard stands in for Move, and the cursor keys do not move the pointer. In an emulator, use AMX mouse emulation, or map something to CPC key 78 (keyboard line 9, bit 6). Plain Caprice32 has no way to send it; in its keyboard joystick mode Z is Cancel and X is Execute.

## Starting

```
RUN"ZICON
```

The title picture appears; press any key ("Press any Key to Continue"). The main screen takes about half a minute to appear. ESC and BASIC break are disabled.

## The screen

- **Top left box:** the name of the current object and the current drive ("No File / data Drive A"). Pressing it opens the **disc menu**. Prompts for names and numbers also appear here.
- **Zicon logo:** shows the copyright box. Press Cancel to close it.
- **UTILITIES, STATUS, OUTPUT:** pull-down menus.
- **Large white area:** the view. Pressing a button here does nothing by itself.
- **Bottom row of icons,** left to right:

| Icons | What they do |
|---|---|
| 1st and 2nd (solid up and down arrows) | rotate about the X axis (tip top and bottom), one way and the other |
| 3rd and 4th (solid right and left arrows) | rotate about the Y axis (turn left and right) |
| 5th and 6th (slanting arrows) | rotate about the Z axis (spin in the plane of the screen) |
| 7th (arrows pointing in) | reduce the viewing distance: the object looks bigger |
| 8th (arrows pointing out) | increase the distance: the object looks smaller |
| four outline arrows | move the object up, down, right, left |
| disc | list the object files (`*.3d`) on the current drive; **Move** continues |
| cross-hair | **auto centre**: move the object so that the middle of its extent is at the origin |
| zig-zag | **magnify**: scale by separate X, Y and Z percentages |
| `0>` | **lasso** one point |
| `1`, `2` | choose between two loaded objects |
| bin | clear the model |

Except for the disc icon, the icons do nothing while there is no object. `1` lights when there is one. One press of a rotate icon turns by the Rot value (45° at the start).

The cross-hair first asks "EXECUTE TO AUTO CENTRE": Execute does it, Move or Cancel leaves things as they are. If Execute is still down when the question appears, it is done at once.

## Using the pointer and menus

Move the pointer with the mouse or joystick directions; it speeds up while held. Point and press **Execute** to choose.

A pull-down menu works differently: **while it is open there is no arrow.** Move down and a highlight bar follows; press Execute on the highlighted line. The menu closes by itself when you move below it. **Trap:** if you move up past the first line, the highlight stays on it but Execute does nothing; move down a little and back.

Answer prompts on the keyboard and press RETURN. Press the buttons briefly: a press held a moment too long counts twice.

### Leftover button presses

Characters typed by Execute and Cancel wait in the keyboard buffer and **answer the next prompt before you can**. Signs:

- `SAVE one File` (or another item that asks something) seems to do nothing;
- a pull-down menu seems stuck open, with Execute doing nothing: the prompt was answered and closed, and the still-held button opened the menu again;
- `Z Value?` in Sketch goes by and the drawing stays flat.

Look at the top box before typing. If no prompt is waiting, move the pointer well down to close any menu and choose the item again: each try uses up some of the leftovers. Check that a saved file is there with Catalogue Disc.

**The cure.** Start the program by hand instead of with `RUN"ZICON`, and switch the typing off (this is what `ZICON.BAS` does, with one line added and without the title picture). At `Ready` type:

```
KEY 0,"goto 40"+CHR$(13)
MEMORY &7FFF:LOAD"zicon.rsx",&8500:CALL &8500:LOAD"dump.bin",&9000
FOR a=&85A9 TO &85D3 STEP 7:POKE a,255:NEXT
MODE 2:RUN"init"
```

Then the pointer and buttons work as before but type nothing: prompts wait for you, and one press of Execute in Sketch gives one point. Where the program says "Press a button to CONTINUE", or after a press in Sketch, it may then wait for a key on the keyboard: press the space bar (in Sketch, once after each press of Move, Execute or Cancel). The files saved are the same.

## Your first object: a box

1. Point at **UTILITIES** and press Execute. Move down to **TubeMaker** and press Execute.
2. Type each answer and press RETURN: `No. Sides` 4, `No. Levels` 2, `Side Size` 100, `Level size` 100.
3. After "Please Wait" a square shows, standing on one corner: you are looking straight down the box. The name is TUBE. Press the 4th rotate icon once to see it in 3D.
4. To save on a second disc: top left box, **Change Drive**, then **Move** for drive B.
5. Top left box, **SAVE one File**, type `BOX` and RETURN.
6. Bin icon: "Are You Sure ? Press MOVE TO CLEAR or CANCEL TO CONTINUE". Press **Move**. Top left box, **LOAD one File**, `BOX`.
7. After restarting the computer: `RUN"ZICON`, then **Change Drive** and **Move** again before **LOAD one File**, because the program always starts on drive A. Loading a name that is not on the drive gives "A Disk Error has occured repeat last action / Press a button to CONTINUE".

## Disc menu (top left box)

| Item | What happens |
|---|---|
| **LOAD one File** | `Enter LOAD name`: up to 8 characters, without `.3d`. The memory must be empty, else "CLEAR Memory before Using this Feature". |
| **SAVE one File** | `Enter SAVE name`: writes `NAME.3D`. Does nothing with no object. As usual on the CPC, an older file of that name becomes `NAME.BAK`. |
| **LOAD two Files** | asks for two names and holds both objects together (see below). |
| **Change Drive** | "EXECUTE TO USE Drive A, MOVE TO USE Drive B, CANCEL TO USE Drive C". Drive C is not a normal CPC drive: don't choose it. |
| **Catalogue Disc** | full `CAT` of the current drive (files and free space); **Move** continues. |
| **EXIT ZICON** | "Are You Sure ? Press MOVE TO CLEAR or CANCEL TO CONTINUE": **Move** resets the computer to BASIC's `Ready`, Cancel goes back. It says "CLEAR", but it quits, and unsaved work is lost. |

A name of more than 8 characters is asked again. An empty name cancels.

A disc holds 64 directory entries, and `.BAK` copies count. A SAVE to a full disc showed no message, saved nothing and switched the drive back to A.

## UTILITIES menu

### TubeMaker

Makes a prism, or a flat regular polygon. It needs an empty memory. It asks:

- **No. Sides:** 3 or more.
- **No. Levels:** how many copies of the polygon, joined by lines from corner to corner. With 1 you get a flat polygon and `Level size` is not asked. 2 gives a prism, 3 a prism with a middle ring.
- **Side Size:** sets the width. It is **not exactly the length of a side**: the corners are placed at a radius of *Side Size × cos(180°/sides)*. With 4 sides the side really is Side Size; with 3 sides of "100" the radius is 50 and a side 86.6; with 8 sides of "50" the radius is 46.2 and a side 35.4.
- **Level size:** distance between levels.

The object is centred and named TUBE. The first corner is on the +X axis, so a 4-sided tube looks like a diamond until you spin it. There is room for 400 points and 700 lines (400 sides with 1 level works).

Two limits that stop it without a proper message:

- With 2 or more levels, **sides × levels must not be more than 350**, because it writes sides × levels joining lines before dropping the last ring of them. 35 sides × 10 levels works; 36 × 10 stays at "Please Wait".
- **Level size × (levels + 1) must not be more than 32767**, or it stops with `Overflow in 1780`. Sizes are whole numbers: 33.3 is taken as 33.

### Sketch

Freehand drawing in the plane of the screen. It needs an empty memory. The top box shows "SKETCH CANCEL TO Exit".

- **Move** at a point starts a new run of lines there. The pointer may then stay still until you move the stick again or press a key: that is normal.
- **Execute** draws a line from the last point to the pointer. If you press Execute before any Move, the first line starts at the centre of the screen.
- **Cancel** finishes. The program waits for one key and then asks `Z Value?` for the depth of an extrusion: 0 or nothing keeps a flat drawing; a number above 0 gives a copy of the outline at that distance, half in front and half behind, with a line joining each corner to its copy.

**To get the `Z Value?` prompt to wait for you** (leftover characters otherwise answer it):

1. When the outline is finished, leave the pointer still and press **Move** 30 times or so. Each press uses up one waiting character and draws nothing.
2. Press **Cancel** once. Nothing visible happens: it was taken as the key the program was waiting for.
3. Press **Cancel** again. `Z Value?` appears and stays.
4. Type the depth, for example 100, and RETURN. (A third Cancel would answer with nothing and leave the drawing flat.)

The drawing gets the name "Sketch". To close a shape, press Execute on the starting point; this adds a second point there rather than reusing the first (Crush Data does not merge them). Even a very short press of Execute is often counted twice, leaving a second point and a zero-length line at each corner. That does no visible harm, but the file and the `P n L m` count are about twice what you drew.

The joining lines are right for an outline drawn as one run. If you used **Move** inside the drawing, one corner per extra run gets no joining line; add it with Edit.

### SphereMaker

It asks `No. Sides` and `Diameter`, **but it does not work in this version, with any values**. After the second answer nothing is drawn and no message appears. The program now believes it holds an object, so TubeMaker, Sketch and LOAD answer "CLEAR Memory before Using this Feature": clear with the bin icon.

The reason: line 1700, which should build the sphere, contains a `GOSUB` with no line number, and every pair of values that passes its check (at least 2 sides, diameter above 0) reaches it. Smaller values just return. If you have used Change Drive, the failure also switches back to drive A, and if no object has been made since the program started it stops with "Division by zero in 140 / Ready" (see "When it stops with Ready").

### Edit

"Execute = Line add, Move = Line Take, Cancel = Crush Data". Choose with the matching button.

- **Line add:** a small square follows the pointer, up and to the left of its tip. Put a point inside the square and press **Move**; it beeps and the square marks the point. Do the same on a second point: the line is drawn. Repeat for more. **Cancel** ends: "Lines Added = 1" (the count), then press a button. After you have picked the first point of a pair, Cancel does nothing unless the square is on a point: put it on any point and press Cancel.
- **Line Take:** the same, picking the two ends of each line to remove. It ends with "Lines Removed =".
- **Crush Data:** removes points that no line uses and says how many ("Points Removed ="). **One pass can leave some behind:** of two unused points that follow each other it removes only the first. Run it again until it reports 0.

Edit cannot create or move points; use Sketch to create and the lasso to move them.

### Mirror

Asks three times: "Press MOVE TO Mirror X", then "Mirror Y", then "Mirror Z". **Move** mirrors on that axis (you see it at once) and goes on to the next. **Cancel** leaves it as it is, but in practice **ends Mirror altogether**, because the same press is read again at the next questions. Releasing Execute at the wrong moment (it is still down from choosing Mirror) can pass over an axis, so look at which question is shown. To mirror only Y: Mirror, Move, Move, Cancel (X and Y are mirrored), then Mirror, Move, Cancel (X is put back). To mirror only Z: Move three times, then Move, Move, Cancel. The mirror is about the origin: mirroring X changes the sign of every x.

The Cancel press leaves a RETURN waiting, so a SAVE straight afterwards may seem to do nothing: choose **SAVE one File** again until the `Enter SAVE name` prompt stays.

### Re-Origin

Meant to move the point of the screen that the object is drawn and rotated about. The top box shows "EXECUTE TO EXIT RE-ORIGIN". Move the pointer and press **Move** to put the origin there; **Cancel** returns it to the middle of the screen; **Execute** leaves. In an emulator, the prompt went away after the pointer was moved or Move was pressed, and the object stayed where it was.

## STATUS menu

It shows the current settings; choose one and the top box shows, for example, "Dist= 1000 / New Val=?". Type the new value and RETURN. An empty answer or 0 keeps the old one. The settings can be changed only when there is an object. With two objects loaded, a new Dist or Pers is seen at once only on the selected one.

| Line | Meaning | Start value |
|---|---|---|
| **Dist** | distance of the viewer from the origin. A point at depth z is drawn at x × Pers / (Dist − z) | 1000 |
| **Zoom** | how much the two distance icons change Dist in one press | 100 |
| **Move** | how far one press of a move icon goes | 50 |
| **Pers** | projection scale; make it and Dist both larger for a flatter view | 1000 |
| **Rot** | degrees turned by one press of a rotate icon (done as two half steps) | 45 |
| **P n L m** | number of points and lines (information only) | |

A button held down repeats the step, and the values are saved in the object's file and come back when you load it.

## OUTPUT menu

| Item | What it does |
|---|---|
| **Screen** | `Enter SAVE name`: saves the whole screen as `NAME.zsc`, a 16K binary dump of screen memory (&C000 to &FFFF) in MODE 2. View it from BASIC with `MODE 2:LOAD"NAME.zsc"` (it appears in BASIC's colours). |
| **Graphics** | meant to save the lines as drawn on screen, in 2D, to `NAME.zgr` for your own BASIC programs. **It does not work:** it asks for a name, writes nothing, and the name stays in the top box. It opens a variable that was never set (`OU$` instead of the name). After Change Drive this failure switches back to drive A, and a second one stops the program with "Bad command / Ready". |
| **Epson Dump** | "Are You Sure ? Press MOVE TO DUMP or CANCEL TO CONTINUE": Move prints the screen on an Epson-compatible printer. |
| **Plotter** | "NOT AVAIABLE IN THIS VERSION" (the program's spelling). |
| **Colours** | asks `BORDER (0-27)`, `PAPER (0-27)`, `INK (0-27)`: CPC colour numbers. For example 1, 0, 26 gives white lines on black with a dark blue border. If ink equals paper you get black ink on white. |

## Magnify

Press the zig-zag icon and answer `X-mag=`, `Y-mag=`, `Z-mag=` with percentages: 200 doubles that direction, 50 halves it, an empty answer or 0 means 100. This changes the object's coordinates, not just the view. The values offered are the ones typed last time.

## Lasso: moving one point

Press `0>`: "Select POINT to 'LASSOO'", and the icon lights. Put the small square over a point and press **Move**. The rotate, distance and move icons now act on that point alone; for example the right outline arrow moves just that corner by the Move value. Press `0>` again to release it. If no point was under the square, nothing is selected. In this mode the rotate and distance icons also push the point away from the Z axis by the Move value (the 7th icon pulls it in), so check the result; the move icons are the predictable tool.

## Two objects

**LOAD two Files** asks for two names, loads both `.3D` files into one model and lights both `1` and `2` in the icon row. The top box shows both names, the second one first. Icons then act on the selected object(s):

- both lit: pressing a number keeps **only that one**;
- only one lit: pressing the other number adds it.

This lets you place one object against the other. **SAVE one File** writes both together as a single object, which is the way to build up a model from parts. The settings (Dist and so on) come from the **first** file.

## Files

### NAME.3D (the object)

Plain ASCII, written with BASIC `PRINT #9`, lines ending CR LF, ended by a &1A byte (the rest of the last 128-byte record is junk). No AMSDOS header. Numbers are separated by spaces, padded into columns:

1. number of points minus 1;
2. one line per point: `x y z` (y up, z towards the viewer);
3. number of lines minus 1;
4. one line per line: `start end`, point numbers counted from 0;
5. `Dist Move Zoom step Pers`, where *step* is the Rot value × π / 360 (0.3927 for 45).

A file written by another program in this shape loads too. The program disc has `ZDATA.BAS`, an example that turns `DATA` statements (a cube) into a `.3d` file, and sample objects: CAM, CHALICE, CUBE, GUNSHIP, HEX, LOGO, NUT, RING, ROTOR, RUBIC.

### NAME.zsc, NAME.zgr

`.zsc` is a screen picture (above), with an AMSDOS header. The disc also has `ZDRAW.BAS` and `ZDRAW2.BAS`, which draw `.zgr` files: a list of 2D lines. This version cannot write them.

## When it stops with "Ready"

An error can drop the program into BASIC, with its message and `Ready` written across the drawing. Your object is still in memory. **Do not type RUN.** Press `f0` (the 0 on the numeric keypad), which the program has set to type `goto 40`, or type that and press RETURN. The screen comes back with the object; save it.

Disc errors (such as a name that is not there) show "A Disk Error has occured repeat last action"; press a button. Running out of room shows "OUT OF MEMORY !!!!!".

After **Change Drive** the error handling is changed: the next error of any kind switches back to drive A, and a second one stops the program. Check the drive in the top box before saving.
