# Using DynaCADD 2.04 (Atari ST, 1993)

[![A bell for a ferry landing](pictures/dynacadd-atari.png)](https://youtu.be/_ZlZUo4t-Qg)

DynaCADD is Ditek International's program for 2D drafting and 3D wire-frame and surface modelling. This guide covers the Atari release that calls itself **VERSION 2.04.06**, Copyright (c) 1988-1992, with program files dated November 1993. You work on a **part**. A part has one 3D model and one or more **drawing sheets**; each sheet holds 2D drafting objects and can show the model through several views.

There's a [film of drawing a bell for a ferry landing](https://youtu.be/_ZlZUo4t-Qg) in it.

## Installing and starting

**Files.** The program comes on four disks, `DCDISK1` to `DCDISK4`. On a hard disk, the contents of all four can be copied into one folder, for example `C:\DYNACADD`, keeping the subfolders (`CONFIG`, `DRIVERS`, `FONTS`, `PARTS`, `RESOURCE`). `INSTALL.TOS` is the supplied "DynaCADD Hard Drive Installation Utility" (version 2.00, 1991); it starts by asking `Install Version (T)-TT (S)-ST [B]-Both`.

**Programs.** `DCAD3STF.PRG` is the program for ST machines. `DCAD3TTF.PRG` is the build for the TT.

**Screen and memory.** A monochrome ST screen (640 x 400) and 4 MB of memory work well.

**Running it today.** The Hatari emulator runs it: machine type ST, 4 MB, monochrome monitor, EmuTOS 1.4 (US) as the system ROM, and a folder on the host computer mounted as GEMDOS drive C:. Then start `C:\DYNACADD\DCAD3STF.PRG` from the desktop.

**Copy protection.** `README.200` says that the cartridge-port dongle of earlier releases "has now been replaced with a joystick port key". The program contains a message headed **Protection Key Missing** that tells you to turn the computer off, install the DynaCADD key and turn it on again. A copy that shows it needs the key.

**Version and serial number.** **DynaCADD > DynaCADD...** in the menu bar shows them.

### The first screen

After a session that ended with **File > Quit**, the program asks at the next start **Do you wish to continue with the previous session...**, shows the part and sheet that were active, and offers these buttons (otherwise it may go straight to the parameters box):

- **Auto** loads the last part and sheet.
- **No** opens **MODIFY CURRENT DRAWING PARAMETERS**.
- **Exit** returns to the desktop.
- **Graphics Card** and **System Color** are for other display set-ups.

A newly copied set of disks may name a part on a drive that you do not have (for example `E:\...\3D_CUP`). Press **No**.

### Open or create a part and sheet

In **MODIFY CURRENT DRAWING PARAMETERS** (later: **Set-Up > Drawing...**, Alternate+N):

1. **Activate Part...** opens the file selector (`*.PRT`). Pick a part, or type a new name of up to eight characters and press Return. A new part goes into the program's folder unless you change the path.
2. **Activate Drawing...** opens the selector for the sheet (`*.DWG`) inside the part's folder. Pick one or type a new name, for example `SHEET`.
3. For a new sheet, now choose units, paper size and scale (below). **Do this after activating the sheet:** a newly activated sheet starts with the default settings, in inches, and replaces whatever you had clicked before.
4. Click **OK**.

If you activate another part while one is open, the program warns **Activating a new Part will abort any changes to the current Part which have not been filed.** (**Ok** / **Cancel**). The warning can appear even just after saving, and after you have picked the file. If the sheet selector then does not come up, or you see **No Drawing currently active. Please activate a Drawing.**, click **Ok** and use **Activate Drawing...**.

### Units, paper and scale

- **Units:** Inches, Feet, Yards, Miles, mm, cm, m, km. Coordinates you type and numbers you enter are in these units.
- **Paper:** A to E, AA to AE, A4 to A0, W and H, or a width and height of your own. The default sheet is 34 x 22 inches. A4 in centimetres is 29.7 x 21.
- **Scale:** two rows, **D:** and **A:**, each with a number and a unit. For a full-size drawing in centimetres set both to 1 cm.

## The screen and how commands work

From top to bottom and left to right:

- The **menu bar** (DynaCADD, File, Set-Up, Tools, Images, GCP) with the X and Y position of the pointer. GEM menus drop as soon as the pointer crosses a title; click outside to close one.
- A row of **view buttons** (zoom and pan) above the sheet, with the active **LAYER:** number at its left.
- Nine **command family icons** at the top left. First row: Insert, Curve, Dimension, Transform. Second row: View (EDITVIEW), Create, Output, Inform. Third row: the stacked sheets (EDITLAYER). Beside it are the **2D/3D** button and **UNDO**.
- Three **pads** below them. They change with the command: the upper one holds the commands of the family, the middle one the options of the command, and the lower one the ways of giving a position or selecting objects.
- The **prompt** at the bottom left, such as **Select a 2D Location...**, **Select a 2D Entity...** or **Select a 3D Location...**.

Resting the pointer on an icon or button shows the command word and a line of help in the menu bar (with **Tools > Help Messages** ticked, as it is by default).

### Typing commands

Every command can be typed, and this is the surest way. Type each command word followed by a **space**, including the last one:

`INSERT LINE ` (with the space after LINE)

The icons of the command light up and the prompt appears. If no icon lights, the command did not arrive; type it again. Typing a new command cancels the one in progress; objects already made stay.

### Entering numbers and positions

- Commands that need a number (for example a fillet radius) open a small **calculator** at the top left. Type the digits and press Return. It also works with the mouse: it calculates strictly in the order entered, **=** shows the result, **M1-M4** store and **R1-R4** recall values, **CLR** clears the display, **ACL** clears all, **CNL** or Undo cancels.
- When a **location** is asked for, either click it, or press **Return** to open the coordinate box, type `x,y` (in 3D `x,y,z`), and press Return again. Wait for the box to appear before typing. Positions are in the sheet's drawing units.
- When an **entity** (object) is asked for, click on it. It turns dotted. Typed coordinates do not pick objects.
- **;** or the **right mouse button** ends a chain or confirms a selection.
- A location can also be taken from an existing object with the lower pad (end, centre, intersection, on an object, offset) or with F1 to F4.

In the coordinate box and on the location pad you can also give increments from the last point, angle and distance, and single X, Y or Z values (increments are typed with a leading `i`, as in `i4,0`).

### Snap, selection and zoom keys

| Key | Word | Effect |
| --- | --- | --- |
| F1 | LOC | free position |
| F2 | END | snap to an end point |
| F3 | ORG | snap to a centre or midpoint |
| F4 | INT | snap to an intersection |
| F5 | BYDIG | select objects one by one |
| F6 | BYWIN | select the objects inside a window given by two corners |
| F7 | BYPWIN | select inside a polygon-shaped window |
| F8 | DZALL | fit the whole sheet on the screen |
| F9 | DZWINDOW | zoom to a window |
| F10 | REPAINT | redraw the screen. It can also leave the view zoomed out; F8 returns to the sheet |

The lower pad for selections also offers ALL, inside and outside windows, by view, by polygon, the last object, by layer, colour, style, weight, connected objects and a filter.

The **view buttons** above the sheet are previous zoom (`DZLAST`), zoom in and out about a point (`DZIN`, `DZOUT`), fit sheet (`DZALL`), fit objects (`DZEXTENTS`), zoom window (`DZWINDOW`), pan (`SCROLL`), centre on a point (`CENTER`), and redraw/regenerate (`REPAINT`, `REGEN`).

### Undo, delete and help

- **UNDO** (the button, or the Undo key; in Hatari the PC's End key can stand for Undo) asks **UNDO will reverse ALL changes made to the database during the last major command. Do you wish to continue.** with **UNDO** and **Cancel**.
- `DELETE ` then click the objects and press **;** removes them. The delete icon is on the Transform pad.
- The **Help** key shows the help text for the active command; **Control+S** stops and **Control+Q** restarts scrolling, **Control** slows, **Alternate** speeds up, **Undo** leaves.
- **Delete**, while drawing, takes back the last object of a chain, or the last positions, one at a time. The **SHOWCOM** button opens the **Command History** window, where reports appear; close it with the box at its top left.

## A first drawing

This makes a rectangle, a circle, a line, a dimension and a word on a centimetre A4 sheet.

1. Start the program. If it asks about the previous session, press **No**.
2. **Activate Part...**, type `PRACTICE`, Return.
3. **Activate Drawing...**, type `SHEET`, Return.
4. Click **cm**, then paper **A4**. In the scale rows set 1 cm (D:) to 1 cm (A:). Click **OK**.
5. Press **F8** to see the whole sheet.
6. Type `INSERT BOX `. Press Return, type `4,5`, Return. Press Return, type `20,14`, Return. A rectangle of four lines appears.
7. Type `INSERT CIRCLE `. Give the centre `8,9`, then the rim point `10,9` in the same way.
8. Type `INSERT LINE `. Give `4,16`, then `20,16`, then click the right button.
9. Type `DIMENSION DIMHORI `. Give `4,5`, then `20,5`, then `12,3` for the dimension line, **then click the right button**: only now is the dimension drawn. It reads `16.000` in small lettering.
10. Type `INSERT TEXT TEXTLOC `. The text editor opens. Type `PRACTICE` and press **Enter on the numeric keypad** (Return would only start a new line). Then give the position `4,18`.
11. Type `INFORM MEASURE MEASDIST ` and give `4,5` and `20,14`. The Command History window shows dX 16, dY 9 and a distance of about 18.358. Close the window with the box at its top left, and do not right-click in the drawing now, which brings the window back.
12. Choose **File > Save Part** (Alternate+S) and click **SAVE**.
13. Choose **File > Quit** (Alternate+Q) and click **QUIT**.
14. Start again. The program names `PRACTICE` and `SHEET`; press **Auto**. Press **F8**. The drawing is back.

If a command's icon does not light when you type it, type the whole command again.

## Insert: drawing objects

All words below follow `INSERT `. For example, type `INSERT LINE ORTHO `. "Position" means a click or typed coordinates.

### Points and lines

| Words | What to give |
| --- | --- |
| `POINT` | positions; each makes a small cross-shaped point object |
| `LINE` (or `LINE LINELOC`) | positions one after another; right click ends the chain. Each segment is a separate line |
| `LINE ORTHO` | as above, each segment forced horizontal or vertical, whichever is nearer |
| `LINE VERTICAL`, `LINE HORIZONT` | one direction only |
| `LINE PERPEND` | click the reference line, then start and end positions |
| `LINE PARALLEL` | click the reference line, then start and end positions |
| `LINE TANTO` | click two circles or arcs; where you click decides which side is touched; 2D only |
| `LINE TANPOINT` | a position, then a circle or arc |

`LINANG` (angle, -360 to 360) and `LINLEN` (length) fix the angle or length of new lines. **Tools > Close Curve** closes curves, not line chains.

### Circles

| Words | What to give |
| --- | --- |
| `CIRCLE` (`C2POINT`, the default) | centre, then a point on the rim |
| `CIRCLE CIRRAD` | radius, then centre |
| `CIRCLE CIRDIA` | diameter, then centre |
| `CIRCLE CIRCIRCUM` | three points on the rim |
| `CIRCLE CBETWEEN` | the two ends of a diameter |
| `CIRCLE CIRRADLOC` | radius, then two points on the rim; nothing is drawn if they are more than a diameter apart |

### Arcs and ellipses

| Words | What to give |
| --- | --- |
| `ARC` (`ARC3POINT`) | centre, start, end. The arc runs **counterclockwise** from start to end |
| `ARC ARCRAD`, `ARC ARCDIA` | radius or diameter, then centre, start, end |
| `ARC ARCCIRCUM` | three points on the arc |
| `ARC ABETWEEN` | the two ends of a diameter |
| `ARC ARCRADLOC` | radius, then the two end points |
| `ELLIPSE` | centre, end of the major axis, a point for the minor axis |
| `ELLARC` | as `ELLIPSE`, then start and end |

Option words that replace a click with a number: `ARCSTARTA`, `ARCENDA` (arc angles); `ELLMAJRAD`, `ELLMINRAD`, `ELLMAJDIA`, `ELLMINDIA`, `ELLROT` (ellipse); `ELAMAJRAD`, `ELAMINRAD`, `ELAMAJDIA`, `ELAMINDIA`, `ELAROT`, `ELASTARTA`, `ELAENDA` (elliptical arc). Even when a number is given, you still click the "dummy" positions the command asks for.

### Boxes, polygons, filled areas and faces

| Words | What to give |
| --- | --- |
| `BOX` | two opposite corners; makes four separate lines |
| `POLYGON` | centre, then a point that sets size and turn. Six sides unless changed; the sides form a group. Options: `POLYSIDES`, `POLYROT`, `POLYRAD`, `POLYDIA`, `POLYAFLAT` (width across the flats) |
| `SOLID` | 2D only: three or four corners, right click to finish. After four, two more corners continue the strip |
| `FACE` | 3D only: three or four corners `x,y,z`; three and `;` make a triangle; after four you can continue the strip |

### Rounding a corner (fillet)

| Words | What to give |
| --- | --- |
| `FILLET FILRAD` | radius, then two lines or arcs (lines only in 3D) |
| `FILLET FILDIA` | diameter, then two lines or arcs |
| `FILLET CFILRAD`, `FILLET CFILDIA` | radius or diameter, then three entities; rounds them pair by pair |

The radius is typed once and stays for further corners; the command stays active.

**Fillet is fussy; look at every corner it makes.** Press F8 or F10 first to redraw.

- **Reliable:** lines that stop where the arc is to begin. At a right angle that is one radius short of the corner on each line. Click one, the other, then `;`: a quarter circle joins them.
- **Lines that already meet at the corner** give **An error has occured while trying to Trim the selected line. Trim not performed.** Click **Ok**. The arc goes inside the corner, but typically one line is left uncut and only half the arc (45 degrees) is drawn, and it can come out worse (no visible arc and neither line cut). Clicking on one side or the other of a line makes no difference. The order in which the two lines were drawn and clicked can.
- **Lines that cross** can get the arc in the wrong quarter, with both lines cut down to stubs.

If a fillet comes out wrong, press **UNDO**, or delete the pieces and redraw the two lines so that they stop short of the corner.

### Section lines and hatching

- `SECTION` draws plain parallel lines inside a closed boundary. Type `INSERT SECTION BYWIN `, give two window corners around the whole boundary, and right click. A box with a circle inside is hatched around the hole. The lines form one group. Options: `SECTDIST` (spacing), `SECTANGLE` (angle).
- `HATCH` fills the boundary with a pattern. Choose the pattern first with **Set-Up > Hatch Pattern...** (**SELECT HATCH PATTERN**, with a preview and arrows). Scale options: `HATCHX`, `HATCHY`.

The boundary must be made of lines or arcs that join exactly into closed outlines. Hatching is a group; use `CREATE RELEASE` to work on single strokes.

### Stored figures

`SUBFIG` (inserted as one group) and `POLYFIG` (inserted as loose objects) place a figure file. See "Figures" below.

## Curve

| Words | What to give |
| --- | --- |
| `CURVE BEZIER`, `CURVE BSPLINE` | control points; right click to finish |
| `CURVE CONVERT TOBEZIER` / `TOBSPLINE` | curves to change to the other type, then `;` |
| `CURVE BREAK` | a curve at one of its control points; makes two curves |
| `CURVE JOIN` | two curves; the result has the type of the second one |
| `CURVE MODCURVE MOVECP` | the control point, then its new position |
| `CURVE MODCURVE DELETECP` | the control point to remove |
| `CURVE MODCURVE INSCPB` / `INSCPA` | a control point and a new position before / after it |
| `CURVE MODCURVE REVERSE` | curves whose direction you want to turn round |

Turn on **Tools > Graphics** (ticked by default) to see control points while editing. **Tools > Close Curve** makes new curves closed.

## Dimensions

| Words | What to give | Measures |
| --- | --- | --- |
| `DIMENSION DIMLOC` | two positions, then the place of the dimension line | aligned distance |
| `DIMENSION DIMHORI`, `DIMVERT` | the same | horizontal or vertical distance |
| `DIMENSION DIMLINE` | a line, then a position | its length |
| `DIMENSION DIMRAD`, `DIMDIA` | a circle or arc, then a position (inside or outside) | radius, diameter |
| `DIMENSION DIMHCHAIN`, `DIMVCHAIN` | positions, then `;` | chains |
| `DIMENSION CHCHAIN`, `CVCHAIN` | positions, then `;` | chains on one constant line |
| `DIMENSION DIMHBASE`, `DIMVBASE` | positions, then `;` | all from a common first point |
| `DIMENSION DIMANGLE` | two lines, then a position | the angle on that side |
| `DIMENSION DIMCLINE` | a circle or arc | centre lines, 1/8 inch past the rim |
| `DIMENSION DIMCCLINE` | a centre position, then entities, `;` | circular centre line |
| `DIMENSION DIMLEADER` | text in the editor (keypad Enter; may be empty), then the arrow point and further points | leader |

**A linear dimension is drawn only when you confirm with the right button (or `;`) after its last position**; until then you see small x marks.

A linear dimension is a group of two extension lines, two arrowheads, two dimension lines and the text, with three decimals by default. It does not follow later changes to the object.

**Set-Up > Dimension...** (Alternate+D) opens **DEFINE DIMENSION PARAMETERS** (defaults in bold):

- **ARROWHEAD**, CIRCLE, SLASH; **ARROWS IN**, OUT; **ARROW FILL**, OPEN
- TOL. ON, **TOL. OFF**, SET LIMITS; **LIMITS**, VARIATION1, VARIATION2
- ARCH, **DECIMAL**; **IN LINE**, ABOVE, BELOW; **UNIDIRECT**, ANGLED, ALIGN
- LEAD ZERO(S), TRAIL ZERO(S), D.M.S., **DEG.**; ABB'R, 000,00, **000.00**
- SUPPRESS ARROW 1, ARROW 2, EXTNSN 1, EXTNSN 2, TEXT
- SET GLOBALS; **PREC** 0 to 9 (**3**); VIEW ECHO 1 to 4; OK

**Text size in dimensions** follows the text settings `TEXTWID`, `TEXTHEI`, `TEXTSLANT` below.

## Text

`INSERT TEXT TEXTLOC ` opens the **text editor**. **Return** starts a new line, **Enter on the numeric keypad** accepts, **Undo** cancels. Then give the position of the text's lower left corner. The command stays active, and **every further click places another copy**, so choose another command as soon as the text is placed. Up to 800 characters.

| Words after `INSERT TEXT` | Use |
| --- | --- |
| `TEXTLOC` | place at one position |
| `TEXT2ROT` | two positions give place and direction |
| `TEXTDIGI` | three positions form a box the text is fitted into |
| `TEXTASSUM` | click existing text to take its size, turn and slant, then give the position |
| `TEXTWID`, `TEXTHEI` | width and height of one character |
| `TEXTROT`, `TEXTSLANT` | rotation; slant -60 to 60 degrees (italic is about -10) |
| `SETPSPACE` | character spacing |
| `TEXTLEFT`, `TEXTRIGHT`, `TEXTCENT` | justification |

**Trap:** text width and height are **always in millimetres on a metric sheet and in inches otherwise**, not in the sheet's unit. On a centimetre sheet, height `1` gives 1 mm lettering. The values stay as defaults for later text and dimensions. With the mouse, the width and height icons open the calculator; they do not stay dark afterwards. The default font is `LEROY_R` at 0.1 x 0.125 inch.

Special characters: `%%c` diameter, `%%d` degree, `%%p` plus/minus, `%%nnn` character number.

**Fonts:** `CREATE LOADFONT ` loads a font file; `CREATE SELFONT ` chooses among the loaded ones (the current one is ticked). Keep the fonts a drawing uses, as the drawing stores only the name.

## Figures, groups, pictures and macros

**Figures.** `CREATE DEFFIG `: click the objects, `;`, give the reference point, `;`, then type a name in the file selector (`*.FIG`). Insert it with `INSERT SUBFIG ` (or `INSERT POLYFIG `): in the selector type the name **with its extension** (`SQ.FIG`), Return, then give the position. Without the extension you get **An error has occured while attempting to open the selected file. No figure has been selected.** A figure inserted with `SUBFIG` is one group. Before placing you can set `SFIGROT`, `SFIGXSCA`, `SFIGYSCA`, `SFIGZSCA` (`PFIG...` for `POLYFIG`); a negative scale mirrors. `.PRT` and `.DPT` files can also be used as figures. **Tools > Inheritance** keeps the figure's own layer and colour.

**Groups.** `CREATE GROUP ` makes the selected objects act as one; `CREATE RELEASE ` then `;` breaks groups (also dimensions, hatches, polygons) into single objects.

**Pictures (saved screen windows).** `CREATE DEFIMAGE ` names the current zoom and scroll; pick it in the **Images** menu to return there (16 places, shown as **Empty** until used). `CREATE REMIMAGE ` removes one.

**Page origin.** `CREATE DEFORIGIN ` then a position moves the sheet's 0,0.

**Macros.** `CREATE DEFMACRO ` opens **DEFINE MACRO**: click a letter A to Z (or **Control+**), press Esc to clear, type the command words exactly as on the command line, **including the final space**, and click **OK**. **Ctrl** plus the letter runs it. For example `INSERT CIRCLE ` on Z makes Ctrl+Z start a circle. `INFORM LIST LSTMACRO ` lists them. A macro cannot call itself; for automatic selection it can use `BYALL` or `BYWIN`. To keep macros for later sessions choose **File > Save Macro** and click **SAVE** (**Do you wish to permanently save the current Macro definitions.**); it writes `CONFIG\MACRODEF.INF`.

As supplied, Ctrl+A sets up a 3D view and Ctrl+B runs a long revolving demonstration that expects 3D mode. The sample parts have their own macro file: copy `PARTS\MACRODEF.INF` into `CONFIG` to use it.

## Transform: changing what is there

### How a transform command runs

1. Type the command (with its option words).
2. Click each object. It turns dotted. **Shift**-click takes it out of the selection again.
3. Press **;** (or the right button).
4. Give the positions the command wants. They show only as small **x** marks.
5. Press **;** or the right button **again** to carry it out.

Starting another command before step 5 cancels the change.

Move, rotate, mirror and scale replace the original by default. The **Transform:COPY** switch in the pad keeps originals, and `TRANCOPY` copies.

| Words after `TRANSFORM` | What to give, and the result |
| --- | --- |
| `TRANSLATE TRANMOVE` | from, to: moves |
| `TRANSLATE TRANCOPY` | from, to: copies |
| `TRANSLATE TRANMCOPY` | click, `;`, from, to, `;`, the next "to", `;`, and so on; right click to leave. One copy for each "to", measured from the same "from" |
| `ROTATE` | centre. **90 degrees anticlockwise** unless you set `ROTANG`; `ROTNCOPY` repeats in steps of that angle |
| `MIRROR` | two positions on the mirror line |
| `SCALE` | from, to: the ratio resizes. A circle keeps its centre: radius 1 became 2 with from and to one diagonal unit apart away from the centre |
| `STRETCH` | from, to: lengthens by a ratio about the middle of the selection. A line from x=2 to 6, with from at 6 and to at 8, became 0 to 8 |
| `ARRAY` | `NX` number, `INCX` spacing, `NY`, `INCY` (3D also `NZ`, `INCZ`), then click and `;`. **The number counts the original**: `NX` 3 gives the object and two more |
| `ALIGN` | objects, `;`, then positions that define where from and where to, including a turn |
| `OFFSET DISTANCE` | distance, object, `;`, a position on the wanted side; the parallel copy appears at once |
| `OFFSET THROUGH` | object, `;`, a position the copy passes through |
| `OFFSET TRACEPATH`, `TRACEENDS`, `SOLIDPATH` | distance or width, then a connected path: outlines both sides, with closed ends, or filled (2D) |
| `TRIM TRIMCORNR` | two lines or arcs: both are cut or extended to meet |
| `TRIM TRIMINTOF` | two entities: only the first is trimmed to the second |
| `TRIM TRIMINC` | increment, then click near the end to move, `;`. A line 12 to 18 with increment 1 became 12 to 19 |
| `TRIM TRIMDIST` | the new total length, then the entity |
| `TRIM TRIMONE` | the entity near the end to move, then the new position |
| `TRIM TRIMMULTI` | several entities, `;`, a position: their near ends go to it |
| `DIVIDE DIVNDIV` | number of pieces, then the object, `;`. The screen looks the same, but there are now separate pieces |
| `DIVIDE DIVLOC` | the object, `;`, the position to break at |
| `EQUIDIST` | number, then a path: puts that many equally spaced points along it |
| `MASK` / `UNMASK` | hide selected objects / show all hidden ones again |
| `BURNVIEW` | a view, then 3D entities: makes 2D objects of what the view shows |
| `PROJECT`, `REVOLVE`, `SWEEP` | 3D; see below |

### Modify (`TRANSFORM MODIFY`)

| Words | Use |
| --- | --- |
| `CHARAD` | type the radius, click circles or arcs, `;` |
| `CHALAYER` | box **Layer :**, type the number, **Ok**, click objects, right click |
| `CHAPEN` | **SELECT CURRENT PEN PARAMETERS** (colour, weight, style), **OK**, click, right click. A row is applied only when its **Set** button is highlighted |
| `CHALOC` | objects, `;`, new position; not for lines |
| `EDITTEXT` | click a text; it opens in the editor |
| `CHATWID`, `CHATHEI`, `CHATROT`, `CHATSLA`, `CHATFONT` | text width, height, rotation, slant, font |
| `CHATSPACE` | constant, proportional or kerned spacing |
| `TXTORIENT` | text, then two positions for its new baseline |

## Layers, pens and reports

### Layers

There are layers 0 to 255, each with an optional name. **Set-Up > Layers...** (Alternate+L) shows a table with the columns **Layer, Name, Ste** (state: visible), **Act** (active), **Lck** (lock), **Col, Wgt, Style**, twelve rows at a time with arrows to page, then **OK** / **Cancel**. Click a cell to change it. The active layer is shown above the sheet and is saved with the sheet.

The stacked-sheets icon gives the same by command, `EDITLAYER` plus:

| Words | Effect |
| --- | --- |
| `SELLAYER` | box **Layer :**, type the number, Return: makes it active **and switches every other layer off** |
| `SELLAYERT` | makes a layer active and leaves the others visible |
| `LAYERON`, `LAYEROFF` | show, hide. Press F8 afterwards to redraw |
| `LAYLOCK`, `LAYUNLOCK` | a locked layer cannot be edited or erased (`DELETE` then does nothing). The active layer cannot be locked |
| `LAYERNAME` | box **Layer :**, type a name, Return: names the current layer |
| `COPYLAYER` | layer number, click objects, `;`: copies to that layer; originals stay |
| `COLLAYER`, `COLSTYLE`, `COLWEIGHT` | switches: objects take colour, line style or weight from their layer |

If all your objects seem to have vanished after choosing a layer, you used `SELLAYER`: switch the others on again with `LAYERON`.

### Pens and colours

- **Set-Up > Pen Indexes...** (Alternate+P): current colour (1 to 9, A to F), weight 1 to 3 and line style.
- **Set-Up > Pen Style...**: **Style Name** (**CONTINUOUS** first) with arrows, **Global Line Scale**, **Local Line Scale**, **Line Index**, **Load**, **Save**, **Cancel**, **OK**.
- **Set-Up > Color Palette...**: **SET COLOR PALETTE**, colours 0 to F with red, green and blue arrows, **Reset**, **OK**, **Cancel**.
- **Set-Up > Paper Color...** (Alternate+Z): **SELECT COLOR**, choose one of 0 to F, or **Cancel**.

On a monochrome screen all pen colours look black. They are still stored in the file.

### Reports (`INFORM`)

Reports appear in the **Command History** window; **Tab** or `SHOWCOM` opens it, and you close it with the box at the top left. **Tools > Printer Echo** also sends them to a printer.

| Words after `INFORM` | Reports |
| --- | --- |
| `COUNT` | total number of entities and a count for points, lines, circles, arcs, ellipses, elliptical arcs, texts, solids, B-splines, Beziers, groups |
| `MEASURE MEASDIST` | two positions: X1, Y1, X2, Y2, dX, dY, distance |
| `MEASURE MEASANG` | two lines: the angle |
| `MEASURE MEASPERIM` | objects, `;`: total length |
| `MEASURE MEASAREA` | a closed outline, `;`: area |
| `VERIFY` | click objects, `;`: type, pen, style, weight, layer, coordinates |
| `LIST LSTDRAW`, `LSTIMAGE`, `LSTGCP`, `LSTVIEW`, `LSTLAYER`, `LSTEXTENT`, `LSTMACRO` | drawing settings, pictures, work planes, views, used layers, extents, macros |

## Working in 3D

A part has one 3D model. You see it through **views**, rectangles placed on a sheet, and you build it on the current **GCP** (geometric coordinate plane). The **2D/3D** button, or typing `INIT3D` / `INIT2D`, chooses which kind of object you work on: what was made in one mode cannot be edited in the other, though both show.

### Make a view

1. Type `EDITVIEW DEFVIEW `. For a direction other than Top add `CVIEWGCP ` and choose in **SELECT GEOMETRIC CO-ORDINATE PLANE**: Top, Front, Right, Bottom, Rear, Left, Iso.
2. Give the sheet position where model 0,0 should appear.
3. Give two corners of the view window (or right click for the whole sheet).

`CVIEWSCL` sets the view's own scale. A dotted frame and axis arrows mark the view.

| Words after `EDITVIEW` | Use (click the view first) |
| --- | --- |
| `DELVIEW` | remove the view (the model stays) |
| `VIEWGCP` | turn the view to a named plane |
| `ROTVIEW` | turn by angles: `AXROT`, `AYROT`, `AZROT` |
| `REVCLIP`, `REVORG`, `REVSCALE` | change window, origin, scale |
| `RESETVIEW` | back to the settings it was made with |
| `DYNAMIC` | turn, zoom and scroll with arrows |
| `VIEWZIN`, `VIEWZOUT`, `VIEWZEXT`, `SCRVIEW` | zoom in, out, to fit the model; scroll |
| `HIDE`, `SEEK` | hide objects in one view; bring them back |
| `HIDEFACE` | redraw with hidden lines removed; F8 returns the frames and axes |

**Set-Up > Hidden Line...** (**HIDDEN LINE PARAMETERS**): **Generate Entities** (make 2D lines of the visible edges on the active layer), **Display All Entities**, **Blended Planes** (drop the seam between faces in one plane), **HIDE VIEW 1-4**.

### Draw in 3D and build surfaces

With a view made, press **3D** and give positions as `x,y,z`: `INSERT LINE`, `INSERT FACE` and most other commands work in the current plane.

**Extrude** (`PROJECT`), for example:

1. In 3D type `INSERT LINE `, give `1,1,0`, `5,1,0`, `5,4,0`, right click.
2. Type `TRANSFORM PROJECT PROJDEPTH `, type 2, Return.
3. Type `PROJFACES `, click both lines in the Top view, `;`.

You get two walls 2 units high. `PROJSCALE` makes the copy larger or smaller as it goes.

**Revolve:**

1. Type `TRANSFORM REVOLVE REVANG `, type the total angle (-360 to 360), Return.
2. Type `REVNCOPY `, the number of new profiles, Return. It must be above zero.
3. Optionally `REVNMESH `, a number: arcs round the axis (1 puts them at the end points). `REVFACE` makes faces between profiles; its pad icon was already lit and faces were made without typing it.
4. Click the profile (or **ALL** on the lower pad), then `;` or the right button.
5. Give two positions for the axis, then `;` or the right button **again**.

With the mouse, **Revolve** is the curly arrow in the Transform family. Angle and number of copies are forgotten each time the command starts; their icons turn dark once set, and pressing a dark one switches it off.

**Keep the profile just off the axis.** A profile that ends on the axis itself may never finish. Ending it at X = 0.05 works. On an 8 MHz ST, a profile of 9 lines turned into 16 copies with faces, in two views, takes about two minutes, and `HIDEFACE` afterwards about six.

A line parallel to the Y axis, 5 away from it, revolved 360 degrees with 8 copies gives an eight-sided drum: 8 lines, 8 faces and an arc at each end.

**Sweep** (`TRANSFORM SWEEP`): type a number of profiles per path piece, click the profile, then a connected path, `;`. The path is read along the Z axis and its distance from the start sets the size of each copy. `SWEEPFACE` adds faces.

**Copies with faces:** `TRANSFACE` with `TRANCOPY` or `TRANMCOPY` joins old and new with faces.

### Work planes (GCP)

The **GCP** menu lists **Top, Front, Right, Bottom, Rear, Left, Iso** and your own planes; the current one is ticked.

To define one, type `CREATE DEFGCP `. The box **INPUT 8 CHARACTER NAME** opens at once; type the name and click **OK**. Then pick the method on the pad:

| Method | What to give |
| --- | --- |
| `GCPVIEW` | click a view: the plane faces the way the view does. The name then appears in the GCP menu |
| `GCPPLANE` | origin, a point on the new X axis, a point on the new Y axis |
| `GCPNORMAL` | two points along the new Z axis |
| `GCPARC` | a circle, arc or ellipse whose plane to use |

`CREATE TRANGCP ` moves the origin of the current plane, and `CREATE REMGCP ` removes one of your own. Do not move one of the seven supplied planes; make a copy with `GCPVIEW` first.

## The menus

The Alternate key with the letter shown is the shortcut.

### DynaCADD

**DynaCADD...** shows version and serial number. Below it are the usual places for desk accessories.

### File

| Item | What it does |
| --- | --- |
| **Save Part** (Alternate+S) | saves part and sheet; confirm with **SAVE** |
| **Save Part As..** | file selector (`*.PRT`); writes a copy under a new name |
| **Save Default** | asks **Saving the current parameters will install the current Drawing/Dimension setup as the default. Continue ?** (**SAVE** / **Cancel**); writes `CONFIG\SEEDLC.DWG`, the pattern for new sheets |
| **Save Macro** | keeps the macro definitions (`CONFIG\MACRODEF.INF`) |
| **Merge Drawing** (Alternate+M) | asks **Merge Drawing will merge an existing drawing with the current drawing...** (**MERGE** / **Cancel**), then a selector for a `.DWG` |
| **File Transfer** (Alternate+X) | import and export, below |
| **Clear** | **Clear will remove the current Part and Drawing from memory. All fonts will be removed.** (**CLEAR** / **Cancel**). Cannot be undone |
| **Restore** | **Restore will update the Part and Drawing from the last file. All changes will be lost.** (**RESTORE** / **Cancel**) |
| **Database Sort** | compacts the database |
| **Memory Status** | system memory, memory used and available, contiguous and fragmented memory, percentage free |
| **List Ascii** (Alternate+K) | file selector (`*.*`), then shows a text file, such as `README.200`. Any key pages on; **Control** slow, **Alternate** fast, **Undo** leaves |
| **Background Output** | **SELECT BACKGROUND PLOT / PRINT PARAMETERS**: priority **1** (low) to **6** (**2** preset), **Parallel** or **Serial**, **OK**; then choose a `.PFL` spool file |
| **Quit** (Alternate+Q) | **QUIT** (leave without saving), **SAVE** (save and leave) or **CANCEL** |

### Set-Up

| Item | Contents |
| --- | --- |
| **Drawing...** (N) | part, sheet, units, size, scale |
| **Dimension...** (D) | see "Dimensions" |
| **Track/Grid/Axis...** | coordinate read-out **Abs. Cartesian**, Rel. Cartesian, Abs. Polar, Rel. Polar; **Grid-X**, **Grid-Y**, **Axis-X**, **Axis-Y** spacing (1.0), each with a **Major** interval |
| **Pen Indexes...** (P), **Pen Style...** | see "Pens and colours" |
| **Layers...** (L) | see "Layers" |
| **Hatch Pattern...** | pattern for `INSERT HATCH` |
| **Hidden Line...** | see "Working in 3D" |
| **Color Palette...**, **Paper Color...** (Z) | screen colours |

### Tools

Each item switches on (ticked) or off.

| Item | Key | At start | Effect |
| --- | --- | --- | --- |
| Frame | F | on | sheet outline |
| GCP | J | on | work plane display |
| Drawing Origin | O | on | origin mark |
| Grid | G | off | grid |
| Tracking | T | on | coordinate read-out |
| View Clipping | V | on | cut off the model at view edges |
| Rubber Band | R | on | preview line while placing |
| Printer Echo | E | off | print reports |
| Text Boxed | B | off | draw text as boxes |
| Inheritance | I | on | copies and derived objects keep attributes |
| Help Messages | H | on | command word and help line in the menu bar |
| Screen Buffer | none | on | faster redraw after dialogs; turn off to free memory |
| Axis | A | off | axis marks |
| Graphics | Y | on | curve control points |
| Close Curve | W | off | new curves are closed |
| Full Crosshairs | C | on | full-screen or small crosshair |

The meanings in the last column are where the names alone do not say them.

### Images and GCP

**Images** lists your saved screen windows (`CREATE DEFIMAGE`). **GCP** picks the work plane.

## Files

| File | Contents |
| --- | --- |
| `NAME.PRT` | the part: the 3D model |
| `NAME\SHEET.DWG` | a sheet's settings and views. **Not** an AutoCAD DWG |
| `NAME\SHEET.DPT` | the sheet's 2D objects |
| `*.FIG` | stored figure |
| `*.FNT` | vector font or hatch pattern |
| `*.PFL` | plot or print spool file |
| `*.PTF` | list of point coordinates |
| `CONFIG\SEEDLC.DWG`, `MACRODEF.INF`, `PLOTTER.INF`, `PRINTER.INF`, `POSTSCRT.INF`, `HELP.DAT` | default sheet, macros, output settings, help |

Always copy or back up the `.PRT` **together with its folder**. A part with only 2D work has an almost empty `.PRT`; the drawing is in the `.DPT`.

Native files begin `DYNACADD2.0` and hold coordinates in inches whatever the sheet's units. Parts and drawings from DynaCADD 1.5 to 1.84 are not compatible with 2.0 and later; convert them with `150_200.PRG`.

## Import and export

**File > File Transfer** (Alternate+X). Import and export need an open drawing.

- **In:** DEF, DXF 2D, DXF 3D, 3D2 (CAD-3D 2.0), and a merge button. In the selector type the file name **with its extension**.
- **Out:** DEF 3.0, DXF 2D, DXF 3D, 3D2. Type a name; the extension is added. Writing a surfaced model can take a minute or more on an ST. The hourglass shows until it's finished.
- The **Imagine** and **Sculpt 3D** buttons are greyed.
- Writing takes a while for a surfaced model (a minute or more on an ST). The hourglass shows, and the file may be empty until it is finished.

**DEF** is DynaCADD's own exchange text. It carries 2D objects, the model and the views; `DEF300.DOC` on the disks describes it. DEF 1.0 files are not read by version 2.0 and later, and since version 3.00 the `Version` entry is required.

**DXF** is compatible with AutoCAD Release 10. **DXF 2D** writes only the sheet's own 2D objects, without what the views show of the model. **DXF 3D** writes the model; export both for a mixed part. On export, ellipses and curves become polylines, and dimensions and hatching become plain lines, filled areas and text. On import the box **DXF COLOR TRANSFORM: BACKGROUND** offers **Dark**, **Light** or **None** (keep colour numbers). Work planes come in from AutoCAD's UCS table, and polyline bulges become arcs.

**3D2** import switches to 3D and shows the model from the top.

## Printing, plotting and point files

Open the **Output** family or type the command.

**PostScript** (`OUTPUT POSTSCRPT`): choose **Postscript** or **Encapsulated**, **Color** if wanted; extents **Drawing**, **View** or **Dbase** (the objects); scale **Drawing**, **None** or **Best Fit**; destination **Serial**, **Parallel** or **Disk**; **Mirror X**, **Mirror Y**, **Rotate**; pen weights (pens 1 to F), page size and number; then **PRINT**. On a sheet with two 3D views, only the first view and the 2D objects come out. The plain PostScript output has **no `%!PS` first line**: add that line yourself if a printer or converter refuses the file. **Rotate** may be preset on, which turns the drawing by 90 degrees.

**Plotter** (`OUTPUT PLOTTER`), box **CHANGE CURRENT PLOTTER PARAMETERS**: the driver name at the top (**GEM Metafile** as supplied); **PLOT EXTENT** Drawing, View, Window, Dbase; **PLOT SCALE** None, Drawing, User, Best Fit; **PAPER SIZE** A to E, MAX, AA to AE, A4 to A0; **Save**, **Config**, **Mirror**, **Rotate**, **Inquire**, **Disk**; pens with speeds; **Serial** / **Parallel**; **PLOT**. **Config** / loading a driver: choose a `.PLT` file from `DRIVERS` (HP-GL plotters, DMPL, Calcomp-compatible and others). With **Disk** on, **PLOT** asks for a file name; the GEM driver writes a `.GEM` vector file.

**Printer** (`OUTPUT PRINTER`): load a `.PNT` printer driver, choose extent, orientation, scale and paper, and print to the port or to disk. `DRIVERS` has Epson-type, LaserJet and image drivers (`IMAGE72`, `IMAGE150`, `IMAGE300`).

**Background output:** first write a spool file with **Disk**, then **File > Background Output**. The driver chosen at that time must be the one the file was made for.

**Point file** (`OUTPUT POINTFILE `): select point objects, `;`, name the file. One `X,Y` (3D: `X,Y,Z`) line per point.

## Programs that come with it

| Program | Purpose |
| --- | --- |
| `FONTEDIT.PRG` | **DynaCADD FontEdit**, the vector font editor. Start it from the desktop |
| `MAKEPLOT.PRG` | editor for plotter definitions |
| `150_200.PRG` | converts version 1.5 to 1.84 files |
| `CVG2DEF.TTP` | converter to DEF, started with parameters. It converts Calamus vector graphics (CVG) into a DynaCADD DEF 2.0 file; double-clicking it asks for parameters, and with none it ends without a message |
| `INSTALL.TOS` | hard disk installer |

**FontEdit** menus: **File** (Open Font..., Save Font, Save Font As..., Load Buffers, Save Buffers, Select Character, Font Status, Quit), **Edit** (Undo, Cut, Copy, Paste; Helplines, Guides, Cpoints and Kerning switches), **View** (Zoom In 2x/4x, Zoom Out 2x/4x, Zoom Previous, Zoom All), **Tools** (Snap, Grid, Set Values). The shortcuts are Alternate+O, S, Z, X, C, V and Q. It opens an untitled font at **Character Slot 065** (the letter A), with tool buttons for drawing and editing strokes beside the character grid. **Quit** asks **Quiting without saving will lose any information...** (**Quit**, **Save**, **Cancel**). Work on a copy of a font, then load it in DynaCADD with `CREATE LOADFONT`.

**MakePlot** has a **Plotter Name**, global parameters (number of pens, resolution) and the plotter's commands (pen speed, pen up and down, window clip, select pen, rotate plot, delimiter). Save a new driver under a new name.

## Traps and troubleshooting

| What happens | Why, and what to do |
| --- | --- |
| A typed command does nothing | No icon lit: a character was lost. Type it again, with the space at the end |
| Keys go nowhere | A menu has dropped under the pointer, or a box such as Command History is open. Close it |
| A dimension does not appear, only small x marks | Press the right button (or `;`) after the last position |
| A move or rotate shows only x marks | Press `;` or the right button a second time |
| The sheet is suddenly in inches | A newly activated sheet starts with the defaults; set units, size and scale after activating it |
| Text is tiny | Sizes are in millimetres on metric sheets |
| Everything vanished after choosing a layer | `SELLAYER` switches the other layers off; use `LAYERON` |
| Fillet gives **An error has occured while trying to Trim the selected line** | See "Rounding a corner" |
| Right button brings Command History back | A measuring command is still active; close the window and type the next command without right-clicking first |
| Part of the screen is missing after editing | F8 or F10 redraws |
| **Protection Key Missing** | The copy needs its joystick-port key |

## Sources

The program's own screens, messages and files; its built-in help (`CONFIG\HELP.DAT`); and `README.200` and `DEF300.DOC` from its disks. Ditek's reference manual for DynaCADD is the fuller book; `README.200` notes that features were added after the printed manual and that the on-screen help is the up-to-date reference.
