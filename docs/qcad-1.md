# Using QCad 1.4.7 (Linux, 2001)

[![A pair of ice tongs](pictures/qcad-1.png)](https://youtu.be/zeMN2jSPQy8)

QCad 1.4.7 is a small 2D drafting program by Andrew Mustun (RibbonSoft). Its About box reads "Version: 1.4.7, Released: 24/Mar/2001". The bundled manual also credits, among others, Jan Van Sweevelt (DGN support), Gerald Pichler (measuring, dimension panel, layer attributes), Giovanni Dicanio (expression input), Eugene Osintsev (translations support), Milos Cempirek (DXF input), Guenter Szolderits (area measuring), Dennis J Houy (break between two points) and Markus Mohr (part libraries).

This page is about version 1.4.7 only. Later QCad versions work very differently.

The program comes with an HTML manual (in `/usr/share/doc/qcad/html/en/` in the Debian package).

There's a [film of drawing a pair of ice tongs](https://youtu.be/zeMN2jSPQy8) in it.

## Running it today

The Debian 3.0 "woody" i386 package `qcad_1.4.7-2` runs with woody's own libraries (glibc 2.2.5, Qt 2.3.1, libstdc++ 2.10, X libraries), for example in a woody chroot or virtual machine with an X display. The old packages are on archive.debian.org. It asks for no serial number or key. The manual says there are also Windows 95/98/NT versions.

The first start shows **Initial Setup Dialog**: choose Language and Unit (for new drawings) and press Ok. Settings are kept in `~/.qcad/qcad.conf` (edit it only while QCad is closed).

## The screen

- **Menu bar:** File, Edit, Zoom, View, Options, Documents, Help.
- **Top toolbar:** new, open, save, print preview, print, zoom buttons, cut, copy, paste, undo, redo, grid, layer list, library browser, then three lists for **colour**, **line width** and **line style**.
- **Left tool palette,** two columns. The main level is: Points | Lines, Arcs | Circles, Text | Dimensions, Hatches | Measure, Select | Edit. Clicking a group replaces the palette with that group's tools.
- **Drawing area:** shows the page outline, the zero point (red mark, bottom left of the page at first) and a grid. The grid spacing is printed at the bottom right.
- **Right side:** the Layer List, and the Library browser when shown.
- **Status bar:** left, the pointer position (Abs: and Rel:); middle, what the left and right mouse buttons will do now; right, the name of the tool. Read the middle box: it tells you what to click next.

## Rules that matter

1. **The right mouse button goes back one step:** it ends a chain of lines, then leaves the tool, then returns to the main palette. The manual says Escape does the same, but the right button is the dependable one.
2. Dragging does not move objects. You work by choosing a tool and then clicking points.
3. When a tool asks for a point, the palette changes to the **snap** buttons. The chosen snap stays selected for later tools.
4. **Typed coordinates are placed by a click.** With the X/Y snap, type the values, then click anywhere on the drawing. The place you click is ignored; the typed point is used.
5. When you start another tool, press the X/Y button again to get its input boxes back.
6. Input boxes accept expressions such as `2.5/2` or `sin(15)*4`, and `pi` and `e`.

## A first drawing

A 100 x 60 plate with a hole, two dimensions and a label (millimetres, A4).

1. Lines group, **rectangle** tool. Press the **X/Y** snap button. A box with "X pos.", "Y pos." and abs/rel appears at the top left.
2. Type 20 and 20, then click on the drawing. Type 120 and 80 and click again. Right-click until you are back at the main palette.
3. Circles group, **centre and radius**. Type 15 in "Radius:". Press X/Y, type 70 and 50, click. Go back.
4. Dimensions group, **horizontal**. Press the **endpoints** snap, click the rectangle's bottom left corner, then its bottom right corner. Press the **free** snap and click below the rectangle to place the dimension line. It reads 100. Go back.
5. Dimensions group, **radius**. Click the circle. Press the free snap, click where the label should go, then click the end of the dimension line. It reads R15. Go back.
6. **Text** tool. In the dialog type PLATE in the text box, press Ok, then click above the plate. Go back.
7. Ctrl+S, type `plate.dxf`, Enter. Ctrl+Q quits. Start QCad again, Ctrl+O, type `plate.dxf`, Enter.

## File menu

| Entry | Key | What it does |
|---|---|---|
| New | Ctrl+N | New empty "Document n". QCad already makes one at startup. |
| Open | Ctrl+O | Loads DXF, HPGL (`*.plt *.hpgl *.inc`), MicroStation DGN, font `*.cxf`. DGN support is beta. |
| Add | | Adds a file into the current drawing. |
| Save | Ctrl+S | Asks for a name the first time, then overwrites without asking. |
| Save As | | File types: Drawing Exchange `*.dxf`, EPS, Font `*.cxf`. An existing name gets "The file '...' does already exist! Do you wish to overwrite it?" |
| Setup printer... | | Printer settings. |
| Print Preview | | Shows the page as it will print. Choose it again to return. |
| Print... | Ctrl+P | To a printer or to a PostScript file. |
| Close input file | Ctrl+W | Closes the current drawing. |
| Quit | Ctrl+Q | |

Recently used files are listed under Quit. Closing a changed drawing asks "... has been modified but not saved! - Save now?" (Yes, No, Cancel). Saving clears the undo history.

## Edit, Zoom, View, Options, Documents, Help

**Edit:** Undo, Redo, Copy (Ctrl+C), Cut (Ctrl+X), Paste (Ctrl+V). The manual: at least 200 undo steps; adding, removing and renaming layers cannot be undone. The clipboard works between QCad drawings only, not with other programs; to copy, select the objects and give a reference point, and on paste click where that point goes.

**Zoom**:

| Entry | Key | What it does |
|---|---|---|
| Redraw | R | Repaints the screen. |
| Autozoom | A | Shows all objects. |
| Zoom to page | | Shows the whole page. |
| Increase / Decrease | + / - | Zoom by a factor of 1.5. |
| Window | W | Press at one corner, drag to the other, release. |
| Pan zoom | Shift+P | Click the new centre of the view. |
| Tagged | | Zooms to the selected objects. |
| Zoom 1:x | | Shows the drawing at 1:1 or the drawing scale. |

**View:** Show/hide Layerlist, Show/hide library browser, Show/hide grid.

**Options:** General Preferences (defaults for the program and new drawings) and Current drawing settings (only the drawing on screen).

**Documents:** the list of open drawings; pick one to switch to it.

**Help:** About..., and Manual (F1), which starts the web browser named in the preferences (`netscape` by default).

## Snap buttons

In palette order, left to right and top to bottom. The hot keys are from the manual.

| Snap | Key | What you get |
|---|---|---|
| Free | F | Exactly where you click. |
| Grid | G | The nearest grid point. |
| Endpoints | E | The nearest end of an object. |
| Centre | C | The centre of a circle or arc. |
| Middle | M | The middle of a line. |
| Intersection (automatic) | X | A visible crossing. |
| Intersection | | Click the two objects. It also finds crossings that lie beyond their ends. |
| Distance | D | A point a given distance from an end: set "Distance:", then click near that end. |
| On object | L | The closest point on an object. |
| X/Y | K | Typed coordinates: "X pos.", "Y pos.", Mode abs or rel. |
| Angle/radius | | Polar input: "Angle:", "Radius:", Mode abs or rel. Angles run counter-clockwise from the X axis. |

A small red circle shows the point you will get. **rel** measures from the relative zero, which moves to the last point you used. So to draw a line 50 long at 30 degrees: give the start point, choose angle/radius, choose rel, type 30 and 50, click.

## Drawing tools

### Points
One tool: click to place single points.

### Lines
In palette order:

1. **Two points.** Click start and end. It goes on from the last end ("Next point") until you right-click.
2. **Angle.** Set "Angle:" (starts at 45) and click a position. The line runs to the edges of the window; trim it afterwards.
3. **Horizontal** and 4. **vertical.** Click a position. These also run to the window edges.
5. **Rectangle.** Click two opposite corners. It makes four ordinary lines.
6. **Parallel.** Set "Distance:" (starts at 10) and click a line near the side you want. Works for arcs and circles too.
7. **Bisector.** Set "Length:" (starts at 50), click two lines. The bisector goes to the side where you clicked.
8. **Tangent from a point to a circle.** Give the point, then click the circle or arc near the side wanted.
9. **Tangent between two circles.** Click both; of the four possible tangents you get the one nearest your second click.
10. **Orthogonal.** Click a base element, then a position: a line at right angles to it.
11. **Relative angle.** Set "Angle:" (starts at 90), click the base element, then a position.

### Arcs
- **Centre, point, angles:** click the centre, a point giving the radius, a point towards the start, a point towards the end. The panel has Direction buttons for counter-clockwise or clockwise.
- **Three points:** start, a point on the arc, end.
- **Parallel:** set the distance and click an arc or line.

### Circles
- **Centre and radius:** type "Radius:", click each centre.
- **Centre and point:** click the centre, then a point on the circle.
- **Three points:** click three points on the circle.

### Text
The tool opens a dialog:

- **Proportional** (ticked at first): spacing follows the text height, and Letter spacing, Word spacing and Line distance are greyed.
- **Textheight** (10), **Letter spacing** (2), **Word spacing** (6), **Line distance** (14).
- **Angle** and **Radius** (radius for curved text).
- **Fixed width:** equal letter widths, for tables; use the courier font.
- **Alignment:** left, centre, right. **Shape:** straight, arched up, arched down.
- **Font:** Normal (default), and others including romans, cursive, courier and cyrillic (files in `/usr/share/qcad/fonts`).
- The text box, with buttons for new, open a text file, save to a text file, cut, copy, paste.

Press Ok and click the position. Special characters: Ctrl+Shift+D degree, Ctrl+Shift+O diameter, Ctrl+Shift+U micro, Ctrl+Shift++ plus/minus, Ctrl+Shift+: divide.

Traps: the dialog **remembers Angle, Radius and Shape** from the last time, so check them or a new label comes out tilted or curved. The Normal font draws nothing for é and %, and the romans font nothing for micro, plus/minus and divide, although the characters are kept in the file.

### Dimensions
A panel at the top left has a diameter-sign box, a label field and upper and lower tolerance fields. Leave the label empty to show the measured value.

| Tool | Clicks |
|---|---|
| Aligned | Two points, then the position of the dimension line (parallel to the two points). |
| Horizontal / Vertical | The same, measuring X or Y only. |
| Angle | Two lines (counter-clockwise order), the arc position, then where the first and the second extension line start ("Shorten 1st leg", "2nd leg"). |
| Diameter | A circle, "Set position", "Set dimension line". |
| Radius | A circle or arc, the label position, the end of the dimension line. |
| Arrow | Tail, then head. An arrow without text. |

Trim, stretch and other edits are meant to keep dimensions up to date when you stretch them together with the part.

### Hatches
1. Choose the tool; the selection palette appears.
2. Select the lines, arcs and circles that bound the area (for example with Select all), then press the big button under the palette.
3. In "Create hatchings" choose a pattern (0, 135, 45, 90, arcs, concrete, honeycomb, plastic, sand) and a factor (1.0).

A closed shape inside another is left unhatched as an island. The outlines must be connected end to end; boundaries that only cross each other do not work, so cut them at the crossings first.

### Measure
Results appear at the right of the status bar.

- **Two points:** for example "dx = 100  dist = 116.619  dy = 60".
- **Line and point**, **two parallel lines**, **angle between two lines**.
- **Coordinates:** click an object to see its coordinates in a dialog; changing them there edits the object.
- **Area and circumference:** click the edges of a polygon one by one; an open outline is closed for you.

## Selecting

Selected objects turn red. The tools, in palette order:

1. Deselect all (Shift+S)
2. Select all (S)
3. Single: click to select or deselect
4. Contour: a whole connected outline
5. Deselect window and 6. Select window: two corners; only objects completely inside count
7. Deselect crossing and 8. Select crossing: draw a line; everything it cuts counts
9. Invert
10. Layer: click an object to take its whole layer
11. Doubles: selects the second copy of objects drawn twice, so you can delete them

## Editing

For tools that work on a selection: choose the tool, select the objects, press the **big button under the selection palette** (or key O), then give the points. A dialog usually follows.

In the dialogs, **Number of copies (n)** means: 0 changes the originals; 1 keeps the originals and makes one changed copy; more makes a series. **The default is 1**, so set 0 if you only want to move, rotate or scale.

The tools, in palette order:

| Tool | Steps | Dialog and options |
|---|---|---|
| Move / Copy | Reference point, target point | "Number of copies (n):" (1). An "Angle:" box at the top left also rotates. |
| Rotate | Centre | "Angle:" (30, counter-clockwise), copies (1) |
| Scale | Reference point | "Factor:" (1.5), copies (1) |
| Mirror | Two points of the mirror axis | "Copies (0/1):" (1) |
| Move and rotate | Reference point of the move, reference point of the rotation, target | "Angle:" (0), copies (1). Each further copy is turned by one more angle step. |
| Rotate around two centres | First centre, second centre | "Angle a", "Angle b" (0), copies (1). Angle a turns about the first centre; angle b about the second, which travels with the first rotation. With b = -a, copies go round a circle without turning. |
| Trim | The object to trim, on the part to keep; then the object to trim to | Shift+T |
| Trim two | The first, then the second, each on the part to keep | Both end at their crossing. |
| Trim by amount | Set "Amount:", click near the end to change | Positive lengthens, negative shortens. |
| Divide | The object, then the dividing point | The point must lie on the object: use an exact snap. A free click slightly off it does nothing. |
| Cut out | The object, then two points on it | The piece between them is removed. The status bar also calls this "Divide". |
| Stretch | Two corners of a range, reference point, target | Only the end points inside the range move. |
| Bevel | Two lines or arcs, on the parts to keep | "Dist. 1", "Dist. 2" (10), Trimming on or off |
| Round | Two objects, then "Set rounding": click near the rounding you want | "Radius:" (10), Trimming on or off. Circles can be rounded to but are not trimmed. |
| Edit text | Click a text | The text dialog opens filled in. |
| Text to objects | Select texts, press the big button | Each text becomes lines and arcs and can no longer be edited as text. Use it before sending a DXF to a program that shows QCad's text badly. |
| Move to layer | Select objects | "Change Layer": pick a layer, or type a new name to create it. |
| Delete | Select objects, press the big button | |
| Attributes | Select objects | Color, Width, Style; each starts at "unchanged". |
| Move zero point | Click the new zero | This **renumbers every coordinate** in the drawing and in the saved file. |

## Colour, width, style

The three toolbar lists set the attributes of new objects, and keep their setting for new drawings (change existing ones with the Attributes tool). Width runs from 0 to 8. Styles are solid, dash, dot, dash-dot and dash-dot-dot.

## Layers

New objects go on the current layer, the one clicked last (dark bar). A new drawing uses layer "default".

Buttons above the list: show all, hide all, **+** add, **-** remove, attributes/rename, remove empty layers.

- **+** opens "Add layer" with Name, Color, Width, Style; they start at the current toolbar settings.
- Double-click a name to hide or show the layer.
- Removing a layer that has objects asks first; it deletes them and cannot be undone.
- "Remove empty" keeps layers that still hold deleted objects in the undo memory.
- **Hidden layers are visible again after the file is reopened:** visibility is not saved.

## Part library

View > Show/hide library browser. The top pane holds folders (3rd, misc, screws, templates). Double-click a folder to open it, click a subfolder to see previews, click a preview. Fill in the boxes that become active (**Height, Length, Factor, Angle**), press **Insert**, then give the target point on the drawing. Layers the part uses are created as needed.

For example screws > M4 offers M4_hex and M4_nut; the hex screw starts with Length 10, Factor 1.0, Angle 0.0 (the factor enlarges the head and thickness, not the length) and brings layers SOLID, DASHED and CENTER.

### Making your own library parts
Save each part as a DXF under `~/.qcad/libraries/`, `/usr/local/qcad/libraries/` or `/usr/share/qcad/libraries/`; folders of the same name are merged, and two more paths can be set in the preferences. The drawing's zero point is the insertion point. Common layer names: OBJECT, AUXILIARY, DIM, TEXT, HATCH. Parts that are usually drawn at size 1 let the user type the size into Factor. For a stretchable part add one line on a layer named `_stretch_XY_n`, where `n` is the length as drawn and `XY` is `ll`, `lr`, `lc` (length to the left, right, both) or `hu`, `hd`, `hc` (height up, down, both); the line marks where to stretch and is not inserted.

## Your own fonts and hatch patterns

- **Fonts** (CXF) live in `/usr/share/qcad/fonts`, `/usr/local/qcad/fonts` or `~/.qcad/fonts`. Install a font there before you open it: File > Open shows the *installed* font of that file name, not the file you picked, and Courier if there is none. Open one like a drawing: each character sits in a marked range, with the frame on layer "Border" and the glyphs on layer "Letters". Anything outside a range is lost when saved as a font, so keep a DXF copy too.
- **Patterns:** draw lines inside a 100 x 100 square and save it as DXF in the hatch pattern folder (`/usr/share/qcad/hatches`). Only lines are allowed.

## Preferences

Options > General Preferences:

| Page | Settings and defaults (millimetre setup) |
|---|---|
| Measuring system | Unit: None, Inch, Foot, Mile, Millimeter, Centimeter, Meter, Kilometer, Microinch, Mil, Yard, Angstrom, Nanometer, Micron, Decimeter, Decameter, Hectometer, Gigameter, Astro, Lightyear, Parsec. Type "Absolute"; Drawing scale "1.0 mm = 1 Millimeter". |
| Language | English; the program ships with many translations. |
| Appearance | Font Helvetica, charset ISO-8859-1; sizes GUI 12, grid info 12, status 12, library 10. |
| CAD | Preview elements 100, Snap range 32 px, Mark size 4 px, Auto redraw off. |
| Grid | Decimal or fractional, minimum spacing 0.001; meta grid; autoscale. |
| Dimensions | Unit Millimeter, format Decimal (also fractional, scientific), exactness 0.01; angles in degrees, decimal, 0.01; text height 5, arrow 3, extension over and under length 2. |
| Page | A4 Portrait, 210 x 297, origin 0/0, show page border. |
| Printing | Printer "lp", print program empty. |
| Paths | Browser for the manual, extra library path. |

- A unit changed here may not apply to File > New until QCad is restarted.
- **After changing the unit, check the Page, Grid and Dimension pages.** Going from millimetres to inches and back can leave inch values behind (page 8.26772 x 11.6929, fractional dimensions, text height 1/5), which are then read as millimetres: new drawings open zoomed far in with tiny dimensions.
- If a printed length is slightly wrong, set `PrintAdjustmentFactor` in `qcad.conf`, for example `"1.01"`.

## Printing and export

**Setup Printer** has: Print to printer, or Print to file (with Browse...); colour or grayscale; Portrait or Landscape and paper size; number of copies. In the file name box Ctrl+A does not select all: press End, then Shift+Home.

**Save As > EPS** writes an Encapsulated PostScript file, which QCad is not meant to read back. It keeps line widths, text (as drawn strokes) and hatching, but:

- **all colours come out black;**
- **all line styles come out solid;**
- **dimensions are not reliable:** in one drawing they lost their arrowheads and the numbers turned into dots, in another they came out whole;
- text at the left edge can be cut off, because the picture's frame (bounding box) is too small.

To get good dimensions on paper, use Print to a PostScript file and check the result, rather than EPS.

After saving as EPS, the drawing takes the `.eps` name and counts as saved, so **the next Ctrl+S writes EPS again, not your DXF.** Save the DXF first, and use Save As to go back to it.

## Files

### DXF (QCad's own format)
Plain ASCII DXF with LF line ends, in the style of AutoCAD R12: no `$ACADVER`; sections HEADER, TABLES, BLOCKS (empty), ENTITIES. Entities written: POINT, LINE, CIRCLE, ARC (always counter-clockwise; a clockwise arc has its ends swapped), TEXT, DIMENSION, HATCH. There are no polylines, blocks or inserts; library parts and rectangles are plain objects.

Things to know when another program reads or writes these files:

- **Colour numbers (group 62) are not AutoCAD's colour index.** They are positions in QCad's own list:

| 62 | Colour | 62 | Colour |
|---|---|---|---|
| 0 | black | 8 | dark grey |
| 1 | dark blue | 9 | blue |
| 2 | dark green | 10 | green |
| 3 | dark cyan | 11 | cyan |
| 4 | dark red | 12 | red |
| 5 | dark magenta | 13 | magenta |
| 6 | dark yellow | 14 | yellow |
| 7 | light grey | | |

  The last entry in the colour list, white, is saved as 0, the same as black.
- Line style (group 6) is CONTINUOUS, DASH, DOT, DASHDOT or DASHDOTDOT, but the line type table declares only CONTINUOUS, so strict readers may show dashed lines as solid.
- Line width 0 to 8 is stored in group 39 (normally "thickness").
- Layers store name, colour and style, not width. Every object carries its own colour, width and style.
- TEXT group 7 is not a style name. It is `Font#letterspacing#wordspacing`, for example `Normal#2.000000#6.000000`; upward-arched text is `Font_ri#radius#ls#ws`. Each line of a multi-line text is a separate TEXT. Characters are Latin-1.
- DIMENSION has no block or drawn geometry. Type (group 70): 0 horizontal or vertical, 1 aligned (also the diameter dimension), 2 angle, 4 radius, **7 for the Arrow tool**, which is not a standard DXF type and may be rejected elsewhere. Group 1 holds label and tolerances (`;;` means the measured value).
- HATCH names its pattern in group 2 and uses its own layout for the boundary loops.
- `$INSUNITS` is 4 for millimetres, 1 for inches.
- A very bare DXF that has only an ENTITIES section opens as an empty drawing; give it a header and tables.
- The settings file has `DxfSplineSegments` and `DxfEllipseSegmentAngle`, which point to splines and ellipses being broken into segments on import.

### HPGL import
The reader is very limited. Of a command such as `PD4000,0,4000,2000,0,0` only the first segment arrives, and circles (`CI`) are dropped. Coordinates come in as millimetres (40 plotter units = 1 mm) while the drawing unit is set to Mil, and the layer gets a meaningless numeric name. Check any imported plot carefully.

## Hot keys

| Keys | Action |
|---|---|
| Ctrl+N, O, S, P, W, Q | New, open, save, print, close, quit |
| U or Ctrl+Z | Undo |
| Shift+U or Ctrl+Shift+Z | Redo (the manual's key list also prints "R", but R is Redraw) |
| Ctrl+C, X, V | Copy, cut, paste |
| Shift+T | Trim |
| S / Shift+S | Select all / none |
| O | Finish selecting and go on with the edit tool |
| R, A, +, -, W, Shift+P | Redraw, autozoom, in, out, window, pan |
| F, G, E, C, M, X, D, L, K | Snap free, grid, endpoints, centre, middle, intersection, distance, on object, keyboard |

## Traps in brief

- Right button to go back.
- Typed coordinates need a click on the drawing.
- Edit dialogs default to 1 copy, keeping the original.
- **Objects can seem to vanish** or leave remains after edits or picking, because Auto redraw is off. Press Redraw or Autozoom before believing something is gone.
- The text dialog remembers angle, radius and shape.
- Colour numbers in the DXF are not AutoCAD's.
- EPS drops colour and line style, can spoil dimensions, and takes over the file name.
- Layer visibility is not saved.
- Adding, removing and renaming layers cannot be undone.
- Check page and dimension settings after changing units.
