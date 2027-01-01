# Using FLASH! CAD 1.8 (DOS, 1994)

[![A birthday cake as a wire frame](pictures/flash-cad.png)](https://youtu.be/saxHftWGixc)

FLASH! is a 2D, 3D and animation CAD program for DOS from DIGITARCH U.S.A. of Thousand Oaks,
California (the menu screen also says "DIGITARCH Roma"). Its files are dated April 1994 and carry
"Copyright (c) 1978-1994". The read-me says it was prepared by Fardad Farhat, with thanks to Daniele
Tommei and Antonio Durbe'; the status screen reads "Copyright 1994 Digitarch, A Durbe, D Tommei &
F Farhat". The package calls itself version 1.8, and the menu says **FLASH! (c) Rel. 1.89**. It was
given out as shareware to "try it for 30 days".

Its drawings are `.DGB` files. It also writes and reads DXF.

There's a [film of drawing a birthday cake](https://youtu.be/saxHftWGixc) in it.

## Getting it

The shareware package is `top1117.zip`, on
[discmaster](https://discmaster.textfiles.com/file/17232/NEW.img/top2000/top1/top1117.zip). Inside are
`FLASH.EXE` (a self-unpacking archive, not the program yet), `INSTALL.BAT` and read-me files.

## Installing and starting

1. Unzip into a folder. On the old machine it was a floppy disk.
2. In DOS, go to that disk and type `INSTALL C` (or `INSTALL D`). Press a key at each pause. It makes
   `C:\FLASH!` and puts `FLASH!.BAT` in the root.
3. Type `cd \FLASH!` and then `FLASH!`, with the exclamation mark.
4. It asks for the operator's name. Return takes `ARCHI`, which sets it up for architecture (feet
   and inches). `ENGINEER` sets it up for engineering. The name of the last session can
   carry on where it left off: the program asks `Continue the previous edit session? (Y/N)`. Y brings the
   last screen back, saved or not.
5. A shareware notice comes up; press Esc. If the manual comes up, press Esc and wait, as it can take a
   while to leave.

**QUIT**, at the bottom right of either menu, goes back to DOS. The next start brings back the last
screen.

Reinstalling deletes the settings files (`*.STP`), the fonts, the tutorials and `BOX.DGB` in
`C:\FLASH!` before unpacking again.

The batch file also takes a word: `FLASH! DEMO2D` and `FLASH! DEMO3D` run demonstrations, `FLASH!
BASICS` and `FLASH! KEYS` teach the basics and the keys, and `FLASH! -NEW` installs a registered
copy (all from the read-me).

### In DOSBox

It runs in DOSBox-X with a VGA card (`machine=svga_s3`), a Pentium at 30000 cycles and 16 MB:

```
[cpu]
cputype=pentium
cycles=30000
[dos]
int33=false
[autoexec]
mount c /path/to/hard-disk
mount d /path/to/unzipped
c:
```

Then `d:`, `INSTALL C`, `c:`, `cd \FLASH!`, `FLASH!`.

**Mouse trouble.** With DOSBox-X's mouse, the cross jumps hundreds of feet at a time and drifts, so
that nothing can be drawn. `int33=false` turns the DOS mouse off. The program then says "Mouse driver
not found. Please use the keyboard." and everything works from the keys:

| Key | Does |
|---|---|
| arrows | move the cursor (about 8 pixels across, 6 down per press). Ctrl moves faster |
| Return | the left button: click |
| `.` | cancel; press twice to leave a function |
| Home | cursor to the centre of the screen |
| F10 | type an exact distance |
| `1` | the menu |
| `5` | the other area |

`Alt+D` chooses another input device (mouse or digitizer and its COM port).

## The two areas

Everything in FLASH! hangs on this.

- The **construction area** is for raw lines. Rectangles, circles and curves are just collections of
  short straight lines here. They can be cut, trimmed and filleted. **They are never saved.** The
  cursor is an `X`.
- The **groups area** holds finished objects. A group moves, copies and erases as one piece, sits on
  a level, and **is what gets saved**. Text and dimensions are made here. The cursor is a square.

So the way of work is: draw lines in the construction area, turn them into a group (ALLVECTORS, `-`,
A SEQUENCE or WINDOW CC), then arrange groups. To change the shape of a group, EXPLODE it back into
lines.

`5` changes from one area to the other. `1` opens the menu of the area you are in, and each area has
its own menu. In the construction area, groups show dotted; in the groups area, solid.

There are also two **tables**, `TV01` and `TV02`: two separate drawing boards, each with both areas
and its own 256 levels. `/` switches between them, as does the TV button.

## The screen

The top line is the **status line**, from left to right:

| Item | Meaning |
|---|---|
| function bar | the area or the function in use, in the current colour |
| `1` to `6` | colours: green, red, yellow, blue, cyan, magenta. Click to choose |
| `TV01` | the table. Click to switch |
| `LV011` | the current level. Click and type a number |
| `INCHA` | the units (set with COORDINATE; a click on it does nothing) |
| clock | the time |

The line under it is the **data line**, where prompts and F10 entries appear. A row of 12 shortcut
buttons, the **quick menu**, is at the bottom; a function's own options replace it while the function
runs. Two numbers follow the cursor: the distance across and up from the last point clicked.

Clicking a colour that is not current, twice, turns that colour off. In the construction area, lines
of a colour that is off can't be edited and are not grouped, which is a way to protect them.

**Choosing functions.** Open the menu with `1`, move to a button, press Return. A function stays on
until `.` `.` or another is chosen. With no function chosen, the construction area draws lines.

## Keys

| Key | Does |
|---|---|
| Return | click |
| `.` | cancel, leave a function, close a menu |
| `0` | zero the coordinates, let go of a rubber band; ends a curve |
| `1` | menu of this area; twice for the status screen |
| `2` / `3` | zoom out / in, at any time |
| `4` | snap on/off, in steps of the SNAP setting. The arrow key steps don't change |
| `5` | construction area / groups area |
| `6` | between the work screen and the overview |
| `7` | ortho on/off: a nearly level or upright line is pulled straight (the manual also says every 45 degrees). Four dots show round the cursor |
| `8` | repeat the last command |
| `9` | hooks on/off: Return grabs an end or crossing inside the square of hooks |
| `*` | with hooks on and the square over a line: jump to its middle and click |
| `+` | erase the last line |
| `-` | group what is in the construction area; also explode |
| `+` `-` | turn a single group being copied or moved |
| `,` | zoom on the overview screen |
| `/` | switch table |
| Insert / Delete | place up to 10 alignment markers / clear them |
| Home | cursor to the centre |
| Esc | ends multi-line text; twice stops a tutorial |
| `H` or `?` | the on-line manual |
| F1 | overview of the whole drawing |
| F2 | 3D view in perspective (`6` goes back) |
| Alt+F2 | hidden lines removed, result put on the other table |
| Alt+F3 | shaded view |
| F4 | panning on/off |
| F5 | trace mode |
| F7 | coordinates relative / absolute (an `A` shows) |
| F8 | coordinates x,y / polar (a `P` shows) |
| F10 or Backspace | type a distance |
| F12 | show the other table on top of this one |
| Alt+F | folder for temporary files, such as a RAM disk |
| Alt+I | speed of tutorials |

Turn `7` and `9` off again as soon as you're done with them; left on, they give surprises.

## Moving the cursor exactly

- **Panning.** Pushing the cursor against the edge of the screen slides the drawing. F4 turns this
  off and on.
- **Zoom** with `2` and `3`. They zoom only when no number is being asked for.
- **Overview.** F1 shows everything, with a white frame. Move the frame with the arrows over the part you
  want and press `6` to work there. This is the way to find a drawing that is off the screen; `2`
  zooms out if only a corner of it then shows.
- **F10** asks `HORIZONTAL :` and `VERTICAL :`. Right and up are positive. The distance counts from
  the **last point placed**, not from where the cursor is now. In drawing functions, TEXT, DIMENSION,
  FILLET and BEVELS it also places the point, so don't press Return afterwards unless you want a
  second point in the same spot. A menu button counts as a click, so place a point of the drawing
  first. In polar mode it asks for length and angle.
- **Units.** In feet-and-inches (`INCHA`), a plain number is **inches**: `20` is 20 inches and is
  dimensioned as `1'-8''`.
- **Decimal points.** The manual says distances and angles need one (`2.` or `2.0`) and counts and
  level numbers must not have one. F10 takes whole numbers.
- **Hooks.** `9`, bring the square over a corner, press Return.
- **Measuring.** Click the first point (or press `0` on it), move to the second and read the numbers.

## A first drawing

A 20 x 12 inch plate with a hole, a label and a dimension, by keyboard. It assumes a new setup with
empty screen, in the construction area.

1. Press F4 to stop panning.
2. `1`, **RECTANGLES**, then **CE 1P** on the bottom row (centre and corner). Press Home, Return. Press
   F10, type `10` Return, `6` Return. A green rectangle appears. Press `.` `.`
3. `1`, **CIRCLES**. Home, Return. F10, `3` Return, `0` Return. `.` `.`
4. `1`, **ALLVECTORS**. The shapes become one group.
5. `5`, `1`, **TEXT**, then **SIZE** (bottom right). On line 5 of the table click **EDIT**. At "Enter
   the height of character :" type `1` Return; for the width, `0.7` Return (it becomes 0.6875). Line 5
   is now selected. Press `.` to close the table.
6. F10, `-4` Return, `-4` Return (this counts from the right edge of the circle). Type `ROOM1` and
   Return. `.` `.`
7. `1`, **DIMENSION**, **OFSET**. Press `9`. Home, then Left 26 times and Down 16 times, to the lower
   left corner; Return. F10, `20` Return, `0` Return (that is the second point). Home, Down 22 times,
   Return. The dimension appears with its witness lines and reads `1'-8''`. Press `9` again, then
   `.` `.`
8. `1`, **SAVE FILES**, **SAVE**. At "Drawing :" type `PLATE001` Return, at "Description :" `plate`
   Return. It answers "Saving onto the disk has been completed."
9. To load it after a restart: `5` (the screen comes back in the construction area), `1`, **LOAD FILES**,
   **NEW**, `PLATE001` Return. It says "Resolution of the drawing mm.: .063". The work screen may
   look empty: press F1 to see the drawing, move the white frame onto it and press `6`.

## Picking: CC, PC, CUT, SNG, MLT

Most editing is *pick what, pick it up by a point, put it down*. The words on the buttons say how
you say what:

| Word | Picks |
|---|---|
| **CC** | a window: only what is completely inside |
| **PC** | a window: everything inside or partly inside, whole |
| **CUT** | a window that cuts: what is inside, with lines cut off at the edge |
| **SNG** | one group, by clicking on it |
| **MLT** | several groups (up to 99), clicking each, then **DO IT** |

A window is two clicks at opposite corners. A picked group turns white. The **handle** is the point
you pick things up by; rotation and mirroring turn about it. `.` cancels.

Example: erase on a rectangle with the window round its right side. CC takes only the right edge. PC
leaves only the left edge. CUT removes the right edge and shortens the top and bottom to the window.

## Construction area menu

### Erase

| Entry | Does |
|---|---|
| **CC**, **PC**, **CUT** | erase by window, as above. The lines go at the second corner |
| **ARC/CIRCLE** | click on a circle, arc or dashed line: the run of pieces lights up; **DO IT** erases it |
| **W/CROSSING** | draw a line; every line it crosses is erased |
| **GRPS/CONST** | "ERASE CONTENTS OF SCREEN": choose **CONST** and/or **GROUP**, then **DO IT** |

### Copy

**RANDOM** (anywhere), **LINEAR** (a row) and **RADIAL** (round a centre), each with CC, PC or CUT.

- **RANDOM:** window, handle, then click for each copy; `.` ends. Options `90100`, `ROTAT` (type an
  angle), `+90`, `180`, `-90`, `MIR X`, `MIR Y`, `SCALE`, `C.C.`, `CUT`. `+90` turns the copy a
  quarter turn counterclockwise. `90100` counts angles with 100 to a right angle.
- **LINEAR:** window, handle, **SPACE**, then a point: one copy appears at that spacing. **QTY** and
  `3` gives three in all, the original included. Also `UP TO`, `DIRCT`, `DISTN`, `UNDO`.
- **RADIAL:** window, then the centre point, then **QTY**: `4` puts copies every 90 degrees. `ANG`
  (step between copies) and `ARC` (total angle) are the other ways to say it; angles run clockwise.

### Move

**MOVE** CC, PC, CUT: window, handle, new place. The original goes. The same turning, mirroring and
scaling options as copy. **UNDO can't take back a move**, and using it afterwards can erase what you
moved.

### Create geometric shapes

| Entry | How | Options |
|---|---|---|
| line (no button) | Return to start, then each next point | |
| **RECTANGLES** | two corners (`1P 1P`), or centre and corner (`CE 1P`) | `NORML`, `ROTAT` (tilted: draw its direction first), `CONCN` (nested), `DASHD`, `DTDSH`, `TOTAL` (four sides), `VERTI` or `HORIZ` (two sides only) |
| **CIRCLES** | centre, then a point on it (`CE 1P`) | `1P CE`, `2P CE`, `3P` (one to three points), `CONCN`, `CENTR`, `UNDO`, `SOLID`, `DASHD`, `DTDSH` |
| **ARCS** | points as for circles; if the last point comes round to the start you get a full circle | as CIRCLES |
| **ELLIPSE** | centre, then a second point: F10 `4`,`2` gives a tilted ellipse | `1P CE`, `ARCS` (then pick start and end counterclockwise), `CPYAR`, `CPYEL`, `CENTR`, `CONCN`, `RATIO` (three points set the axes), `ISOMT`, `UNDO` |
| **POLYGONS** | hexagon by default: centre, then a corner | `HEXGN`, `NSIDES` (type the number), `ELIPT`, `1P 1P`, `CE 1P`, `FIXED`, `CONCN`, `RATIO`, `UNDO`, `RPEAT` |
| **CURVES** | "PARABOLIC CURVES": click the points (up to 300), then `0` | `OPEN`, `CLOSD`, `FACTR` (smoothness 1 to 9), `UNDO`. With only three or four points `CLOSD` left one straight segment; eight points round an oval closed properly |
| **DASHEDLINE** | start, end; more ends chain on; `0` breaks off | `DASHD`, `DTDSH` (dot-dash) |
| **PROJECTION** | like RANDOM copy, and joins the ends of the two copies with lines | as copy |
| **OFFSETS** | see below | `THICK`, `UNDO`, `OFSET`, `SECT.`, `WALLS` |

Dash, gap and dot lengths are set with **DASH PARAM**.

**OFFSETS** ("OFFSET & WALL THICKNESS"):

- **WALLS:** draw the centre line, choose WALLS, put a window round it, answer `Total thickness :`.
  A wall of that width appears round the centre line.
- **OFSET:** copies a shape at a distance. Click the shape and give the distance. For a shape drawn
  counterclockwise the copy goes inside; a negative `THICK` puts it on the other side.
  Picking one side of a rectangle can give slanted nonsense; UNDO it.
- **SECT.:** runs a group, as a profile, round an outline of another colour.

### Hatch and grid

- **HATCH CC:** window round one or more closed outlines; they fill with slanting lines. Set `ANGLE`,
  `SPACE`, `DOUBL`, `CROSS` **before** the second corner. The outline must be closed without the
  smallest gap, or the fill leaks.
- **HATCHMULTI:** click each outline, then **DO IT**.
- **GRID:** draw one cell (two corners, such as F10 `2`,`1`), then give the far corner of the whole
  area (F10 `8`,`4`). It fills with lines.

### Create groups (blocks)

Each moves lines to the groups area, onto the current level.

| Entry | Groups |
|---|---|
| **ALLVECTORS** (or `-`) | everything not yet grouped, in colours that are on. No questions |
| **A SEQUENCE** | click a chain of joined lines: the whole chain. `CENTR`, `NAME`, `TOTAL` |
| **WINDOW CC** | what is completely inside a window. `CENTR` (choose the group's centre), `NAME` |
| **3D BLOCKS** | a 3D group, see [3D](#3d) |

### Edit shapes and existing lines

| Entry | Does |
|---|---|
| **MOVE POINT** | pick an end or corner and put it elsewhere; the lines stretch. `AUTO` |
| **STRETCH PC** | window, handle, new place: line ends inside the window move, the others stay |
| **POINTS&GRP** | the same, and also moves groups lying wholly inside the window |
| **CHANGCOLOR** | recolour a window (CC, PC, CUT) to the current colour. CUT splits lines at the edge |
| **EXTENDTRIM** | "EXTEND/TRIM/PARALLELS", see below |
| **BEVELS** | click two lines of a corner: it is cut off at once. `DIST`, `ANG` set the size; `MOD 1`, `MOD 2` which lines are shortened |
| **FILLETCRNR** | click the two lines, type the radius at `Enter the radius of the fillet :`. `CENTR`, `CLIP` (on: trims the corner), `UNDO`, `SOLID`, `DASHD`, `DTDSH` |
| **FILLETCIRC** | click two circles, give a radius: an arc touching both. The order matters |
| **TANG1CIRCL** | tangent (`TNGNT`) or normal (`PERPN`) to a circle; `1 PT` asks for one point only |
| **TANG2CIRCL** | tangent to two circles; click near where it should touch |

**EXTENDTRIM** options:

- **EXTRM** (the default): click a line beyond its middle, **on the part to keep**, then click a point.
  The end at the *other* side moves to the point, trimming or extending the line.
- **PERPN:** click a line, then a point: a perpendicular from the point to the line.
- **PARAL:** click a line, then a point: a parallel through it. With **DIST**, click a side and type
  the distance.
- **ANGLE:** the angle used instead of 90 degrees.
- **TRIAN:** a triangle on a picked line from two typed side lengths.
- `SOLID`, `DASHD`, `DTDSH` choose the line type.

For all corner functions, F10 is a sure way to place a click on a line.

### Erases and cuts

| Entry | Does |
|---|---|
| **BREAKLINES** | draw a line across others: they are cut in two there. Nothing visible changes |
| **ERASE1SIDE** | draw a cutting line (two points), then click one side: what crosses it loses the part on that side |
| **COOKIE CUT** | put a group (the cutter) over lines, choose `INTER` or `EXTER`, click the cutter, click again. `UNDO` brings them back |
| **BTWEEN 2PT** | click a line between two crossings (small squares mark them), then click anywhere: that piece goes. `CONST`, `GROUP` say which crossings count |

### The right-hand entries

| Entry | Does |
|---|---|
| **UNDO** | takes back what was just drawn or copied. Not moves or other changes |
| **FLASH! S/W** | a button beside UNDO |
| **PARAMETERS** | "SCREEN PARAMETERS", see [Settings](#levels-settings-and-units) |
| **COORDINATE** | units |
| **DASH PARAM** | lengths of dash, gap and dot |
| **CIRCLE @3D** | 1 to 64: a larger number draws circles with fewer pieces, which keeps 3D models simple |
| **QUICK MENU** | change the 12 bottom buttons: pick a function, a button, a colour (1 to 6) and a name of 5 letters |
| **QUIT** | back to DOS |

The quick menu as delivered holds, in the construction area: 3DBLK, ERASE, CUT2P, COPY, MOVE, GROUP,
RECTN, CIRCL, ARCS, STRCH, EXTRM, QUIT. In the groups area: 3DEDT, VIEWP, TUTOR, MANUAL, ERASE, COPY,
TEXT, DIM, LOAD, SAVE, MOVE, QUIT.

## Groups area menu

### Erase

| Entry | Does |
|---|---|
| **CC** | groups wholly in a window; click again to confirm |
| **GLOBAL** | a group and every copy of it |
| **SINGLE** | click a group (it turns white), click again |
| **COOKIE CUT** | cut groups inside (`INTER`) or outside (`EXTER`) a cutter group. No undo |
| **GRPS/CONST** | empty the construction area, the groups area, or both |

### Copy and move

**COPY** RANDOM, LINEAR, RADIAL, each by **CC**, **MLT** or **SNG**; **MOVE** by the same.

- **RANDOM SNG:** click the group (it turns white), click the handle, click each new place; `.` ends.
  An outline follows the cursor; F10 places it at an exact distance from the handle. Copy has `90100`, `ROTAT`, `+90`, `180`, `-90`, `MIR X`, `MIR Y`,
  `ZAXIS` (height of a 3D copy), `CUTIT`. **MOVE SNG** works the same way, with `2ZERO` in place of
  the last two.
- **CUTIT:** the group placed cuts away construction lines under its bounding box. A door dropped on
  a wall opens the wall.
- **LINEAR:** two points give the step, **QTY** the total number.
- **RADIAL:** any two of `QTY`, `ANGLE`, `ARC`; `ORIGN` keeps the copies upright; then pick, handle
  and centre. Clockwise.

A copy of a group is the same group used again: REPLACEGRP, GLOBAL erase and STRETCH ALL act on all
of them.

### Text

**TEXT:** click the start point (bottom left of the line), type, press Return. `.` leaves. Options:

| Option | Does |
|---|---|
| `ROTAT` | tilted text: pick two points for its direction, or press **Space** and type the angle. `30` makes the text climb to the right, anticlockwise |
| `MULTI` | several lines; Esc ends |
| `LEFT`, `CENTR`, `RIGHT` | what the clicked point is |
| `MONO` | equal spacing; off, an M is wider than an I |
| `WINDW` | centre text in a window |
| `LSPAC`, `CSPAC` | spacing of lines and of letters |
| `SIZE` | the size table |

The size table holds five sizes with `HEIGHT`, `WIDTH`, `SELECT`, `EDIT` and `PICK`. As delivered:
1 = 48 x 32, 2 = 24 x 16, 3 = 12 x 8, 4 = 6 x 4, 5 = 3 x 2 (inches). Size 4 is selected, which is
huge beside a small drawing. PICK copies the size of a text you click.

Special characters: Ctrl+Backspace the degree sign, Ctrl+Y plus-minus, Ctrl+Z a vertical
bar. A line of text is one group. Text can't be exploded.

**EDIT TEXT:** by default (`EDIT`), click a line: an underline marks the first character. Typing
overwrites from there (`ZZ` on `ROOM1` gives `ZZOM1`), Return finishes. With no line picked, keys keep
their usual meaning (`H` opens the manual). `SPACE`, `ALIGN`, `FONT`, `COLOR`, `SIZE` change that
property. Choose first which lines: `TOTAL` (all),
`SFONT`, `S.COL`, `S.SIZ` (all with the same font, colour or size as the one clicked).

**IMPORT TXT:** brings in a plain ASCII file as text, in the current size, font, colour and level;
type the path at `Enter file name :`.

**LOAD FONTS:** type a name such as `FONT3`. Fonts are `FONTn.DGT` in `C:\FLASH!`; `FONT1`, `FONT2`,
`FONT3` and `FONT27` come with the program, and FONT27 is the default. At most five in a drawing.

### Dimensions

**DIMENSION** ("AUTOMATIC DIMENSIONING"). First choose:

| Option | Does |
|---|---|
| `INLIN` | dimension line runs between the two points |
| `OFSET` | dimension line set off to one side, with witness lines |
| `ANGLE` | an angle: click centre, start, end (clockwise), then **type** the angle followed by a space |
| `ARROW`, `SLASH`, `DOT` | the ends. Slashes are the default |
| `TRMIN` | size of the ends |
| `PARAM` | level and colours of dimensions |
| `SIZE` | text size |

After INLIN or OFSET a second row appears: `PARAL` / `PERPN` (number along or across the line),
`AUTO` (measure by itself; off, you type the number), `DIAM` (diameter sign), `DECIM` (1 to 4
decimals), `ZEROS` (keep trailing zeros), `DUAL` (metric in brackets after inches; when we tried it the brackets held only question marks), `HORIZ`, `VERTI`,
`UNDO` (remove the last). PARAL, AUTO and DECIM start on.

INLIN: click the two ends. OFSET: the two ends, then where the line goes. The number is written in the
current text size, so set that first. The default slashes are large beside 1 inch text.

### The other groups entries

| Entry | Does |
|---|---|
| **EXPLODE CC / MULTIPLE / PICK** | group back to construction lines. CC: window, then click again to confirm; only groups wholly inside go. `MOVE` puts it elsewhere, `RPEAT` repeats; it gets its level back when regrouped. Text stays text |
| **CHANGE** | levels: `SHOW`, `CHNGE` (click a group, type the level), `ALL` |
| **CONTROL** | the table of all 256 levels, see [Levels](#levels-settings-and-units) |
| **COPY BETWEEN TABLES** | window round whole groups, click the handle; the screen changes to the other table; click the place. `ROTAT`, `+90`, `MIR X` and so on turn or mirror. `/` goes back |
| **REPLACEGRP** | click the old group, then the new one, and set it over the first: every copy is replaced. Both need the same rotation. `ARCH.`, `ONE`, `ALL` |
| **STRETCH PC** | stretch a group: `ONE` or `ALL` copies; click the group, window, handle, new place |
| **POINTS&GRP** | move groups and line ends inside a window together |
| **PATTERNS** | fill a closed outline group with a pattern group: click outline, pattern, then three points for the steps across and up; `Y`/`N` keeps the pattern |
| **AREA-PERIM** | click a closed group: area and perimeter on the data line, with running totals. `AREA-`, `PERM+`, `PERM-` |
| **INFO GROUP** | name, rotation and so on of one (`ONE`) or all (`ALL`) groups; `CHNGE` renames (8 letters or digits) |
| **TUTORIAL** | the lessons. **Running one empties the screen.** Press Esc once, type the 3-digit number. `001` is a demonstration; it leaves the units set to metres |
| **MANUAL** | the on-line manual, also on `H`. Up, down, page keys; Esc quits. It can jump to a line, FIND a word, and has parts on keys, 3D and printing |

## Levels, settings and units

**Levels.** 256 of them, independent of colour. A group gets the current level when it is made. A
level that is off is invisible, and its groups can't be touched. The current level can't be turned
off. **CONTROL** shows a matrix of the levels: each has a green half (visible) and a red half
(editable); buttons marked `R` reverse a row or column. DIGITARCH's suggestion: walls
green on 11, fixtures yellow on 3, doors cyan on 4, text yellow on 20, dimensions on 10.
Colours are also what plotting uses for line weight.

**Units (COORDINATE).** `MILLI`, `CENTI`, `METER`, `KILOM`, `INCHD` (decimal inches), `INCHE`,
`INCHA` (feet, inches and fractions; it asks for the denominator, up to 64), `FEETD`,
`MILES`. Dimensions are written in these units.

**Resolution.** The smallest step of the cursor, and so the size of the board: a drawing is a square
of 65,536 steps each way. The default with ARCHI is .0625 inch, which gives 4096 inches.
Change it with PARAMETERS, `RESOL` (`M` or `I`, then a number). Set it before drawing: changing it
later, or mixing drawings of different resolutions, goes badly.

**PARAMETERS** options:

| Option | Sets |
|---|---|
| `GRID` | where the grid of dots sits (seen when zoomed in) |
| `SNAP` | snap step for key `4`, as a multiple (1 to 999) of the resolution |
| `ONOFF` | grid dots on or off |
| `KEY 7` | how near to level or upright ortho takes hold, 1 to 45 degrees |
| `CENTR` | where absolute 0,0 is |
| `RESOL` | resolution |
| `STEP` | spacing of the grid dots, in snap steps |
| `TXBOX` | text smaller than this on screen is drawn as a box |

**Status screen** (`1` twice): swap path, resolution, units, drawing area, grid and snap, text size and
font, operator, dates and revision.

Operator settings are kept in `.STP` files: `ARCHI`, `ENGINEER`, `METRIC` and `DETAILS`.

## 3D

A 3D model is made from plan lines.

1. Draw the plan in the construction area.
2. `1`, **3D BLOCKS**. The data line shows `Height from zero` and `Enter Parameter`.
3. Set the options, then put a CC window round the lines.

| Option | Does |
|---|---|
| `ZAXIS` | height of the base above ground (negative is below) |
| `HIGHT` | how far to extrude, or the parameter of SLOPE and PROFI |
| `EXTRU` | extrude the plan upwards (on by default) |
| `XY`, `XY@Z` | add a bottom face, a top face |
| `TRANS` | see-through when hidden lines are removed; needed for flat things |
| `MATCH` | copy the 3D settings of a group you click |
| `ELEVA` | stand a drawn elevation, such as a door, upright about one of its lower corners |
| `SLOPE` | roofs: draw the footprint in colours 1 to 5 and the sloping edges in magenta |
| `PROFI` | draw a section in magenta and a plan: the section is carried round the plan. If it comes out inside out, reverse the `+`/`-` |

**3D EDITING** (groups) changes these settings on an existing 3D group.

**VIEW POINT** (groups): `MAKE`, click where the viewer stands, answer `Height from zero :` and
`Vertical rotation of view point? (down=negative):`. Blue lines show the view. `CHNGE`, `HIGHT` and
`ANGLE` alter it. Then **F2** shows the model in perspective, and `6` goes back. The newest view point
is the one used.

**3D UTILITY**: `HIDDN` (hidden lines removed) and `WIREF` (wire frame) put a flat drawing
on the **other table, replacing what is there**. Animation needs two or more view points: `ANIMS`
makes one on the other table and `SEE.S` plays it; `ANIMM` writes numbered files (give 5 letters,
it adds `000` to `999`) and `SEE.M` plays them; `TIME` (1 to 5) sets how long each frame stays.

## Files

Only groups are saved, so group your lines first. Names are up to 8 letters and digits.

**SAVE FILES:**

| Option | Does |
|---|---|
| `SAVE` | a `.DGB` drawing; asks name and description |
| `DXF` | asks name, then `Keep the group (block) names? (Y/N)`. **Answer it, or the file stays empty** |
| `LIST`, `PATH` | list files, change folder (starts at `C:\FLASH!\`) |

The DXF file holds lines, text, and blocks with inserts (dimension ends are blocks). It is in inches,
with positions measured from the middle of the drawing.

**LOAD FILES:**

| Option | Does |
|---|---|
| `NEW` | replaces what is on the table, and takes the drawing's resolution. Shows `Resolution of the drawing mm.` |
| `MERGE` | adds a drawing: it is shown alone, you click its handle, the old screen comes back, you click where it goes |
| `SCALE` | asks `Enter the enlargement factor(Enter=1.)`; `2` doubles the size |
| `DXF` | shows `Minimum Resolution: ... Calculated: ... Proceed (Y/N)?:` (Return accepts), then `Conversion completed!`. Start with an empty screen |
| `HPGL` | a plot file in HP-GL: answer `LOAD FROM FILE OR COM1 ? (F/C)`, then give the name |
| `DGL` | Digitarch Graphic Language, programs that act as macros |
| `DGI` | another format of the program's |
| `LIST`, `PATH` | list files, change folder |

A loaded drawing may be off the screen: press F1. The program's own DXF files load again with text and
dimensions. Its own `.PLT` plot file, on the other hand, was refused by `HPGL` with a message about a
font.

Sample drawings that come with it include `BOX`, `CHAIR1`, `CHAIRTAB`, `DEMO1`, `DETAIL`, `SAMPLE1`
and `SAMPLE2`.

The program also keeps the current drawing on disk by itself (the description file calls it
"EVERSAVE"), in files such as `MEMORY.TMP` and `TABLE1.TMP`, so the last screen comes back at the
next start. That is not a saved drawing: save what you want to keep.

A `.DGB` file is binary. It holds the description, operator name, dates, units and resolution, and
for each group its level and lines by colour.

## Printing and plotting

Both print the groups area of the current table.

**PLOTTER** ("PLOT"): choose `WINDW` (part, by window) or `EXTNT` (all); the language `HPGL`,
`HPGL2`, `DMPL` or a `CALC` (CalComp) plotter. A form shows `DRAWING
SCALE`, the size on paper in mm and inches, the port (`PORT:COM?`), a pen box for each colour and
`START`. The scale is a divisor: 1 is full size; 48 is 1/4" to the foot, 96 is 1/8", 24 is 1/2", 16
is 3/4". For a serial plotter set the port first, with DOS `MODE COM1:9600,N,8,1,P`.

**Plotting to a file** needs no plotter. In this order: **PLOTTER**, **HPGL**, **FILE**, type a name at
`Output file in .PLT ? :`, then **EXTNT**, and **START** on the form (it now reads `PORT:.PLT`). The
`.PLT` file is plain HP-GL, at the scale shown (1 to 100 to begin with).

**LASERPRINT** ("PRINT ON HP COMP PRINTERS"): `WINDW`, `8x11` or `8x14`. The form starts at the
largest scale that fits; then set `COPY #`, click each colour box for a line weight 1 to 5, and
`START`. The printer must be on LPT1.

## Messages

| Message | Meaning |
|---|---|
| `Mouse driver not found.  Please use the keyboard.` | keyboard control |
| `# ERROR #  Drawing has been placed outside limits press <CR>` | a copy or move went off the board |
| `Saving onto the disk has been completed.` | saved |
| `Running a tutorial erases the entire contents of the screen!` | save first |
| `Either the path or file name of font is incorrect!` | a font that LOAD FONTS can't find; also seen on refusing a file at LOAD HPGL |
| a warning about `closing an irregular curve` | a closed curve whose points can't be joined sensibly |

## Traps

- Construction lines are not saved. Group them.
- A plain number is inches in feet-and-inches mode.
- F10 counts from the last point placed, and already places the point.
- UNDO after a MOVE can erase what you moved.
- EXTENDTRIM moves the end away from where you clicked.
- Arrow keys jump in steps. A dimension taken one step past a corner reads `1'-8 5/8''` instead of
  `1'-8''`. Use `9` and check the numbers by the cursor. Hooks only grab a corner inside their square.
- The default text is 6 inches high.
- Digits zoom or switch modes when nothing is being asked for.
- A menu button reacts only after the function in use has been left.
- A tutorial or GRPS/CONST wipes the screen; LOAD NEW replaces it.
- Hidden line removal and animation overwrite the other table.
