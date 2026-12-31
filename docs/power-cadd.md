# Using Professional Power CADD 6.5 (DOS, 1992)

[![A hand wheel for an irrigation headgate](pictures/power-cadd.png)](https://youtu.be/e8MRYUYtOQk)

Professional Power CADD, "ProCadd" or "ProPower CAD" for short, is a two-dimensional drafting
program for DOS from Professional Power Cadd, Inc. of New Orleans, distributed as shareware. Its
STATUS screen reads `ProPower CAD version 6.5.0 19 October 1992`; its documents call it 6.5.0w.
You draw in real sizes (inches and feet, or centimetres) on a drawing area without edges, with a
menu column at the side and a mouse. It saves its own `.DWG` drawings, symbol sets and parts, and
plots in HP-GL or DMPL, to a plotter or to a file.

The program's own manual is `CADMANUL.TXT`. Where it differs from what the program does, this page says so.

There's a [film of drawing a hand wheel for an irrigation headgate](https://youtu.be/e8MRYUYtOQk) in it.

## Read this first

- **F10 leaves the program at once**, without asking (in DOSBox-X; the manual and help
  list other duties for it). See [Keyboard](#keyboard).
- **SAVE DRAWING needs a NUMBER.** With that field empty the SAVE DRAWING button at the bottom
  does nothing, with no message, and no file is written.
- **NEW DRAWING clears the screen at once**, with no question. **RESTORE**, which appears in the
  menu right after, brings the drawing back.
- **The last drawing comes back every time you start.** It is kept as a working file, not as a
  saved drawing. Save it with DWG FILES > SAVE DRAWING to keep it.
- **In SAVE DRAWING, give the file name with `.DWG`.** The program doesn't add it.
- **The fields of the save screen keep their old text**, and typing adds to it. Press Home and
  then Delete until a field is empty before you type a new value.
- **There is no general undo.** After DELETE and some other operations a **RESTORE** item
  appears in the menu and takes back the last one.
- **Colour 1 is black**, so it can't be seen on the standard black screen.
- **A mouse driver is required**; the program will not start without one.

## The files you have

The distribution is unpacked and installed with `install`. The installed directory `\CAD650` holds:

| Item | What it is |
| --- | --- |
| `PROCAD.BAT` | Starts the program (`CAD.EXE`), and runs the help reader when you ask for help |
| `CAD.EXE` | The program |
| `PHDR.EXE`, `CADDSTAR.PHD` | The help reader and the help text |
| `CADMANUL.TXT` | The operations manual |
| `RELNOTES.TXT`, `INSTALL.TXT`, `1ST_INFO.TXT` | Quick tour and features, installation, ordering |
| `PARAMS.TXT` | Description of the settings file |
| `CAD.ICO` | An icon for Windows |
| `DRAWINGS\` | Drawings; six samples `SAMPELEC`, `SAMPFIL`, `SAMPHOUS`, `SAMPLAY`, `SAMPSEN`, `SAMPTXT` (`.DWG`) |
| `SYMBOLS\` | Symbol sets `ELECTSYM.SYM` and `MECANSYM.SYM` |
| `STDPARTS\` | Parts library, empty at first |
| `SESSION\` | The settings file `PARAMS`, the working drawing `ENT.SES` and other working files |
| `PLOTTERS\` | Plotter drivers `HP`, `HI`, `PR`, `SP` |
| `FONTS\` | Lettering fonts 0 and 1 |

## Installing and starting

The program needs DOS 3.3 or later, a 286 or better, 640 KB, CGA, EGA or VGA, a Microsoft
compatible mouse and about 2 MB of disk. It runs in DOSBox-X with the default S3 VGA
machine and DOSBox-X's own mouse support.

1. Put the unpacked distribution files in a folder, for example `DIST`, and mount its parent as
   drive C in DOSBox-X: `mount c /path/to/folder`, then `c:`.
2. `cd DIST`, then `install`. It makes `C:\CAD650`; press Enter to continue and again at the end.
   (Ctrl+C aborts.)
3. `cd \CAD650` and type `procad`.

Ways to start:

- `procad` — reopens the drawing you had when you last left.
- `procad NAME.DWG` — opens that drawing; a name without a path is found in `DRAWINGS`.
- `cad NAME.DWG D:\PATH\ENT.SES` — also puts the working file elsewhere, for instance on a RAM
  disk.
- `procad dwgini` — starts with an empty working drawing, for when a damaged working file stops
  the program loading.
- `procad symini` — the same for the working symbol set.

The standard screen is VGA 640 x 480. Other modes are set with `display=` in the settings file
(see [Settings](#settings)).

## The screen and how the menus work

The drawing window fills the left of the screen. The menu column on the right lists, from the top:

| Group | Items |
| --- | --- |
| Draw | LINE, RECTANGLE, CIRCLE, WINDOW |
| Change | MOVE, COPY, GROUP, COMBINE |
| Annotate | DIMENSION, TEXT, SECTION, DELETE |
| Transform | ROTATE, SCALE, TRANSLATE, ATTRIBUTES |
| Curves | ELLIPSE, SPLINE, FILLET, PORTS |
| Files | DWG FILES, PLOT/PRINT, DWG SET UP, EXIT |
| System and libraries | HELP, SHELL, STATUS, SYMBOL, SYM FILES, STD PARTS |

(The group names are this guide's; the screen shows only the items.)

Click an item to open its menu. **Click on the word itself**: a click in the blank space after a
short word such as TEXT does nothing. The item's name then heads the column. **Click that heading or
press Esc to go back.** In a tool menu you find, from top to bottom:

- the variants of the tool, with `*` before the one in use;
- options and values (a value is changed by clicking it, typing and pressing Enter);
- on drawing tools, the **attribute bars**: colour, line structure, WIDTH and LAYER, each with `-`
  and `+`;
- the **view locator** (see [Looking around](#looking-around-window-and-layers));
- the **point facilities** (see [Giving points](#giving-points-distances-and-directions)).

The attributes you set apply to everything drawn afterwards, until you change them.

The program's words for what you draw: an **element** is one basic thing (a line, a circle, a
spline); an **entity** is what you pick as one item, a single element or a permanent combination of
several. A **group** is a temporary selection; **COMBINE** makes it permanent.

## Keyboard

Esc goes back to the main menu (pressed twice it also leaves a tool that is half done).

**Function keys in DOSBox-X.** Only these four did anything, from the main menu:

| Key | What happens |
| --- | --- |
| F7 (also Alt+F7) | SECTION |
| F8 | DELETE |
| F9 | DWG SET UP |
| F10 | **EXIT**, at once |

F1 to F6, F11 and F12 did nothing, and neither did Shift+F1, F2, F3 and F5 or Ctrl+F4, F5 and
F6 (Shift+F7 opens SECTION like F7), so **use the mouse**. F7 to F10 behave like the Alt
stand-ins that the manual gives for keyboards without F11 and F12, without needing Alt.

**As documented.** The manual's appendix and the help agree that F1 to F12 are the first twelve
items of the main menu (LINE to DELETE) and Shift+F1 to Shift+F12 the next twelve (ROTATE to
EXIT), with Alt+F7 to Alt+F10 standing in for F11, F12, Shift+F11 and Shift+F12. They
disagree about the rest:

| Item | Manual | Help screen |
| --- | --- | --- |
| HELP | Ctrl+F1 | Alt+F1 |
| SHELL | Ctrl+F2 | Alt+F2 |
| STATUS | Ctrl+F3 | Alt+F3 |
| SYMBOL | Ctrl+F4 | Ctrl+F3 |
| SYM FILES | Ctrl+F5 | Ctrl+F4 |
| STD PARTS | Ctrl+F6 | Ctrl+F1 |
| sample the system beeps | Ctrl+F3 | Alt+F4 |

**Ctrl+R** redraws (RELOAD).

In tool menus, a point facility can be chosen by typing its first letter, for instance `M`
midpoint, `C` circle centre, `I` intersect, `D` direction and distance, `H` hold.

## Giving points, distances and directions

### Points

When a tool waits for a point you can:

- **Click.** A click near an existing element attaches to it, or to its end point. The reach is
  3 pixels unless changed (`pick_app=`, manual). Where two elements cross, a click only takes one
  of them: use INTERSECT. To place a point close to something without snapping to it, move the
  cursor there and press Enter instead of clicking.
- **Type coordinates**: X, then Y, each with its letter and a sign if negative, then Enter. For
  example `2x1y` is 2 right and 1 up from the origin, `-2x0y` 2 left. One Enter sets the point.
- **Type a step from the last position**: `2DX` or `-.5DY`, then Enter.
- **Step with the arrow keys**: an arrow moves one unit; type a number first to move that far
  (`1` then Up moves one up). Then Enter.

A bare number is inches, or centimetres in metric mode. Feet, inches and fractions can be
written as `5' 3.5"`, `5' 3 1/2`, `5.25' 1/2"`, `63.5"` or `63 1/2`. Units `mm`, `cm`,
`dm`, `m`, `km`, or `in`, override the mode. Feet work inside coordinates too:
`1'x0y` is 12 inches to the right.

The TEXT tool is the exception: while you type text, coordinates are just letters, so pick the
text's position with the mouse.

### Point facilities

At the bottom of most tool menus. Click one, then answer it.

| Item | What it gives |
| --- | --- |
| LAST POINT | the point given last |
| GRID ON / GRID OFF | a patch of grid dots that follows the cursor. With it come **SPACING=** (also key `S`; type a distance and Enter) and **ORIGIN** (key `O`, then a point the grid should pass through). The manual says points can then only be placed on grid points |
| ALIGN | X from the first pick, Y from the second |
| CIR CEN | centre of a circle, arc or ellipse: pick it away from an arc's ends. It can also take three points of an imaginary circle |
| MIDPOINT | middle of a line, or halfway between two points |
| INTERSECT | where two elements cross: pick one, then the other. Two pairs of free points can stand for lines |
| DIR/DIST | a point at a direction and distance from the last point: give the direction, then the distance |
| PORTS ON / PORTS OFF | whether entities that have ports can only be attached to at their ports (see [Ports](#ports)) |
| HOLD | gives a point that only becomes the "last point", for instance as the base for DIR/DIST |

### Distances

Where a distance is asked for (a radius, a spacing, a scale) you can type it, click two points,
or use one of **LINE LENGTH**, **ARC LENGTH** or **RADIUS** and pick an element (keys `L`, `A`,
`R`). LINE LENGTH works as described; ARC LENGTH gives the circumference for a circle.


### Directions

0 degrees points right and angles grow anticlockwise: 90 is up. Type an angle (decimal degrees,
or degrees, minutes and seconds) and Enter; or click the **rose** that appears at the
bottom of the menu; or click two points; or pick a line to copy its direction. To get a
direction at an angle to a line, type the angle, don't press Enter, and give two points on the
line.

## A first drawing

A 4 x 2 inch plate with a hole, one dimension and a name.

1. Start with `procad`. Click **DWG FILES**, then **NEW DRAWING**, then press Esc.
2. Click **RECTANGLE**. Type `-2x-1y` Enter, then `2x1y` Enter. Press Esc.
3. Click **CIRCLE** (it is set to CIRCLE and CENTER/POINT). Type `0x0y` Enter, then `.5x0y`
   Enter. Press Esc.
4. Click **DIMENSION**, then **HORIZONTAL**. Type `-2x-1y` Enter, then `2x-1y` Enter. A preview
   appears. Click **MOVE DIMENSION**, then click below the plate. Click **ACCEPT**. Press Esc.
5. Click **TEXT** (EDIT/INSERT). The default letters, 0.1 inch high, are too small to read at
   this zoom, so click **SIZE=**, type `.25` and press Enter. Click above the plate, type
   `PLATE`, press Enter, then Esc. (In fast text the word shows spread out over a bracket; that
   is normal.)
6. Click **DWG FILES**, then **SAVE DRAWING**. Click **FILE NAME**, type `FIRST.DWG`, press
   Enter. The cursor is now in **NUMBER**: type `1` and press Enter (this field must not be
   empty). **REVISION** and **NAME** (a description) may be left empty. Click **SAVE DRAWING** at
   the bottom of the screen.
7. Press Esc, click **EXIT**. Start again with `procad`: the plate is there, as the working
   drawing. To see that the file is good, choose DWG FILES > NEW DRAWING, then **GET DRAWING**,
   click the `FIRST.DWG` line and click **GET DRAWING** at the bottom.

## Drawing

### LINE

| Variant | How |
| --- | --- |
| POINT/POINT | two points |
| SLOPE/POINT | click **SLOPE**, give a direction, then a point. The line runs across the whole screen: a construction line to trim or delete later |
| CHAIN LINE | like POINT/POINT, but each end starts the next line. Esc ends the chain |
| MODIFY | pick a line, then give both new ends. It keeps its own direction and position: your points are projected onto it |
| MODIFY ONE END | pick the line nearer the end to change, then give the new point (also projected) |
| TRIM | pick the limit (an element or a point) first, then pick each line to cut, **on the side to be removed**. Several lines can be trimmed to the same limit |
| BREAK LINE | pick the line, then the two ends of the gap. The two pieces remain **one entity**: deleting one deletes both. COMBINE > SEPARATE splits them |

Below the variants choose the allowed directions: **ALL DIRECTIONS**, **4 DIRECTIONS** (0, 90,
180, 270), **8 DIRECTIONS** (every 45 degrees) or **ISOMETRIC** (30, 90, 150, 210, 270, 330).
With **TANGENT TO** switched on, give one end freely and click a circle or arc for the other: the
line ends at the tangent point.

### RECTANGLE

**POINT/POINT**: two opposite corners. **CENTER/POINT**: centre, then a corner. **CONCENTRIC**:
one centre, then a corner for each rectangle wanted. A rectangle is one element.

### CIRCLE

The CIRCLE menu has three parts: **CIRCLE** (full circles), **ARC** and **MODIFY**.

Full circles:

| Variant | How |
| --- | --- |
| CENTER/POINT | centre, then a point on the circle |
| POINT/CENTER | point on the circle, then the centre |
| CONCENTRIC | centre, then a point for each circle |
| 3 POINTS | three points on the circle; three in a line give nothing |
| RAD/POINT/POINT | radius, then two points on the circle; nothing is drawn if they are more than a diameter apart |
| TANGENT/TANGENT | pick two lines. The circle touches the first where you picked it, and its radius equals the distance from that spot to the point where the lines cross. It can come out on the outer side of the corner whatever side you pick the second line on, so check the result |

**TANGENT TO**, used with CENTER/POINT: give the centre, then click a line: the circle touches it.

Arcs are always drawn **anticlockwise** from their first end to their second.

| Variant | How |
| --- | --- |
| 3 POINTS | start, end, then a point the arc passes through. **The end must not be level with the start** (the same Y): the program doesn't accept it and takes your next click as the end. Draw a level arc with RAD/POINT/POINT instead |
| RAD/POINT/POINT | radius, start, end |
| TANGENT/TANGENT | a point on each of two elements the arc is to touch. A **COUNTERCLOCKWISE** switch appears, which can be set to clockwise. The arc may come out on the outer side of the corner. No arc if tangency is impossible |

**MODIFY**: pick a circle or arc (not at an end), then give the new start and end points,
anticlockwise. A full circle can be cut down to an arc this way.

### ELLIPSE

Set the shape first. **RATIO** asks for two distances: `2` Enter, `1` Enter gives a ratio of
2.000, twice as long as wide. **SLOPE** is the direction of the long axis.

| Variant | How |
| --- | --- |
| ELLIPSE, CTR/PT | centre, then a point on the ellipse; its size follows from ratio and slope. Centre `0x0y` and point `2x0y` with ratio 2 give radii 2 and 1 |
| ELLIPSE, CTR/RAT/ROT | centre, the two radii (two distances), then the angle |
| CONCENTRIC | centre, then a point for each ellipse |
| ARC | centre, start, end, anticlockwise |
| MODIFY | pick an ellipse or elliptical arc, then the new start and end, anticlockwise |

### SPLINE

A spline is a smooth curve through the points you give.

- **NEW SPLINE**: give the points; only crosses show. **DELETE LAST** takes back a point.
  **DRAW SPLINE** draws the curve.
- **ADD POINT**: pick the spline (its points appear), then place the new point between two of
  them.
- **DELETE POINT**: pick the spline, then the point to remove.
- **MOVE POINT**: pick the spline, the point, then its new place.
- **ENDPOINT SLOPE**: click the spline near the end to change and press Enter. A rose of directions
  appears at the bottom of the menu. Type the angle and press Enter.

`spline_points=1` in the settings file shows the points of all splines all the time.

### FILLET

Rounds the corner where two lines meet, or would meet if extended. Click **RADIUS**, type the
value and Enter, then pick the two lines, each **on the part you want to keep**. The lines are
shortened to meet the arc. If both lines belong to one entity the arc joins it; otherwise it is a
separate element. Parallel lines can't be filleted.

## Looking around: WINDOW and layers

These change the view only, never the drawing.

- **View locator** (in most menus): the inner rectangle shows where you are. The numbers round
  it, **8 4 2** and **1/2 1/4 1/8**, zoom in or out by that factor from the present view; the
  present scale, such as `1X`, is written under it. Clicking the rectangle itself opens WINDOW
.
- **WINDOW > SET SIZE**: type the width of drawing the screen should show, e.g. `8` Enter.
- **WINDOW > SET BOUNDS**: two opposite corners of the area to fill the screen.
- **RELOAD** (or Ctrl+R): redraws.
- **Panning**: in WINDOW with no variant waiting, click a spot in the drawing and it becomes the
  centre of the screen.

A long redraw stops if you press a key or click a command. Screen curves are drawn as
short chords; they plot smooth.

### Layers

There are 120 layers. The WINDOW menu lists ten at a time, each ON or OFF; **+10** and **-10**
move to the next or previous ten. **ALL ON/OFF**: click the `ON` or the `OFF` part.

**Switching a layer changes nothing on screen until you press RELOAD.** New elements go on the
layer set in the LAYER attribute bar. Only layers that are on are plotted.

## Editing

### GROUP: a temporary selection

**GROUP > SELECT** then click elements, or click two opposite corners in empty space to take
everything completely inside the box. Selected items turn yellow. **DESELECT** removes items the
same way. **SELECT ALL** takes the whole drawing, including what is off screen; **DESELECT ALL**
drops the group and offers **RESTORE GROUP**.

The group then behaves as one item for MOVE, COPY, ROTATE, delete and the other tools.
 **While a group is active, SAVE DRAWING, SAVE PART and PLOT take only the group** (the
screen says `ONLY THE GROUP WILL BE SAVED` or `... PLOTTED`). Drop the group first if
you mean the whole drawing.

### COMBINE: a permanent group

- Click **ADD TO GROUP**, then pick the items. They vanish as you pick them. **RESTORE** takes
  back the last pick, **CANCEL** the whole selection. Click **COMBINE** (the lower item) to join
  them; they reappear as one entity.
- The manual also gives the shorter way: pick the items, then click COMBINE.
- **SEPARATE**: pick a combined entity, then click SEPARATE. It splits into its elements.

Only a single entity can be made into a symbol, so combine a symbol's parts first.

### MOVE

| Variant | How |
| --- | --- |
| MOVE | pick the entity (the spot you pick is the handle), then place it |
| PLUMB | place a vertical guide line, then pick an entity: it slides sideways until the picked spot is on the line |
| LEVEL | the same with a horizontal guide: it slides up or down |

**ALL DIRECTIONS**, **X ONLY** or **Y ONLY** restricts the movement. **DRAG ALL / DRAG BOX**
chooses whether the whole object or only its outline follows the cursor.

After a move these appear:

- **BRING OTHERS**: each further item you pick moves by the same amount.
- **EXTEND LINES**: click a horizontal or vertical line that used to meet what you moved; it is
  lengthened or shortened to meet it again. It moves **the end nearer your click**, even if that
  is the far end, so click near the end that should follow.
- **RECONNECT LINES**: click a line that was attached; its attached end follows, and its slope
  may change.
- **RESTORE**: takes back the last of these.

### COPY

**COPY/MOVE**: pick the item, then place the copy. **COPY/ROT**: pick the item, type the angle
(anticlockwise) and Enter; it turns about the spot you picked, or about **NEW CENTER** (appears
after the pick). After a copy:

- **REPEAT**: one more, the same step further on.
- **REPEAT COUNT**: type how many more.
- **REPEAT DISTANCE** (after COPY/MOVE): type a distance; copies are made up to that far from the
  original. **REPEAT ANGLE** (after COPY/ROT): likewise up to an angle. With a step of 30 and
  `90` you get copies at 60 and 90.
- **COPY OTHER**: pick another item to copy by the same step.

**COPY ARRAY**: set **ROW SPACE**, **COL SPACE**, **ROWS** and **COLS** (Enter after each), then
pick the item. Positive spacings go up and right, negative ones down and left. The
count includes the original: 2 rows by 2 columns adds three copies.

### DELETE

Pick an element and it is gone at once, with no question. **RESTORE** appears and brings back the
last deletion. A port that belongs to the entity goes with it.

### ROTATE and MIRROR

**ROTATE**: pick the item, then type the angle and Enter (positive is anticlockwise), or use the
rose. The turn is about the spot you picked; **NEW CENTER**, which appears after the pick, lets
you place another centre. **BEG.ANG.** sets a starting angle: the item turns by the difference
between it and the angle you then give (with BEG.ANG. 45, giving 90 turns it 45). **RESTORE**
takes it back.

**MIRROR**: first click **MIR.ANG.**, give the direction of the mirror axis and Enter; then click
a point the axis goes through; then pick the item. It moves to the mirrored place (no copy is
left).

### SCALE

Changes the real size of an item. Pick it, then give an old and a new distance: `1` Enter, `.5`
Enter halves it. The centre is the spot you picked, or **NEW CENTER**.

### TRANSLATE: copy, scale, turn and mirror at once

Set **SCALE=** (two distances), **ROTATION=** (angle) and **MIRROR=** (axis angle, 0 for none
), choose **DRAG ALL** or **DRAG BOX**, pick the item and place the copy. The original
stays. **NEW CENTER**, **REPEAT** and **BRING OTHERS** then appear; they work as for COPY.


### ATTRIBUTES

| Item | What it does |
| --- | --- |
| ENQUIRE | pick an element: its colour, structure, width and layer are shown |
| LAYER, WIDTH, STRUCTURE, COLOR | only that control appears; set it, then pick elements. **RESTORE** takes back the last |
| SET ALL | set all four, then pick elements |

If an entity has a port and **PORTS ON** is showing, a pick can go to the port, so the line seems
not to change. Switch to **PORTS OFF** first.

## Colours, line structures and widths

- **Colour** 1 to 16 are: black, dark blue, dark green, turquoise, dark red, purple, brown, soft
  white, gray, medium blue, bright green, cyan, bright red, magenta, yellow, bright white
  (the menu numbers them from 1). 16 is the default.
- **Structure** 1 is a solid line. 2 to 8 are dashed patterns, listed on the PLOT screen as
  segment and gap lengths in inches: `.1,.1` · `.2,.2` · `.15,.1,.05,.1` ·
  `.1,.1,.1,.1,.3,.1` · `.2,.4,.2` · `.3,.1` · `.35,.05`. (The manual prints `.4,.4` for the
  sixth; the program as supplied shows `.2,.4,.2`.)
- **Width** 1 to 8 are only numbers in the drawing. Their thickness in inches is set on the PLOT
  screen; all are 0 as supplied, meaning a single pen stroke. Wider lines are plotted as several
  strokes.

## DIMENSION

| Variant | What to pick |
| --- | --- |
| PARALLEL | a line, or two points; measures along them |
| HORIZONTAL, VERTICAL | a line or two points; measures the horizontal or vertical part |
| ANGULAR | a point on one arm, then the corner, then the other arm. The angle is measured anticlockwise from the first to the last, so the order chooses the inner or outer angle |
| RADIAL | a circle or arc; the arrow points towards where you picked it |
| LABEL | the point the arrow should touch, then type the label text. With no text you get just an arrow |
| ARC LENGTH | a circle or arc |

Every dimension first appears as a **preview**, with these commands:

- **MOVE DIMENSION**: place the dimension line. **MOVE LABEL**: place the text alone (a short
  leader is added).
- **INTERNAL ARROW / EXTERNAL ARROW**: arrows inside or outside.
- **TEXT=** and **ARROW=**: text height and arrow size, both 0.100 to start with. They stay for
  the following dimensions.
- The units item (**FT/IN MARKS**, **INCH**, and millimetres, centimetres, metres, kilometres
 ) and **RESOL.=**, which steps through fractions and decimals with each click.
- A **LAYER** control, and for some kinds **ROTATE DIMENSION**.
- **ACCEPT** puts the dimension in the drawing. **CANCEL** or Esc drops it; the preview lines may
  stay on screen until you RELOAD.

Angles are written with `^` for degrees. A dimension is not updated when you later change the
scale: make it again.

## TEXT

**EDIT/INSERT** writes and edits.

- **New text**: click where it starts, type, press Enter. A new cursor appears one line spacing
  below for the next line. Press Esc when done.
- **Editing**: click the start point of existing text (in Fast Text, the corner of its bracket).
  The text appears at the bottom and the menu shows its settings. **Home** goes to the start,
  **Delete** removes the character at the cursor, typing inserts. Change settings in the menu if
  wanted, then press Enter. (End goes to the end of the input field, not of your text.)

| Setting | Meaning |
| --- | --- |
| FAST TEXT / REAL TEXT | names the display in use; click to change. Fast shows small lettering and a bracket giving the true length and height; Real draws the letters as they will plot, more slowly |
| SIZE= | letter height, 0.100 at first |
| ROTATION= | direction of the writing |
| SPACING= | line spacing; set automatically to 1.667 x size |
| LEFT / CENTER / RIGHT JUSTIFIED | which part of the text sits on the start point |
| FONT= | 0 or 1. More fonts can be added as `F`*n*`.S` and `F`*n*`.W` files in `FONTS` |
| NORMAL / BOLD / ITALIC / UNDERLINE | style, one at a time |

**MOVE TEXT**: the manual says to choose it, point at the text and drag it. This does
not work in every setup: in DOSBox-X the menu falls back to EDIT/INSERT and the text stays where
it is, and the MOVE tool does not move it either. If so, delete the text and type it again at the
new place.

The half box round fast text is not plotted.

## SECTION: hatching and filling

1. Choose how to give the boundary: **ADD ENTITY** (click a whole entity, such as a rectangle),
   **ADD ELEMENT** (click its edges one by one) or **ADD POINT** (click the corners, and the first
   one again to close; the outline vanishes afterwards).
2. **CANCEL LAST** removes the latest pick, **CANCEL ALL** all of them.
3. **DIRECTION** is the angle of the hatch lines; the first **DISTANCE** is their spacing (0.250).
   The menu has two more lines also called DISTANCE, 0.000 at first.
4. **FILL** draws the hatching.

Picked boundaries are highlighted; picking one a second time takes it out again, and FILL with
nothing picked does nothing. The angle and spacing are remembered. FILL can stop with
`INVALID BOUNDARY DESCRIPTION` after drawing only some strokes, even on a plain rectangle that
fills normally another time: delete the strokes and pick the boundary again, or change the angle. A very small spacing gives a solid fill.

## PORTS

A port is a fixed attachment point, shown as a small diamond. Once an entity has ports, other
points can attach to it **only at a port**. Ports show on screen but are not plotted.

- **Add one**: choose **PORTS** and click on an element; the port belongs to it. A click in empty
  space makes a free port, an entity of its own. Set its layer in the menu.
- **A port off the object**: place it free, then join it to the object with COMBINE.
- **Several ports on one entity**: switch **PORTS OFF** in a drawing tool's facilities before
  adding the second.
- **Use**: in a drawing tool with **PORTS ON**, clicking anywhere on the entity gives the port's
  position. With two ports, the one you get is not necessarily the one nearest the click.
  **PORTS OFF** lets you attach anywhere again.
- Ports move and are copied and deleted with their entity; MOVE, PLUMB and LEVEL use the port as
  the handle.

## DWG SET UP: scale and origin

**Both settings last only until you leave the program**, and apply to whatever drawing is loaded.


- **SET SCALE**: give two distances, shown as `SCALE IS = 1.000 /2.000`. Nothing changes on
  screen, but lengths now measure differently: with 1 and 2, a line 4 inches long dimensions as
  8". For either number you can use **LINE LENGTH** and pick a line, or **ARC LENGTH** or
  **RADIUS**. Redo existing dimensions.
- **SET ORIGIN**: click or type the point that is to be `0x0y` from now on. The drawing does not
  move.

## Metric and US units

The mode is set by `user_units=` in the settings file: `5` inches (default), `2` centimetres.
 Separately, **DWG FILES > NEW DRAWING** offers **US UNITS / METRIC UNITS**: this sets
the units the drawing is **saved** in and does not change what a typed number means.
The choice stays after you leave the program, so check it before making a drawing in the other units.
A drawing saved as metric holds centimetre values. Loading a US drawing sets the flag back to US.


## DWG FILES: drawings

The menu offers, and most open a full-screen file list:

| Item | What it does |
| --- | --- |
| NEW DRAWING | clears the drawing at once; offers **RESTORE** and the units switch |
| GET DRAWING | loads a drawing, replacing the present one |
| COMBINE DRAWING | loads a drawing on top of the present one; it arrives as a highlighted temporary group, which ends when you choose another function |
| SAVE DRAWING | saves |
| DELETE FILE | deletes a drawing file |
| CREATE DIRECTORY | makes a folder inside the one shown |
| DELETE DIRECTORY | removes an empty folder |

**The file list** shows name, number, revision and description. Click a row (it turns green),
then the command at the bottom of the screen. Click a `<DIR>` row to enter a folder, `..` to go
up. **NEXT PAGE** and **PREVIOUS PAGE** appear when needed. At the top:

- **CURRENT PATH**: may be typed; clicking part of the path goes back up to it. The
  default is `C:\CAD650\DRAWINGS`.
- **FILE NAME**: may hold a pattern such as `*.*` when browsing.
- **SORT BY NAME ASC**: click `SORT BY` to switch sorting off (**NO SORT**), `NAME` to sort by
  date instead, `ASC` to reverse.
- **FILTER / NO FILTER**: with the filter on, the list shows only what matches the fields at the
  top. Those fields hold the name and number of the drawing you are working on, so **after you
  save or load a drawing, the list may show only that one file**. Type `*.*` in FILE NAME or
  switch to NO FILTER. After NEW DRAWING the list is complete again (`*.*`).
- **FIND / FIND NEXT**: searches this folder and those below it.

### Saving

1. Choose **SAVE DRAWING**.
2. Click **FILE NAME**, type a DOS name **including `.DWG`**, press Enter.
3. Fill **NUMBER** (up to 15 characters). **It is required**: with it empty, step 4 silently does
   nothing. **REVISION** (2) and **NAME** (a description, up to 60) are optional. The three label
   the drawing in the file list. (Lengths: manual.)
4. Click **SAVE DRAWING** at the bottom.

In a field, Enter goes on to the next one, and typing inserts at the cursor; old contents stay
until you delete them (Home, then Delete repeatedly).

If the file exists you are told `File already exists, Press SAVE again to overwrite`. Click again:
the old file is kept as `NAME.BAK` (it shows in the file list too), replacing any earlier backup
of that name.

With `df_file_name_gen=1` the file name is made from the number and revision: the first ten
characters of the number become the name and two letters of the extension, and the revision's
first character ends it.

Your work is also held in `SESSION\ENT.SES` as you draw.

## PLOT/PRINT

The PLOT screen holds all the settings; **START PLOT** sends the drawing. Any function key stops
a plot. The program has no printer output in this version; the release notes give
printing as a feature of the registered one.

| Setting | Choices |
| --- | --- |
| Pens | each of the 16 colours is assigned a pen number (all pen 1 at first) |
| Line structures | the seven patterns; can be retyped, segment and gap lengths with commas. Changes apply to the drawing on screen too |
| WIDTH 1 to 8 | line thickness in inches; 0 is one stroke |
| Scale presets | FIT TO PAPER, 1=1, 6"=1', 3"=1', 1-1/2"=1', 1"=1', 3/4"=1', 1/2"=1', 3/8"=1', 1/4"=1', 3/16"=1', 1/8"=1', 3/32"=1', 1"=10', 1"=50', 1"=100' |
| SCALE= | any scale, e.g. `.1` for one tenth |
| PLOT WIDTH=, PLOT HEIGHT= | shows the plotted size; typing one changes the scale to match |
| PAPER SIZE= | A 8.5 x 11, B 11 x 17, C 17 x 22, D 22 x 34, E 34 x 44 inches; D at first |
| PAPER ORIENTATION= | LANDSCAPE or PORTRAIT |
| DEVICE= | two-letter name of a driver in `PLOTTERS`; HP at first |
| Margins | LEFT, BOTTOM, RIGHT, TOP, in inches; defaults come from the driver |

**Look at the scale before plotting.** The preset chosen last stays selected. If that is `1"=100'`, a 4
inch line plots as a dot. Click `1=1` for full size.

Line widths and dash lengths are not scaled with the drawing. Single-pen plotters are
prompted for each colour in turn if the driver has `pause=1`.

The drivers supplied:

| DEVICE | Output |
| --- | --- |
| HP | HP-GL to COM2, 1016 steps per inch, 8 pens |
| HI | DMPL (Houston Instrument) to COM2, 1000 steps per inch, 1 pen |
| PR | HP-GL to the file `C:\PRINT_HP.PLT` |
| SP | HP-GL to COM2, 6 pens |

**To plot to a file**, click the DEVICE value, erase it (Home, Delete), type `PR`, press Enter,
then START PLOT. To capture COM2 in DOSBox-X instead, choose SHELL and type
`config -set "serial serial2=file file:/path/to/capture.plt"` with a path on your computer, type
`exit`, and plot with HP or HI.

For another plotter, copy a driver file and edit it. Its lines are: `format=` 0 HP-GL,
1 DMPL; `plottype=` 1 flatbed, 2 autoscale; `arctol=` smoothness of curves in plotter steps;
`steps=` per inch; `pens=`; `pause=` stop between pens; `pensort=` plot colour by colour;
`output=` port; `xon=` and `hardwire=` handshake; `velocity=` 1 to 16; `swapp1p2=`; `read_pen=`
0 stops the program asking the plotter for its page corners and uses the margins; `read_limits=`;
and the four `..._margin=` values. Serial cable: cross pins 2 and 3, pin 7 to 7, pin 20
of the computer to 5 of the plotter, and join 6 and 20 at the computer end.

## Symbols

A **symbol set** holds reusable pictures. The set in use stays loaded whatever drawing you work
on. It is saved and loaded with **SYM FILES**, separately from drawings.

**SYMBOL** shows ten slots of the current page along the bottom of the screen.

| Item | What it does |
| --- | --- |
| ENTER SYMBOL | click a slot, then click in the drawing to place it, as often as you like |
| CREATE SYMBOL | pick one entity, set name and picture, click an empty slot |
| DELETE SYMBOL | click a slot to empty it |
| DELETE PAGE | then **DELETE THIS PAGE** to confirm |
| DELETE ALL | empties the whole working set; **RESTORE** brings it back |
| SCALE=, ROTATION=, MIRROR= | applied when placing: scale as two distances, angles for the others (mirror axis through the symbol's origin) |
| DRAG ALL / DRAG BOX | what follows the cursor |
| SHOW AS SAVED / NAME ONLY | pictures or names in the slots |
| - PAGE + | change page; up to 384 pages |

To make a symbol: draw it, COMBINE it into one entity, then SYMBOL > CREATE SYMBOL and pick it. A
mark shows its origin (the point it will be placed by): **NEW ORIGIN** moves it. Click **NAME=**
and type up to 10 characters (otherwise `NONAME`), switch **PICTURE** on to store a
picture, and click the middle of an empty slot. Then save the set, or it exists only in the
working set.

A symbol placed with a changed scale or rotation may not show; set them back to 1 and 0.

**SYM FILES** has **GET SET**, **COMBINE SET** (adds another set to the loaded one), **SAVE SET**,
**DELETE FILE**, **CREATE DIRECTORY** and **DELETE DIRECTORY** (these three: manual), with the same file list as for
drawings, starting in `C:\CAD650\SYMBOLS`. Type the name with `.SYM` when saving.

## Standard parts

A part is a whole drawing kept in the parts library, `C:\CAD650\STDPARTS`.

- **SAVE PART** saves the drawing there (or only the active group). Type the name with an extension,
  such as `.PRT`, and click SAVE PART at the bottom.
- **GET PART** shows a part in a temporary, enlarged view. There **COMBINE PART** appears: click
  it to return to your drawing with the part placed in its middle. To take only some of the part,
  first click elements or box an area. The part arrives as a group, to be moved into
  place.
- **DELETE FILE**, **CREATE DIRECTORY**, **DELETE DIRECTORY** as elsewhere.

## HELP, SHELL, STATUS, EXIT

- **HELP** (Ctrl+F1) starts the help reader on `CADDSTAR.PHD`. Choose a topic with Tab or
  Shift+Tab and press Enter (double-click also works); **Previous**, **Index** and
  **eXit** are buttons. It has a **Print <F9>** button. eXit returns to the program.
- **SHELL** gives a DOS prompt in `C:\CAD650`; type `exit` to return.
- **STATUS** shows name, version, date and serial number at the bottom of the screen. Esc returns.
- **EXIT** (also F10) leaves at once. The drawing is kept as the working drawing and comes back next time,
  but it is not saved to a `.DWG` file.

## Settings

`C:\CAD650\SESSION\PARAMS` is a text file of `name=value` lines, in lower case, read at start.
`PARAMS.TXT` and appendix D of the manual describe them. Change a copy first.

| Line | Meaning |
| --- | --- |
| `serial#=` | registration number; a wrong one stops the program starting |
| `display=` | 0 CGA 640x200, 1 EGA 640x350, 2 VGA 640x480 (default), 3 800x600, 4 1024x768, 5 1280x1024 (VESA), 6 and 7 special cards |
| `windowloc=` | 0 menu on the right, 1 menu on the left |
| `screen_width=`, `screen_height=` | size of your screen with units (`12.5"`, `9.5"`), so that 1X is life size |
| `frame_color=`, `fg_color=`, `bg_color=`, `hi_color=`, `sel_color=` | screen colours, numbered 0 to 15; `bg_color=7` with `fg_color=0` gives a light screen |
| `colors=`, `structs=` | how many colours and line structures are offered |
| `style2=` to `style8=`, `bit_length=` | the dash patterns; each length a multiple of bit_length, at most eight, adding up to 2, 4, 8 or 16 bits |
| `width1=` to `width8=` | line widths in inches |
| `user_units=` | 5 inches, 2 centimetres |
| `text_size=`, `real_text=` | default letter height; 1 starts in real text |
| `dimresol=`, `dimmark=`, `dim_units=`, `dim_arrow=` | dimension resolution (-16 is 1/16; 100 is .01), marks (0 none, 1 ticks, 2 units), units (1 mm, 2 cm, 3 m, 4 km, 5 in, 6 ft/in), arrow size |
| `dim_color=`, `dim_text_color=`, `dim_witness_color=` | dimension colours |
| `scale1=` to `scale15=` | the plot scale presets, as `factor,label` |
| `color1pen=` to `color15pen=` | default pen for each colour |
| `color1=` to `color14=` | colour translation for drawings from versions before 6.0.5 |
| `plotter=`, `paper_size=`, `orientation=` | plot defaults (`HP`, `D`, 0 landscape, 1 portrait) |
| `drag=`, `may_drag=` | 1 drags the whole image; 1 offers the DRAG ALL/BOX switch |
| `spline_points=`, `loadbnd=` | show spline points; draw a red box round every element |
| `file_sort=`, `file_filter=` | file list order (0 none, 1 name, 2 name reversed, 3 and 4 date, 5 and 6 size) and filter |
| `df_file_name_gen=`, `sym_file_name_gen=`, `sp_file_name_gen=` | 1 makes file names from number and revision |
| `drawings=`, `symbols=`, `stdparts=`, `plotters=`, `fonts=`, `entfile=`, `symfile=`, `tmp=`, `params=`, `cadfile=` | where the program's folders and working files are; a drawing to load at start |
| `resolution=`, `min_window=`, `pick_app=`, `circle_chords=` | screen precision (1000), closest zoom (250, i.e. 1/4 inch), pick reach in pixels (3), chords per circle (48) |
| `efubufs=` | file cache, in 512-byte blocks |
| `beep=`, `help=`, `shell=` | beeps after plotting (Alt+F2 tries them), help reader, command interpreter |
| `pw_dma=`, `pw_irq=`, `pw_port=` | Pixelworks display card |

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Program doesn't start | load a mouse driver; check `serial#=` |
| Stops while loading | `procad dwgini`; if it is the symbol set, `procad symini` |
| Screen empty after starting a new line or arc | check the colour bar: colour 1 is black |
| Line or symbol change on a layer not visible | press RELOAD |
| `corrupted entity file - reinitialized` at the bottom of the screen | the program was cut off last time instead of left with EXIT; the working drawing is lost and you start empty. Load your last saved `.DWG` |
| SAVE DRAWING button does nothing | fill NUMBER |
| Function key leaves the program, or does nothing | use the mouse; see [Keyboard](#keyboard) |
| Menu item doesn't open | click on the word itself |
| Saved file has no extension | type `.DWG` in FILE NAME |
| A drawing is missing from the list | switch FILTER to NO FILTER |
| Changing attributes of a ported line does nothing visible | switch PORTS OFF |
| Three-point arc won't take the end point | make the end higher or lower than the start, or use RAD/POINT/POINT |
