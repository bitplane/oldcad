# Using CoCreate OneSpace Drafting / ME10 11.00 (Windows, 2002)

[![A school bell and its clapper](pictures/cocreate-drafting.png)](https://youtu.be/THedYDqEh9Q)

ME10 is a 2D mechanical drafting program. It was begun at Hewlett-Packard; this version was made by CoCreate Software GmbH & Co. KG (the About box reads "Copyright (c) 1985 - 2001 CoCreate Software GmbH & Co. KG"; CoCreate Software Inc., Fort Collins, Colorado, is named there too). The title bar calls it *CoCreate OneSpace Designer 2002 - ME10 Dynamic Drafting 11.00*; it is also known as OneSpace Drafting. Release string: `11.00 14-Dec-2001`.

This guide covers the English Windows version with its default user interface. Text in `this type` is something you type, or a message exactly as the program writes it. All lengths are millimetres unless said otherwise.

Contents: 1 Running it today · 2 Evaluation mode · 3 The screen · 4 Giving commands · 5 Points and catching · 6 Selecting elements · 7 The view · 8 The menu bar · 9 Geometry · 10 Construction geometry · 11 Modify, delete, undo · 12 Hatching · 13 Dimensions · 14 Text, leaders, symbols, pictures · 15 Parts, layers and info texts · 16 Parametric, hidden lines, revision check · 17 Colours, line types, units, settings · 18 Files · 19 Printing and plotting · 20 Macros · 21 Worked example · 22 Traps and messages

There's a [film of drawing a school bell clapper](https://youtu.be/THedYDqEh9Q) in it.

## 1 Running it today

The program is a Windows application. It installs and runs under Wine 11 (64-bit prefix) as well as being made for the Windows of its day.

1. Run the InstallShield setup from the CD or download. Choose **Complete**. User name and organisation may stay blank.
2. The setup asks: `Please enter your license servers. Multiple hostnames can be separated with either spaces, commas, or semicolons. No license server is required for the demo version.` With the field blank the program starts in evaluation mode.
3. Start it with the Start-menu shortcut, or run `me10.exe` in `C:\Program Files (x86)\CoCreate\ME10`. (The setup also adds "Classic" and "Mixed" user-interface shortcuts; this guide describes the default one.)
4. **Under Wine** set the string value `GrabPointer` = `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`, then restart the program. Without it the menus open but their entries do nothing:

       wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f

Make a working folder such as `C:\work` for your drawings. To leave the program type `EXIT` and then `CONFIRM`, or use File > Close.

## 2 Evaluation mode

The title bar ends in `EVALUATION MODE`. No key, start-up dialog, watermark or time limit appears. Drawing, parts, dimensions, hatching, macros, saving in every file format, loading and plotting to a file all work.

What needs a licence or a companion program answers like this:

| you choose | the program says |
|---|---|
| ME Symbols: surface, weld and geometric tolerance symbols (for example `Load_sym 'Tolerance'`) | `'No license for ME Symbols'  Click OK to continue` |
| Modules > Design Data Mgmt | `'WMDT is not available'` |
| Modules > Dynamic Modeling (without SolidDesigner running) | `'*** Cannot DDE connect to SolidDesigner'` |

The program also contains the messages `Evaluation version is expired` and `Evaluation version will be terminated`, and says that Save, Store and Plot are "not supported if evaluation version is expired", so some evaluation copies of this program had a time limit. A normal install with the server field left blank shows none.

Full use needs a CoCreate licence server.

## 3 The screen

- **Title bar**: the drawing's file name (`Untitled` at first), the product name and `EVALUATION MODE`.
- **Menu bar**: File, Edit, Insert, View, Setup, Tools, Modules, Help.
- **Toolbar**: new, open, save, print; cut, copy, paste; undo, redo; parts list, calculator, selection box.
- **Drawing area** (black). At its top left the name of the active part (`Top`) and a percentage that changes with the zoom; at its top right the viewport number.
- **Side menu** at the right. Most drafting is done from here:
  - groups that open a flyout: Geometry, Dimension, Hatch, Text, Pixmap, Symbols, Infos, Modify, Parts, Parametric, Hidden, Rev Check;
  - Select and Construct;
  - the fixed buttons Delete, Cancel, End, Confirm, Undo, Redo;
  - **All** (the selection word `ALL`: take everything when a command asks for elements), **Fit** (show the whole drawing), **New** (new view window: click two corners, prompt `Indicate corner of new window`).
- **Status row**: cursor X and Y; a word saying what the last pick caught (`Vertex`, `Pick`); current colour; current line type; catch mode (`ALL`); dimension standard (`COMPANY`); drawing scale (`1:1`); angle unit (`deg`); length unit (`mm`); active part (`0: Top [~1]`).
- **Bottom row**: at the left the **prompt** (`Enter command` when idle), at the right the **command line**.

## 4 Giving commands

There are three ways, and they are the same thing underneath: a menu entry just issues the typed command.

1. **Side menu**: click the group, move onto an entry to open its sub-menu, click the command. Then follow the prompt, clicking points in the drawing.
2. **Typing**: click into the command line, type the command, press Enter. Options and points can go on the same line: `LINE TWO_PTS 0,0 100,80`.
3. **Menu bar and toolbar**, mostly for files, views and settings.

Hold the pointer over a button or entry and a tooltip shows the command behind it (`M_UNDO`, `WINDOW FIT`, `HATCH Set_hatch_automatic`). A small corner mark at the top of a flyout tears it off as a little window that stays on screen; close it with its X.

**A command stays active until you end it.** After one line, circle or hatch the prompt asks for the next. Finish with **End** (side menu) or `END`, or simply choose another command. **Esc** is Cancel: it returns to `Enter command` and drops anything half done. **Confirm** / `CONFIRM` is asked for by dangerous or multi-step commands (`DELETE ALL CONFIRM`, `EXIT CONFIRM`). Inside many commands `UNDO` takes back the last step.

Messages: errors starting `***` usually come in a box with an OK button, which must be clicked before anything else works. A misspelled option often draws nothing and leaves no lasting message, so watch the prompt.

Past input lines are kept and can be recalled from the drop-down list of the command line.

## 5 Points and catching

### Entering a point
- **Click** in the drawing.
- **Type** absolute coordinates `x,y`, for example `120,45.5`.
- Computed points: `(PNT_XY x y)` from two numbers, `(PNT_RA length angle)` from a length and an angle, and point arithmetic such as `(PNT_XY 10 0) + (PNT_XY 0 5)`.
- A measured value is placed in the command line, so it can be used as input at once.

Where a length is asked for, a number may be typed, or two points whose distance is taken.

### Catching (snap)
A click is moved onto exact geometry if something lies within the small cursor. The **catch mode** is shown in the status row and can be typed:

| mode | catches |
|---|---|
| `CATCH ALL` (default) | first a vertex, then an intersection, then a grid point, then any point on an element; otherwise the clicked point is used as it is |
| `CATCH VERTEX` | end points of lines, arcs, splines |
| `CATCH INTERSECTION` | crossing of two elements, or of an element and the ruler |
| `CATCH ELEM` | the nearest point on an element |
| `CATCH CENTER` | the centre of a circle or arc, or the midpoint of a line: click the element itself, not the centre |
| `CATCH GRID` | grid points |
| `CATCH OFF` | nothing: the raw cursor position |

The catch box in the status row drops down to the same list: ALL, VERTEX, ELEM, INTERSECTION, CENTER, GRID, OFF. A mode typed alone applies to **the next pick only**; `CATCH PERMANENT CENTER` keeps it until changed. `CATCH RANGE n` sets how near you must be. To measure a centre type `CATCH CENTER` first and then `MEASURE_COORDINATE`, and click the circle. Typed in the middle of a `DIM_LINE` command line, `CATCH CENTER` has no effect.

`SHOW VERTEX ON` displays vertices.

### Grid and rulers
`GRID_FACTOR 10` sets the spacing, `DOT_GRID ON` shows dots, `RULER ON` shows green axes with ticks; `OFF` hides them. With `CATCH GRID` a click at about 51.7,40.5 becomes exactly `50,40`. Setup > Grid > Settings... has the same in a dialog (**Grid Settings**): Grid None/Dot/Line; Ruler None/Ruler/Origin; Spacing (10); axis angles X 0 and Y 90 with "Keep fixed"; grid origin X, Y.

### Moving the coordinate system
- `CS_REF_PT 200,150` moves the origin of typed coordinates: a circle then entered at `0,0` appears at 200,150. The command reads its point in absolute coordinates unless told otherwise, so `CS_REF_PT 0,0` puts the origin back.
- `CS_SET TWO_PTS origin x-point` sets origin and rotation together, `CS_SET THREE_PTS` also the Y axis; `CS_AXIS`, `CS_ROTATE` and `CS_MIRROR` turn and mirror it.

### Measuring
The answer appears **in the command line**, not at the prompt. Empty the line before typing the next command, or the command is appended to the number (`50,40END` gives `*** Illegal token`).

| command | pick | example answer |
|---|---|---|
| `MEASURE_LENGTH` | an element | `60` |
| `MEASURE_DISTANCE` (also `HORIZONTAL`, `VERTICAL`) | two points | `36.0555127546399` |
| `MEASURE_ANGLE` | two lines, by a point on each | `90` |
| `MEASURE_COORDINATE` | a point | `130,70` |
| `MEASURE_RADIUS` | a circle or arc | `20` |
| `MEASURE_AREA` | a circle or other curved element | `1256.637...` |

Tools > Measure has these as menu entries. Tools > Area Properties... computes properties of a face; it asks `Enter DENSITY of first face or identify face`.

## 6 Selecting elements

Commands that work on existing elements (Delete, Modify, Change colour...) ask you to select. You can:

- **click an element**: that element;
- **click a vertex**: every element ending there;
- **click empty space**, then the opposite corner: a **box**, taking what lies wholly inside. `BOX p1 p2` forces a box. Construction geometry is taken by a box only if nothing else is in it;
- `ALL`: everything in the active part; side menu **Select**: All, Box, Poly (a polygon contour), Global (all parts), Subtree (this part and its subparts), PreSelected, Advanced...;
- by kind, followed by `ALL`, a box or a pick: `POINTS LINES ARCS FILLETS CIRCLES TEXTS SPLINES BSPLINES C_LINES C_CIRCLES PARTS HATCHING DIMENSIONS GEO C_GEO`, for example `DELETE CIRCLES ALL`;
- by info text: `INFOS 'string'`.

Picks add up until you go on with the command or press End. To combine sets, start with `SELECT`, use `ADD`, `SUBTRACT`, `AND`, `OR`, `EXOR`, `NOT`, `CONTOURS` (whole chains), `UNDO`, and finish with `CONFIRM`:

    DELETE SELECT CIRCLES ALL SUBTRACT 170,20 CONFIRM

deletes every circle except the one through 170,20.

**Select > Advanced...** opens the `Select` dialog: buttons Select, Confirm, Add, Subtract, And, Or, Exor, Not, Vertex, Contours, All, Box, Poly, Global, Subtree, PreSelected; filters by colour, line type, line size, pen size and font; element kinds, reference points, text, hatch, construction lines and circles, info, URL, layer; and Back, Load, Store, Execute, OK, Close.

## 7 The view

| do this | by button or menu | typed |
|---|---|---|
| show everything | side **Fit**; View > Fit | `WINDOW FIT` |
| window on an area | side **New**, then two corners | `WINDOW p1 p2`, then `END` |
| previous view | View > Last | `WINDOW LAST_WINDOWS` |
| zoom by a factor | View > Zoom | `WINDOW ZOOM 2` in, `WINDOW ZOOM .5` out |
| move the view | View > Pan, View > Center | `WINDOW PAN ...`, `WINDOW CENTER p` |
| keep and recall a view | View > Store, Recall | `WINDOW STORE_WINDOWS`, `WINDOW RECALL_WINDOWS` |
| redraw | View > Redraw | |
| live pan/zoom | | `WINDOW DYNAMIC` |

`WINDOW TWO_PTS p1 p2` sets the corners exactly (the box is stretched to the shape of the viewport), which is the way to get a known view: `WINDOW TWO_PTS -10,-10 390,262`. (The side button **All** beside them is not a view command: it means "all elements" in a selection.) Setup > Viewport splits the drawing area into several views.

## 8 The menu bar

- **File**: New > (Window `Ctrl+N`, Dwg in New Window, Drawing); Open... `Ctrl+O`; Save `Ctrl+S`; Save As...; Load File... (adds a file to the drawing); Store Part...; Import > (Macro, Font, Picture..., Load HPGL...); Export > (Macro, Font, Bitmap to File); Print...; the last four files; Close. See section 18, and note there that **Save As... fails**.
- **Edit**: Cut, Copy, Copy Contour, Paste, Paste As Subpart, Undo, Redo.
- **Insert**: Object..., OLE > (Show, Edit, OLE Browser..., Activate, Delete): embedding of other Windows programs' objects.
- **View**: Redraw, Fit, New, Last, Zoom, Pan, Center, Store, Recall (section 7).
- **Setup**:
  - Edit Environment > Construction..., Geometry..., Dimension..., Hatch..., Text..., Parts..., Line Patterns..., Projected Reference Points..., Refline..., Symmetry Line..., Center Line..., System...: settings dialogs for new elements. Geometry Settings, for example, has line type, colour (White), size or width, pens, spline feedback and conversion, and the vertex colours (vertex green, centre cyan, multiple yellow, multiple centre magenta).
  - Show...: what is visible.
  - Viewport > Current, Select, Create, Change, Move, Redraw, Large, Delete, Settings...
  - Grid > Settings..., Follow, Move, Place, Turn >, Hide, Isometric >, Reset.
  - Keys...: keyboard shortcuts.
  - Splitting (ticked): automatic splitting and merging, see section 9.
- **Tools**: Measure > (Distance, Length, Horizontal, Vertical, Point, Angle, Radius); Properties > (Put, Get); Area Properties...; Font Editor > (section 14); Calculator...; Customize > (Save Layout..., Save Toolbars..., Load Layout..., Load Toolbars..., Reset Layout..., Customize Layout...).
- **Modules**: Design Data Mgmt and Dynamic Modeling need other CoCreate products (section 2). Annotation opens a panel at the left: Drawing, Hide Geometry, Unhide Geometry, Show as Annotation, Store Annotation.
- **Help**: Contents, CoCreate on the Web, Readme, Explore ME10, About ME10.... Contents opens the HTML help in a web browser; where none is available to the program (as under a bare Wine), it answers `*** SIGNAL RECEIVED: Segmentation violation`, and you can open `locale\en\me_help\me_frame.htm` yourself. The help also comes in German, Spanish, French, Italian and Japanese.

## 9 Geometry (side menu Geometry)

The colour and line type of new elements are the current ones (section 17). With **Splitting** on, an element whose end lands on another one splits it there; when you delete, two pieces that become a pair again are merged.

In "clicks" below, "point" means a click or typed coordinates.

### Point
`POINT p1 p2 ...`: click as many places as you like. Points show as small triangles. `POINT MIX p1 p2 0.5` puts one halfway between two points.

### Line >

| entry | typed | clicks |
|---|---|---|
| 2 Pts | `LINE TWO_PTS p1 p2` | begin point (`Indicate begin point of line`), end point |
| Horizontal | `LINE HORIZONTAL p1 p2` | the second point only gives the length in X |
| Vertical | `LINE VERTICAL p1 p2` | the same for Y |
| Parallel | `LINE PARALLEL 10 pick side` | type the distance, click the line, click the side |
| Perpendicular | `LINE PERPENDICULAR pick p` | click the line, then the end point |
| Angle & Length | `LINE PT_ANG_DIST p 30 50` | start point, type angle and length |
| Tangential Arc & Point | `LINE TAN_PT pick p` | click the circle near the tangent spot, then the end point |
| Tangential Arc & Arc | `LINE TAN2 pick pick` | click both circles near the tangent spots |
| Rectangle | `LINE RECTANGLE c1 c2` | `Indicate corner of rectangle`, then `Indicate opposite corner of rectangle` |
| Polygon | `LINE POLYGON p1 p2 p3 ...` | click corner after corner; each side is a separate line |

Poly Element > draws chains of elements joined into one (`POLYELEM` joins existing ones). There is no `LINE POLAR`; use `PT_ANG_DIST`.

### Circle >

| entry | typed | clicks |
|---|---|---|
| Center & Point or Radius | `CIRCLE CENTER c p` or `CIRCLE CENTER c 20` | `Indicate center of circle`, then `Indicate peripheral point or enter radius` |
| 3 Points | `CIRCLE THREE_PTS p1 p2 p3` | three points on the circle |
| Tangential | `CIRCLE TAN2_PT pick pick 20` | click two elements, then type a radius or click a position |
| Concentric | `CIRCLE PARALLEL p 5` | click the circle, type the gap; positive is outwards |
| Diameter | `CIRCLE DIAMETER p1 p2` | the two ends of a diameter |

### Arc >
Arcs always run **counter-clockwise** from begin to end.

| entry | typed |
|---|---|
| 3 Points | `ARC THREE_PTS end1 end2 point-on-arc` |
| Center & Radius & Angle | `ARC CEN_RAD_ANG c radius begin-angle end-angle` |
| Center & Radius & Ends | `ARC CEN_BEG_END c begin end` |
| Concentric | `ARC PARALLEL ...` |
| Point & Radius & Angles | `ARC PER_RAD_ANG ...` |
| Diameter | `ARC DIAMETER begin end` (a half circle) |
| Smooth | `ARC SMOOTH pick-end new-end` (tangent continuation) |

### Fillet > and Chamfer >
Each has a **Keep Corner** tick box; Fillet has Create and Change.

- Fillet: `FILLET 10 corner-point`, or `FILLET 8 pick-line1 pick-line2`. The lines are trimmed to the arc.
- Chamfer Vertex: `CHAMFER VERTEX 8 corner` (8 along both sides).
- 2 Points: `CHAMFER TWO_PTS ...`.
- Dist. Dist.: `CHAMFER DIST_DIST 15 5 pick-line1 pick-line2`.
- Dist. Ang.: `CHAMFER DIST_ANG 10 30 pick-line1 pick-line2` (10 along line 1, at 30 degrees to it).

A chamfer is an ordinary line.

### Equidist (offset a contour)
Command `EQUIDISTANCE`. The prompts, in order:

1. `Enter distance`: type it.
2. `Identify start point of contour`: click the end where the chain starts.
3. `Identify element`, then `Identify element or click UNDO or click END`: click the elements of the chain one after another.
4. `Indicate which side of last element contour is to be drawn`. This comes **by itself** when the chain is closed or cannot go on; then click the side and do **not** press End first, which drops the whole contour. Otherwise press End to get this prompt.
5. `Enter new distance or identify start point of contour`: go on, or End.

The side is judged against the **last** element clicked, taken as an endless line.

### Overdraw
`OVERDRAW`, prompt `Enter start point`: draws a chain of lines and arcs over construction geometry, point by point; End finishes.

### CenterLine >, SymLine >, Projected Reference Point
- CenterLine > Create: `CENTERLINE pick-circle` adds a dash-dot cross that stays attached to the circle. Change and Rotate alter it.
- SymLine > Create: `SYMLINE pick-line1 pick-line2` draws the line halfway between them, linked to both. Change alters it.
- Projected Reference Point carries a point across views.

### Ellipse >, Hyperbola >, Parabola >
These are macros that draw splines.

| entry | macro |
|---|---|
| Axis Ends & Peripheral Point | `Ell_vvp` |
| Center & Angle & Radius | `Ell_car centre angle major-radius minor-radius`, e.g. `Ell_car 40,90 0 30 15` |
| Center & 2 Peripheral Points | `Ell_cpp` |
| 2 Focal Points & Circumference Point | `Ell_ffp` |
| Focal Point & Angle & Ex_value & Radius | `Ell_faem` |
| Hyperbola: Center & Focus & End Point | `Hyp_cfp centre focus end` |
| Hyperbola: Center & Tangential & Focus Point | `Hyp_ctf` |
| Parabola: Center & Focus Point | `Par_cf centre focus` |
| Parabola: Focus & Direction & End Point | `Par_fdp` |

The parabola and hyperbola macros also leave point elements at the centre and focus.

### Interpolation Spline > and Control Spline >
- **Interpolation spline** (Create): the curve goes **through** the points you give. Typed: `BSPLINE p1 p2 p3 p4 END`. Entries: Create, Closed, Order, Append, Tangent, Modify Point >, Modify Tangent >, Trimming (ticked), Convert >, Subdivide.
- **Control spline** (Create): you give the control polygon, which the curve only approaches. Entries: Create, Closed, Order, Modify Point >, Modify Tangent, Trimming, Convert >, Subdivide.
- Older C-splines are typed only: `SPLINE NATURAL p1 ... END` (through the points) and `SPLINE CYCLIC p1 ... END` (closed). `SPLINE TANGENTIAL a1 a2` and `PERIODIC` also exist.
- **Editing**: the Modify Point entries, or typed `BSPL_MOVE_C_PNT` (move a control point): `Identify spline to be modified`, `Pick the control point of the spline to be modified`, then its new place; the control polygon is shown meanwhile. Related: `BSPL_MOVE_I_PNT`, `BSPL_MOVE_PNT`, `BSPL_ADD_C_PNT`, `BSPL_ADD_I_PNT`, `BSPL_DEL_C_PNT`, `BSPL_DEL_I_PNT`, `BSPL_DEL_TANGENT`.

### Change >
Line Type..., Color..., Pen Width, Line Width: give existing elements a new look (this entry has nothing to do with editing shapes). Typed: `CHANGE_COLOR RED pick`, `CHANGE_LINETYPE DASHED pick`.

## 10 Construction geometry (side menu Construct)

Construction lines run across the whole screen, construction circles are full circles; both are drawn dotted red and serve only as a scaffold for catching. The Construct flyout is a column of icons: lines (horizontal, vertical, through two points, parallel, combined horizontal and vertical crosses, at an angle, tangent) and eight kinds of circle. Typed: `C_LINE HORIZONTAL p`, `C_LINE VERTICAL p`, `C_LINE TWO_PTS p1 p2`, `C_CIRCLE CENTER c p`. Setup > Edit Environment > Construction... holds their settings.

## 11 Modify, delete, undo

### Side menu Modify
Two tick boxes at the top, **Keep** (keep the original and change a copy) and **Repeat** (make several), then the operations. Typed, everything is one command:

    MODIFY [COPY] [count] operation points... selection...

`COPY` keeps the original; a count repeats it: `MODIFY COPY 3 MOVE TWO_PTS 0,0 40,0 BOX -5,-5 35,25` leaves the original and three copies 40 apart. Give the transformation first and then the elements (or the other way round); End leaves.

| entry | typed | clicks and effect |
|---|---|---|
| Move > 2 Points | `MODIFY MOVE TWO_PTS from to` | see below |
| Move > Horizontal, Vertical | `MODIFY MOVE HORIZONTAL ...` | only the X or Y difference counts |
| Move > Multiple | | several placements in a row |
| Rotate > 2 Points, Center | `MODIFY ROTATE CENTER c 60 pick` | angle in degrees, counter-clockwise |
| Mirror > 2 Points, Horizontal, Vertical, Center | `MODIFY MIRROR VERTICAL 50,0 pick` | mirrors in the line (here x = 50) or point |
| Scale > 2 Points, Center | `MODIFY SCALE CENTER 120,70 2 pick` | factor about a centre |
| Similar | `MODIFY SIMILAR a b c d select` | moves, turns and scales so that segment a-b lands on c-d (`Indicate first point of line segment`) |
| Transform | `MODIFY AFFINE a b c d e f select` | maps triangle a b c onto d e f: shears and stretches (`Enter first point of triangle`) |
| Stretch > Free, Horizontal, Vertical | `STRETCH corner... MOVE TWO_PTS from to` | click the vertices to drag (or box them); everything joined to them follows |
| Isometric | `ISOMETRIC` | builds an isometric view from front, side and top views: `Select front view elements`, a reference and a destination point, then the same for side and top |
| Trim/Expand > Trim One Element | `TRIM_ONE pick-line pick-edge` | cut or lengthen the first to the second; the part you clicked stays |
| Trim Two Elements | `TRIM_TWO pick pick` | both are cut or lengthened to their corner |
| Cut Middle, Chain | | remove a middle piece; trim a chain |
| Contour | `CONTOUR BOX p1 p2` | `Box elements for contour`: trims crossing elements to one closed outline |
| Split | `SPLIT pick point` | cut an element in two |
| Merge | `MERGE pick pick joint` | join two collinear pieces |
| Clean > Points, Duplicate, Stacked, Staggered, Gaps, Show Gaps | `CLEAN_DRAWING CLEAN_DUPLICATE_GEOMETRY GLOBAL 0.01 CONFIRM` | removes doubles and closes near misses; asks `Enter distance tolerance` and a confirmation |

**By mouse**, for example a copy of a circle: Modify, tick **Keep**, Move > 2 Points. The prompts are `Identify elements to modify or select option or enter repeat factor` (click the circle), `Select modify option or indicate reference point for move` (click the point to move from; do not press End before it, which leaves the command), `Indicate destination for move reference point` (click where to), then `Identify further elements to modify or select new option or click UNDO` (click more, or End). The other entries work the same way: elements first, then the points.

`GATHER` and `MODIFY PARTS` move whole parts (section 15).

### Delete, Cancel, End, Confirm, Undo, Redo
- **Delete**: `Identify elements to delete`, then select (section 6). `DELETE ALL` asks for `CONFIRM`; it leaves the current colour, line type and hatch settings as they were.
- **Cancel** (Esc) aborts; **End** finishes; **Confirm** agrees.
- **Undo / Redo**: side menu, toolbar arrows, Edit menu, or `M_UNDO` / `M_REDO`. `REDO` is not a command (`*** The macro Redo is not defined`), and `UNDO` typed at the idle prompt does nothing: it is a step-back word inside commands such as Delete, Hatch, Spline and Equidist. Not every command can be undone, and one that cannot empties the undo list.

## 12 Hatching (side menu Hatch)

A hatch belongs to a face bounded by geometry.

- **Enter > Automatic** (`HATCH AUTO p`): prompt `Indicate point inside face or enter option MANUAL or EQUIDISTANT`. Click inside a closed outline; inner outlines such as holes are left free. Click more faces or End.
- **Enter > Manual** (`HATCH MANUAL`): `Identify start point for outer contour`, then `Identify element or point or click UNDO`: go round the outline by clicking corners or elements **back to the start point**. Then `Enter start point for inner contour or click END if face finished`. End after three corners of a triangle does nothing until you have returned to the first one. No outline geometry is needed: the hatch alone is drawn.
- **Enter > Equidistant** (`HATCH EQUIDISTANT distance ... side`): hatches a band along a contour.
- **Match Point** sets the point the hatch lines pass through (`HATCH_REF_PT`).
- **Change >**: Multiple..., Angle, Distance, Color..., Linetype..., Match Point, Pattern, Text Window. Typed: `CHANGE_HATCH_ANGLE` asks `Enter new hatch angle`, then `Identify hatch for angle change`; click the hatch (or inside its face). Also `CHANGE_HATCH_DIST`, `CHANGE_HATCH_COLOR`, `CHANGE_HATCH_LINETYPE`, `CHANGE_HATCH_PATTERN`, `CHANGE_HATCH_REF_PT`.
- **Delete** removes a hatch.
- **Settings...** opens `Hatch Settings`: **Distance** (5), **Angle** (45), Linetype, Color (White), Ref. Point (0, 0); the radio buttons **Hatch / Pattern / Standard**. *Pattern* builds a pattern of several line families, each with offset, distance, angle, colour and line type (Add To). *Standard* offers ready ones: Iron, Steel, Copper. **Automatic** ticked means click-inside-face. Buttons Hatch (start hatching), OK, Cancel.

`HATCH_ANGLE 135` and `HATCH_DIST 10` set the values for new hatches from the command line.

## 13 Dimensions (side menu Dimension)

Defaults: standard `COMPANY`, yellow, text 3.5 mm high, millimetres, angles with two decimals. Dimensions are tied to the points you pick (associative).

| menu | typed | clicks | result |
|---|---|---|---|
| Linear > Single | `DIM_LINE HORIZONTAL p1 p2 place` (or `VERTICAL`) | two vertices, then where the number goes | `60` |
| Linear > Symmetry Single, Symmetry Long | | for symmetrical parts | |
| Linear > Datum Long | `DIM_DATUM_LONG p1 p2 place p3 ...` | stacked from one side | `30`, `60` |
| Linear > Datum Short | `DIM_DATUM_SHORT` | the same on one line | |
| Linear > Chain | `DIM_CHAIN p1 p2 place p3 ...` | end to end | `30` `30` |
| Linear > Coordinate | `DIM_COORD HORIZONTAL p1 p2 place p3 ...` | coordinates, no arrows | `30` `60` |
| Linear > Chamfer | `DIM_CHAMFER pick place` | click the chamfer | `C8` |
| Circular > Radius > | `DIM_RADIUS pick place` | circle or arc, then the place | `R10` |
| Circular > Diameter > | `DIM_DIAMETER pick place` | the same | `20` (no diameter sign by default) |
| Circular > Tangential > | `DIM_TAN` | from a tangent | |
| Circular > Arc | `DIM_ARC end1 end2 place` | both arc ends | arc length `47.12` |
| Angular > Direct, Opposite, Adjacent +, Adjacent - | `DIM_ANGLE pick1 pick2 place` | a point on each line, then the place; the four entries choose which of the angles | `36.87°` |

To dimension between hole centres, draw centre lines first and give the points where they cross; `CATCH CENTER` typed inside `DIM_LINE` has no effect. After one dimension the command asks for the next; End finishes.

For datum, chain and coordinate dimensions the first two points must lie on elements (vertex, centre); the further points follow the place of the number. End finishes.

- **Changing what is there**: `ADD_DIM_TOLERANCE PLUS_MINUS 0.1 pick-number` gives `60 ±0.1`; `ADD_DIM_PREFIX '2x ' pick-number` gives `2x 60`. `CHANGE_DIM_TEXTS DIM_ALL ABSOLUTE 7 pick CONFIRM` makes the number 7 mm high. The other `CHANGE_DIM_...` commands change arrows, colour, format, frame (boxed, ballooned), places, text location and orientation, vertices and offsets; side menu **Change...** collects them in a dialog, and **Modify >** (Line, Text, Insert, Freeze, Underline, Edit Dim Text, Cancel Edit) reworks single dimensions.
- **Text Ext...** sets the standard text before and after the number; **Style >** Grab, Apply, Clear Text Ext copies a dimension's look; **Geo Sense** and **Scan** dimension automatically; **Match...** copies settings from an existing dimension; **Delete** removes dimensions.
- **Settings...** opens `Dimension Settings`, with tabs Line, Text, Text Ext, Units, Filter, Style, Options and System.
- Defaults for new ones can also be typed: `DIM_TOLERANCE`, `DIM_PREFIX`, `DIM_POSTFIX`, `DIM_FORMAT`, `CURRENT_DIM_UNITS`, `DIM_BROKEN`. The standards ANSI, ISO, DIN and JIS are in `ansi.m`, `din.m`, `jis.m` in the program folder.

## 14 Text, leaders, symbols, pictures

### Text (side menu Text)
- `TEXT "Plain drawing 123" p`: one line in the stroke font, lower left corner at p, 3.5 mm high. Click the place, or type it. Text has its own colour setting: new text can come out red while the colour box says white (Text > Settings..., or change it afterwards with `CHANGE_COLOR WHITE` and a pick).
- `TEXT_SIZE 7`, `TEXT_ANGLE 30` (then End) set size and direction for new texts and stay until changed. `TEXT_FONT`, `TEXT_RATIO`, `TEXT_SLANT`, `TEXT_FILL`, `TEXT_FRAME`, `TEXT_LINESPACE`, `TEXT_ADJUST`.
- **Enter Text...**, **Edit Text**, **Change Text...**, **Settings...**: the dialog versions. **Inplace >** Enter, Edit writes directly on the drawing.
- `TEXT SCREEN` opens a text editor (Notepad) for several lines. The drawing program waits until the editor is closed; close it from its own File menu. In some Wine set-ups the program takes no more typing afterwards until restarted.
- **Text to Geometry** turns lettering into lines; **Get Text**, **Put Text** move text to and from files.
- **Leaders**: `LEADER_LINE p1 p2 p3`, End: a line with an arrow at the **last** point. `LEADER_ARROW` chooses the arrow.
- **Reference lines** (Enter RefLine >: Create, Parallel, Horizontal, Vertical, Perpendicular, Reference Angle, Attach Source, Underline, Invisible): `REFLINE pick-text pick-element` draws a line from a text to the element, and keeps them linked. Prompt `Identify source element or specify option`. **RefLine Settings...** sets their look.
- **Font Editor >** (also under Tools): Font..., Show Font, Edit Character, Update Character, Show Character, Draw >, Change >, Load Font..., Store Font.... You draw a character as geometry and store it into a font.

### Symbols (side menu Symbols)
Create..., Edit, Spec Char.... The ready symbol libraries for surface finish, welding and geometric tolerances (`symbols\pool\surf_sym.sfs`, `weld_sym.wls`) belong to the separately licensed ME Symbols module and are refused in evaluation mode.

Drawing sheets come as ordinary drawings in the program folder: `format.a0` to `format.a4` and `format.a` to `format.e`. Load one with `LOAD "C:\Program Files (x86)\CoCreate\ME10\format.a4"`. The A4 sheet is two dashed borders of 297 x 210, without a title block, with its reference point in the middle. **Loaded into an empty drawing, the sheet becomes the top part** (named `format_A4`) and behaves as a symbol part even after `DELETE ALL`; draw in a new part, or load the sheet last.

### Pixmap (side menu Pixmap)
Raster pictures in the drawing, brought in with File > Import > Picture...: **Show >** On, Off, Box; **Edit >** Move, Rotate, Scale, To Front, To Back; **Change Color >** Change, Box, Polygon, Brush, Set Color; **Modify >** ReLocate, BW Invert; **Pixmap Browser...**; **Delete**. Typed, `LOAD "C:\folder\picture.bmp" 'name' x,y` places a bitmap: without the `'name'` it stops at `Enter pixmap 'name'`, and without a position at `Select insertion position`. A 24-bit BMP of 40 x 20 pixels came in 6.77 x 3.39 mm (150 dpi). The picture is kept inside the `.mi` file and shows again on loading; DXF, DWG, IGES and plot files leave it out.

## 15 Parts, layers and info texts

### Parts (side menu Parts)
A drawing is a tree of parts under `Top`. What you draw goes into the **active** part, shown in the status row; geometry of other parts is drawn magenta and dotted or thin.

| do | typed | menu |
|---|---|---|
| new empty part under Top, make it active | `INIT_PART "plate"` | New > Part |
| new part inside the active one | `INIT_SUBPART "boss"` | New > Subpart |
| make a part active | `EDIT_PART "plate"`, `EDIT_PART TOP`, `EDIT_PART PARENT` | Edit > Part, Top, Parent |
| part from existing elements | `CREATE_SUBPART "name" select` | Create > Subpart |
| magnified detail view | `CREATE_DETAIL ...` | Create > Detail |
| bring elements in from another part | `GATHER ...` | Include > Element, Part, Dimension |
| dissolve a subpart into the active part | `SMASH_SUBPART PARTS "lid"`, End, `CONFIRM` | Smash > Move, Move KeepData, Move KeepDisplay |
| share a part | `SHARE_PART "plate"`, End | Share |
| make one copy independent again | `UNSHARE_PART point-on-that-copy`, then `CONFIRM`, End (naming the part does not do it) | Unshare |
| copy a part | `MODIFY PARTS "plate" MOVE COPY 0,0 80,0`, End | |
| rename the active part | `RENAME_PART "lid"` | |
| part's own drawing scale | `PART_DRW_SCALE "plate" 2`, End | Scale > |
| fixed-size part (title block) | `SYMBOL_PART "name"` | Symbol > On, Off |
| reference point | `CHANGE_PART_REF_PT p` | Set Ref Point |
| show, hide, box | `SHOW_PART`, `HIDE_PART` | View >, Show >, Hide > |

**Part Browser...** shows the tree; **Spotlight** (ticked) highlights parts as you point at them.

A **shared** part is one set of geometry placed several times: what you draw in one copy appears in all of them. If several copies have the same name, `EDIT_PART "name"` takes the newest.

The parts list: `PARTS_LIST DEL_OLD "C:\work\list.txt"` writes count and name (`  2   plate`); `PARTS_LIST TREE DEL_OLD "file"` writes the tree, with part number, sharing group and scale, `[*]` marking the active part:

    [*] Top [~1][1:1]
        plate [~2] [shared #1][1:1]
            boss [~3] [shared in shared #2][1:1]

`PARTS_LIST SCREEN` opens it in Notepad; `COUNT_TREE` and `PARTS_LIST_FORMAT` are variants.

### Infos and layers (side menu Infos)
Any element can carry **info texts**. A **layer** is nothing but the info text `LAYER: n`; new elements get `LAYER: 1`.

- Current Layer: `CHANGE_CURRENT_INFO 'LAYER: 1' 'LAYER: 2'` (what is drawn from now on is on layer 2).
- Hide and show: `SHOW INFOS 'LAYER: 2' OFF` and `... ON`.
- Add Layer, Change Layer; typed `CHANGE_ELEM_INFO old new select` moves elements to another layer.
- Own information: `ADD_ELEM_INFO 'material steel' pick`; nothing shows on the drawing.
- Add > Current Element, Select Element, Screen; Edit >; Change > (also Global); List; Delete >; Namespaces...; URL > (Global..., Current..., Element, Part) attaches web addresses. Select by info with `INFOS 'string'`.

## 16 Parametric design, hidden lines, revision check

These three side-menu groups are add-on capabilities; the descriptions here are from the menus and the help.

- **Parametric**: Current Constraints..., Generate Constraints..., Generate Rigids..., Solve > (Preview, Keep, No Keep), Zone > (Display, Add Single, Add Multiple, Remove), Clean > (Points, Duplicate, Stacked), Inquire > (Element, Icon), Modify > (Move Icon, Dimension), Settings > (Display..., Icon...). You mark a modify **zone** (`PD_ZONE_ADD`); `PD_RESOLVE` then finds constraints until the zone is fully determined, or moves the geometry to satisfy changed dimension values. Demonstration drawings are in `pd_demos`.
- **Hidden** (2D hidden lines for assembly drawings): Generate Element > (Element, Shared Part, Inquire Z Value, HL Z Values..., Current Z Value, Load Z Value, Current Offset), Generate Part > (Elements & Faces, With Holes), Generate Face > (Single Automatic, Single Manual, All in Part, With Holes), Edit > (Change Line..., Change Face..., Delete Face), Change to Hidden > (Backup, No Backup, Load Backup), Hidden Mode > (On, Off), Show > (Hidden, Range..., Reset Show), Settings..., Options > (Above, Below, Same, Between, None). You give surfaces a height (z value), define covering faces, and the program draws what lies under them as hidden lines (`HL_SET_Z_VALUE`, `HL_GENERATE_FACE`, `HL_GENERATE_HIDDEN`).
- **Filling an area with colour**: `HL_GENERATE_FACE AUTO`, click inside a closed outline, End; then `HL_SET_FACE_COLOR RED`, click inside it, End. Nothing changes on screen until `HL_REDRAW_MODE ON` and a click in the viewport (the part name then reads `Top - H -`). Holes stay open. The face and its colour are saved in the `.mi` file, the view mode is not: switch it on again after loading. DXF, DWG, IGES and plot files carry only the outlines.
- **Rev Check**: Load Files... (original and revised drawing), Compare > (Geometry, Annotation, Parts), View > (Original, Revised, Both), Reset Show, Show Difference, Continue > (Original, Revised), Color Settings.... It lays the revised drawing over the original and marks the differences in colour.

## 17 Colours, line types, units, settings

**Colours**: type the name to make it current: `BLACK RED GREEN YELLOW BLUE MAGENTA CYAN WHITE` (or `COLOR RED`), or use the colour box in the status row (`?` for more). The drawing area is black, so black lines are invisible.

**Line types**: `SOLID DASHED LONG_DASHED DOTTED DOT_CENTER DASH_CENTER PHANTOM CENTER_DASH_DASH` (or `LINETYPE DASHED`), or the line-type box, where each has a symbol (solid triangle, dashed square, long dashed circle, dot-center x, dash-center star, phantom diamond, center-dash-dash small circle, dotted +). Line width and pen size: `LINESIZE`, `PENSIZE`, `LINE_WIDTH`.

**Units**: `UNITS INCHES` or `UNITS MM` changes what typed numbers mean and the unit written into the file. It does **not** change the unit of dimensions (a rectangle typed as 2 x 1 inch is still dimensioned `50.8`): that is `CURRENT_DIM_UNITS`.

**Where settings live** (program folder):

| file | what |
|---|---|
| `startup.m` | macro run at start (the place for your own loading of macros) |
| `defaults.m` | units, layer 1, dimension standard, plotters and plot settings |
| `customize.m` | user-interface set-up |
| `ansi.m`, `din.m`, `jis.m`, `me10anno.m` | drafting standards |
| `me10.ini` | start-up settings |
| `plotdefs` | pens and resolution for plotting |

`SAVE_ENVIRONMENT "file"` writes the current settings as commands that `INPUT` reads back; `EDIT_ENVIRONMENT` edits them in an editor. Keyboard shortcuts: Setup > Keys.... Window layout and toolbars: Tools > Customize.

## 18 Files

### Saving
    STORE [MI | DXF | DWG | IGES | DWF | VRML] ALL [DEL_OLD] "C:\work\name.ext"

- **`STORE MI`** writes the drawing as plain-text MI, the program's own format.
- **`STORE` without a format writes compressed MI** (a gzip file), even if you name it `.mi`. Compressed files of 11.00 cannot be read by older versions.
- **`DEL_OLD`** is needed to overwrite an existing file.
- Instead of `ALL` give a part name (`STORE MI "plate" DEL_OLD "file"`) or selected elements. File > Store Part... is the menu form.
- The drawing takes the name of the **last file stored, whatever its format**: after `STORE DXF` the title bar reads `name.dxf`.
- **File > Save** and the toolbar disk rewrite a drawing that already has a name, without asking.
- **File > Save As... does not work**: it ends in `*** SIGNAL RECEIVED: Segmentation violation` before any dialog appears, or hangs the program. Name a drawing with `STORE` instead.
- Older formats: `STORE_250 MI`, `STORE_260 MI`, `STORE_270 MI`, then `CONFIRM`. The program warns: `This irreversible command destroys datastructures unknown in target MI format. Click CONFIRM to continue`.

### Opening and loading
- File > **Open...** (`Ctrl+O`) opens a drawing; the last four are listed in the File menu.
- `LOAD "C:\work\name.mi"` (or File > **Load File...**) reads MI (plain, compressed, older), DXF, DWG and IGES. Into an empty drawing the file replaces `Top`. Into a drawing that already holds something it becomes a **subpart**, and you give the place for its reference point (usually the lower left corner; the supplied sheets have it in the centre): `LOAD "file" 0,60`. `ABSOLUTE` keeps the stored position; `SUBPART`, `KEEP_SCALE`, `CHECK_2D` are options. Parts are renumbered.
- DWF and VRML can be written but not loaded.

### Exchange formats
| format | written as | when loaded back |
|---|---|---|
| DXF, DWG | AutoCAD R14 (AC1014) | lines, circles, arcs, ellipses, hatches, colours, line types, text, parts and dimensions come back; a dimension line now runs through its number; diameter dimensions can come back magenta; the top part is `TOP` |
| IGES | IGES 2D translator 11.00 | the same, splines included |
| DWF, VRML | | cannot be loaded |

In DXF and DWG a `BSPLINE` curve goes out as a spline entity and a natural `SPLINE` as a polyline, both inside a block for the part; both load back. Give each `STORE DXF` or `STORE DWG` a few seconds before typing the next command (the translator runs on its own), and load an exported file back to look before you rely on it.

The DXF/DWG and IGES translators write a `.log` file beside the output, and the log and the IGES header contain full folder paths: look before you pass files on.

While a DXF or DWG file is loaded the title bar can show a temporary name such as `M_a00308.mi`; save under your own name with `STORE`.

### Macros, fonts, pictures
File > Import > Macro, Font, Picture..., Load HPGL...; Export > Macro, Font, Bitmap to File. `BITMAP_TO_FILE BMP DEL_OLD "C:\work\screen.bmp"` saves the whole screen as a picture (`TIFF` is the default; `JPEG`; `BOX` for a part of it).

### About MI files
A plain MI file is text with CR LF line ends, one value per line, sections starting `#~1`, `#~2`, ..., records ending `|~` and `##~~` at the end. The header holds the file name, date, time, release (`CoCreate ME10 Release 11.00  14-Dec-2001`), format version `2.80`, the drawing's extents and the length unit; a small preview picture is stored too. No user or computer name was seen. The full syntax was published by the maker in its Interfacing Manual.

## 19 Printing and plotting

- **File > Print...** (or the printer icon) opens `Print`: Print Configuration; Printer (the built-in `ME10_HPGL_GENERIC`, `ME10_HPGL2_GENERIC`, the clipboard as EMF, and Windows printers); paper Size and Copies; Orientation; Position (Center, Left, X and Y offset, Rotate); Range (All, Viewport, Box); Scale (Fit, Factor); Content (Drawing, Current Show); colours (True Color, Plot Transformation); picture options; Stop On Error; Linetype / Length. Under Wine with the built-in HPGL printer, OK ended in `*** SIGNAL RECEIVED: Segmentation violation`.
- **Plot to a file**, which works:

      PLOT_DESTINATION DEL_OLD "C:\work\drawing.plt"
      PLOT ALL NORM_VIDEO

  The result is HPGL/2. `PLOT ALL` alone waits at `Enter plot options or select elements to plot`; the last word of the line starts the plot.
- Other options: an offset point, rotation, `AS_DISPLAYED`, `CURRENT_WINDOW`, a selection or `TWO_PTS`, `REVERSE_VIDEO`; `PLOT_SCALE`, `PLOT_CENTER`, `PLOT_TRANSFORMATION` (colour to pen); an empty destination `''` sends to the printer. Pens and resolution are in `plotdefs`.

## 20 Macros

ME10's menus are built from its macro language, and you can write your own. A macro is a named list of commands:

    DEFINE name
      PARAMETER p1        { asked for after the name }
      LOCAL x             { a private variable }
      LET x (p1 * 2)      { assignment; expressions go in parentheses }
      ...commands...
    END_DEFINE

Comments are in `{ }`. There are `IF ... ELSE_IF ... ELSE ... END_IF`, `WHILE condition ... END_WHILE`, `REPEAT ... UNTIL`, `READ` to ask the user, `PNT_XY` and `PNT_RA` to compute points, and many functions.

### A script that runs
Type this into a plain text file, for example `C:\work\plate.mac`:

```
{ a plate with a hole 10 mm in from each corner }
DEFINE Hole_plate
  PARAMETER W
  PARAMETER H
  LOCAL D
  LET D 10
  LINE RECTANGLE 0,0 (PNT_XY W H)
  CIRCLE CENTER (PNT_XY D D) 4
  CIRCLE CENTER (PNT_XY (W - D) D) 4
  CIRCLE CENTER (PNT_XY D (H - D)) 4
  CIRCLE CENTER (PNT_XY (W - D) (H - D)) 4
  END
END_DEFINE

{ a row of N holes, Pitch apart, from a point you click }
DEFINE Hole_row
  PARAMETER N
  PARAMETER Pitch
  LOCAL P
  LOCAL I
  READ PNT 'Indicate centre of first hole' P
  LET I 0
  WHILE (I < N)
    CIRCLE CENTER (P + (PNT_XY (I * Pitch) 0)) 3
    LET I (I + 1)
  END_WHILE
  END
END_DEFINE
```

Then, in the program:

    INPUT "C:\work\plate.mac"
    Hole_plate 80 50
    Hole_row 4 15

`Hole_plate 80 50` draws the plate at once; `Hole_row 4 15` asks for a point and draws four holes.

### Keeping and recording macros
- `SAVE_MACRO Hole_plate DEL_OLD "file"` writes a macro back to a file; `ALL` instead of a name writes every macro.
- `INPUT "file"` runs any file of commands. To have your macros always there, load them from `startup.m`.
- **Recording**: `TRACE DEL_OLD "C:\work\trace.txt"`, work, `TRACE OFF`. The file holds the commands as processed. A recording made while macros or expressions were used can seldom be replayed.
- `EDIT_MACRO name` and `EDIT_FILE "file"` open an editor.

## 21 Worked example: a plate with holes on an A4 sheet

A plate 100 x 60 with a 30 mm hole in the middle and four 10 mm holes, 10 mm in from the edges; hatched, dimensioned, put on an A4 sheet, saved and exported. Start the program fresh and make the folder `C:\work` first. Type each line into the command line and press Enter.

**1. The view.** Show an area the size of the sheet:

    WINDOW TWO_PTS -10,-10 310,220
    END

**2. The plate and holes.** (By mouse, the first line is Geometry > Line > Rectangle and two clicks, a circle is Geometry > Circle > Center & Point or Radius.)

    LINE RECTANGLE 100,80 200,140
    CIRCLE CENTER 150,110 15
    CIRCLE CENTER 110,90 5
    CIRCLE CENTER 190,90 5
    CIRCLE CENTER 110,130 5
    CIRCLE CENTER 190,130 5
    END

**3. Hatch** the plate face; the holes stay open:

    HATCH AUTO 125,110
    END

**4. Centre lines**, picking each circle on its rim:

    CENTERLINE 165,110
    CENTERLINE 115,90
    CENTERLINE 195,90
    CENTERLINE 115,130
    CENTERLINE 195,130
    END

**5. Dimensions**: width, height, the spacing of the small holes, and the two diameters. The points 110,90 and 190,90 are where the centre lines cross. For the diameters type points that lie exactly on the circles (162,119 is 12 and 9 from the centre of a circle of radius 15): between hatch lines a rounded point can miss, and the prompt `Indicate circle, arc or fillet` then just stays.

    DIM_LINE HORIZONTAL 100,80 200,80 150,60
    DIM_LINE VERTICAL 200,80 200,140 225,110
    DIM_LINE HORIZONTAL 110,90 190,90 150,72
    DIM_DIAMETER 162,119 180,160
    DIM_DIAMETER 107,134 75,155
    END
    ADD_DIM_PREFIX '4x ' 75,155
    END

**6. A title**, 5 mm high:

    TEXT_SIZE 5
    END
    TEXT "PLATE 100 x 60" 20,20
    END

**7. The sheet.** It is loaded last, so that it becomes a subpart and leaves `Top` alone. The sheet's reference point is its **centre**, so this puts its lower left corner at 0,0:

    LOAD "C:\Program Files (x86)\CoCreate\ME10\format.a4" 148.5,105
    END
    WINDOW FIT

**8. Export and save.** The title bar takes the name of the last file stored, so store the MI last: the disk button then saves to the MI file and not to the DXF.

    STORE DXF ALL DEL_OLD "C:\work\plate.dxf"
    STORE MI ALL DEL_OLD "C:\work\plate.mi"

**9. Check.** Leave with `EXIT`, `CONFIRM`, start the program again and load the drawing:

    LOAD "C:\work\plate.mi"
    END
    WINDOW FIT

The plate, hatch, centre lines, five dimensions, title and sheet should all be there.

## 22 Traps and messages

| what happens | why, and what to do |
|---|---|
| Menus open but clicking an entry does nothing (Wine) | set `GrabPointer` = `N` (section 1) |
| `*** SIGNAL RECEIVED: Segmentation violation` after File > Save As... | Save As fails; use `STORE` |
| the same after OK in the Print dialog, or after Help > Contents (Wine) | plot to a file (section 19); open the help files yourself |
| A saved `.mi` file looks like binary rubbish | `STORE` without `MI` writes a compressed file |
| `STORE` does nothing to an existing file | add `DEL_OLD` |
| After `STORE DXF` the disk button writes the DXF | the drawing takes the last stored name; `STORE MI` last |
| A command typed after measuring gives `*** Illegal token` | the measured value is still in the command line; delete it first |
| Clicks are ignored | an error box is open: click OK |
| Nothing is drawn and no message stays | a wrong option word; read the prompt and press Esc |
| `*** The macro Redo is not defined` | type `M_REDO` |
| The offset contour vanishes, or comes out on the wrong side | no End before the side pick; the side is judged against the last element |
| A dimension prompt just stays after picking a circle | click or type a point exactly on the circle |
| Nothing typed arrives after using the text editor or a list on screen | close the editor from its own menu; if the program stays deaf, restart it |
| A supplied sheet loaded first turns `Top` into a symbol part | load sheets last, or draw in a new part |
| A loaded file lands in the wrong place | a part is placed by its reference point; the sheets have theirs in the centre |
| `'No license for ME Symbols'` | that module is not part of evaluation mode |
| Drawing inches, dimensions still in mm | set `CURRENT_DIM_UNITS` too |
