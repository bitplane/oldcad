# Using RiscCAD Professional 8f Demo (Acorn RISC OS, 2005)

[![A nine men's morris board](pictures/risccad-demo.png)](https://youtu.be/v9BYJH_LTU4)

RiscCAD is a 2D drafting program for Acorn RISC OS computers by David K Buck (© 1990-2005). This guide is for the
demonstration copy, version "8f Demo", dated 3rd March 2005.

Marks: **†** means "from the maker's own help texts and documents inside the program", retold here. Everything else
describes what the program does.

There's a [film of drawing a nine men's morris board](https://youtu.be/v9BYJH_LTU4) in it.

## What the demo will not do

The demo's README says: "You cannot save anything. You cannot print anything. You cannot plot anything." and that
`!NetPlot`, `!RiscDXF`, `!RiscDRAW`, `!Plotters` and `!Settings` are not supplied.

| You try | What appears |
|---|---|
| Save drawing, Save to CADStore, Save symbol, Save template | "This demo version of RiscCAD is unable to save" |
| Print, Plot | "This demo version of RiscCAD is unable to print" |
| Drag a DXF file to the icon bar icon | "To convert DXF files use the !RiscDXF utility supplied." |
| Drag a Draw file to the icon bar icon | "To convert DRAW files use the !RiscDRAW utility supplied." |

**Whatever you draw is lost when the window closes, and closing does not ask.** The one thing that writes to disc is
*Utilities > Save defaults* (program settings, not drawings). The demo opens RiscCAD's own drawings.

## Starting

The demo is a folder holding `!RiscCAD`, `!Library`, `!Templates`, `!Patterns`, the folders `Drawings` and `Docs`, and
`README`. It runs today under the RPCEmu emulator with RISC OS 5: copy the folder onto the emulated disc with RISC OS
filetypes preserved. The middle mouse button is Menu.

1. Open the RiscCAD folder in a Filer window. This also lets RISC OS notice `!Library` and `!Templates`; without that
   the library reports "Error when reading directory. Locate !CADStore, !Library or !Templates and try again."
2. Double-click `!RiscCAD`. A bolt icon appears on the right of the icon bar. If a window covers it, drag the window away.
3. On the icon: **Select** opens a blank drawing, **Menu** opens the program menu, **Adjust** opens the CAD Store browser†.

The blank drawing is called `Untitled1 at 100%` and is A3 landscape. A `•` after the title means it has been changed.
At first the toolbar, Tools and Snap windows lie on top of one another at the top left. Drag Snap by its title to the
right; click in the drawing and drag the toolbar by the strip at its left end to the bottom. The drawing window covers the
icon bar, and its close icon is under the Tools window: drag it by its title to reach either.

## The screen

- **Drawing window.** Positions are in millimetres from the bottom left corner of the paper, X to the right, Y upwards.
- **Tools window** (two columns): Point, Line; Circle, Arc; Text (`Aa`), Dimension; Enquire (`?`), Edit; Select (arrow),
  Construction.
- **Snap window**: how a click is adjusted to an exact point.
- **Toolbar**, with the help line above it. The help line says what the next click means; the box beside it names the snap.
  Buttons: Save, Zoom, Print (Adjust: Plot†), Layers, Display control†, Line style, Grid, Cut, Copy, Paste, Library; then
  the current layer's name and the layer menu button.
- **Coordinates window** (*Menu > Windows > Coordinates*, titled `XY`): the pointer's X and Y.

## The three mouse buttons

- On a tool icon, **Select** switches to the construction used last in that group. **Adjust** (or Menu†) opens the
  group's toolbox.
- In a toolbox, Select chooses a construction. **Menu on a toolbox icon** opens that construction's settings box.
  Close such a box with OK or Cancel.
- In the drawing, **Select** picks points and objects. **Menu** opens the main menu.
- **Adjust** in the drawing cancels the step in progress, and so ends a chain of lines or repeated pasting. With the
  Select tool, Adjust on an object adds it to the selection.
- A toolbox's small title-bar button turns it between horizontal and vertical.
- Toolboxes open on top of one another, and Adjust on the icon of one that is already open may leave it hidden. Drag
  them apart by their titles, and read the help line to see which construction you really have. Untick a toolbox in
  *Menu > Windows* to remove it.

## A first drawing

A rectangular plate with a hole, one dimension and a label.

1. Click Select on the bolt icon on the icon bar. Then press Menu over the drawing and choose **Windows > Coordinates**.
   At first the toolbar, Tools and Snap windows lie on top of each other at the top left: drag the Snap window by its
   title to the right-hand edge, click once in the drawing, then drag the toolbar to the bottom by the grab strip at its
   left end. Put the Coordinates window somewhere out of the way; it shows where the pointer is.
   Grid snap is already on, so clicks near
   round numbers land exactly.
2. **Plate.** Click **Adjust** on the Line tool. In the toolbox choose **Rectangle** (tenth icon of twelve). Click at
   X 40 Y 200, then at X 120 Y 250. The rectangle is one object (a group).
3. **Hole.** All toolboxes open at the same place, so first drag the Line toolbox by its title to the lower part of the
   window. Then click Adjust on the Circle tool and choose the first icon, *At cursor*. Click the centre at X 80 Y 225,
   then a point on the circle at X 95 Y 225.
4. **A line.** In the Line toolbox choose the first icon, *At cursor*; the help line should say "Line (At cursor)".
   Click X 40 Y 260, then X 120 Y 260. Press **Adjust** in the drawing to stop the chain.
5. **Dimension.** Click Adjust on the Dimension tool and choose *Horizontal external* (sixth icon). Click the plate's
   two bottom corners, X 40 Y 200 and X 120 Y 200, then click at X 80 Y 185 to place the dimension line. It reads 80.
6. **Label.** Click Adjust on the Text tool and choose the first icon. **Move the pointer onto the drawing**, type
   `PLATE`, then click at X 60 Y 235.
7. **Free the hole.** Click the Select arrow in the Tools window. A click inside the plate picks the whole grouped
   rectangle, even on the circle. So click the plate's edge, choose **Menu > Select > Ungroup**, then **Menu > Select >
   Clear**.
8. **Move the hole.** Click on the circle; it turns red with black handles. Hold **Ctrl** and click Select on its centre,
   X 80 Y 225: a red target marks the **reference point**. Now hold Select down for half a second in the drawing until
   the help line says "Select (Move): Pick destination point of move", let go, and click at X 100 Y 225. The hole's centre
   is now there.
9. **Delete the line.** Click on the top line, choose **Menu > Select > Delete** and confirm with *Delete*. There is no
   undo.
10. Press **F3**: the demo says it cannot save. The window's close icon is hidden under the Tools window, so drag the
    drawing window a little to the right by its title, then click the close icon; the drawing goes without a question.
    To leave, press Menu on the bolt icon and choose **Quit**.

## Snaps

Click an icon in the Snap window. The letter printed on a button is its key†. The buttons, row by row:

| Snap | A click gives |
|---|---|
| None (`+`) | exactly where the pointer is |
| Grid (G, on at start) | the nearest minor grid point |
| Point (P) | the nearest point object |
| End (E) | the nearest end or node of an object |
| Centre (C) | the centre of a circle or arc; **click on its circumference**, not near the centre |
| Quad (Q) | the nearest quadrant point; Menu on the button changes the angle† |
| Mid line (M) | the middle of the nearest line |
| Distance on line (D) | a point a set distance along the line from the end nearest the click. The distance starts at 0mm, which gives the end itself. Menu sets it |
| Distance round arc (A) | a point a set angle or distance round a circle or arc (at 0, the 3 o'clock point). Menu sets it |
| Intersection (I) | the nearest crossing of two objects |
| Absolute XY (X) | typed coordinates |
| Relative XY | adds an X and Y offset to another snap |
| Polar XY | adds a distance and angle to another snap |

**Typing a coordinate.** Press Menu on the Absolute XY button, enter X and Y (the Down arrow moves to Y), press Return,
**then click anywhere in the drawing**. The point goes to the typed position. The snap stays on, so every later click,
including a click meant to pick an object, is taken at that position until you choose Grid or another snap.

**Offsets.** Menu on Relative XY or Polar XY opens a box for the values and switches the offset on. The help line then
shows, for example, `Grid+RX,RY` or `Grid+PX,PY`. Choosing another snap does **not** remove the offset. **Adjust** on
the offset's button turns it off.

## Point tool

Toolbox†: *At cursor*; *Mid point* (half way between two picks); *Corner* (pick a point for X, then one for Y: the point
goes where they meet); and a button choosing the layer for new points.

## Line tool

Twelve constructions, in toolbox order. After the first click of a plain line each further click continues the chain;
Adjust ends it.

| Icon | Clicks (help line) | Settings (Menu on the icon) |
|---|---|---|
| At cursor | "Pick start of line", "Pick end of line" | |
| Axis | start, end; gave a horizontal line when the second click was nearer horizontal | fixed length or angle; length 0 locks to the angle† |
| Perpendicular | "Pick original line", "Pick perpendicular position" | † |
| Tangent | "Pick start point", "Pick approximate position on circle" | |
| Tangent to 2 circles | pick near the wanted tangent point on each circle | |
| Normal to circle/arc | "Pick original circle/arc", "Pick normal position" | box *Normal to circle*: length (1mm, so the default line is a tiny tick), *Fix at snap position* |
| Divide | "Pick line to divide": puts point objects along it | number of parts (6) |
| Parallel | "Pick original line", then click the side wanted | distance (2mm) |
| Angle bisect | "Pick first line", "Pick second line". **Crashes: see Traps** | |
| Rectangle | "Pick first corner of rectangle", "Pick second corner of rectangle" | box *Rectangle*†: by opposite corners, centre and corner, three corners, or fixed Width/Height/Angle; option to group it |
| Polygon | "Pick centre of polygon", "Pick edge point of polygon" | box *Polygon*: across flats (default), across corners or length of side†; optional Radius; Sides (6) |
| Chamfer | "Pick required end of first line", "... second line", "Pick chamfer position" | box *Chamfer*: distance on Line 1 and Line 2 (5mm), *Trim lines* (off) |

With *Trim lines* on, **click each line near the corner**, on the end that is to be cut back. Clicking near the far ends
throws away the long parts and leaves the little corner pieces.

## Circle tool

| Icon | Clicks | Settings |
|---|---|---|
| At cursor | centre, then a point on the circumference | |
| 2 points | two opposite points of the circle | |
| 3 points | three points on the circle | |
| Fixed radius | centre | radius (1mm) |
| Fixed diameter | centre | diameter |
| Divide | "Pick circle to divide": puts point objects round it | start angle (0), number (12) |
| Parallel | "Pick original circle", then click a place | distance; 0 (default) means "through the clicked point" |
| By example | "Pick original circle to copy", "Pick centre of new circle" | |
| Centre mark | "Pick original circle/arc": draws centre lines | box *Centre mark*: distance from centre or circumference (5mm past the circumference by default), optional layer |

## Arc tool

Arcs run anticlockwise from start to end; Ctrl-F8 swaps the direction†.

| Icon | Clicks | Settings |
|---|---|---|
| At cursor | centre, start, end | |
| Start, end, point | start, end, then a third point that the arc passes through (the help line calls this form "Start, end, centre") | |
| Start, point, end | start, a point on the circumference†, end | |
| Fixed angle | centre, start | *Arc angle* (0 at first: set it) |
| Fixed radius | centre, start angle, end angle | *Arc radius* (1mm) |
| Fixed angle and radius | centre, start angle | box *Arc*: radius and angle |
| Divide | "Pick arc to divide": point objects along it. **Can crash: see Traps** | start angle, number (12) |
| Parallel | "Pick original arc", then click a place | distance (0 = through the clicked point) |
| Fillet | "Pick required end of first line", second, position | box *Fillet*: line/line, line/circle† or circle/circle†; Radius (5mm), *Trim lines*, *Full circle* |

## Text tool

- **At cursor** (first icon): with the pointer over the drawing, type the text, then click where it goes ("Type text then
  pick snap position"). Keys typed with the pointer elsewhere are lost.
- **Scaled**†: fits the text into a picked distance. **Rotated**†: turns it to a picked angle.
- **Increment**†: numbered text. Its box *Text generation* has Leading, Trailing, Start value, Increment, Copies, and
  how to place each copy (by cursor, picked offset, picked line or typed offsets).
- The other two icons choose the layer for new text and open the text entry box†.
- **Ctrl-T**† opens the text entry box: left, centre or right justified, italic, underlined, boxed, and buttons for
  ° ± ² ³ ¼ ½ ¾ Ä Ö Ø Ü ß ä ö ü.

Text already drawn is changed through the *Style* menu (below) or the Edit tool.

## Dimension tool

The toolbox `Dims` has these, in order†: linear internal, linear external, linear external left, linear external right,
horizontal internal, horizontal external, vertical internal, vertical external, diameter internal, diameter external
(three kinds), radius internal, radius external (four kinds), pointer with one arrowhead, pointer with two, single-line
balloon, double-line balloon, and the `?` ruler for the style box.

- Linear, horizontal and vertical: pick the first point, the second point, then where the dimension line goes (a preview
  follows the pointer). Linear follows the slope of the two points.
- Diameter internal: pick the centre, then a point on the circle.

**Dimension style** (Menu on the ruler icon, or Ctrl-D†): Leading and Trailing text, Text size (2.5), Arrow size (2),
0 to 3 decimal places (0), left/centre/right alignment, boxed, and *Manual*, a typed value that replaces the measured one.

## Enquire tool

- **Distance**: click two points. The window *Enquiry mode: Distance* shows Start, End, Length and Angle.
- **Object**: click an object. Shows its type, position, size and layer, or "No object in range".
- **Perimeter**†: reports the number of objects counted and the perimeter.

## Construction tool

| Icon | What it does |
|---|---|
| **Stretch** | "Pick first corner of stretch box", opposite corner, "Pick reference point for stretch", destination. Line ends inside the box move; ends outside stay. |
| **Break** | "Pick line to break", "Pick line break point": the line becomes two. Its box† also breaks circles and arcs into arcs, or only places a point without breaking. |
| **Trim** | "Pick end of line to trim". The end is changed by a set amount, then "Accept (Select) or reject (Adjust) trim". The default is *Length by 10mm*, which **lengthens** the end by 10mm; it does not cut to another line. |
| **Join** | "Pick required end of first line", "... of second line": both are extended or cut to meet in a corner. |

**Menu on the Trim icon** opens *Trim object*: lines, circles or arcs; the parameter (for a line *Length by*, *Length
to* or *Length dynamic*; for circles diameter or centre; for arcs radius, centre, start or end angle, or the arc's
complement†); and the Value.

## Edit tool

Click it ("Edit: Pick object to edit") and pick an object to change it. Menu on the icon limits it to one kind†:
Nearest (Ctrl-E), Point, Line, Circle, Arc, Text, Symbol, Dimension.

## Selecting

Click the Select arrow (clicking it again turns selecting off). A click inside a group's outline can pick the group
rather than what lies under the pointer. Select picks one object, Adjust adds more. Selected
objects get black handles and most turn red. Clicking a selected object again with Select lets it go. The *Select* menu:

| Item | Key | Notes |
|---|---|---|
| Select all | Ctrl-A | |
| Window | Ctrl-W | pick two opposite corners of a box round the objects |
| Clear | Ctrl-Z | deselects. It is **not** undo |
| Cut / Copy | Ctrl-X / Ctrl-C | set the reference point first |
| Paste | Ctrl-V | use the menu or the toolbar button: the key may do nothing |
| Delete | Ctrl-K | "About to delete ALL selected objects. This operation cannot be undone. Are you sure ?" |
| Move by | | box with X and Y distances |
| Group / Ungroup | Ctrl-G / Ctrl-U | |
| Pull onto grid | | moves the selection's points to the grid† |
| Move to layer | | |
| Area fill... | Ctrl-F | hatching, below |

### The reference point

Moving, copying and most transforms work relative to one marked point. **It starts at the paper's bottom left corner
(0,0).** If you move without setting it, the objects jump by the whole distance from the corner to the place you click,
usually off the paper, and there is no undo.

- **Set it:** with the Select tool on, **Ctrl + click Select**. The current snap applies. A red target shows it.
- It stays where you put it, even after the objects move away. Set it again before the next job.

**Move:** select, set the reference point, then hold Select down for a moment until "Select (Move): Pick destination
point of move" appears. Release and click where the reference point should go.

**Copy:** select, set the reference point, Copy, then Paste. "Select (Paste): Pick paste position for objects": each
click places a copy with the reference point's position at the click. Adjust ends. Cut works the same way and does not
ask.

While pasting, Menu can open a **Paste toolbox**† (switched on in Preferences): rotate 90°, 180°, 270° or a typed angle;
mirror in X, Y or both; scale 50%, 200%, by the drawing scale or a typed factor; move all objects to the current layer.

## Transform menu

Available when something is selected.

| Item | Box |
|---|---|
| Mirror | X axis, Y axis, XY axis, and a tick *Use reference point* |
| Rotate | angle in degrees anticlockwise; *Use reference point* |
| X scale, Y scale | factor; *Use reference point* |
| Magnify | factor for both directions; *Use reference point* |
| Polar array | Number of copies (6), Angle between (60°); *Pick circle after OK*, *Keep upright*, *Full circle*, *Use original* |
| Rectangular array | Rows, Columns (2, 2), Column offset (X), Row offset (Y); *Pick offset after OK*, *Place box after OK*, *Centre objects*, *Use original* |
| Step and repeat | X offset, Y offset, Number of copies; *Pick offset after OK*, *Pick line after OK*, *Use original* |

- *Use reference point* is normally ticked in the Rotate and scale boxes, but **not in Mirror**. Without it the object is
  mirrored about itself, so a symmetrical shape seems not to change. Tick it with Adjust, which keeps the menu open, then
  choose the axis.
- With the reference point at a shape's corner, *Mirror > Y axis* flips it to the other side of that corner, and
  *Magnify 2* doubles it outwards from the corner.
- *Use original* counts the selection as the first copy: Step and repeat with 3 copies and X offset 30mm leaves three
  shapes in all, 30mm apart.

## Area fill (hatching)

Select a closed object, press Ctrl-F. The *Area fill* window lists Single line, Double rule, 3 of 5, 4 of 5, Solid fill
(0.2mm), Mesh 1 x 1, Diagonal 60° and Diagonal 45°, with a preview, *Scale*, *Angle* and *Indent*. Choose one, set the
values, press **Hatch**; the fill goes on the Hatching layer. *Try* previews new values†. *Add*, *Edit* and *Delete*
manage your own fills†; *Show patterns* switches between line hatches and fill patterns†; *1st Row* and *1st Col* limit
a pattern to one row or column†. The window stays until you press *Close*.

## Layers and line styles

**Layers** (toolbar): a list with tick boxes *Active* and *Visible*, and a colour for each layer. Supplied names:
Drawing_border_light, Drawing_border_heavy, Construction_1, Construction_2, Hidden_lines, Centre_lines, Hatch_boundary,
Hatching, Dimensions and notes, Light_outlines (the starting layer), Heavy_outlines, then Layer_11 onwards. Press *Set*
to apply. To rename, pick a layer, type over its name and press *Update name*. *Table* opens a layer translation table
used when merging symbols†; dropping a drawing file on the window imports its layer structure†.

The **current layer** is chosen with the button right of the layer name on the toolbar: the list ticks the current one
and greys the inactive ones.

**Line style** belongs to a layer, not to an object. The window offers six patterns (solid and five dashed or dotted
ones), the layer to change, and *Thickness* (arrows or menu: Thin, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0,
5.0mm). Press *Set*: everything on that layer changes, and so does what you draw next on it.

## Style menu

Items are greyed unless the selection holds something they apply to†: Text size (Shift-F5), Text angle (Shift-F6), Text
alignment (left F5, centre F6, right F7), Italic (Ctrl-I), Underline (Shift-Ctrl-U), Boxed (Ctrl-B), Symbol size, Symbol
angle, Dimension text size, Dimension arrow size, and 0, 1, 2 or 3 decimal places for dimensions.

## Drawing menu

| Item | Key | What it does |
|---|---|---|
| Drawing info... | Ctrl-F1 | file name, changed or not, size, scale, units, paper, selection count, date created, editing time. Escape closes it |
| Save drawing... | F3 | refused in the demo |
| Save to CADStore... | | refused |
| Save symbol... | Shift-F3 | refused |
| Save template... | Ctrl-F3 | refused |
| Drawing setup... | Shift-F10 | paper A0 to A5 or User width and height; landscape or portrait; paper colour; units mm, cm, m, in, ft, yd or your own (in microns†); scale as two numbers (2: 1 is twice full size†); origin X and Y (also set with Ctrl-O in the drawing†). Press *Set*. Greyed while the drawing is empty |
| Protection... | | password protection of a drawing, 4 to 12 characters†; greyed in the demo's blank drawing |
| Print..., Plot... | Print key | refused |

## Windows and Utilities menus

**Windows** ticks which windows show: Help (the help line and toolbar), Main tools, Object snap, Point, Line, Circle,
Arc, Text, Dimension, Enquire, Construction, Coordinates.

**Utilities**:

- **Scale view...** (F11, or the magnifier): zoom. A percentage box, buttons 33, 50, 66, 80, 100, 200, 400, 800, *Scale
  to window* and *Previous*.
- **Grid...** (Shift-Ctrl-G): Show, Dotted, major spacing and minor divisions†. Grid snap uses the minor grid†. The grid
  is not drawn when too fine for the zoom†.
- **Cursor style** (F4): Crosshair, Cross, Box, Pointer, Layer colour, User colour, Search box†.
- **Stretch groups** (ticked): lets Stretch change objects inside groups†.
- **Save defaults**: writes the current settings to `!RiscCAD.Setup.Prefs`.

**Display control** (toolbar, the button after Layers): tick boxes for *Points, Lines, Circles, Arcs, Text, Symbols,
Dimensions* (show or hide) and *Line styles, Line weights, Redraw by layer, Fast text, Text origin, Page rulers, Print
border, Crossed zero*. Press *Set*.

## Library, symbols and templates

The books button opens **Library**: folders *Electrical*, *Logic*, *Mechanical* (double-click to open), a preview with a
red `+` at the insertion point, and buttons Up, Root, Open (a Filer view†), Delete (deletes the file†), Close, Insert.
Pick a symbol (for example Mechanical > MetricNuts > PlanView > M10), press *Insert*, then click in the drawing for each
copy; Adjust ends.

**Load template...** (icon bar menu) opens ready-made drawings from `!Templates`†. **Load from CADStore...** browses
`!CADStore`† (not part of the demo).

## Program menu (icon bar)

- **About RiscCAD**: version, date, serial number (1111 in the demo), maker's address.
- **Preferences...**: below.
- **Load from CADStore...**, **Load template...**
- **Password maintenance...**†: set or clear the password that protects drawings (New, Verify, Clear).
- **Quit**. The full program refuses to quit with unsaved drawings†; do not count on a warning when closing a window.

## Preferences

Buttons: *Set* (use now), *Save* (use and keep†), *Cancel*. Sections:

- **Start up drawing**: what a new drawing is made from (`<CAD$Dir>.Default.BlankA3`); drop a drawing on it to change†.
- **Automatic save**: every 20 minutes, with prompt (greyed in the demo).
- **Toolboxes**: choose a toolbox and how many icons wide it is; *Paste toolbox*; *Keep tool windows on top*.
- **Colours**†: paper, print border, paper origin, selection box and corners, reference point, rulers, grids, selected
  objects, inactive layers.
- **Rulers**† (units, spacing, divisions), **Plotting**† (default queue), **Memory**† (symbol viewer up to 2048K, area
  fill up to 128K).
- **Miscellaneous**†: drag limit (objects redrawn while dragging), default zoom and units, nudge angle (turns text,
  symbols or a selection with Shift-F8), dynamic merge (show the clipboard or symbol while placing it), snap to visible
  layers, colour selected objects, Quickboard symbol files, library window updating, scale dimension attributes.

## Keys

From the menus and the key strip in `Docs/KeyStrip` (a Draw file)†.

| Key | Alone | With Shift | With Ctrl |
|---|---|---|---|
| F1 | line angle lock | | drawing info |
| F2 | last text | | |
| F3 | save drawing | save symbol | save template |
| F4 | cursor style | dimension text | dimension accuracy |
| F5 | left align | text or symbol size, scale | move to this layer |
| F6 | centre | rotate by | scale by drawing scale |
| F7 | right align | rotate 90° | |
| F8 | last XY | nudge | anticlockwise / clockwise arcs |
| F9 | set layer | show layer | mirror X |
| F10 | swap points | drawing setup | mirror Y |
| F11 | scale view | | mirror XY |

F12 is the usual RISC OS command line.

## Files

- Drawings are RISC OS files of type `&020`. Open one by double-clicking it. An example such as `COLUMBIA` (a space
  shuttle in coloured lines on black) opens at its own zoom. Each drawing brings its own current layer and paper colour
  (`Cassette2`, a cassette in white on black, opens on the layer "Drawing border").
- Supplied in `Drawings`: Cassette2, COLUMBIA, Demo, Demo3, Demo5, Demo7, Demo11, Demo12, Demo13, GE910, Geartray,
  SCREW, T9, Trek, WorraCar.
- Older drawings†: "This file was created on a previous version of RiscCAD and will now be converted. If saved, it will
  be incompatible with previous versions."
- **Quickboard** files† cannot be opened directly; drag them onto an open drawing window to merge them.
- DXF and Draw files need the converters, which the demo does not include.
- `Docs` holds four Draw files: key strip, main tools, lines/arcs/circles, point and dimension types.

## Traps

- **No undo anywhere.** *Clear* (Ctrl-Z) only deselects.
- **A click inside a group** (a rectangle drawn by the Rectangle tool is one) can select the group instead of what you
  clicked inside it. *Ungroup* first.
- **Closing a window discards the drawing without asking**, and the demo cannot save.
- **Set the reference point** (Ctrl + Select) before moving or copying.
- **Absolute XY stays on** and takes over later clicks. Relative and Polar offsets stay on until turned off with Adjust.
- Default sizes are tiny (radius 1mm, normal 1mm): open the settings with Menu on the toolbox icon first.
- **Line > Angle bisect crashes** at the second line with "Unknown or missing variable. (Error code 18880)". *Continue*
  does not recover: quit and restart. The drawing is lost.
- **Arc > Divide crashes** with "Not in a function. (Error code 17850)" on any arc that does not pass through its 3
  o'clock position (0°). An arc that does pass through 0°, such as a right-hand half circle from bottom to top, divides
  normally; a quarter arc from 0° to 90° crashes. Quit and restart; the drawing is lost.
