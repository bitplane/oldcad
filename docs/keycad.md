# Using Key CAD Complete 6.0 (DOS, 1993)

[![A sundial plate](pictures/keycad.png)](https://youtu.be/5WxAqhi_GxQ)

Key CAD Complete is a 2D drafting program for DOS from Softkey Software Products Inc. It is also written
KeyCAD Complete. It draws lines, arcs, circles, curves and text on a sheet at a
chosen scale, with layers, dimensions, symbol libraries, hatching, a small slide animator, and
printing or plotting.

**It saves**, and its drawings open again after you quit and restart. Drawings are `.KCF` files,
symbol libraries `.LIB`. It also exports DXF, HPGL (PLT), PCX, PIC, WPG and a binary screen
dump, and imports those and a few others. It asks for no key, password or serial number, and no
trial limit appears.

There's a [film of drawing a sundial plate](https://youtu.be/5WxAqhi_GxQ) in it.

## Read this first

- **File > New throws away the drawing without asking**, saved or not. Save first.
- **Enter is the left mouse button and Esc is the right button.** Enter clicks whatever is under
  the pointer. After using a button on the right-hand panel, move the pointer back into the
  drawing before you press Enter.
- **Type coordinates when accuracy matters.** At any prompt for a point, just start typing, for
  example `3,2`, and press Enter. See [Giving points](#giving-points).
- **Selecting works in two ways, PICK and WINDOW**, and Esc ends the selection in both. See
  [Selecting objects](#selecting-objects).
- **File > Erase deletes a file from disk as soon as you press ERASE**, with no second question.
- **In file boxes the first key you type is lost.** Press `F` (or click FILE) first, type the
  name, press Enter, then click SAVE or LOAD. Enter alone only closes the name field.
- **DXF export is in metres**, whatever units the drawing uses (1 ft = 0.3048).
- **To make an HPGL plot file, plot to a file.** File > Transfer > Export > PLT only tells you so.
- **Many dialogs put the pointer on CANCEL.** Press the red letter of the answer you want.
- **Menus stay on screen after many commands, and many commands repeat.** Press Esc until no
  menu is showing before you start the next one; Draw > Text needs three presses.

## Getting and starting it

A 3.5-inch disk image, `KeyCAD35.img`, is
[at the Internet Archive](https://archive.org/details/keycad). The disk holds `INSTALL.BAT`,
`PKUNZIP.EXE` and `KEYCAD.ZIP`. To install, either run `INSTALL A C` from the floppy (source
drive, then destination drive, no colons), which makes `C:\KEYCAD`, or simply unzip
`KEYCAD.ZIP` into a folder. About 1.4 MB of free disk space is needed. Unzipping is enough:
there is nothing to register or set up.

It runs well in **DOSBox-X** with its S3 VGA card (`machine=svga_s3`): put the files in a
folder, mount it as C:, and type

```
cd \KEYCAD
keycad
```

The screen is 640 x 480. The mouse works without any set-up in DOSBox-X.

### Command-line switches

Written after the program name, for example `KEYCAD /VGA`.

| switch | effect |
|---|---|
| `/H` | Hercules graphics |
| `/EGA` | EGA graphics |
| `/V1` | force CGA mode on an EGA monitor |
| `/ATT` | AT&T graphics |
| `/VGA` | VGA graphics |
| `/MVGA` | monochrome VGA |
| `/SVGA=nn` | 800 x 600, 16 colours; `nn` is your card's mode number in hexadecimal |
| `/MONO` | black and white colour scheme, for LCD screens |
| `/VEMS=n` | use n pages of virtual memory (16K each, up to 256) |
| `/NEMS` | don't use expanded memory |
| `/NK` | turn off the "turbo cursor", needed on some machines such as the PC JR |
| `/CGA=x` | overall drawing colour on CGA, 0 to 15 |
| `/VP=path;` | where to keep virtual memory (the semicolon is needed) |

## The screen, mouse and keyboard

The program opens with the File menu showing. Across the top is the menu bar: **File, Draw,
Complex, Edit, Modify, View, Option, Library, Auto, Pen**. The same top line shows the prompt
while a command runs: read it, it says what is wanted next. The grey area is the drawing, with
the sheet outlined in green. Its bottom left corner is 0,0. Bottom right are the cursor
coordinates `[ x,y ]` and the zoom, such as `1.000 x`.

**Choosing a command.** Press the red letter of a menu title (F, D, C, E, M, V, O, L, A, P),
then the red letter of the item. Or click them. Esc closes a menu. In this page, *Draw > Line
(`D L`)* means press D, then L.

**Moving the cross-hair**: the mouse, or the arrow keys, which move one step.
Page Up doubles the step and Page Down returns it to one pixel. Enter or the left button sets a
point; Esc or the middle or right button cancels.

### The buttons on the right

| button | what it does |
|---|---|
| **HELP** | the list of help topics |
| **CALC** | calculator: type a formula such as `2*35+5` and press Enter |
| **In** / **Out** | zoom in or out by 2 |
| **All** | show everything |
| **Pan** | move the view: point at a place, then where it should go |
| four squares | zoom to a window: two corners |
| **Last View** | back to the previous view |
| **W** / **P** | select by WINDOW or by PICK (the dark one is on; PICK at start) |
| **A** / **S** | add to a selection, or take away from it |
| **GRID** | show or hide the grid dots |
| **SNAP** | points jump to the snap spacing (0.25 at start) |
| **ISO** | isometric drawing, see below |
| **ORTHO** | lines come out exactly horizontal or vertical |
| **ATCH** | a click near the end of a line lands exactly on it |
| **Oops! UNDO** | take back the last action; press again for more |
| **PERP** | perpendicular lines, see below |
| **DIR** | direction of arcs and angle dimensions: clockwise or counter-clockwise |

**ISO.** The cross-hair turns into three axes and lines drawn with the pointer are held to
isometric directions: vertical, or 30 degrees up or down from horizontal. A nearly level line
comes out at 15 degrees. The angle is `ISOAGL` in File > Config > Default.

**PERP** draws a line square to the last line you drew. Turn PERP on, choose Draw > Line, press
Enter once anywhere to begin, then move the pointer: the rubber line now runs from the
cross-hair at right angles onto the last line (or its extension). Press Enter and that
perpendicular is drawn. Use the pointer here: typed coordinates draw nothing in this mode. Turn
PERP off again afterwards.

### Function keys

| key | | key | |
|---|---|---|---|
| F1 | help | F9 | snap on/off |
| F2 | coordinate readout on/off | F10 | attach on/off |
| F3 | calculator | Shift-F1 | undo |
| F4 | WINDOW / PICK | Shift-F2 | perpendicular |
| F5 | select / de-select | Shift-F3 | arc direction |
| F6 | grid on/off | Shift-F5 | zoom in x2 |
| F7 | isometric on/off | Shift-F6 | zoom out x2 |
| F8 | orthogonal on/off | Shift-F7 | extents |
| | | Shift-F8 | pan / last view (the help gives both) |

## Giving points

Point with the cross-hair and press Enter, or type. The first character you type opens a box,
**Enter Point Coordinate - (A)bs, (R)el, (P)olar, (B)ear, (T)raverse**. Numbers are in the
drawing's units. Angles are in degrees, counter-clockwise from the positive X axis.

| type | means | example, after a point at 1,1 |
|---|---|---|
| `x,y` or `Ax,y` | absolute position | `3,2` is the point 3,2 |
| `Rdx,dy` | so far from the last point | `R2,0` is 3,1 |
| `Bdistance,angle` | distance and angle from the last point | `B2,30` is 2 away at 30 degrees |
| `Pdistance,angle` | distance and angle from the origin 0,0 | `P2,90` is the point 0,2 |
| `Tdistance,angle` | distance, with the angle turned from the last line | `T1,90` turns left a quarter turn and goes 1 |

A typed point also selects in PICK mode, which is the surest way to pick one of several lines
that lie close together: type a point that is on the line you want.

## Selecting objects

The Edit, Modify, Library and some other commands ask for objects first.

- **PICK** (the start-up mode): "Put PICK box on top of object". Put the small box on an object
  and press Enter; it turns dotted. Pick as many as you like, then press **Esc** to carry on.
- **WINDOW** (the **W** button): "Place WINDOW around object(s)". Give two opposite corners.
  The window must take in each object's reference mark (the small box or cross); if in doubt,
  go round the whole object. Then press **Esc** once to carry on. Offset and
  Adjust > MultiPT go on by themselves.

The message ".. Found n object(s)" tells you what you caught.

## A first drawing

A small floor plan, saved, closed and opened again.

1. Start KEYCAD. Press **N** for New. In **DRAWING SETUP** leave 1 ft = 1 inch on 8.5 x 11 and
   press Enter on **OK**. The sheet is 10 ft wide and 7.5 ft high.
2. Move the pointer into the drawing. **Walls:** press `D R` (Draw > Rectangle). Type `1,1` and
   Enter, then `8,6` and Enter. Press Esc until no menu is showing, and do the same after each
   step below.
3. **A partition:** `D L`, type `5,1` Enter, `R0,3` Enter, Esc.
4. **A round table:** `D C P`, centre `3,4` Enter, then `R0.8,0` Enter, Esc.
5. **A label:** `D T P`, type `1.5,1.5` Enter, type `KITCHEN` in the ENTER TEXT box, Enter. The
   command stays on for more text: press Esc three times.
6. **A dimension:** `A D P`, type `1,0.5` Enter for the start and `8,0.5` Enter for the end. The
   program writes the length, `7.000 FT`, along it. Esc.
7. **Save:** `F S`. Press `F`, type `ROOM`, press Enter, click **SAVE**. This writes `ROOM.KCF`.
8. **Quit:** `F Q`, then `E` at **Exit to DOS ?**. (With unsaved changes it says **Drawing was
   Modified !** instead and offers SAVE, EXIT and CANCEL.)
9. Start KEYCAD again, press **L** for Load, press `F`, type `ROOM`, Enter, click **LOAD**.

## File menu

`F`, then: **N**ew, **L**oad, **S**ave, **P**lot, **T**ransfer, **E**rase, **C**onfig, **O**Shell,
**Q**uit.

**New** opens **DRAWING SETUP** and, on OK, clears the drawing and the symbols in memory. It does
not ask about unsaved work.

- **Real > Ft :1.000** and **Paper > Inch:1.000** set the scale: so many real units to so many
  paper units. The arrows cycle through the units. For 1 inch on paper to 4 feet, make Real 4.
- Paper size: **A** 8.5 x 11, **B** 11 x 17, **C** 17 x 22, **D** 22 x 34, **E** your own
  (starts as 7.5 x 10).
- OK or CANCEL.

**Load** and **Save** open a box with the files of the current folder, their sizes, a **FILE**
field, a **PATH** field (select it to work in another folder) and the SAVE or LOAD and CANCEL
buttons. The `.KCF` extension is added for you. Loading replaces the drawing and the symbols in
memory. Saving onto an existing name asks **VERIFY REPLACE / CANCEL**: press `R` to replace.
Loading a name that doesn't exist gives **File Not Found**, ACCEPT / CANCEL. After a load the
zoom readout may show an odd figure such as `170.276 x`; the view is normal.

**Erase** shows the same kind of box with an **ERASE** button. It deletes that file from disk at
once.

**OShell** goes to a DOS prompt (`COMMAND.COM`) and needs a hard disk.

**Quit** returns to DOS. It asks **Exit to DOS ?** (EXIT / CANCEL), or, with unsaved changes,
shows **Drawing was Modified !** with **SAVE**, **EXIT** (leave without saving) and **CANCEL**.

### Config

`F C` opens **Configure Draft Choice**:

- **Device** (`D`): choose the printer or plotter from a list of 46, starting with the HP7470
  plotter and Epson FX80 (9-pin, the default). If yours isn't there, choose one it can emulate.
- **Output** (`O`): **LPT1, LPT2, COM1, COM2**, or a name in the **FILE** box to send the
  output to a file.
- **Baud** (`B`): for a serial plotter. Speed 110, 150, 300, 600, 1200, 2400, 4800 or 9600
  (9600); parity ODD, NONE or EVEN (NONE); 1 or 2 stop bits (2); 7 or 8 data bits (8); **DELAY**
  (200). Raise the delay if a plot comes out incomplete.
- **Default** (`E`): **GLOBAL DEFAULTS**, with these starting values: ASPECT 1.100 (screen
  aspect ratio), MOUSE 12 (mouse sensitivity), RATE 7, SPDUP 2, ISOAGL 30.000 (isometric angle),
  COLOR 113, PICK 8, LEVEL 3, 1:FONT `nfont.fnt`, 2:FONT empty.
- **Save Config** (`S`): writes the settings to `KEYCAD.CFG` in the program folder, without
  asking. The help says these include screen aspect, default colour and the two font files.

## Printing and plotting

Set **Device** and **Output** under File > Config first. The defaults are an Epson dot-matrix on
LPT1. Then `F P` (File > Plot):

- **Print**: asks **Output 7.5" x 10.0", Printer Ready ?** (PRINT / CANCEL), then **CONFIRM
  OFFSETS AND FACTOR**: X OFFSET 0, Y OFFSET 0, FACTOR 1.016.
- **Clip** prints only a part of the drawing; **Eject** advances the paper; **Image** sets
  density (HIGH, MEDIUM, LOW; higher is slower), PORTRAIT or LANDSCAPE, FIT (scale to the plot
  size) and V-ASPECT (vertical scale, adjust it for your printer).

**An HPGL file:** set Device to **HP7470 Plotter**, put a file name such as `ROOM.PLT` in the
Output FILE box, then Plot > Print. The result is plain HPGL text, at 1016 units per inch of
paper, and can be imported back or placed in other programs.

Bitmap fill patterns print only on dot-matrix and laser printers, not on plotters; use hatch
patterns for a plotter.

## Import and export

File > Load and Save handle only `.KCF`. Everything else is under **File > Transfer** (`F T`),
then **E**xport or **I**mport. Pick the type from the list, then name the file.

### Export

| type | what you get |
|---|---|
| KCF | a KeyCAD drawing |
| LIB | the drawing's symbols as a library |
| DXF | AutoCAD text DXF, **coordinates in metres**. Everything goes on one layer with continuous lines, ellipses come out as circles, symbols are exploded, and dimensions, leaders and tapes are left out |
| PLT | no file: it says **Use PLOT to FILE to Create HPGL file** (see above) |
| PCX | Z-Soft bitmap of the screen. It asks **Invert Bits at time of saving**: REVERSE inverts the colours, CANCEL keeps them; the file is written either way |
| BIN | "Basic BSAVE" picture of a window you mark. The file gets the extension **.SCR**, not .BIN |
| PIC | Lotus-style vector picture |
| WPG | WordPerfect graphic of a window you mark |

### Import

| type | what happens |
|---|---|
| KCF | brings in a KeyCAD drawing |
| LIB | adds the symbols to the current set; use them with Library > Use |
| DXF | objects arrive at their own positions (the grid may come on) |
| PLT | asks **IMPORT:Indicate Insertion Point** |
| PCX bitmap | shows **PCX HEADER INFO**; press a key, then point where it goes |
| PCX scan line | for a scanned PCX image |
| PRN text | an ASCII file, brought in as a text object |
| PRN XY coords | a file with one X,Y pair on each line |
| BIN | a binary picture with width and height in a 4-byte header. The program's own BIN export, the .SCR file, did not show when imported again |
| PIC | objects at their own positions; circles arrive as straight segments, and the sheet outline comes too |
| WPG | objects at their own positions |
| FNT primary / secondary | loads a text font as font 1 or font 2 |

## Draw menu

`D`, then **L**ine, **R**ectangle, **C**ircle, **T**ext, **A**rc, **M**ultigon, **B**ezier. New
objects get the active layer and the current line style, fill and hatch.

**Line** (`D L`). "LINE: Press ENTER for start", then point after point: each line starts where
the last ended. Esc ends.

**Rectangle** (`D R`). One corner, then the opposite corner. It is one object; Edit > Explode
turns it into four lines.

**Circle** (`D C`) has **PLACE** (`P`) and **SETUP**. PLACE: centre, then a point on the circle.
SETUP opens **CIRCLE DEFAULTS**; the method stays until you change it:

- **Radius** (the default): centre, then a point on the circle.
- **Diameter**: two points at opposite ends.
- **Point**: three points on the circle (counter-clockwise, and not in a straight line, *from its
  help*).
- **Ellipse**: centre, then the corner of the box round the ellipse. Centre `5,4` and then `8,5`
  gives a radius of 3 across and 1 up.

**ASPECT** (1.000) in the same box squeezes or stretches circles drawn by **Radius**, not ellipses:
the upright radius is the radius divided by ASPECT, so 0.500 gives a shape twice as tall as it is
wide. It stays in force until you set it back to 1.

**Arc** (`D A`). Centre, start point, end point. The prompt says **( clockwise )** or **( Counter
Clockwise )**; change it with the **DIR** button. With centre 5,4 and start 7,4, ending at 5,6
gives a quarter circle counter-clockwise and three quarters clockwise.

**Text** (`D T`) has **PLACE**, **SETUP** and **EDIT**.

- **SETUP**, the box **TEXT DEFAULTS (FT)**: Height 0.250, Width 0.200 (per character), Angle
  0.000 (90 reads bottom to top, 180 right to left, 270 top to bottom; any angle works), Space
  1.200 (line spacing). Placement: **Left**, **Center**, **Right** of the point, or **Fit**,
  which scales the text between two points. **1:** and **2:** choose the primary or secondary
  font for text made from then on. The fonts are proportional.
- **PLACE**: point, type the string in **ENTER TEXT**, press Enter. It repeats; press Esc three
  times to get back to the menu bar.
- **EDIT**: pick a text and press Esc; it opens in the **ENTER TEXT** box. Change it and press
  Enter. Insert, Delete, Home, End and the arrows work.

Type accented letters with Alt and the number on the numeric keypad (Alt+130 is é). They are saved, but NFONT does not draw them. The font files supplied are `NFONT.FNT` (the default), `ROMAN.FNT`, `ITALIC.FNT`, `SCRIPT.FNT`
and `ORNATE.FNT`.

**A second font has to be loaded again after a restart.** Text placed in the secondary font does not show when the drawing is
loaded into a freshly started program, until the same font file is imported again as the secondary font (*File > Transfer >
Import*).

**Multigon** (`D M`): a regular polygon. **SETUP** offers TRIANGLE, SQUARE, PENTAGON or
**Sides** with arrows for any number, then ACCEPT. **PLACE**: centre, then the first vertex.

**Bezier** (`D B`): start, end, then a third point ("BEZIER MID") that bends the curve.

## Complex menu

`C`, then **P**olyline, **S**pline, **F**reehand, **T**ape, **G**enerate, **A**djust. These make
one object out of many segments, with a single reference point. Modify can change their fill and
hatch.

**Polyline** (`C P`): give the points, Esc ends.

**Spline** (`C S`): give the points the same way; a smooth curve goes through every one.

**Freehand** (`C F`): "Pen is UP". Press Enter to put the pen down, move to draw, press Enter to
lift it. Esc stops.

**Tape** (`C T`): a double line. Enter the **TAPE WIDTH** (0.125), give the points along the
middle, press Esc.

**Generate** (`C G`), the **FUNCTION GENERATOR**: formulas for X(t) and Y(t), START(t), END(t)
and ITERATE (number of steps), then point where the curve's centre goes. The starting values,
X = `2*SIN(13*t)`, Y = `2*COS(13*t)`, t from 0 to 360 in 50 steps, draw a many-pointed star.

### Adjust

`C A`, then:

- **Control** (`C`): pick an object; handles appear on its vertices. Hold the left button on a
  handle, drag and release. Leave with the **right mouse button**; the Esc key does not leave.
- **MultiPT** (`M`): pick the object, put a window round the vertices to move, then give a FROM
  and a TO point. All the boxed vertices move together.
- **Double** (`D`): pick an object, press Esc, enter the **Width of Complex Line**: a parallel
  copy is made at that distance, joined to the original at one end.
- **Join** (`J`): pick lines in order, press Esc: they become one object. Use PICK mode, since
  they are joined in the order chosen.

## Edit menu

`E`, then **C**opy, **M**ove, **E**rase, **S**cale, **R**otate, **X**tend, **A**rray,
M**i**rror, **T**rim, **B**reak, **O**ffset, **F**illet, C**h**amfer, Ex**p**lode, R**u**bber,
**W**arp, Twee**n**, Un**d**o. Most ask you to [select](#selecting-objects) first.

**Copy**: select, Esc, then **FROM** point and **TO** point. It keeps asking for more TO points,
one copy each, until Esc. **Move** is the same without the copies.

**Erase**: select, Esc, then **CONFIRM CHOICE ERASE / CANCEL** (press `E`). It then asks for
more; Esc ends.

**Scale**: select, then **Set SCALE Defaults**: X and Y factors (1.000), **Half** x 0.5,
**Dble** x 2.0, **Invert**, **Reset** to 1.0, **Local**, **Fit**, Accept, Cancel. Press `D` then
`A` to double, then give the reference point, which stays where it is.

**Rotate**: select, then enter an angle or press one of 45, 90, 135, 180, 225, 270, 315 or SGN
(change sign). Positive is counter-clockwise. Accept, then give the centre of rotation.

**Xtend**: pick the boundary line, Esc, pick the lines to lengthen, Esc, then choose **INNER**
(only if the lengthened line really meets the boundary) or **ANYWHERE** (meet the boundary's
imaginary continuation).

**Array**: select, then choose **LINEAR**, **CIRCULAR**, **SWEEP 3d** or **TRACE**, with the
options **TOTAL** (how many), **ANGLE**, **SCALE** (size of each copy against the one before) and
**ROTATE**. For a linear array set TOTAL, then give FROM and TO points: their distance is the
spacing. A circular array copies round a centre, turning each copy; the angle is worked out from
TOTAL unless you set it. Sweep 3d offsets and turns copies for a pseudo-3D effect.

**Mirror**: select, give the **Vertical Reflection Line**, then answer **FLIP or MIRROR?**:
MIRROR keeps the original, FLIP replaces it. FLIP does not mirror a placed symbol: only its reference point moves across. The line is always vertical. To mirror up and down,
rotate 90, mirror, and rotate back.

**Trim**: pick the cutting lines, Esc, then touch each line on the side to be cut off. Esc ends.

**Break**: pick a line, give two points on it; the piece between them is removed.

**Offset**: enter the distance, select the line, circle, arc or polygon, then point on the side
where the parallel copy should go (a circle gives a concentric one). It then asks for the next
object; Esc ends. Where lines cross or meet, use PICK mode, or a window may copy the wrong one.

**Fillet**: select two lines that meet, Esc, give the radius, ACCEPT: the corner is rounded.

**Chamfer**: select the two lines, set **A Length**, **B Length** (how far back along each) or
**MEET**, ACCEPT.

**Explode**: **CONFIRM EXPLODE**. A rectangle or polyline becomes separate lines. (Symbols are
exploded with Library > Explode.)

**Rubber**: stretch lines by their ends. Put a window round the end point or points that are to
move, then give FROM and TO. Lines that share that end stretch together.

**Warp**: select with a window; an envelope with corner handles appears round the objects, and
moving a corner bends them. Explode text before warping it. As with Adjust > Control, leave
with the right mouse button.

**Tween**: pick two objects, Esc, then choose **LINE** or **SPLINE**, **TOTAL** (how many
in-between shapes) and **POINTS** (10), ACCEPT. Two lines and TOTAL 1 give one line half-way
between.

**Undo** (`E D`): takes back the last action, including an erase. Repeat it to go further; about
the last 100 steps are kept. There is no redo command in the menus.

## Modify menu

`M`, then **S**tyle, **F**ill, **H**atch, **U**nits. These change objects already drawn.

- **Style**: select, Esc, choose a line style, then thickness (**NONE, SLIM, THICK, FAT**) and
  **SPACE** (dash spacing, 0.125), ACCEPT. At 1.000 x, fine dashes can look solid.
- **Fill** and **Hatch**: choose the pattern **first**, then select the objects. They work only on
  complex objects such as rectangles, not on single lines.
- **Units**: select a dimension, Esc, choose the unit and **Fix Digits**, ACCEPT. A dimension
  reading `3.000 FT` changed to inches reads `36.000 IN`.

## View menu

`V`, then:

| command | effect |
|---|---|
| **R**edraw | clean up the screen and apply changed display options |
| **W**indow | two corners; that area fills the screen |
| **L**ast | the previous view |
| **D**ouble / **H**alf | zoom in or out by 2 |
| **E**xtents | the whole drawing |
| **P**an | FROM and TO points shift the view |
| **U**ser View | the window set with Option > View Define, or the whole sheet if none |

## Option menu

`O`, then **G**rid, **E**nable, **A**ttach, **F**ill, **H**atch, **S**tyle, **U**nits, **M**acro,
**R**eference, **V**iew Define, **C**olors, Ca**l**c.

**Grid**: **GRID SETTINGS**: the spacing of the grid dots (X 1.000, Y 1.000) and of the snap
points (H 0.250, V 0.250). Turn them on with the GRID and SNAP buttons.

**Enable**: tick boxes under **Global Options**. **C** COORD (cursor coordinates), **M** MARK (the
reference marks on objects; on), **T** TEXT (turn off for faster redraws; on), **O** MONO (one
colour on black; off), **F** FILL (show fills; on), **S** STYLE (show line styles; on). Then OK.

**Attach**: what ATCH (F10) snaps to: **END** (default) or **MIDDLE**.

**Fill**: the fill for new objects: Blank, Solid and patterns, 40 in all, Opaque or SeeThru, or
NONE. They are read from `KEYCAD.PAT`.

**Hatch**: vector hatching, which scales: Brick, Cross, Grid, Horizontal, Parque, Plus,
Rectangle, Slash-Left, SlashRight, Vertical. An object has a fill or a hatch, not both; NONE
under Fill clears either.

**Style**: line style for new objects: SOLID, DASHED, HIDDEN, PHANTOM, DOT, DASHDOT, CROSS,
DBL-SLASH, SLASH, FENCE, FENCE2 (from `KEYCAD.LIN`), then NONE, SLIM, THICK or FAT and SPACE.

**Units**: MM, METER, KM, INCH, FT.IN, FEET, YARD, MILE or NONE (no unit written on dimensions),
and the number of decimals (**FIX**, 3).

**Macro**: **Enter macro sequence; Assign ALT-A,B,C,D,E**: type key sequences into the slots and
give each an Alt key, to repeat tedious jobs. The program's own text includes these words for
special keys and states: `{LT} {UP} {DN} {PGUP} {PGDN} {F4} {F7} {F8} {F9} {F10} {WIND}
{POINT} {ISON} {ISOOFF} {ORTHON} {ORTHOFF} {SNAPON} {SNAPOFF} {CDON} {CDOFF} {PERPON}
{PERPOFF} {CPOS} {CNEG} {ELADD} {ELSUB} {GETKEY} {GETXY} {GRIDON} {GRIDOFF}`.

**Reference**: the mark drawn at each object's reference point: Cross (default), Plus or Box.

**View Define**: give two corners for a second view, shown by View > User View.

**Colors**: **Menu, Letter, Hilite, Prompt, Screen, Active, Inactive, BackGnd**. Each opens a
16-colour box with **Fore** and **Back**, then OK.

**Calc**: the calculator, as the CALC button. It knows functions such as `SIN`:
`2*35*SIN(45)-5+6` gives 50.4975.

## Library menu: symbols

`L`, then **U**se, **M**ake, **D**elete, **E**xplode, **R**eset, **A**nimate.

A symbol is a named group of objects that you can place many times. Symbols are saved inside the
drawing. To share them between drawings, export a `.LIB` (File > Transfer > Export > LIB) and
import it elsewhere. A library called `AUTOLOAD.LIB` is loaded at start-up.

- **Make** (`L M`): select the objects, Esc, type the **Symbol Name**, then give the reference
  point, the spot that will sit under the cursor when placing it.
- **Use** (`L U`): a list, eight to a page with pictures. Click the **name bar** above a picture
  (not the picture). Set **SCALE** (1.000) and **ROTATE** (0.000, or 90, 180, 270), press `A` to
  accept, then point where it goes. It repeats until Esc.
- **Delete**: click a name to remove that symbol. Copies of it in the drawing go too.
- **Explode**: select placed symbols, Esc: they become ordinary objects.
- **Reset**: **DISCARD SYMBOL LIBRARY?** removes all symbols from memory and from the drawing.
  New and Load do the same.

### Supplied libraries

Bring one in with File > Transfer > Import > LIB.

| file | symbols |
|---|---|
| ARCH1 | 31: outlets, lights, switches, kitchen, laundry and bathroom fittings |
| ARCH2 | 39: walls, doors, windows, cabinets, tables, seating |
| HOME2 | 16: baths, showers, beds, pianos, fireplace, sauna |
| OFFICE | 29: work surfaces, desks, chairs, couches, panels |
| OFFICE2 | 14: chairs, couches, work stations, copier |
| LNDSCP | 26: trees, shrubs, decks, patios, car, garden furniture |
| ELECT | 22: wiring outlets, switches, bells, panel |
| ELECTRON | 41: gates, resistors, capacitors, diodes, transistors, meters |
| DIGITAL1 | 8: integrated circuit outlines |
| DIGITAL2 | 9: 74-series logic chips |
| MECH | 40: valves, pumps, fans and other piping symbols |
| MISC | 24: stars, bursts, arrows, flags |
| STATES | 49: outlines of the 48 mainland US states and the District of Columbia |

The program also comes with sample drawings: `ANIMATE`, `BATCAR`, `BUTRFLY`, `BUTRFLY2`,
`CANADA`, `CONE`, `COPTER`, `DOOR`, `DRILL`, `HOME2`, `OFFICE2`, `ROSETTE`, `SHIP`, `STATES`,
`TANK` and `WALLSECT` (all `.KCF`).

### Animate

A slide show made from parts of the screen, up to 50 slides.

1. First turn on **Option > Enable > MONO**. Without it Get says **ANIMATION: Requires
   Option/Enable/MONO on**.
2. `L A G` (**Get**): select what belongs in the slide, press Esc, and enter **Time
   (mSec)/Frame** (20). Each Get makes the next slide.
3. **Play** (`P`) shows them in a loop: Up is faster, Down slower, Left backwards, Right forwards,
   Esc stops.
4. **Step** (`S`) shows one at a time with the Left and Right arrows; the top line gives the
   slide number and time.
5. **Reset** (`R`) discards all slides, without asking. **Quit** (`Q`) leaves.

Put the same frame, such as a box, round every slide and include it in each Get. The frame clears
the previous picture; without it slides pile up on each other. Slides belong to
the screen mode they were captured in, and a high resolution can run out of memory before 50.

## Auto menu: dimensions and measuring

`A`, then **D**imension, **C**oordinate, **R**adius, D**i**ameter, **A**ngle, **L**eader,
**B**oundary, **Q**uery.

- **Dimension** (`A D`) has **Place** and **Setup**. Place: start and end point; the line, arrows
  and length are drawn along them, for example `5.099 FT`. Setup chooses **PARALLEL** (default),
  **ORDINATE** or **HORIZON**, and the arrow: **Notch** (default), Delta, Wire, Half or Slash.
- **Coordinate**: point at a place; a label such as `(3.000 FT, 3.000 FT)` is written there.
- **Radius**: centre, then a point on the circle.
- **Diameter**: the two ends of a diameter.
- **Angle**: centre, then two points. It measures in the direction set by DIR, so check DIR if
  you get the outside angle.
- **Leader**: the tip, then the bend. You get an arrow with a shelf and no text: add the note with
  Draw > Text.
- **Boundary**: pick objects, Esc, and they are dimensioned automatically.
- **Query** measures without drawing. **Length**: two or more points; the line shows **Total
  Length** and **Segment Length**. **Angle** between two lines and **Area** of an irregular
  polygon. **Metrics**: number of elements (up to 32000) and symbols (up to
  100), undo use, video, printer and memory.

Dimensions use the units set in Option > Units.

## Pen menu: layers

`P`, then **A**ctive, **D**isplay, **P**rotect, **C**olor, **M**ove, C**r**eate.

There are 16 layers to start with, named `1-Layer` to `16-Layer`, and up to 64. Each has a
colour, which also serves as a pen number on a plotter.

- **Active**: the layer new objects go on.
- **Display**: tick the layers to show, then ACCEPT. Keep the active layer displayed, or you may
  not see what you draw. Use View > Redraw to clear a layer you have just
  switched off.
- **Protect**: ticked layers can't be picked for erasing. The help says Modify and Edit commands
  otherwise work on all layers.
- **Color**: give a layer its colour (not while MONO is on).
- **Move**: select objects, Esc, pick the layer they should go to.
- **Create**: **Enter New Layer Name**, with `17-Layer` offered.

## Help

The **HELP** button or F1 opens a list of 61 topics. Esc leaves.

## Files

| file | what it is |
|---|---|
| `*.KCF` | drawings, including their symbols and layer names. They begin with the text `KeyCad Drawing`, and store lengths in metres |
| `*.LIB` | symbol libraries |
| `*.FNT` | text fonts |
| `KEYCAD.HLP` | the help |
| `KEYCAD.LIN`, `KEYCAD.PAT` | line styles; fill and hatch patterns. Both must stay beside `KEYCAD.EXE` |
| `KEYCAD.CFG` | saved settings, written by Save Config |

## When something seems stuck

- **A command won't end**: press Esc (or the right button) until only the menu bar shows.
- **Adjust > Control or Warp won't end**: use the right mouse button.
- **Enter does something unexpected**: the pointer is over a button or CANCEL. Move it first.
- **Nothing gets selected**: check W and P, and whether the layer is protected.
- **Lines won't draw from typed points**: turn PERP off.
