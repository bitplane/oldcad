# Using SolveSpace 2.0 (Windows, 2013)

[![An axle block for a grindstone](pictures/solvespace-2.png)](https://youtu.be/5ha8DVeEZxo)

SolveSpace is a small parametric CAD program by Jonathan Westhues. You sketch lines and curves in a plane, tie them
down with *constraints* (lengths, angles, "parallel", "equal" and so on), and the program moves the sketch until they all
hold. A finished sketch can be extruded or turned into a solid, holes can be cut, parts can be assembled, and the result
can be exported as a drawing, a mesh, NURBS surfaces or a tool path.

The About box reads "This is SolveSpace version 2.0", "Built 10:11:23 Aug 13 2013", "Copyright 2008-2013 Jonathan
Westhues". It is one file, `solvespace.exe`, a 32-bit Windows program with no installer and no key. 2.0 was released
as free software under the GPL. **This page is about version 2.0 only.** Later versions differ.

It saves its drawings as `.slvs` files, and they open again.

There's a [film of drawing a grindstone axle block](https://youtu.be/5ha8DVeEZxo) in it.

## Read this first

- **Esc while drawing lines leaves a stray segment** that was hanging on the mouse. Press Ctrl+Z straight after Esc.
  Only the stray segment goes.
- **Select first, then give the command.** Constraints act on what is already selected. With the wrong selection you get
  a message that lists what the command accepts.
- **A red background means the constraints contradict each other.** The text window says "SOLVE FAILED!" and lists
  constraints you can remove. Edit > Undo is usually the quickest way out.
- **Red writing on the drawing**, such as "not closed contour, or not all same style!", means the sketch cannot yet be
  made into a solid.
- **Text needs a TrueType font** in `C:\Windows\Fonts`. With no fonts there, the text tool draws a crossed box.
- **There is no Print command.** Export the view as PDF, EPS or HPGL and print that.
- The program has no built-in help. Help > Website / Manual opens `http://solvespace.com/helpmenu` in a browser
 ; that site describes newer versions too.

## Getting it and starting it

The 2.0 executable is attached to the v2.0 release of the project at
`https://github.com/solvespace/solvespace/releases`.

On Windows, put `solvespace.exe` in a folder you can write to and run it.

It also runs under Wine 11: `wine solvespace.exe`. A new Wine set-up may have no Arial, the default
font of the text tool. Copy a TrueType font to `drive_c/windows/Fonts/arial.ttf` (Liberation Sans works) and restart
the program.

## The screen

There are two windows.

- **The drawing window**, with the menu bar, a toolbar down the left side and a small X, Y, Z triad in the bottom left
  corner (red X, green Y, blue Z). Its title shows the file name, or "(not yet saved)".
- **The text window**, titled "SolveSpace - Browser". It shows the list of groups, details of whatever is selected,
  settings and the pages some commands need. Blue words are links: click them. Tab shows and hides this window.

The top of the text window has a `home` link, then "in plane: …" (the workplane you are drawing in) or "drawing /
constraining in 3d", then a row of picture buttons that show and hide things: workplanes, normals, points, constraints,
faces, and the parts of the solid (shaded view, edges, triangle mesh, hidden lines).

A new drawing looks straight down on the XY plane, at 5 pixels to the millimetre. It already has two groups:
`g001-#references` (the origin and the XY, YZ and ZX planes) and `g002-sketch-in-plane`, the active one, where you
start drawing. Units are millimetres.

The toolbar has buttons for the drawing tools, the constraints, the new groups and two view commands. Everything on it
is also in the menus.

### Mouse

| Action | Effect |
|---|---|
| Left click | select; further clicks add to the selection |
| Esc | unselect all; also leaves the current tool |
| Left drag on a point or a dimension label | move it (the constraints still hold) |
| Right drag | pan |
| Middle drag | rotate the view |
| Wheel | zoom |
| Right click on something | menu: Assign to Style, Group Info, Style Info, Select Edge Chain, Cut, Copy, Delete, Unselect All |
| Double click on a dimension | edit its value |

F zooms to fit everything.

## A first part: a plate with a hole

This makes a plate 60 × 40 × 5 mm with a 10 mm hole.

1. Start the program, or File > New (Ctrl+N).
2. Press **R** (rectangle). Click one corner, move, click the opposite corner. Make it roughly 60 × 40 mm, with the
   origin somewhere inside. The program adds the horizontal and vertical constraints itself.
3. Click the bottom edge (away from its H mark, or you select the mark instead) and press **D** (distance). A
   dimension appears. Double-click its number, type `60`, press
   Enter.
4. Press Esc. Click a side edge (away from its V mark), press **D**, double-click the number, type `40`, Enter.
5. Press **C** (circle). Click where the centre goes, inside the rectangle, move out and click. Press Esc.
6. Click the circle and press **D**. It shows the diameter. The label sits on top of the centre point, so drag it
   clear of the circle first, then double-click it, type `10`, Enter.
7. Press **Shift+X** (extrude). A new group, `extrude`, appears. The circle inside the rectangle becomes a hole.
8. Rotate the view with a middle drag, to see the solid from an angle. The extrusion depth is free so far, and may
   start far deeper than you want.
9. To fix the depth, click one of the edges that run from the sketch to the far face, press **D**, double-click the
   number, type `5`, Enter.
10. Analyze > Measure Volume should report a little over 11600 mm³ (for instance 11646: the hole is measured with
    straight sides).
11. Ctrl+S, give a name such as `plate`, Enter. File > Exit then closes without a question, and Ctrl+O brings the
    plate back.

To edit the sketch again, go to the text window's home page and click the circle beside `g002-sketch-in-plane` to make
it the active group. The solid follows the changes.

## Drawing

Pick a tool from the Sketch menu, the toolbar or its key, then click in the drawing. Esc leaves the tool. The prompt at
the point of use says what to click, for example "click first point of line segment".

Clicking on an existing point while drawing joins to it: the program adds a "points coincident" constraint.

| Command (Sketch menu) | Key | How |
|---|---|---|
| Line Segment | S | click, click, click for a chain of lines; Esc to stop, then Ctrl+Z (see above). Clicking on an existing point ends the chain there |
| Rectangle | R | two opposite corners; four lines with horizontal and vertical constraints |
| Circle | C | centre, then a point on the circle |
| Arc of a Circle | A | start point, then end point; it is drawn anticlockwise. The centre is placed for you and can be dragged |
| Bezier Cubic Spline | B | see below |
| Text in TrueType Font | T | click the top left, move down to set the height, click. The text reads `Abc`; change it in the text window |
| Datum Point | P | one click |
| Workplane | | click the origin of a new workplane |
| Toggle Construction | G | select, then G. Construction lines are green and are left out of solids |
| Tangent Arc at Point | Shift+A | rounds a corner: click the point where two lines meet, then Shift+A. The old lines stay as construction lines |
| Split Curves at Intersection | I | select two lines, circles or curves that cross, then I |

With nothing selected, Shift+A opens "TANGENT ARC PARAMETERS": choose the radius automatically or give one, and whether
to delete the original entities afterwards.

**Sketch > In Workplane** (key 2) draws in the active workplane; **Anywhere In 3d** (key 3) draws free in space. Text,
arcs and rectangles need a workplane.

### Bezier curves and splines

- **A plain cubic Bezier** (two ends and two control points): press B, click the first end, then **click on an existing
  point** for the other end (for example the end of a line). The curve stops there. Drag the two control points to shape
  it. Select the curve and the text window calls it "CUBIC BEZIER CURVE" and lists p0 to p3.
- **A spline through several points**: press B and keep clicking in empty space. Each click adds a point that the curve
  passes through; the text window calls it "INTERPOLATING C2 CUBIC SPLINE". Press Esc to stop. After only one click,
  Esc removes the curve. Ctrl+Z removes the whole curve, not just its last point.

- **A closed spline**: click at least a few points and then click the first point again. It joins into a smooth loop,
  which the text window calls "PERIODIC C2 CUBIC SPLINE".

### Text

Select the text. The text window shows "TRUETYPE FONT TEXT", the font, and the text with a `[change]` link; below, a
list of the fonts in `C:\Windows\Fonts` to choose from. The letters are real outlines, so they can be extruded.

A text, and a comment, keeps **at most 63 characters**: the rest is cut off without a message. In
Wine, accented letters such as é or ß come out as boxes in TrueType text and as gaps in comments, though the file
stored them (as Windows-1252 bytes).

## Editing

| Edit menu | Key | |
|---|---|---|
| Undo, Redo | Ctrl+Z, Ctrl+Y | |
| Regenerate All | Space | recalculate everything |
| Snap Selection to Grid | . | select points (or comments), then "." They jump to the nearest grid point. To snap a line, select its end points |
| Rotate Imported 90° | 9 | turns an imported part a quarter turn |
| Cut, Copy, Paste | Ctrl+X, C, V | work only in a workplane. The pasted copy appears a little way off, selected |
| Paste Transformed... | Ctrl+T | see below |
| Delete | Del | |
| Select Edge Chain | Ctrl+E | with a line selected, adds the ones joined to it |
| Select All, Unselect All | Ctrl+A, Esc | |

**Paste Transformed**: copy something first, then Ctrl+T. The text window shows "PASTE TRANSFORMED" with *repeat*,
*rotate* (degrees), *about pt*, *translate* and *scale*. Change them with the `[change]` links, or select points and
click `[use selected]`, then click **paste transformed now**. With repeat 3 and rotate 30 you get three copies, turned
30, 60 and 90 degrees about the point. A negative *scale* gives a mirror image, left to right. A paste that would make
too many things at once is refused with "Too many items to paste; split this into smaller pastes." (199 copies of one
line were refused, 99 went in).

**The snap grid**: View > Show Snap Grid (key `>`) draws it in the active workplane. The spacing is 5 mm unless changed
on the configuration page.

## Constraints

Select the things, then choose from the Constrain menu or press the key. To change a dimension, double-click its number,
type the new value, press Enter. The box also takes arithmetic: `20*2` gives 40. Drag a label to move it out of the way. Delete a constraint by clicking its label and
pressing Del.

| Command | Key | What to select |
|---|---|---|
| Distance / Diameter | D | a line (length); two points; a point and a line, plane face or workplane (shortest distance); two points and a line or normal (distance measured along it); a circle or arc (diameter) |
| Angle | N | two lines; a line and a normal; two normals |
| Other Supplementary Angle | U | click an angle's label first; it swaps to the other angle (64.75° becomes 115.25°) |
| Toggle Reference Dim | E | a dimension: it now only measures, and shows "REF" after the number |
| Horizontal, Vertical | H, V | a line, or two points (in a workplane) |
| On Point / Curve / Plane | O | two points; a point and a line, circle, arc, workplane or plane face |
| Equal Length / Radius / Angle | Q | two lines; two circles or arcs; a line and an arc (length = arc length); three or four lines or normals (equal angles); other point-and-line distance combinations |
| Length Ratio | Z | two lines. It takes the present ratio, shown as for instance "0.554:1"; double-click to change |
| At Midpoint | M | a line and a point; or a line and a workplane |
| Symmetric | Y | a line, or two points: mirrored about one of the workplane's axes. Add a line or a workplane to the selection to mirror about that instead |
| Parallel / Tangent | L | two lines, a line and a normal, or two normals (parallel); a line, arc or curve that shares an end point with another (tangent) |
| Perpendicular | [ | two lines; a line and a normal; two normals |
| Same Orientation | X | two normals |
| Lock Point Where Dragged | ] | one point: it stays where you put it |
| Comment | ; | click where the text goes; it reads "NEW COMMENT -- DOUBLE-CLICK TO EDIT" |

The lists of what to select are the program's own messages. For Symmetric with no line or plane given, you must be in a
workplane. Tangent needs the two curves joined first with On Point.

An angle between two nearly parallel lines puts its label very far away, and it can look as though nothing happened:
zoom out.

A dimension that the sketch or an earlier group already fixes cannot be added again: the solve fails. Make it a
reference dimension (E) if you only want to read it. If a label lies on top of the origin and double-clicking does
nothing, drag the label aside first.

## Groups: from sketch to solid

A drawing is a list of **groups**, done in order. Each new group builds on the ones before it. The home page of the text
window lists them, with the active one marked, a tick for "shown" and "ok" if it solved. Click a group's name for its
page; click the circle beside it to make it active; "show all / hide all" are below.

A group's page has `[rename/del]`, "show entities from this group", "force NURBS surfaces to triangle mesh", "relax
constraints and dimensions", "treat all dimensions as reference", the requests (things you drew) and the constraints,
with the remaining degrees of freedom ("DOF").

### The New Group menu

| Command | Key | Select first | Result |
|---|---|---|---|
| Sketch In 3d | Shift+3 | | a group for drawing free in space |
| Sketch In New Workplane | Shift+W | a point (the plane goes through it, square to the axes), or a point and two lines (parallel to the lines, through the point) | a new sketch plane |
| Step Translating | Shift+T | | copies of the active sketch in a row |
| Step Rotating | Shift+R | a point, or a point and a line or normal (the axis) | copies turned about it |
| Extrude | Shift+X | | the active sketch, pushed out into a solid |
| Lathe | Shift+L | a line; or a point and a line or normal | the sketch turned about that axis |
| Import / Assemble... | Shift+I | | another `.slvs` part placed in this drawing |
| Import Recent | | | the same, from recent files |

**Extrude.** Draw a closed contour first (loops inside it become holes), then Shift+X. The group page offers "one-sided /
two-sided", "solid model as union / difference" and a colour. The depth is set by dragging, or by dimensioning one of
the edges that run along the extrusion.

**Cutting a hole or pocket** in an existing solid: select the origin (or another point), Shift+W for a new workplane
through it, draw the shape, Shift+X, and on the group page choose **difference**. Rotate the view to check which way it
went, and drag the far end until it goes where you want.

**Lathe.** Draw a half profile, click the line that is to be the axis, Shift+L.

**Step Translating.** With a sketch such as a circle drawn, press Shift+T, then drag the original to set the spacing.
The group page has "translate original sketch", "one-sided / two-sided", "start with original / with copy #1" and
"repeat 3 times [change]".

**Step Rotating.** Click a point to turn about (the origin, say), Shift+R, then drag a copy to set the angle. The page is
like the one above.

**Import / Assemble.** Choose a `.slvs` file. The part follows the mouse; click to place it. It has 6 degrees of freedom
until you constrain it to the rest. The group is named after the file, and its page shows the file, the scale
("scaled by 1.000 [change]"), "solid model as union / difference / assemble" and "suppress this group's solid model".

## Looking

| View menu | Key |
|---|---|
| Zoom In, Zoom Out | +, - (or the wheel) |
| Zoom To Fit | F |
| Align View to Workplane | W |
| Nearest Ortho View | F2 |
| Nearest Isometric View | F3 |
| Center View At Point | F4 (select the point first) |
| Show Snap Grid | > |
| Use Perspective Projection | ` |
| Show Text Window | Tab |
| Show Toolbar | |
| Dimensions in Inches / in Millimeters | |

The amount of perspective is the "perspective factor" on the configuration page (0.300 to start with; 0 is none)
.

## Measuring and checking (Analyze menu)

| Command | Key | |
|---|---|---|
| Measure Volume | Ctrl+Shift+V | volume of the solid, in mm³ and mL. Curved surfaces are approximated by triangles, "typically" about 1% error |
| Measure Area | Ctrl+Shift+A | area of the closed region sketched in the active group |
| Show Interfering Parts | Ctrl+Shift+I | checks whether parts of an assembly overlap |
| Show Naked Edges | Ctrl+Shift+N | checks that the mesh is watertight and does not cut itself; gives the number of triangles and surfaces |
| Show Degrees of Freedom | Ctrl+Shift+F | marks the points that can still move |
| Trace Point | Ctrl+Shift+T | select one point; its path is recorded from now on |
| Stop Tracing... | Ctrl+Shift+S | saves the path as a `.csv` file |
| Step Dimension... | Ctrl+Shift+D | select a dimension (not a reference one) |

**Step Dimension** opens a page with *start*, *finish* and *steps* (10). Change them and click "step dimension now": the
value moves in equal steps and the sketch follows each time. Together with Trace Point this plots the motion of a
linkage. The `.csv` file has one line per position, `x, y, z` in millimetres with ten decimals.

## Files

**Drawings** are `.slvs`. File has New (Ctrl+N), Open... (Ctrl+O), Open Recent, Save (Ctrl+S), Save As... and Exit.
New asks "Do you want to save the changes?" if there are unsaved ones. Saving over another file asks first. An opened
drawing is shown from the top (the XY plane), zoomed to fit; the view you had when saving does not come back. No other
kind of file can be opened.

A `.slvs` file is plain text apart from its first three bytes, with one `Name.field=value` to a line, in millimetres.
A drawing that imports parts records their paths, so keep the part files with the assembly.

### Exporting

The export type follows the extension you type.

| File menu | What it writes | Formats |
|---|---|---|
| Export Image... | a picture of the drawing window as seen, constraints and planes included | PNG |
| Export 2d View... | the model and sketch as seen from the current view, flattened | PDF, EPS, SVG, DXF, STEP, HPGL (`.plt`), G code (`.txt`) |
| Export 2d Section... | a cut through the model; select a plane face first (or two lines and a point, or nothing to cut at the active workplane) | the same |
| Export 3d Wireframe... | the edges, in space | DXF, STEP |
| Export Triangle Mesh... | the solid as triangles | STL (binary), OBJ |
| Export Surfaces... | the solid as NURBS surfaces | STEP |

Things to know:

- After an export of a view, the drawing shows "(x, y) = (0, 0) for file just exported"; press Esc.
- **Constraints that are shown are exported too**, as lines. In a DXF they are extra line entities; in G code they become
  part of the tool path, and the program warns about it. Hide them first with the constraint button at the top of the
  text window.
- The size and margins of 2D output, the scale (1:1 gives mm, 1:25.4 gives inches) and the cutter radius offset are on
  the configuration page.
- The EPS file has no `showpage`. Placed in another document that is right, but to view or print it on its own with
  Ghostscript, add `-c showpage` after the file name.
- The STEP files carry a fixed date in 2009 in their header, whatever the day.

## Settings

Program settings and the list of recent files are kept in the Windows registry.

The text window's home page links to three pages at the bottom: **line styles**, **view** and **configuration**.

### Configuration

| Setting | As supplied |
|---|---|
| user colours #0 to #7 | |
| light direction and intensity | #0 (-1, 1, 0) 1.00; #1 (1, 0, 0) 0.50 |
| chord tolerance (in screen pixels): how closely straight pieces follow curves | 2.00 |
| max piecewise linear segments | 10 (raise it for smoother circles) |
| perspective factor (0 for parallel) | 0.300 |
| snap grid spacing | 5.00 |
| digits after decimal point to show | 2 (0 to 8) |
| export scale factor (1:1=mm, 1:25.4=inch) | 1:1.000 |
| cutter radius offset (0=no offset) | 0.00 |
| export shaded 2d triangles | on |
| export curves as piecewise linear | off |
| fix white exported lines | on |
| export canvas size: fixed, or auto with margins left, right, bottom, top | auto, 5.00 each |
| exported G code: depth, passes, feed, plunge feed | 10.00, 1, 10.00, 10.00 |
| draw triangle back faces in red | on |
| check sketch for closed contour | on (turning it off stops the red "not closed contour" warning) |

The bottom of the page shows the OpenGL vendor and renderer.

### View

"3D VIEW PARAMETERS": the overall scale factor in px/mm, the origin (the point at the middle of the screen) and the
directions of screen right, up and out, each with an `[edit]` link.

### Line styles

The built-in styles are active group, construction, inactive group, datum, solid edge, constraint, selected, hovered,
contour fill, normals, analyze, draw error and dimmed solid. Click one to change it. The same page has the background
colour, a background bitmap image ("bottom left will be center of view"), "load factory defaults" and **create a new
custom style**.

A custom style sets line colour and width (in pixels or mm), contour fill colour and whether contours are filled, text
height, angle and alignment, and "show these objects on screen" / "export these objects". To use it, right-click a line
or curve and choose Assign to Style. A closed contour must be all one style to make a solid.

## Selected things

Select one thing and the text window describes it: a point's coordinates; a line's ends and length; a circle's centre
and radius or diameter; a face's normal; a curve's points. Every page ends with the group, workplane and style, and
"(unselect all)". Selecting two things gives the distance or angle between them.

## Keys

| Key | | Key | |
|---|---|---|---|
| Ctrl+N, O, S | new, open, save | S, R, C, A | line, rectangle, circle, arc |
| Ctrl+Z, Y | undo, redo | B, T, P | curve, text, point |
| Ctrl+X, C, V | cut, copy, paste | G | construction on/off |
| Ctrl+T | paste transformed | Shift+A, I | tangent arc, split |
| Del, Ctrl+A, Esc | delete, select all, unselect | 2, 3 | draw in workplane, in 3d |
| Ctrl+E | select edge chain | D, N, U, E | distance, angle, other angle, reference |
| . | snap to grid | H, V, O, Q | horizontal, vertical, on, equal |
| 9 | rotate imported part | Z, M, Y, L | ratio, midpoint, symmetric, parallel/tangent |
| F, +, - | fit, zoom | [, X, ], ; | perpendicular, orientation, lock, comment |
| W, F2, F3, F4 | align, ortho, isometric, centre | Shift+X, L | extrude, lathe |
| >, `, Tab | grid, perspective, text window | Shift+T, R | step translating, rotating |
| Space | regenerate | Shift+3, W, I | new 3d group, new workplane, import |
