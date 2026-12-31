# Using RiscCAD 8.01 (Acorn RISC OS, 2001)

[![A toy passenger coach](pictures/risccad-8.png)](https://youtu.be/Zh_w8mYHGLU)

RiscCAD is a 2D drafting program for Acorn RISC OS computers, written by David K Buck and published on CD by APDL and
ProAction. This guide is for the full version 8.01: installing it, drawing, saving, symbols and templates, printing,
plotting, conversion to and from DXF and Draw files, and settings. The program's title line reads "RiscCAD © 1990-2000
David K Buck"; its start file calls it RiscCAD Professional, © 2001 APDL and ProAction.

There's a [film of drawing a toy passenger coach](https://youtu.be/Zh_w8mYHGLU) in it.

## What you need

- RISC OS 4 (the manual says 3.10 or later). It is a 26-bit program: on RISC OS 5 it stops with "Module 'Upcall' is not
  32-bit compatible". It runs under the RPCEmu emulator with RISC OS 4.02.
- The system variable `Wimp$Scrap` must be set (a normal desktop sets it from `!Scrap`); without it RiscCAD refuses to
  run.
- A three-button mouse. The middle button is Menu.

## The CD and installing

| On the CD | What it is |
|---|---|
| `!INSTALL` | installer |
| `USER_GUIDE`, `REF_MAN` | the manuals in HTML (`INDEX.HTM`); the User Guide has tutorials |
| `DRAWINGS` | example drawings, some used by the tutorials |
| `DOCS` | Draw files (key strip and tool charts) and the version history |
| `UTILITIES` | an archive holding `!Plotters` (with `!RiscDXF` and `!RiscDRAW` inside) and `!NetPlot`; `!ArcFS` to open it is on the CD |

1. Double-click `!INSTALL` and drag the icon from its window into the directory window where RiscCAD is to go (make a
   directory for it first). Type a name when asked and click OK. The installer shows the copy's serial number itself; no
   key or dongle is asked for.
2. Wait for "Installation complete" (a few minutes on an emulator). If a box reports that `<Obey$Dir>.!Sprites` was not
   found, click *Cancel* and let it go on.
3. It installs `!RiscCAD`, `!Drivers`, `!Library`, `!Patterns`, `!Settings` and `!Templates`. Copy the examples, the
   manuals and the utilities yourself if you want them on the hard disc.

The installer also runs on RISC OS 5, though the program does not.

## Starting

1. **Open the installed directory in a Filer window.** This lets RISC OS notice `!Library`, `!Templates` and
   `!Patterns`. Without it, saving a symbol reports "Filing system or path CADLibrary: not present. (Error code 27370)".
2. Double-click `!RiscCAD`. A bolt icon appears on the icon bar.
3. On the icon: **Select** opens a blank drawing, **Menu** opens the program menu (Info, Preferences, Load template,
   Quit), **Adjust** opens the template browser.

The blank drawing is called `Untitled1 at 100%` and is A3 landscape. A `•` after the title means it has been changed.
The toolbar, Tools and Snap windows first lie on top of one another at the top left. Drag Snap by its title to the right;
click in the drawing and drag the toolbar by the strip at its left end to the bottom. At most four drawing windows can be
open ("All drawing windows are in use. Close an existing drawing window and try again.").

## The screen

- **Drawing window.** Positions are in millimetres from the bottom left corner of the paper, X to the right, Y upwards.
- **Tools window** (one column): Point, Line, Circle, Arc, Text (`Aa`), Symbol, Dimension, Enquire (`?`), Edit, Select
  (arrow), Construction.
- **Snap window**: how a click is adjusted to an exact point.
- **Toolbar**, with the help line above it. The help line says what the next click means; the box beside it names the snap.
  Buttons: Save, Zoom, Print (Adjust: Plot), Layers, Display control, Line style, Grid, Cut, Copy, Paste, Library; then
  the current layer's name and the layer menu button.
- **Coordinates window** (*Menu > Windows > Coordinates*, titled `XY`): the pointer's X and Y. Clicking the X or Y icon
  in it changes it to distances from the last point (RX, RY), then to length and angle (Ln, An), then back.

## The three mouse buttons

- On a tool icon, **Select** switches to the construction used last in that group. **Adjust** (or Menu) opens the
  group's toolbox.
- In a toolbox, Select chooses a construction. **Menu on a toolbox icon** opens that construction's settings box.
- In the drawing, **Select** picks points and objects. **Menu** opens the main menu (Drawing, Style, Select, Transform,
  Windows, Utilities).
- **Adjust** in the drawing cancels the step in progress, and so ends a chain of lines or repeated pasting. With the
  Select tool, Adjust on an object adds it to the selection.
- A toolbox's small title-bar button turns it between horizontal and vertical.
- Toolboxes open on top of one another. Drag them apart by their titles, and read the help line to see which
  construction you really have. Untick a toolbox in *Menu > Windows* to remove it.

To set the toolboxes up once: open each from *Menu > Windows*, place it beside its tool, then press **Save** in
Preferences, which stores the window positions.

## A first drawing

A rectangular plate with a hole, one dimension and a label.

1. Click Select on the bolt icon. Press Menu over the drawing and choose **Windows > Coordinates**. Drag the Snap window
   by its title to the right-hand edge, click once in the drawing, then drag the toolbar to the bottom by the strip at its
   left end. Put the Coordinates window out of the way. Grid snap is already on, so clicks near round numbers land exactly.
2. **Plate.** Click **Adjust** on the Line tool. In the toolbox choose **Rectangle** (tenth icon of eleven). Click at
   X 40 Y 200, then at X 120 Y 250. You get four separate lines.
3. **Hole.** Drag the Line toolbox by its title to the lower part of the window. Click Adjust on the Circle tool and
   choose the first icon (cursor). Click the centre at X 80 Y 225, then a point on the circle at X 95 Y 225.
4. **A line.** In the Line toolbox choose the first icon; the help line says "Line (Cursor): Enter start of line". Click
   X 40 Y 260, then X 120 Y 260. Press **Adjust** in the drawing to stop the chain.
5. **Dimension.** Click Adjust on the Dimension tool and choose *Horizontal external* (sixth icon). Click the plate's
   two bottom corners, X 40 Y 200 and X 120 Y 200, then click at X 80 Y 185 to place the dimension line. It reads 80.
6. **Label.** Click Adjust on the Text tool and choose the first icon. **Move the pointer onto the drawing**, type
   `PLATE`, then click at X 60 Y 235.
7. **Move the hole.** Click the Select arrow in the Tools window, then click on the circle; it turns red with black
   handles. Hold **Ctrl** and click Select on its centre, X 80 Y 225: a red target marks the **reference point**. Now hold
   Select down for half a second in the drawing until the help line says "Select (Move): Enter destination point of move",
   let go, and click at X 100 Y 225. The hole's centre is now there.
8. **Delete the line.** Click on the top line, choose **Menu > Select > Delete** and confirm with *Delete*. There is no
   undo.
9. **Save.** Press **F3** (or the disc button). In the box "Save", type a full path in the path field, for example
   `HostFS::HostFS.$.D.plate`, and press Return.
10. **Quit and reopen.** The drawing window covers the icon bar: press **Shift-F12** to bring the bar to the front. Press
    Menu on the bolt icon and choose **Quit**. Later, double-click `plate` in its directory
    window (with `!RiscCAD` seen by the Filer): the drawing comes back as you saved it.

## Saving and opening

| Action | How |
|---|---|
| Save drawing | F3, disc button, or *Drawing > Save drawing...* |
| Save symbol | Shift-F3 |
| Save template | Ctrl-F3 |

- The Save box has a path field, a *Clipboard* switch (greyed when nothing has been cut or copied), *Cancel* and *Save*.
  Type a full path and press Return, or drag the file icon to a directory window in the usual RISC OS way. With
  *Clipboard* on, the clipboard is saved instead of the drawing, placed relative to the reference point.
- Saving a drawing again under its own name replaces the file at once. Saving over another existing file asks: "A drawing with this name already exists. Click on Save to replace the old file with
  the new version." *Cancel* / *Save*.
- **Closing a changed drawing asks** "Do you want to save your edited drawing ?" *Discard* / *Save*. RiscCAD will not
  quit while unsaved drawings are open.
- **Automatic save** is in Preferences (every 20 minutes, with prompt). A new drawing must have been saved once before it
  can work.
- Drawings are RISC OS files of type `&020`. Open one by double-clicking it. Each brings its own layers, current layer,
  paper colour and grid.
- A drawing from an older version is converted on loading and, once saved, cannot be read by the older version.
  RiscCAD refuses a file with a higher version number than it knows (the CD's version history).

## Symbols, templates and the library

### Inserting a symbol

The books button opens **Library**. Folders: Architect, Electrical, Flowchart, Interior, Landscape, Logic, Maps,
Mechanical, Panels (double-click to open). Buttons: *Up*, *Root*, *Open* (shows the folder as a Filer window), *Delete*
(deletes the file, after asking), *Close*, *Insert*. Click a name to see it, with a red `+` at its insertion point and
the display scale. Press **Insert**, click in the drawing for each copy, and press Adjust to stop. Adjust on *Insert*
also closes the window. You can also drag a name from the list onto the drawing. An inserted symbol is
a group.

The **Symbol** tool in the Tools window places symbols.

### Making a symbol

1. Draw it and group it (a group is easier to pick up later).
2. Select it and **set the reference point** (Ctrl + Select) where its insertion point should be, then Copy (Ctrl-C).
3. Press Shift-F3. The box "Save symbol" shows the library folder (`$` is the top) and the name `Symbol`. Type a name and
   **click Save** (Return may not do it). Click in the name field before typing; Ctrl-U empties it. *Clipboard* is ticked
   after a Copy, so what was copied is saved. The red `+` in the Library preview then sits at your reference point, and
   each insert puts that point where you click.

The file goes into `!Library.Root` (or the folder open in the Library window) as an ordinary `&020` file.
**Trap:** if the reference point was never set, the symbol's insertion point is the paper's bottom left corner, and
inserted copies land far from where you click. New library folders are made with the small folder icon in the Library
window. The *Quickboard* preference saves clipboard files without the drawing header: smaller, but they can
only be merged into a drawing, not opened.

### Templates

Ctrl-F3 opens "Save template" (name `Template`); the file goes into `!Templates.Root`. **Load template...** on the icon
bar menu opens the browser "Templates", with the supplied folders *Blanks* and *Borders*, your own templates, and buttons
*Up, Root, Open, Delete, Close, Load*. A loaded template is an untitled drawing, so the original is not overwritten. Do not save templates with *Quickboard* on. A part saved as a template from the clipboard (a company
logo, say) can be dragged from the browser onto a drawing.

## Snaps

Click an icon in the Snap window. The letter printed on a button is its key. The buttons, top to bottom:

| Snap | A click gives |
|---|---|
| None (`+`) | exactly where the pointer is |
| Grid (G, on at start) | the nearest minor grid point |
| Point (P) | the nearest point object |
| End (E) | the nearest end or node of an object |
| Centre (C) | the centre of a circle or arc; click on its circumference |
| Quad (Q) | the nearest quadrant point; Menu on the button changes the angle |
| Mid line (M) | the middle of the nearest line |
| Distance on line (D) | a point a set distance along the line from the end nearest the click; Menu sets it |
| Distance round arc (A) | a point a set angle or distance round a circle or arc; Menu sets it |
| Intersection (I) | the nearest crossing of two objects |
| Absolute XY (X) | typed coordinates |
| Relative XY | adds an X and Y offset to another snap |
| Polar XY | adds a distance and angle to another snap |

**Typing a coordinate.** Menu on the Absolute XY button, enter X and Y (the Down arrow moves to Y), press Return,
**then click anywhere in the drawing**. The snap stays on, so every later click, including one meant to pick an object,
is taken at that position until you choose another snap.

**Offsets.** Menu on Relative XY or Polar XY opens a box for the values and switches the offset on. Choosing another
snap does not remove it; **Adjust** on the offset's button does.

## Drawing tools

### Point

Toolbox: at cursor; mid point between two positions; corner (X of the first pick, Y of the second);
intersection of two lines, of a line and a circle, of two circles; and a button choosing the layer for new points.

### Line

Eleven constructions, in toolbox order. After the first click of a plain line each further click continues the chain;
Adjust ends it.

| Icon | Clicks | Settings (Menu on the icon) |
|---|---|---|
| Cursor | start, end | |
| Fixed line | a line of fixed length and angle; can lock the angle to multiples | length, angle |
| Perpendicular | original line, then position | |
| Tangent | start point, approximate position on circle | |
| Tangent to 2 circles | near the wanted tangent point on each circle | |
| Normal to circle/arc | circle, then position | length (1mm, a tiny tick) |
| Divide | a line: puts point objects along it | number of parts |
| Parallel | original line, then the side wanted | distance |
| Angle bisect | first line, second line | |
| Rectangle | first corner, opposite corner. Makes **four separate lines** | by corners, centre, three corners or fixed size; can group |
| Polygon | centre, then a corner. Makes a **group**, six sides by default | across flats, corners or side; radius; sides |

### Circle

Nine icons: cursor (centre, point on circle); 2 points (opposite ends of a diameter); 3 points; fixed radius; fixed
diameter; divide (puts points round a circle); parallel circle; same size as an existing circle or arc; centre mark
(draws centre lines). Menu on an icon sets its value. The defaults are tiny, so set them first.

### Arc

Arcs run anticlockwise from start to end; Ctrl-F8 swaps the direction.

| Icon | Clicks | Settings |
|---|---|---|
| Cursor | centre, start, end | |
| Start, end, centre | three points that give the arc | |
| Start, centre, end | three points that give the arc | |
| Fixed angle | centre, start | angle (0 at first: set it) |
| Fixed radius | centre, start angle, end angle | radius |
| Fixed angle and radius | centre, start angle | both |
| Divide | an arc: point objects along it | number |
| Parallel | original arc, then a place | distance |

### Text

- **Cursor** (first icon): with the pointer over the drawing, type the text, then click where it goes ("Text (Cursor):
  Type text then enter point"). Keys typed with the pointer elsewhere are lost. Default size 2 mm.
- **Scaled** fits text between two picked positions; **Rotated** turns it to a picked direction.
- **Text generation**: numbered text with leading, trailing, start value, increment and number of copies.
- The other two icons choose the layer for new text and open the text entry box.
- **Ctrl-T** opens the text entry box: justification, italic, underlined, boxed, and buttons for special characters such
  as ° ± ² ½ Ø. **F2** repeats the last text.

### Dimension

The toolbox `Dims` has 23 icons, in this order: linear internal, linear external, linear external left, linear
external right, horizontal internal, horizontal external, vertical internal, vertical external, diameter internal,
diameter external (four kinds), radius internal, radius external (four kinds), pointer styles 1 to 4 (one arrowhead; two;
arrowhead with bubble text; two lines with bubble text), and the dimension style box.

Linear, horizontal and vertical: pick the first point, the second point, then where the dimension line goes. Linear
follows the slope of the two points.

**Dimension style** (Ctrl-D): leading and trailing text, text size, arrow size, decimal places, alignment, boxed, and a
typed value that replaces the measured one. Shift-F4 and Ctrl-F4 cycle the dimension text and accuracy.

### Enquire

*Distance* (two points: start, end, length, angle), *Object* (type, position, size, layer) and *Perimeter* of a chosen
boundary.

## Changing what is drawn

### Edit tool

Pick an object and it follows the cursor as if being drawn again; Select puts it back, **Adjust deletes it**.
Menu on the Edit icon limits it to one kind. F10 moves to the object's other points; F8 puts it back where it was.
It cannot edit objects inside groups, and picks a circle at its 3 o'clock point; text is picked at the point where it was
placed.

### Construction tools

Adjust or Menu on the Construction icon opens the toolbox; Menu on a tool in it opens its settings.

| Tool | What it does |
|---|---|
| Stretch | two corners of a box, a reference point, a destination: nodes inside the box move, so joined lines stay joined. Objects in groups only if *Utilities > Stretch groups* is ticked |
| Break | cuts a line, circle or arc at a picked point (a circle becomes an arc with a 1° gap). *Points only* just places a point. Not in groups |
| Trim | changes the length of a line, the size of a circle or arc, by a set value (negative shortens) or dynamically; then accept or reject. Not in groups |
| Fillet | line/line, line/circle (line first), circle/circle; pick both, move to the wanted fillet, click. *Trim lines* and *Full circle* switches. On RISC OS 4.02 a fillet between two lines draws no arc, and with *Trim lines* on, both lines run off to the corner of the paper. Leave the corner open and draw a quarter circle with the Arc tool instead |
| Chamfer | pick each line at the end to be chamfered, then the position. *Trim lines* switch |
| Join | pick two lines at the ends that are to meet. Not in groups |

## Selecting, moving, copying

Click the Select arrow (again to turn selecting off). Select picks one object, Adjust adds more. Selected objects get
black handles and turn red. A click inside a group's outline can pick the group. The *Select* menu:

| Item | Key | Notes |
|---|---|---|
| Select all | Ctrl-A | |
| Window | Ctrl-W | two corners of a box round the objects |
| Clear | Ctrl-Z | deselects. It is **not** undo |
| Cut / Copy | Ctrl-X / Ctrl-C | set the reference point first |
| Paste | Ctrl-V | |
| Delete | Ctrl-K | "About to delete ALL selected objects. This operation cannot be undone. Are you sure ?" *Cancel* / *Delete* |
| Move by | | slide right off the menu entry for a box with *X* and *Y* (mm), *Cancel*, *OK*. The Down arrow goes to Y, Return is OK. Positive is right and up: X 20, Y -20 moves 20 mm right and 20 mm down |
| Group / Ungroup | Ctrl-G / Ctrl-U | Ungroup goes one level and leaves the parts selected |
| Pull onto grid | | single objects only, not those in groups |
| Move to layer | | active layers only |
| Area fill... | Ctrl-F | hatching, below |

The single-letter Ctrl keys above work only while the Select tool is on, with the pointer over the drawing.
After opening a drawing from the Filer, click in it once before choosing a tool.

### The reference point

Moving, copying and most transforms work relative to one marked point. **It starts at the paper's bottom left corner
(0,0).** If you move without setting it, the objects jump by the whole distance from the corner to the place you click,
and there is no undo.

- **Set it:** with the Select tool on, **Ctrl + click Select**. The current snap applies. A red target shows it.
- It stays where you put it, even after the objects move away. Set it again before the next job.

**Move:** select, set the reference point, hold Select down for a moment until "Select (Move): Enter destination point of
move" appears, release, and click where the reference point should go.

**Copy:** select, set the reference point, Copy, then Paste. Each click places a copy with the reference point's position
at the click; Adjust ends. If *Paste toolbox* is on in Preferences, Menu while pasting opens a toolbox to rotate, mirror
and scale what is being placed.

## Transform menu

Available when something is selected.

| Item | Box |
|---|---|
| Mirror | X axis, Y axis, XY axis, *Use reference point* |
| Rotate | angle, anticlockwise (negative is clockwise); *Use reference point* |
| X scale, Y scale, Magnify | factor; *Use reference point* |
| Polar array | number of copies, angle between; *Pick circle after OK*, *Keep upright*, *Full circle*, *Use original* |
| Rectangular array | Rows, Columns, Column offset (X), Row offset (Y); *Select offset after OK*, *Place box after OK*, *Centre objects*, *Use original*. The Down arrow moves between fields |
| Step and repeat | X and Y offset, number of copies; *Select offset after OK*, *Place line after OK*, *Use original* |

- Without *Use reference point* each object (a group as a whole) is mirrored, turned or scaled about **its own centre**,
  so a symmetrical shape seems not to change.
- Mirroring does not reverse text or symbols; scaling does not resize them, though inside a group their positions move.
  Circles stay circles: X scale scales them both ways and Y scale leaves them alone.
- *Use original* counts the selection as the first copy. Without it, an array puts an extra copy on top of the original.
- Ctrl-F9, Ctrl-F10 and Ctrl-F11 mirror about X, Y and XY. Ctrl-F10 flips each object left to right about its own centre.
  Shift-F7 rotates by 90°, Shift-F8 by the nudge angle. On a selection, Shift-F5 opens "Scale by" and Shift-F6
  "Rotate by", each with *Use reference point*.
- A 3 by 4 rectangular array with 20 mm offsets turns one circle into twelve.

## Hatching (Area fill)

The fill goes into a **group** that encloses the area, with any islands inside the same group. The Rectangle
tool makes four loose lines, so group them first. A circle drawn inside but left out of the group is hatched over.

1. With the Select tool, click one side of the rectangle, Adjust-click the other three, and press Ctrl-G.
2. Press **Ctrl-F**. The window *Area fill* opens with the hatch folders *Mesh* and *Standard*.
3. Double-click *Standard*: Single line, Double rule, 3 of 5, 4 of 5, Solid fill (0.2mm), Solid fill (0.5mm).
4. Click a hatch. It is previewed, and *Scale* and *Angle* are filled in (Double rule: 5 and 45°).
5. Click **OK**. The window closes and the hatch is drawn. It is saved with the drawing.

The window also has *Indent* (the gap between fill and boundary, 0.2mm), *Try* (preview new values), *Up*, *Add*, *Edit*,
*Delete*, *Show patterns* and *Close*. Escape stops a long fill; hatches turn to any angle, patterns only by 90°; *Add*
with a group selected saves the group as a new fill, with the reference point as its origin and a name of up to 10
characters.

**Screen size:** on a 1024x768 screen this window can open with its list and title bar above the top of the screen, out
of reach. A 1280x1024 screen mode shows all of it.

## Layers and line styles

**Layers** (toolbar button, Shift-F9): the window "Layers for 'NAME'" lists each layer with *Active* and *Visible* ticks and
a colour. Supplied names: Drawing_border_light, Drawing_border_heavy, Construction_1, Construction_2, Hidden_lines,
Centre_lines, Hatch_boundary, Hatching, Dimensions and notes, Light_outlines (the starting layer), Heavy_outlines, then
Layer_11 to Layer_31. **To change a layer's colour, click its colour field**: each click of Select steps to the next of the
16 desktop colours (Adjust works too). To rename, pick a layer, type over its name and press *Update name*. *Table* opens a layer
translation table used when merging. Press *Set* to apply.

The **current layer** is chosen with the button right of the layer name on the toolbar.

**Line style and thickness belong to a layer, not to an object** (toolbar button or Ctrl-Shift-L). The window "Line style
for 'NAME'" has six patterns (solid and dashed or dotted ones), the layer, *Thickness*, *Cancel* and *Set*. Thickness is
set with the arrows (0 to 5.0mm in 0.1mm steps, 0 being a single thin line) or from the menu: Thin, 0.2, 0.3, 0.5,
0.7, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0mm. Light_outlines starts at 0.3mm. *Set* changes everything on that layer and what
you draw there next. It shows on screen while *Line styles* and *Line weights* are ticked in Display control, as they are
at first.

## Display control, grid, view and drawing setup

- **Display control** (toolbar, after Layers; Ctrl-Shift-H): show or hide Points, Lines, Circles, Arcs, Text, Symbols,
  Dimensions, and switches *Line styles, Line weights, Redraw by layer, Fast text, Text origin, Page rulers, Print border,
  Crossed zero*. Then *Cancel* or *Set*.
- **Page rulers** (Ctrl-Shift-P): Menu on a ruler sets units, spacing and divisions; stored with the drawing.
- **Scale view** (F11 or the magnifier): a percentage, preset buttons, *Scale to window*, *Previous* (Ctrl-P). Shift and
  drag Select in the drawing draws a zoom box: left to right zooms in, right to left out.
- **Grid** (Ctrl-Shift-G, or Menu on the grid button; Select on it toggles the grid): major spacing, divisions, *Dotted*.
  Grid snap uses the minor points. Stored with each drawing.
- **Cursor style** (F4): small cross, crosshair, box or pointer; *Search box* shows the snap range.
- **Drawing setup** (Shift-F10): paper A0 to A5 or *User* width and height, orientation, paper colour, units (including
  your own, in microns), drawing scale and origin. Ctrl-O puts the origin at the nearest snap position. Objects
  off the paper (an inserted symbol can land there) are kept but cannot be reached, not even by *Select all*; make the
  paper larger to get at them.
- **Drawing info** (Ctrl-F1): the window "About this drawing": Filename, Modified, Size, Scale, Units, Paper size,
  Selection, Size, Created, Editing.

## Style menu

With nothing selected it offers defaults such as *Dimension style*; with a selection, Text size, Text angle, Alignment,
Italic (Ctrl-I), Underline (Shift-Ctrl-U), Boxed (Ctrl-B), Symbol size, Symbol angle, and dimension text, arrow size and
decimal places. The box "Text size" starts at 2 (mm), "Text angle" at 0 (degrees); both have *Cancel* and *OK*.

## Printing

Printing goes through a RISC OS printer driver (load `!Printers` first), from the print button, *Drawing > Print...* or
the Print key.

- The print looks like the screen, so display switches such as line weights affect it. The paper is taken to be white.
- Options: *Monochrome* (all black), *Print grid*, *Centre image*, *Sideways* (turn by 90°), *No clipping*, *Tile image*
  (spread over several sheets, with *Overlap*, a page range, crop marks and tile numbers). To get A3 on A4, scale 70% and
  choose Sideways.

## Plotting

Plotting writes through a RiscCAD **output driver**, a text script, to a plotter or a file.

1. Open the box: **Adjust** on the printer button, or *Drawing > Plot...*. Its title is the driver, at first
   "CalComp 5624 inkjet" (which writes HPGL).
2. To change driver, click *Drivers* and drag a driver file onto the upper part of the box ("Plotter driver for DXF
   loaded.").
3. *Pen usage*: layer, pen number, speed, *Use pen 1 only*, *Thick lines*. Up to 8 pens; pen 0 leaves a layer out. *Plot position*: *Scale plot by*, *X offset*, *Y offset* (mm), *Centre plot*.
4. *Output*: Parallel, Serial, File, Queue, Immediate. For a file choose **File**, then **click the menu button beside the
   field**; in the box "Plot" type a full path and press Return. The field itself takes no typing: keys go into *Scale
   plot by*, which can then read 0.
5. *Plot*. A window "Plotting to file" shows vectors, bytes, lines, time and layer; close it. Escape stops a plot.

*Scan* shows the plot's extents and the pens needed; *Output as screen* sets the pens from the visible layers.

| Driver folder in `!Drivers` | Drivers | Writes |
|---|---|---|
| Misc | DXF, DXF_E (exploded) | DXF with LINE entities in mm; layer names are the layer numbers |
| Misc | CSV ("Point to CSV") | point objects only: a drawing without points gives nothing |
| Misc | Lister ("Object Lister") | a text list such as "Line from x,y to x,y" in mm |
| HPGL | DXY1300, DXY1300T, DraftPro, DraftProT | HPGL plotters |
| Graphtec | MP3x00 | Graphtec plotters |

**Plot settings**: `!Settings` holds small text files giving each layer's pen and speed, centring, offsets,
scale and pen thicknesses; their names appear in the Plot box. With `edit :0` only scale and offsets can then be changed.
**Plot queues**: folders inside `!Plotters` (see it in the Filer before starting RiscCAD), emptied to a plotter
by `!NetPlot`.

## DXF files: !RiscDXF

Dragging a DXF file onto RiscCAD does not convert it. Open the CD's `UTILITIES` archive with `!ArcFS`, copy out
`!Plotters`, and run `!RiscDXF` inside it (version 1.60).

Window "Set source and destination files": *Source*, *Destination*, *Scale* (1.000), *Millimetres* / *Inches*, *Explode
text*, *Explode symbols*, *Quit*, *Start*.

1. Drag a RiscCAD drawing (to make DXF) or a DXF file (to make a drawing) onto *Source*.
2. **Drag the Destination icon into a directory window** until it says "Ready to start". A typed path alone gives "No
   destination file".
3. Press *Start*.

Both directions work: a hexagon sent out and brought back was exact (its lines came back on layer 9).

- DXF files must have filetype `&DEA`; change files that arrive as DOS files.
- *Explode text* turns text into lines; *Explode symbols* replaces block references by their lines. Switch both on for
  Draw's DXF import. Output is always in millimetres; *Inches* applies to reading.
- Dimensions are written as their parts; DIMENSION entities are ignored on reading, polylines become straight lines, line
  styles and weights are not read, filled shapes lose their fill, and spaces are dropped from layer names.
- Dragging a directory onto *Source* converts every file in it (not subdirectories) and **overwrites** files of the same
  name without asking.

## Draw files: !RiscDRAW

`!RiscDRAW` (1.00, also inside `!Plotters`) converts **Draw to RiscCAD only**, worked the same way: drag the Draw file to
*Source*, the Destination icon to a directory, *Start*. A rectangle and a text came through, on layer 0. *Smoother
curves* splits Bézier curves into more lines. Only lines and ordinary text are converted; curves become lines, grouping
is lost, and rotated or scaled text is skipped unless first turned into a path in `!Draw`. A directory as source is
converted as a batch, overwriting without asking.

To get a drawing into `!Draw`, export DXF with both explode switches on, or print to file.

## Preferences and settings

**Preferences** (icon bar menu). Buttons: *Set* (use now), *Save* (use and keep, with window positions), *Cancel*.
Scroll the window for the sections:

- **Start up drawing**: what a new drawing is made from (`<CAD$Dir>.Default.BlankA3`); drop a drawing on it to change.
- **Automatic save**: every 20 minutes, *with prompt*.
- **Toolboxes**: each toolbox's width in icons; *Paste toolbox*.
- The rest: colours; ruler defaults; default plot queue; memory for the library and area fill windows (applies
  at the next start); drag limit (objects redrawn while dragging: 0 none, 1 an outline); default zoom and units; nudge
  angle; dynamic merge; snap to visible layers; colour selected objects and inactive layers; Quickboard; library window
  updating; scale dimension attributes; keep tool windows on top.

***Utilities > Save defaults*** stores the values set in toolboxes and dialogue boxes, but not the Preferences values or
window positions.

## Keys

| Key | Alone | With Shift | With Ctrl |
|---|---|---|---|
| F1 | line angle lock | | drawing info |
| F2 | repeat last text | | |
| F3 | save drawing | save symbol | save template |
| F4 | cursor style | cycle dimension text | cycle dimension accuracy |
| F5 | left align | size or scale | symbol to current layer |
| F6 | centre | angle or rotate | scale symbol by drawing scale |
| F7 | right align | rotate 90° | |
| F8 | last XY | nudge | swap arc direction |
| F9 | use layer | layer box | mirror X |
| F10 | swap points | drawing setup | mirror Y |
| F11 | scale view | | mirror XY |

Ctrl with: A select all, B boxed, C copy, D dimension style, E edit, F area fill, G group, I italic, K delete, O set
origin, P previous zoom, Q enquire, R redraw, S select on/off, T text box, U ungroup, V paste at cursor, W window, X cut,
Z clear. With Ctrl-Shift: G grid, H display control, L line style, O print borders, P page rulers.

## Traps

- **No undo anywhere.** *Clear* (Ctrl-Z) only deselects.
- **Set the reference point** (Ctrl + Select) before moving, copying or making a symbol.
- **See `!Library`, `!Templates` and `!Patterns` in a Filer window** before using them.
- Keys go to the window that has the caret: click in the drawing first and keep the pointer over it.
- An error box blocks everything until you press *Continue*.
- The plot file name field cannot be typed into: use the button beside it.
- Absolute XY stays on and takes over later clicks.

## 8.01 and the later 8f demonstration

A demonstration copy marked "8f Demo" (dated 3rd March 2005) shows the same program with saving, printing and plotting
disabled and without the converters and utilities. Besides that, compared with 8.01:

| | 8.01 | 8f demo |
|---|---|---|
| Tools window | one column, with a Symbol tool | two columns, no Symbol tool |
| Line toolbox | 11 icons | 12, with Chamfer |
| Rectangle tool | four separate lines | one group |
| Fillet and Chamfer | in the Construction toolbox | in the Arc and Line toolboxes |
| Help line | "(Cursor)", "Enter ..." | "(At cursor)", "Pick ..." |
| Closing a changed drawing | asks | discards silently |
| Area fill button | *OK* | *Hatch* |
| Library folders | nine | three |

In 8f, *Line > Angle bisect* and *Arc > Divide* can crash the program and lose the drawing: save before using either.
