# Using Athena II 1.80 (Atari ST CAD, Iliad Software, 1987)

[![A trout weather vane](pictures/athena-ii.png)](https://youtu.be/-5rnuYYp9-A)

Athena II is a two-dimensional drafting program for the Atari ST by **Iliad Software** of Utah. The title screen reads `PRODUCED BY: ILIAD SOFTWARE`, `COPYRIGHT 1986`, `VERSION 1.80 11/13/87`. It draws lines, circles, arcs, ellipses, points, B-splines, fills and text on 256 layers, dimensions them, makes reusable parts and isometric views, and prints through GDOS or plots to a Roland DGY-800.

Where this guide relies on what the program says about itself, it says so: "READ_ME" means `READ_ME.1ST`, Iliad's addendum to the printed manual (supplied on the disk), and "the program's texts" means the prompts and labels stored in `ATHENAII.PRG`. The printed manual was not available. Capital letters in `this type` are the program's own wording.

There's a [film of drawing a trout weather vane](https://youtu.be/-5rnuYYp9-A) in it.

## Getting it running

**Resolution.** High (monochrome, 640x400) or low colour. Medium resolution is refused: `This program only runs in LOW or HIGH resolution!!!`.

**Files on the disk**

| File | What it is |
|---|---|
| `ATHENAII.PRG` | the program |
| `STD.FNT` | the drawing font |
| `AUTO` folder | GDOS, needed for printing |
| `ASSIGN.SYS` | tells GDOS where the printer driver is |
| `FX80.SYS` | Epson FX-80 printer driver for GDOS |
| `ROLANDP.PLT` | Roland DGY-800 plotter driver |
| `ARCHLIB.001` folder | Architecture Library #1, ready-made parts (`.PRT`) |
| `READ_ME.1ST` | changes since the manual |

READ_ME says the disk has 10 sectors per track and is not copy protected: copy the files one by one to working disks or a hard disk. On a hard disk put GDOS in the boot drive's `AUTO` folder and either keep the GDOS files in the root or edit the path in `ASSIGN.SYS`.

**Today, in Hatari.** Choose a monochrome ST (4 MB is plenty; the free EmuTOS 1.4 ROM works), copy the files from the disk image into a folder, mount that folder as the hard disk C:, and start `ATHENAII.PRG`.

## The screen

Eight icons run down each side. An icon opens its menu as a panel over the drawing; click a button on the panel to start a command.

| | Left side, top to bottom | Right side, top to bottom |
|---|---|---|
| 1 | Line Menu | Transformation Menu (move, copy, rotate ...) |
| 2 | Circle Menu | Magnify Menu (zoom) |
| 3 | Point Menu | Info Menu (`?`) and settings |
| 4 | Dimension Menu | Part Menu |
| 5 | Fill Menu | Grid Menu |
| 6 | Layer Menu | B-Spline Menu |
| 7 | Erase Menu | Isometric Menu |
| 8 | Text Menu (`TEXT`) | File Menu |

- The line **above** the drawing shows the prompt and takes your typing. The line **below** shows the selection mode (`ENTITY SELECT`, `AREA SELECT`) and, if you switch it on, the pointer position.
- A right click ends a command only where the prompt says `(RT TO QUIT)` or `(RT TO END)`. At a later `DIGITIZE ...` prompt it places a point where the pointer is.
- **Left button** chooses and digitizes (places a point). **Right button** ends or leaves a command; `(RT TO QUIT)` in a prompt means this.
- After a tool, a right click brings its menu back. A right click with the pointer **on** an open panel does nothing: move off it first.
- Most drawing commands repeat until you right-click or choose another icon (READ_ME).
- Wait for a panel or prompt to appear before the next click. On a slow or busy machine an early click is lost, or lands on the old panel.
- Keys while selecting objects (READ_ME): **A** select by area, **E** single entity, **D** deselect, **S** select. **Undo** removes the last entity (see Erasing).

## A first drawing: a plate with four holes

Start the program. The title screen can stay; the icons work over it. Positions below are in inches, as the readout shows them (0,0 is the middle of the screen, Y upwards).

**1. Set up.**
1. Grid Menu (right, 5th icon) > `SIZE`. At `X GRID SPACING` type `0.5` and Return; at `Y GRID SPACING` type `0.5` and Return.
2. Grid Menu again > `SNAP ON`, then `DISPLAY ON`.
3. Info Menu (`?`) > `SET SCREEN DISPLAY` > `ABSOLUTE CARTESIAN`. From now on `X:` and `Y:` appear below the drawing whenever a tool is waiting for a point.

**2. The outline.** Line Menu (left, 1st icon) > the rectangle button (a box, in the middle of the panel). Click at **(-4,-2)**, then at **(4,2)**. Right-click.

**3. One hole.** Circle Menu (left, 2nd) > the third button of the top row (centre and radius). `DIGITIZE CENTER`: click **(-3,-1)**. `DIGITIZE RADIUS`: click **(-2.5,-1)**. Right-click.

**4. The other three.** Transformation Menu (right, 1st) > `MIRROR COPY`.
1. `SELECT ENTITIES TO MIRROR`: click the top of the circle, **(-3,-0.5)**, then right-click.
2. `DIGITIZE START OF MIRROR LINE`: click **(0,3)**. `DIGITIZE END OF MIRROR LINE`: click **(0,-3)**. The second hole appears on the right.
3. `MIRROR COPY` again: click the tops of both holes, **(-3,-0.5)** and **(3,-0.5)**, right-click, then give the mirror line from **(-5,0)** to **(5,0)**. There are now four holes.

**5. A dimension.** Dimension Menu (left, 4th) > first button of the top row (horizontal). `SELECT REFERENCE LINE`: click the bottom edge at **(0,-2)**. `DIGITIZE LOCATION POINT`: click **(0,-3)**. `8.000` appears with its arrows. Right-click.

**6. A label.** Text Menu (left, 8th) > `ADD TEXT`. `DIGITIZE LOCATION (RT TO QUIT)`: click **(-2,3)**. (If `TEXT SIZE [..]:` appears, press Return.) At `TEXT:` type `PLATE 8 X 4` and Return. Right-click.

**7. Save.** File Menu (right, 8th) > `SAVE`. In the `ITEM SELECTOR`, look at the `Directory:` line, press Esc to clear the name, type `PLATE.AII` and Return.

**8. Open it again.** Quit (File Menu > `QUIT`, then click `OK`; `CANCEL` is the default), start the program again, then File Menu > `LOAD`, type `PLATE.AII`, Return. If asked `Loading a file erases the drawing in memory. Continue?`, click `OK` (the Return key would choose `CANCEL`). The plate, its dimension and label are back, and so is the grid.

## Drawing

### Lines (Line Menu)

The panel has tool buttons with pictures, and nine boxes down its right side: six **line styles** and, below them, three **line widths**. Click a style and a width first, then a tool; they apply to what you draw next, and they combine (dash-dot at width 3, say). From the top the styles are solid, dashed, dotted, dash-dot, long dashes, dash-dot-dot; the widths are 3 (three strokes), 2 (two) and 1 (one, the setting at start).

| Tool | Prompts | Notes |
|---|---|---|
| Line between two points | `DIGITIZE FIRST POINT`, `DIGITIZE SECOND POINT` | A rubber band follows the pointer. Asks for a new first point afterwards. |
| Rectangle | two opposite corners | Makes four ordinary lines, which you can erase or trim one by one. |
| Parallel | `SELECT REFERENCE LINE`, `DISTANCE [..]:`, then `DIGITIZE FIRST POINT`, `DIGITIZE SECOND POINT` | Type the offset. The two points set where the new line starts and ends; they are projected onto the parallel line. |
| Perpendicular | `SELECT REFERENCE LINE`, then points | from the program's texts |
| Tangent, point to circle | `SELECT CIRCLE`, then `DIGITIZE POINT` | The circle first, then the point. |
| Tangent to two circles | `SELECT FIRST CIRCLE`, `SELECT SECOND CIRCLE` | from the program's texts |
| Continuous polyline | `DIGITIZE POINT 1`, then each next point; right-click ends | from the program's texts |
| Line at an angle | `DIGITIZE ANCHOR POINT`, `DIGITIZE SECOND POINT OR ENTER ANGLE`, `ANGLE:`, `LENGTH:` | from the program's texts |
| Vertical (bottom row, 1st) | `DIGITIZE FIRST POINT`, `DIGITIZE SECOND POINT` | A vertical line: it keeps the first point's X. |
| Horizontal (bottom row, 2nd) | the same | It keeps the first point's Y. |
| Point to end of line (bottom row, 3rd) | `SELECT POINT`, `SELECT LINE` | Draws from a point object to an end of the line. |
| Join two lines (bottom row, 4th) | `SELECT FIRST LINE`, `SELECT SECOND LINE` | Draws a line from an end of the first to an end of the second. |

### Points (Point Menu)

Five tools: a point where you click (`DIGITIZE POINT`; the program also has `X COORDINATE:` / `Y COORDINATE:` for typing it), the middle of a line, the end of a line, the centre of a circle, and the intersection of two lines. The last four ask you to select the line or circle.

### Circles, ellipses and arcs (Circle Menu)

| Button | What you give |
|---|---|
| Top row, 1st and 2nd | circle through 2 points; through 3 points (`DIGITIZE FIRST POINT` ...) |
| Top row, 3rd | `DIGITIZE CENTER`, `DIGITIZE RADIUS` (the program also has a `RADIUS:` entry) |
| Middle row, 1st | ellipse: centre, then one corner point that gives both semi-axes |
| Middle row, 2nd | **elliptical arc**: `DIGITIZE CENTER`, `DIGITIZE X SEMI-AXIS:`, `DIGITIZE Y SEMI-AXIS:`, `DIGITIZE BEGIN:`, `DIGITIZE END:`; counter-clockwise from begin to end |
| Bottom row, 1st | arc: centre, begin, end, drawn **counter-clockwise** from begin to end |
| Bottom row, 2nd | arc through 3 points |
| Bottom row, 3rd | fillet: select two lines; `SELECT 2ND LINE OR SET RADIUS = n` lets you set the radius first |

Centre lines: `CENTER LINES ON` / `CENTER LINES OFF` (off at start) decide whether new circles get them. `ADD CNTR LINE` and `REMOVE CNTR LINE` ask `SELECT CIRCLE/ELLIPSE`.

### B-splines (B-Spline Menu, right 6th)

- `INSERT SPLINE`: `DIGITIZE POINT 1 (RT TO QUIT)`, then 2, 3 ... Straight lines join the points while you digitize; right-click draws the curve. It starts on the first point, ends on the last and passes inside the others.
- `MOVE CTRL PT`: `SELECT POINT TO MOVE`; the control points are shown joined up, each with a mark. Then `DIGITIZE POINT TO MOVE TO`.
- `INSERT CTRL PT`: `SELECT POINT TO ADD AFTER`, `DIGITIZE NEW POINT`. `DELETE CTRL PT`: `SELECT POINT TO DELETE`.

## Selecting objects

Commands that change objects ask you to pick them. The line below the drawing shows `ENTITY SELECT`: click each object, then **right-click** to finish the selection.

| Key (READ_ME) | Mode |
|---|---|
| A | area: click two corners of a box. Only objects wholly inside are taken. The foot line reads `AREA SELECT`. |
| E | single objects again |
| D | deselect |
| S | select |

**Area selection stays on** after the command ends. If clicking a line later does nothing, look at the foot line and press **E**.

## Editing (Transformation Menu)

| Button | Steps after selecting | Original |
|---|---|---|
| `MOVE` | `DIGITIZE ORIGIN`, then `DIGITIZE DESTINATION (RT BUTTON MULTIPLE)` | moved |
| `COPY` | the same | stays |
| `ROTATE` | `DIGITIZE ROTATE AXIS`, then `ROTATION ANGLE:` in degrees; positive turns counter-clockwise, negative clockwise | turned |
| `ROTATE COPY` | the same | stays |
| `MIRROR` | `DIGITIZE START OF MIRROR LINE`, then the end of it | replaced |
| `MIRROR COPY` | the same | stays |
| `SCALE` | `DIGITIZE SCALE ORIGIN`, then `SCALE FACTOR:` | replaced |
| `SCALE COPY` | the same | stays |
| `TRIM` | `SELECT ENTITY TO BE TRIMMED`: click the line **on the part to throw away**; `SELECT ENTITY TO TRIM TO`: click the boundary | shortened |
| `BREAK ITEM` | `SELECT ENTITY TO BREAK`: one click where it should be cut | split |
| `ARRAY COPY` | `SELECT ENTITY TO COPY:`, `NUMBER OF ROWS:`, `NUMBER OF COLUMNS:`, `HORIZONTAL SPACING:`, `VERTICAL SPACING:` | stays |
| `MOVE LAYER` | moves **everything on the current layer** by one step: `DIGITIZE MOVE ORIGIN`, `DIGITIZE DESTINATION`. It does not put objects on another layer | |
| `CHANGE LAYER` | first make the destination the current layer in the Layer Menu, then choose `CHANGE LAYER` and pick the objects (READ_ME) | |

- **BREAK ITEM** turns a line into two lines that meet at the click (`LINE HAS BEEN BROKEN`). A whole ellipse becomes one elliptical arc with a small gap at the click (`ELLIPSE HAS BEEN BROKEN`). The program also reports broken circles and arcs. Break a line first when you want to trim out a piece from its middle (READ_ME).
- **ARRAY COPY** treats the numbers as rows and columns **added** to the original: 2 and 3 with spacings of 2.5 give 3 rows of 4, rows going upwards and columns to the right. A spare copy is also left lying on the original; erase it. **Give 2 or more for both numbers:** with 1 and 1 the program does not ask for the spacings and piles all the copies on top of the original, where they look like one object.
- **SCALE COPY** can leave two identical copies where objects lie on top of each other; erase the extra one.

## Erasing and undo

The Erase Menu has a button for each kind of thing (line, circle, arc, B-spline, point, ellipse, elliptical arc, part, fill, layer, `TEXT`) and `ALL`.

- One kind: click the button, at `SELECT ENTITIES TO DEL (RT TO END)` click the objects, right-click. Each click removes **one** object: where several lie exactly on top of each other, click the same place once for each.
- A layer: asks `Are you sure that you want to erase the current layer?`.
- `ALL`: asks `Are you sure that you want to erase drawing in memory?`. **`CANCEL` is the default**: click `OK`.
- **Undo key:** first finish the command and right-click so that its menu is showing, then press Undo. It removes the last object only. Pressed while a tool is still waiting for a point, it counts as a left click and can leave a zero-length object that you have to erase by hand (READ_ME).

## Layers

The Layer Menu has two 16 x 16 grids, `SELECTED` and `VISIBLE`, lettered A to P both ways: 256 layers. A layer is named by row letter then column letter, so `CB` is row C, column B.

- **Right-click** a square under `SELECTED` to make it the current layer. New objects go there; `SCREEN INFORMATION` names it under `CURRENT LAYER`. `AA` is current at start.
- A left click only marks a square; it does not change the current layer.
- `VISIBLE` (every square filled at start) sets which layers are shown.

## Dimensions

The Dimension Menu has 12 buttons, four to a row. All repeat until you right-click. Values are written with three decimals.

| Button | Prompts | Result |
|---|---|---|
| Row 1, 1st: horizontal | `SELECT REFERENCE LINE`, `DIGITIZE LOCATION POINT` | horizontal length of the line, e.g. `4.500` |
| Row 1, 2nd: vertical | the same | vertical length |
| Row 1, 3rd: aligned | the same | true length of a slanted line |
| Row 1, 4th (three lines meeting at a point) | `SELECT LINE` | adds an arrowhead at the end of the line nearest your click |
| Row 2, 1st: horizontal from a base line | `SELECT BASE LINE`, `SELECT NEXT LINE (RT TO END)`, `DIGITIZE TEXT LOCATION`, then more `SELECT NEXT LINE` | each further value is stacked below the last, all measured from the base |
| Row 2, 2nd: vertical, chained | the same prompts | each value is measured from the line picked before it (2.000, then 3.000 beside it) |
| Row 2, 3rd and 4th: horizontal and vertical from a base line | the same prompts | values stacked outwards, all from the base (3.000, 5.000). The 1st button gives the same horizontal result as the 3rd |
| Row 3, 1st: diameter | `SELECT CIRCLE`, `DIGITIZE TEXT LOCATION` | `2.000 DIA` with a leader |
| Row 3, 2nd: radius | `SELECT ARC`, `SELECT LOCATION` | `1.000 R` |
| Row 3, 3rd: angle | `SELECT FIRST LINE`, `SELECT SECOND LINE` | drawn at once, in degrees, no degree sign |
| Row 3, 4th: leader with text | `DIGITIZE FIRST POINT` (the arrow tip), `DIGITIZE SECOND POINT`, `TEXT:` | arrow, line and your note |

A dimension is ordinary lines, arcs and text once drawn. It does not follow the object if you change it: erase its parts and dimension again.

Sizes are under Info Menu > `SET DEFAULT SETTING` > `DIMENSIONS`: `ARROW SIZE` (0.25), `DIM LINE OFFSET` (0.125), then accuracy and baseline spacing (`ACCURACY`, `BASLINE SPACING`, as the program spells it). Press Return to keep a value.

## Text

| Button | What it does |
|---|---|
| `ADD TEXT` | `DIGITIZE LOCATION`, then `TEXT:`; type and Return. Sometimes `TEXT SIZE [..]:` comes first. |
| `ADD ROTATED TEXT` | `DIGITIZE LOCATION`, `TEXT:` (type, Return), then `ANGLE:` in degrees, counter-clockwise |
| `CHANGE TEXT SIZE` | sets the height for new text (`TEXT SIZE [..]:`) |
| `EDIT TEXT SIZE` | `SELECT TEXT`, then a new height |
| `DISPLAY TEXT` / `DO NOT DISPLAY TEXT` | shows or hides text; hiding makes redraws quicker. `DISPLAY TEXT` is on at start |

- One text holds at most **30 characters**; the rest is dropped.
- `DO NOT DISPLAY TEXT` is saved with the drawing: a file saved that way opens with its text hidden. Choose `DISPLAY TEXT` to see it.
- The default height is 0.25. The text starts at the point you clicked (on the grid if snap is on).
- Keep the pointer still until you have pressed Return: the text is placed where the pointer is then.
- While `TEXT:` is waiting, mouse clicks do nothing. Press Return to get out.
- Text prints at the selected line width; its width is not shown on screen (READ_ME).

## Fills

The Fill Menu shows 36 patterns in four rows of nine.

1. Click a pattern. The program goes **straight to** `DIGITIZE POINT 1`, so do not click elsewhere first.
2. Click the corners of the area in order.
3. Right-click: the fill is drawn. It then asks for point 1 of another.

The buttons below, `INSERT`, `MOVE` and `DELETE`, work on the corner (control) points of a fill, much as for splines (READ_ME). `OPAQUE` and `BORDER` choose, before printing, whether fills hide what is under them and have an outline.

**Old drawings:** READ_ME warns that the way fills are stored changed. A drawing with fills from an earlier version will crash 1.80: delete the fills in the old version first and draw them again in this one.

## Parts

A part is a group of objects saved in its own file (`.PRT`) and placed in any drawing.

- `CREATE PART`: `SELECT ENTITIES TO PUT IN PART`, right-click, `DIGITIZE ORIGIN OF PART` (the point you will place it by), then name the file, ending `.PRT`. The drawing is not changed.
- `INSERT PART`: choose the file. The part follows the pointer; `DIGITIZE DESTINATION (RT FOR COPIES)`: click to place it, or use the right button to put down several.
- **`DELETE PART` deletes a part file from the disk**: the file selector opens on `*.PRT`, and the file you choose is gone, without a question. To remove a placed part from the drawing, use the part button of the Erase Menu and click the part's origin.
- `BREAK PART` (`SELECT PART TO BREAK`) turns a placed part back into separate objects. The program marks each part's origin with a small square: click that.
- `ARCHLIB.001` on the disk holds Architecture Library #1, sorted into folders. Open a folder in the file selector to reach its parts.

## Isometric views (Isometric Menu, right 7th)

This builds an isometric picture from flat views of an object that you have drawn (top, front and right side). The panel has nine buttons:

| `SET ZERO` | `SELECT ENTITY` | `VIEW` |
|---|---|---|
| `T-REF F-SEL` | `F-REF T-SEL` | `R-REF T-SEL` |
| `T-REF R-SEL` | `F-REF R-SEL` | `R-REF F-SEL` |

By their names and the program's prompts, T, F and R are the top, front and right views; `REF` is the view that gives the reference plane and `SEL` the view you pick objects from. The prompts are `SELECT COMMON POINT FROM TOP VIEW` (and `FRONT`, `RIGHT`), `SELECT REFERENCE PLANE FROM TOP VIEW` (and `FRONT`, `RIGHT`), `SELECT ENTITIES FOR ISOMETRIC` and `MOVE MOUSE TO CONTINUE`. `VIEW` asks `DIGITIZE CONSTRUCTION POINT`.

READ_ME: lines and circles projected into the isometric plane need not have their original size. For accurate dimensions, project the dimension lines from the flat drawing along with everything else.

## Grid, zoom and information

The grid settings are saved with the drawing and come back when it is loaded.

**Grid Menu:** `DISPLAY ON` / `DISPLAY OFF`, `SNAP ON` / `SNAP OFF`, `SIZE` (`X GRID SPACING`, `Y GRID SPACING`; 0.25 at start), `OFFSET` (`X GRID OFFSET:`, `Y GRID OFFSET:`). A grid too fine to draw gives `GRID TOO SMALL TO DISPLAY`.

**Magnify Menu:** `ZOOM IN`, `ZOOM OUT`, `ZOOM AREA` (a box), `NORMAL` (magnification 1), `ZOOM ALL` (fit the whole drawing), `OFFSET WIN` (shift the view), `ZOOM VALUE` (`ZOOM TO VALUE:`; 2 makes everything twice as large about the middle of the screen), `REPAINT` (redraw).

**Info Menu (`?`)**

| Button | What it does |
|---|---|
| `SCREEN INFORMATION` | a page with magnification, offsets, grid, current layer, text and arrowhead size, snap and display state; click to leave |
| `ENTITY INFORMATION` | `SELECT ENTITY TO VERIFY`; shows type, layer, line style and width, coordinates and so on. Left button for more, right to quit |
| `SET DRAWING UNITS` | inch (start), foot, yard, mile, millimetre, centimetre, metre, kilometre |
| `SET SCREEN DISPLAY` | the pointer readout: `NO DISPLAY`, `ABSOLUTE CARTESIAN`, `RELATIVE CARTESIAN`, `POLAR COORDINATE`; and `SET ASPECT RATIO` (`+` and `-` keys, right button to leave, Esc for the default) |
| `SET DEFAULT SETTING` | `DIMENSIONS`, `TEXT SIZE`, `DEFAULT UNITS`, `SCREEN DISPLAY`, `AUTO REPAINT ON/OFF`, `CENTER LINES ON/OFF` |
| `PRINT ENTITY REPORT` | prints a list of the objects; hold the right button to stop |

- All numbers are in the drawing's unit. With foot chosen, six inches is `.5` (READ_ME).
- If circles look like ellipses, draw one and adjust `SET ASPECT RATIO`. This changes only the screen, not the drawing (READ_ME). It also changes how many screen dots an inch takes, so go by the `X:`/`Y:` readout.

## Files

| Button | What it does |
|---|---|
| `SAVE` | saves the drawing; type the extension `.AII` |
| `LOAD` | replaces the drawing with a file |
| `MERGE` | adds a file's objects to the drawing in memory |
| `DELETE` | deletes a file |
| `PRINT` | prints (below) |
| `QUIT` | asks `Are you sure that you want to exit and lose the drawing in memory?` |
| `SAVE TO DEGAS` | saves the screen as a DEGAS picture (`.PI3` on a monochrome screen) |
| `SAVE TO NEO` | saves a NEOchrome picture; colour only (`CANNOT SAVE NEO FILE IN HIRES`; on a monochrome screen no file is written) |
| `DEFAULT COLORS` | uses the desktop's colours; press again to go back (READ_ME) |
| `PLOT` | plots (below) |

Using the file selector:

- **It stays in the folder you left it in**, for saving, loading and parts alike. `ERROR: CAN'T OPEN FILE name.AII!` usually means the `Directory:` line is pointing somewhere else, often inside `ARCHLIB.001`. `SAVE` will write there without saying anything. Read the line before you type a name; click the box at the top left of the file list to go up a folder.
- Click `LOAD` briefly. A held click can carry through to the selector and open the folder that appears under the pointer.
- Press Esc to clear the name field, then type the name with its extension.
- `SAVE` overwrites an existing file without asking.
- `SAVE` wrote no file, and showed no message, when the drawing was empty.
- `LOAD` asks for the file first and then `Loading a file erases the drawing in memory. Continue?`. **`CANCEL` is the default**: click `OK`.
- READ_ME: a drawing saved by an earlier version may give an error message because it has no aspect ratio in it. Carry on; save it again and the message goes away.
- READ_ME also warns that the program does not notice a full disk. Keep free space on the data disk.

**Which files it opens:** `.AII` drawings and `.PRT` parts from version 1.80. Older drawings load too, with the two cautions above (fills and aspect ratio).

## Printing and plotting

**Printing** needs GDOS loaded from the `AUTO` folder at start-up, `ASSIGN.SYS`, and the driver it names (`FX80.SYS` for Epson FX-80 compatibles). If the driver is missing from that place the program crashes (READ_ME).

1. File Menu > `PRINT`.
2. `Page Orientation`: `HORIZONTAL` or `VERTICAL`.
3. `Scale Output`: `DRAWING` or `VIEW WINDOW` (what is on screen).
4. `Print Output`: `BEST FIT` (one 8.5 x 11 in. page) or `TO SCALE` (then type the scale at `PRINTING SCALE`: 1.0 full size, .5 half, .25 quarter).
5. `Pages required : n`: Return to print, Esc to back out. Drawings larger than a page get cut marks for joining the sheets (READ_ME).
6. `DONE!`

`Printer not responding` means the printer port is not ready.

**Plotting** is for the Roland DGY-800, one pen only: File Menu > `PLOT`, pick `ROLANDP.PLT`, give `DRAWING SCALE [1.000000]:`. **Do not plot a drawing with a B-spline: the program crashes** (`Panic: Illegal Instruction`). Fills are left out of the plot. The output is plain text (`M x,y` move, `D x,y` draw, in 0.1 mm at scale 1).

READ_ME says the driver is for the plotter's printer (parallel) port, and that some line attributes on screen may not come out on the plotter.

## If something goes wrong

| What you see | What to do |
|---|---|
| A click does nothing, or presses something unexpected | Wait for each panel and prompt before clicking again; the program can lag, and a click made too soon is lost or lands on the panel still showing. Read the prompt line. |
| You cannot select a single object | `AREA SELECT` is still on: press E |
| Clicks do nothing and the top line says `TEXT:` | type, or just press Return |
| Right click does nothing | the pointer is on an open panel: move off it |
| `ERROR: CAN'T OPEN FILE ...` | the file selector is in another folder: check `Directory:` |
| A saved file is missing | the same: it was saved in the folder the selector was in |
| `LOAD` opens a folder by itself in the selector | click `LOAD` briefly |
| Nothing happens after an alert | `CANCEL` is the default; click `OK` if you meant it |
| Copies do not appear after `ARRAY COPY` | see the note on 1 and 1 under Editing |
| Circles look oval | `SET ASPECT RATIO` |

## Who made it

Athena II is by **Iliad Software** of Utah (copyright 1986; this is version 1.80 of November 1987). The GDOS printing system supplied with it is copyright Digital Research Inc., used under licence from Atari Corporation.
