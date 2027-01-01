# Using CAD-M (Commodore 64, 1989), a 3D wire-frame program

[![A farmhouse and its water tank on legs](pictures/cad-m-c64.png)](https://youtu.be/78gudwnDNbA)

CAD-M is a 3D wireframe design program for the Commodore 64. You build an object out of flat polygons in a cube of space (the "world box"), turn it and look at it from any side, and save it to disk. It was written by Mike Milroy and published on *Loadstar* #64 ((C) 1989 Mike Milroy). Its loader calls itself "cad-m v.2". Its own manual calls it Computer Assisted Design and speaks of "about 80 commands" in four menus.

There's a [film of drawing a water tank on legs](https://youtu.be/78gudwnDNbA) in it.

## Starting it

The disk side that carries CAD-M needs these files: `cad boot`, `co2r`, `co2z`, `co2p` (the program), `cad-m.docs` (the manual), `enhanced demo` and `ol2z 3d` (a demonstration), and some sample drawings (`house`, `jet`, `spider`, `butterfly`, `king rat`, `cad-m logo`, `cad frame`, `cad frame 2`).

On a Commodore 64 with a 1541 drive, or an emulator of one:

1. Switch the machine off and on, so that it is freshly reset.
2. Type `LOAD"CAD BOOT",8` and then `RUN`.
3. At the title choose:
   - `1. LOAD CAD-M` starts the program. Loading takes a few minutes at real speed.
   - `2. PRINT CAD-M MANUAL` runs a program that prints the manual: its screen offers SPACE to print, or Q to quit to the main program.
   - `3. FIND OUT ABOUT ENHANCED CAD-M` says that an enhanced CAD-M with colour fills and hidden surface removal is available (for details, run `ENHANCED DEMO`) and asks `Run the demo? (Y/N)`. `Y` runs the demo, which draws in filled colours and ends at BASIC's `READY`: its last picture is a filled spider, with `END OF DEMO` under it. The enhanced program itself is described here only as far as that demo shows it.
   - `4. RETURN TO LOADSTAR` goes back to the Loadstar magazine's own menu; started as here, from the program's disk side alone, the screen only went black.

If it answers `shut off computer (to reset) before running this program`, something else has changed the machine since it was switched on: reset and start again.

**In the VICE emulator** (`x64sc`, with true drive emulation of a 1541), attach the disk image and autostart `cad boot`:

    x64sc -drive8truedrive -autostart "DISK.d64:cad boot"

Warp mode (Alt+W) shortens the loading. Switch it off again before you use the program. Use a copy of the disk image if you mean to save on it. The disk has only 20 blocks free; a blank formatted disk is better for your drawings.

## Controls

CAD-M needs only the keyboard; a joystick in port 2 does the same things.

| C64 | VICE, default keyboard layout | use |
|---|---|---|
| cursor keys, or joystick | arrow keys | move the menu highlight; move things while a command is held |
| C= (Commodore) key, or fire | Tab | choose the highlighted command; hold it to move things |
| RETURN | Enter | leave a menu; finish typing |
| CTRL (held) | left Ctrl | finer steps while moving or turning |
| SHIFT + CLR/HOME | Shift + Home | front view, the drawing back in the middle, magnification 9 |
| RUN/STOP | Esc | stop a directory listing or a redraw |

Commands are not typed. A flashing highlight sits on one command of the menu; move it and press C=/fire.

In MENU #1 some commands act while you **hold** C=/fire on them and push a direction: `CURSOR`, `SLIDE`, `ROTATE`, `MAG`, `CLOCKWS`. The yellow ones use all four directions, the grey ones two. When you release the button the highlight jumps back to the middle of the menu (`CURSOR`).

The program is slow to react while it redraws. Hold keys a moment rather than tapping them.

## The screen

The upper part is the drawing. The bottom three lines are MENU #1:

```
ENTER     MENU 2   COORDS     X+00000.  FRNT  1
PUT PNT   CURSOR   MAG        Y+00000.  T P2  2
SLIDE     ROTATE   CLOCKWS    Z+00000.  M 09  3
```

- `X Y Z`: the position of the 3D cursor. In the front view X runs to the right, Y up, and Z out of the screen towards you.
- `FRNT`, `LEFT`, `BACK` ...: the current view.
- `T` or `F`: true or false (relative) coordinates.
- `P0` to `P3`: perspective. `M 09`: magnification.
- `1 2 3`: the three drawing colours; the marked one is active.

The world box is shown as three sides of a cube. It is 16,896 units on a side, from -8448 to +8448 on each axis, with 0,0,0 in the middle.

## The ideas you need

- **3D cursor** (`+`, flashing): where the next point goes. It cannot leave the world box.
- **Polygon**: a list of points joined by straight lines. The last point is joined back to the first. Even a line is a polygon, of two points.
- **Unentered polygon**: the one you are still making or changing. `ENTER` puts it into the drawing (the manual calls it the display file). Choosing a command that changes a polygon takes it out again until you `ENTER`. Commands that cannot do that by themselves answer `UNENTERED POLYGON`.
- **Flashing polygon**: the selected one. Its points flash; one of them is larger, the **big flashing point**. Editing commands act on the flashing polygon or on that point. A polygon you have just entered stays selected. With nothing selected the command answers `NO FLASHING POLYGON`.
- **Faces**: a polygon has a front and a back. The side you see when you draw it is the front and is drawn solid; seen from behind it is drawn dotted.
- **Redraw**: the picture is drawn again after you turn, move or magnify the view, or with `SKETCH`.

Rules the manual gives for drawing: no twisted polygons, no needless points along a straight side, no two polygons passing through each other, and if possible none lying edge-on against each other.

## Your first drawing

A triangle, typed in by coordinates, turned, saved and loaded again. It uses the keyboard; a joystick works the same way. "Choose X" means: move the highlight to X with the arrow keys and press C=/fire (Tab in VICE).

1. Start CAD-M. You see the world box and MENU #1.
2. Choose `COORDS` (from the middle of the menu: right, then up). A typing cursor appears in the X readout. Type `-04000-02000+00000`: for each value the sign and five digits. The cursor moves on to the next value by itself. Press RETURN. The `+` cursor is now low on the left.
3. Choose `PUT PNT` (left). A `P` appears: the first point.
4. Choose `COORDS`, type `+04000-02000+00000`, RETURN. Choose `PUT PNT`. A line joins the two points.
5. Choose `COORDS`, type `+00000+04000+00000`, RETURN. Choose `PUT PNT`.
6. Choose `ENTER` (up, then left). The triangle closes and flashes: it is in the drawing and selected.
7. Look at it from the side: choose `MENU 2` (up), then in the right-hand column `LEFT`. The status says `LEFT` and the triangle is seen edge-on. Choose `MENU 2` again and `DEFLT` to come back to the front.
8. Save it: choose `MENU 2`, then `DISC`. In the disk menu the highlight starts on `RETURN`; go left twice and down once to `SAVE` and press C=/fire. Type `first` and press RETURN. `SAVING` appears. When the drive has stopped, press RETURN again to get back to MENU #1.
9. Quit, then start CAD-M again. Choose `MENU 2`, `DISC`, then `LOAD` (left twice from `RETURN`). Type `first`, press RETURN, and after loading press RETURN again. The triangle is back, in the front view. A loaded drawing is shown without the world box; `BNDRY` in MENU #2 brings the box back.

In VICE, quit with Alt+Q (or the window's close button). If the emulator is ended abruptly right after a save, the file stays unclosed (`*SEQ`, 0 blocks) and is lost.

## MENU #1

| command | what to do | what happens |
|---|---|---|
| `ENTER` | choose | Puts the unentered polygon into the drawing and ends the mode you are in (BOX, CIRCLE, DRAG, TIP ...). `ENT` shows over the cursor. A large solid can take 10 seconds. |
| `PUT PNT` | choose | With the `+` cursor: adds a point there (`P` shows). With the `O` cursor: looks for a point inside the `O` and selects its polygon. It does nothing in DRAG, TIP, STRTCH, GROW, MOVE 1, CIRCLE and BOX. |
| `SLIDE` | hold and push | Moves the picture up, down, left or right. |
| `MENU 2` | choose | Opens MENU #2. |
| `CURSOR` | hold and push | Moves the `+` or `O` cursor up, down, left or right **on the screen**. It cannot move towards you or away: turn to a side view for that. The longer you push, the faster it goes. In BOX, CIRCLE, DRAG and the other modes this is what changes the shape. |
| `ROTATE` | hold and push | Turns the view. |
| `COORDS` | choose, type | Types the cursor's position. Sign and five digits for X, then Y, then Z; the field moves on by itself; cursor keys move between the fields (SHIFT + CRSR down goes up one); RETURN ends. Also works in DRAG, F DRAG, BOX, CUBE and MOVE 1. |
| `MAG` | hold, push towards or away | Pull towards yourself to magnify. With perspective 0 or 1 the picture just grows; with 2 or 3 the object comes towards you, and you can be inside it. |
| `CLOCKWS` | hold, push right or left | Turns the picture clockwise (right) or counter-clockwise (left) on the screen. |

## MENU #2

Choose `MENU 2` in MENU #1. MENU #2 covers the lower part of the screen with five columns. A `*` marks the settings that are on. Choosing a command (or a blank space) returns to MENU #1. The highlight moves one command for each press and stops at the edges.

```
CURSOR     ------ 1 POLYGON ------   DISPLAY     VIEW
T COOR     DRAG      ADDPNT          (*)         DEFLT
F COOR     BOX       DELPNT                      LEFT
F0COOR     TIP       DELPLN                      RIGHT
+          STRTCH    COL 1           (*)         TOP
O & +      CIRCLE    COL 2           BNDRY       UNDER
O ONLY     GROW      COL 3           PERS 0      BACK
-          CUBE                      PERS 1      FRONT
CENTER     MOVE 1    COLCHG          PERS 2
FOLLOW     ALL       1 FACE          PERS 3      MENU 3
           DUPLCT    2 FACE          SHOW        DISC
EXIT       ENCLOS    ABFACE          DOTS        NEW
EX&CLR                               HIDE        F DRAG
```

### Selecting a polygon

The polygon you just entered is already selected. For another one:

1. Choose `O ONLY` (to select only) or `O & +` (to select and put the `+` cursor exactly on the point).
2. A flashing `O` appears. Move it onto a point (a corner) of the polygon with `CURSOR` held. `O` works on the screen picture, so turn the view first if points hide behind each other.
3. Choose `PUT PNT`. If a point is inside the `O`, all the points of its polygon flash and the found one is bigger.

`-` stops the flashing and hides both cursors. Do this first if you want the `O` to start somewhere other than on the big flashing point.

### Cursor column

| command | what it does |
|---|---|
| `T COOR` | the readout shows true coordinates (0,0,0 = middle of the world box); `T` in the status |
| `F COOR` | the readout shows coordinates measured from the false origin; `F` in the status. The cursor does not move: only the numbers change |
| `F0COOR` | makes the cursor's present position the false origin; the readout goes to zero and `F` shows. Use it to draw to given measurements from a starting point |
| `+` | shows the 3D cursor: on the big flashing point if there is one, otherwise at the centre of the screen |
| `O & +` | search cursor; when it finds a point the `+` goes exactly there. This is how you join a new polygon to an old one |
| `O ONLY` | search cursor only |
| `-` | hides `+` and `O` and stops all flashing |
| `CENTER` | moves the picture so that the `+` is in the middle of the screen; its position in the box does not change |
| `FOLLOW` | on/off. When on, holding `CURSOR` and pushing up or down walks the `+` along the edges of the flashing polygon, round its corners, one way for up and back for down; an `F` shows over the cursor once it moves. With nothing flashing you first pick a point with the `O` |
| `EXIT` / `EX&CLR` | leave to BASIC, keeping or clearing the screen; type `CAD` and RETURN to come back, the drawing is still there |

### Making polygons

**By points.** Move the cursor (`CURSOR` or `COORDS`), `PUT PNT`, repeat, then `ENTER`. A polygon holds **at most 16 points**: the 17th point starts a new polygon (the first 16 are entered for you), and the new one does not take over the last point of the old one. `ADDPNT` on a 16-point circle does the same. After typing coordinates, look at the readout: a key pressed too briefly while the program is busy is missed, and the numbers come out wrong. Until `ENTER` the closing line is not drawn; `ENCLOS` draws it without entering.

**`BOX`** — a rectangle. Put the `+` on one corner and choose `BOX`. `BOX` shows over the cursor and `HOROZ` / `VERT` show the size. Move the opposite corner with `CURSOR` or `COORDS`, then `ENTER`. The box lies parallel to a side of the world box; use `TIP` to set it at an angle. From -2000,-2000 to 2000,2000 both sizes read 4000.

**`CIRCLE`** — a 16-point circle round the `+`. `CIR` shows over the cursor. Hold `CURSOR` and pull down to make it larger, then `ENTER`. Near the edge of the box it answers `OUT OF BOUNDS`: move away, or magnify first (which gives a smaller starting size).

**`CUBE`** — makes a solid from the flashing polygon: a second copy of the polygon and one side polygon for each edge. A square gives a 6-sided box, a circle a cylinder of 18 polygons. `CUB` and `A` show over the cursor. Move the new end where you want it with `CURSOR` or `COORDS` (the end moves by the difference between the new cursor position and the big flashing point), then `ENTER`. Before entering you can go straight on to `TIP`, `GROW` or `STRTCH` to shape the new end.

### Changing the selected polygon

Choose the command, do the change, then `ENTER` to put the polygon back and end the mode. `CTRL` gives finer steps.

| command | how | notes |
|---|---|---|
| `DRAG` | `CURSOR` or `COORDS` | moves the whole polygon; the big flashing point goes where the cursor goes. `DRG` shows |
| `TIP` | hold `CURSOR`, push right or left | turns it in the plane of the screen about the big flashing point. Readout in degrees (`+030 DEG`). To tip in another plane, change the view first |
| `STRTCH` | hold `CURSOR`: left/right for width, down (towards you) for height | the big flashing point stays where it is. `STR` shows; `HOROZ` and `VERT` are the width and height. The manual says that pushing forward shrinks |
| `GROW` | hold `CURSOR`, pull down to enlarge | same factor in both screen directions, about the big flashing point. `GRO` shows. The axis pointing out of the screen is not scaled, so a slanted polygon changes its angle |
| `MOVE 1` | `CURSOR` or `COORDS` | moves only the big flashing point |
| `ADDPNT` | move, `PUT PNT`, repeat | the outline opens after the big flashing point and new points go in there |
| `DELPNT` | choose | deletes the big flashing point |
| `DELPLN` | choose | deletes the whole polygon |
| `DUPLCT` | then `CURSOR` or `COORDS` | a copy appears on top of the original, in `DRAG` mode |
| `ALL` | on, during `DRAG`, `TIP`, `STRTCH`, `GROW` or `MOVE 1` | polygons that touch this one at **exactly** the same points change with it. `A` shows over the cursor if any do. You see the others move only after a redraw (`SKETCH`, or any turn). With no mode on, `ALL` starts `DRAG` |

### Colours and faces

- `COL 1`, `COL 2`, `COL 3` set the active colour (shown at the right of MENU #1, and as the colour of the screen border). New polygons, and an unentered one, get it.
- `COLCHG` gives the flashing polygon the active colour: choose `COL 2`, then `COLCHG`.
- `1 FACE` makes the flashing polygon face you as you see it now: solid from here, dotted from behind. To fix a face that is wrong, turn to the side it should face, select it and choose `1 FACE`.
- `ABFACE` ("about face") reverses it.
- `2 FACE` makes it face both ways: it is drawn solid from either side. It works on a polygon that faces you as well as on one that faces away.

Which way a new polygon faces depends on the side you were looking from when you made it.

### Display

The picture is drawn again by `SKETCH` and after every turn, move or magnification.

| command | effect |
|---|---|
| `SKETCH` | redraws. It has no visible name in the menu: it is the top line of the DISPLAY column, which shows only a `*` mark |
| `BNDRY` | world box on/off |
| `PERS 0` | no perspective: distance does not change size |
| `PERS 1`, `2`, `3` | slight, normal (start-up), exaggerated. Choosing `PERS 1` also changed the magnification readout from `M 09` to `M 08` |
| `SHOW` | all polygons solid, whichever way they face |
| `DOTS` | back faces dotted (start-up) |
| `HIDE` | back faces not drawn, those of the world box too |

`HIDE` hides back faces only; a face in front does not cover what is behind it.

### View and the rest

- `DEFLT`: front view, magnification 9, object centred.
- `LEFT`, `RIGHT`, `TOP`, `UNDER`, `BACK`, `FRONT`: turn the object to that side (the status reads `LEFT`, `RGHT`, `TOP`, `UNDR`, `BACK`, `FRNT`). These also set the axis for turning an object about itself.
- `F DRAG`: moves the **whole drawing** inside the world box, with `CURSOR` or `COORDS` (the box stays where it is); end with `ENTER`. Useful before saving a part that will be merged with others.
- `NEW`: erases the drawing. You must **hold** C=/fire for about two seconds. The colour goes back to 1.
- `MENU 3`, `DISC`: the next two menus.

## MENU #3: units, colours, notes

Choose `MENU 3` in MENU #2. RETURN leaves.

- **Decimal point** `XXXXX.` `XXXX.X` `XXX.XX` `XX.XXX` `X.XXXX` `.XXXXX` and **range** `08448` `16896` `33792` `67584` change only how the X Y Z readout shows numbers. The points stored do not change. Example: with range 67584 (8 times) and `XXX.XX`, a Y of 4000 (at range 8448) reads `+320.00`. In false coordinates at the largest range a value can pass 99999 and lose its first digit.
- `(STEP) 1 2 4 8` stands beside the ranges: the multiple of 8448 that each gives.
- **`NEWCOL`** changes the four colours. A `+` marks the colour in each of four rows (background, 1, 2, 3). Up and down pick the row, left and right pick the colour, which changes on screen at once. C=/fire ends; then RETURN.
- **`NOTES`**: two lines of 40 characters that are saved with the drawing and shown here again after loading. Type, then RETURN.

## The disk menu

Choose `DISC` in MENU #2. The lines below show `(NAME)` and `(NAME OF CURRENT FILE)`. Drawings are sequential (`SEQ`) files with no extension, on device 8.

```
LOAD    SCRATCH    RETURN   MERGE   DIRECTY
SAVE    SAV&REP                     NEWDISC
```

- **`SAVE`**: type a name (16 characters fit), RETURN. While a polygon is still being made, `SAVE` answers `UNENTERED POLYGON` and saves nothing: `ENTER` it first. `SAVING` appears and the word stays after the save is done; RETURN leaves. If a file of that name exists, use `SAV&REP`.
- **`SAV&REP`**: saves over an existing file.
- **`LOAD`**: replaces the drawing with the file. Name, notes, colours, decimal point and range come with it; the view is the front view. Use `DIRECTY` first to check the spelling.
- **`MERGE`**: adds the polygons of a file to the drawing in memory, at their own coordinates. No more than 252 polygons in all.
- **`SCRATCH`**: deletes a file from the disk: choose it, type the name in the `(NAME)` field, RETURN. It does not ask again.
- **`DIRECTY`**: lists the disk in the upper part of the screen. RUN/STOP stops it.
- **`NEWDISC`**: **formats the disk in the drive**, giving it the name in the `(NAME)` field and destroying what is on it.
- **`RETURN`**: back to MENU #1; the RETURN key does the same.

The name field keeps the last name you used. If you type a shorter name over it, delete or type spaces over what is left, or the old ending stays part of the name.

There is no import, export or printing of drawings in the menus or the manual.

## Control from BASIC

CAD-M stays in memory when you leave it, and a BASIC program can drive it (the `enhanced demo` on the disk is an example).

- `EXIT` in MENU #2 goes to BASIC's `READY` with the picture still on screen; `EX&CLR` does the same and clears the screen. Type `CAD` and RETURN to come back.
- In a program, `CAD` hands over to CAD-M. **Everything after it, on that line and on the following lines, is read as CAD-M commands until `XX`** (or `XC`). Commands are two characters, separated by colons. Do not repeat `CAD` on the next line: that gives `?SYNTAX ERROR`.

This loads the drawing `first`, sets the strongest perspective and turns it a quarter of the way round (four steps to the right):

    10 CAD:LD"FIRST":CO:P3
    20 RR:RR:RR:RR
    30 XX

Choose `EXIT`, type it in, and `RUN`. Afterwards `CAD` takes you back to the menus.

| commands | meaning |
|---|---|
| `LD"name"` | load a drawing. Print `{CLR}` and a message first: the picture cannot stay on screen during a load |
| `CO` | repair the colours of the drawing area; use it after `LD` |
| `SK` | sketch (redraw) |
| `DS` `DD` `DH` | show all / dot the back faces / hide them |
| `O+` `O-` | outline on / off |
| `M+` `M-` | magnify more / less |
| `P0` `P1` `P2` `P3` | perspective |
| `RL` `RR` `RU` `RD` | turn left, right, up, down, one step |
| `CW` `CC` | turn clockwise / counter-clockwise |
| `SL` `SR` `SU` `SD` | slide |
| `VD` `VF` `VB` `VL` `VR` `VT` `VU` | view: default, front, "bottom", left, right, top, under, as the manual lists them |
| `XC` | the rest is ordinary BASIC (leaves as `EX&CLR` does) |
| `XX` | back to BASIC, leaving the bottom three lines |

There is no command for finer steps; hold CTRL as you would by hand.

BASIC has only about 12,800 bytes free, shared with the drawing. If a large BASIC program is in memory, `LOAD` can fail with `OUT OF MEMORY`. Addresses CAD-M uses, to be left alone by your own programs: 166-182, 737-742 and 14848-65535.

## The drawing file

A drawing is a `SEQ` file with no extension; CAD-M writes nothing else. It is small (one block for a few polygons). Its layout, for those who want to read it elsewhere (worked out from saved files, not from the manual; numbers are 16-bit, big-endian, signed):

| offset | size | content |
|---|---|---|
| 0 | 1 | 3 |
| 1 | 16 | name, stored **backwards** |
| 17 | 80 | notes, stored backwards, as C64 screen codes with bit 7 set |
| 97 | 4 | colours: colour 3, colour 2, colour 1, background |
| 101 | 1 | decimal point: 6 minus the number of decimal places (6 = `XXXXX.`, 4 = `XXX.XX`, 1 = `.XXXXX`) |
| 102 | 1 | range (0 = 8448, 1 = 16896, 2 = 33792, 3 = 67584) |
| 103 | 3 | usually 80 80 80 (meaning unknown) |
| 106 | 1 | number of polygons + 3 |
| 107 | | the polygons |

Each polygon is 6 bytes for each point (in the order Z, X, **minus** Y), then 12 bytes (two points that give the direction of its face), then one flag byte: bits 7-6 the colour (1-3), 0x20 face turned round, 0x10 two-faced, low four bits the number of points (0 means 16, the most there can be). A polygon of n points takes 13 + 6n bytes. A polygon that was selected and entered again (after `DRAG`, `MOVE 1` and the like) goes to the end of the file, with the point it was selected by stored last. The view, perspective, true/false setting and false origin are not saved.

## Limits

- At most 16 points in a polygon; at most 252 polygons.
- About 12,800 bytes of memory; each polygon needs 13 bytes and 6 per point.
- The world box: -8448 to +8448 on each axis.
- A disk drive that uses only addresses $D000-$DFFF; the manual asks for a 1541.

## Traps

- **Hold keys a moment**, above all when typing coordinates, and check the readout.
- **NEW** does nothing with a short press. Hold C=/fire for about two seconds. There is no undo, neither for `NEW` nor for `DELPLN` or `DELPNT`.
- **`NEWDISC` formats the disk.**
- **Save to a disk with room.** The program disk has only 20 blocks free.
- **A shorter file name** typed over a longer one keeps the old ending. Delete it or type spaces.
- **Do not switch off, reset or kill the emulator straight after saving** before the drive has finished: the file can be left unclosed (`*SEQ`, 0 blocks).
- A **loaded drawing has no world box** until you choose `BNDRY`.
- The view, perspective, true/false mode and false origin are **not saved**.
- `CURSOR` moves only across the screen. For depth use `COORDS`, or turn to a side view.
- `NO FLASHING POLYGON`: select a polygon first (`O ONLY`, then `PUT PNT` on one of its points).
- The back of a face is drawn dotted: a polygon that looks dotted from the front was drawn from behind or has been turned about. `1 FACE` mends it.
- CAD-M takes memory from BASIC, and its loader insists on a freshly reset machine.
