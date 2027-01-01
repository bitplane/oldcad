# Using Cyber Sculpt 1.0 (Atari ST, 1988), a 3D modeller

[![A teal decoy](pictures/cyber-sculpt-atari.png)](https://youtu.be/Pwd0X7CV7VA)

Cyber Sculpt is a 3D modelling program for the Atari ST, a companion to CAD-3D 2.0 (The Cyber Studio). It makes objects out of triangles: from
ready-made solids, by spinning or extruding a flat outline, or by joining a row of cross-sections, and it lets you push the vertices and faces
about afterwards. It does not render pictures of its own objects beyond wire frames; it saves them as CAD-3D 2.0 `.3D2` files, which CAD-3D
displays, shades and animates.

The version screen reads "Cyber Sculpt 3D Modeling Package, VERSION 1.0, Copyright 1988 by Tom Hudson, Produced for Exclusive Distribution by
Antic Publishing". There is no help inside the program.

Contents: starting; the screen and the mouse; a first model; menus; primitives; the template editor; Spin; Extrude; the 3D path editor; the
twist graph; Sectional; the 3D editor; files; limits, messages and traps.

There's a [film of drawing a teal decoy](https://youtu.be/Pwd0X7CV7VA) in it.

## Starting

The program is `CSCULPT.PRG`, with `CSCULPT1.RSC` and `CSCULPT2.RSC` in the same folder. Run it from that folder. It needs high resolution
(monochrome) or medium resolution (the program's message: "Run in medium or high resolution."). This guide was written from the monochrome screen.

At start it asks **"Reserve stereo buffers?"** [No] [Yes]. Answer No unless you use stereo glasses; No leaves more memory for objects. After the
answer you get an empty grey screen with a menu bar: **Desk, File, Tools, Object**.

**Running it today.** It runs in the Hatari emulator as a plain (monochrome) ST with 4 MB and the free EmuTOS ROM (1.4). Put the program's files
in a folder, give Hatari that folder as a hard disk (GEMDOS drive C:) and start the program from the desktop, or:

    hatari --machine st --memsize 4 --monitor mono --tos etos512us.img --harddrive FOLDER --auto 'C:\CSCULPT.PRG'

## Five things to know before you start

1. **To select anything in an editor, hold the CONTROL key** while you click or drag in the drawing. A plain click or a right click selects
   nothing. Nothing on the screen tells you this.
2. **Some buttons open an editor only on a DOUBLE click**: "Use Path" and "Variable Twist" on the Extrude and Spin panels, and a section letter
   in the Sectional box. A single click only switches the option or does nothing.
3. **There is no Undo.** Save before you change something.
4. **The file box remembers the last name.** Press **Esc** to empty "Filename:" before you type a new one. Otherwise your typing may be ignored,
   and Return saves over the old file without asking.
5. In a dialog, the button with the **heavy border** is what the **Return** key presses.

## The screen and the mouse

Menus drop when the pointer touches their title; click the entry. The work is done in full-screen **tools** opened from the Tools menu. The two
editors (the 3D editor and the template editor) have a drawing area on the left, with scroll bars on its right and bottom edges, and a panel of
buttons on the right. The chosen button is shown in reverse (white on black). Greyed buttons do not work at the moment.

The drawing has a dot grid and two dash-dot centre lines; their crossing is the point 0,0. On the menu bar, at the right, are the pointer's two
coordinates (when **Coords** is on) and then the counts: **Polys** and **Pts** in the template editor, or **Active:** and the object's name in the
3D editor.

- **Left button:** places points, drags, presses buttons.
- **Right button:** in the template editor it **closes** the polygon you are drawing.
- **CONTROL + left click, or CONTROL + drag a box:** selects (see each editor). Drag the box from its top left to its bottom right corner, and
  make it generous: a box drawn tightly round a point often catches nothing.
- **Selected** points carry small squares and selected edges are solid lines; unselected edges are dotted.
- **Number steppers** have arrows at each end of a bar: an arrow steps by 1, a click in the empty part of the bar beside the number steps by a
  bigger amount (10 for the twist degrees).

The mouse pointer changes to show the operation: a hand for Drag, a round arrow for Rotate, a horseshoe magnet for Magnet, a key for Keys, a
mirror sign for Mirror.

## A first model: a vase

This takes you through drawing an outline, spinning it into a solid, saving, and opening the file again.

1. Start the program and answer **No** to "Reserve stereo buffers?".
2. Choose **Tools > Spin**. The **Spin Template** editor opens. (Right panel, bottom part, is headed "Spin Template".) The drawing is empty:
   "Polys: 000 Pts: 000". If it is not, click **Clear** (bottom right) and answer **Yes**.
3. Click **Coords** (in the row "Snap Grid Coords Global"). The menu bar now shows where the pointer is. The first number is across, the second
   up. **Point** (first button of the panel) is already chosen.
4. Click these six places one after another with the left button. Close is good enough:

       1000 -3000     2500 -3000     3000 -1000     1500 1500     2000 3000     1000 3000

   This is the wall of a vase, seen from the side. The vertical centre line is the axis it will be turned about, so all points are to the right
   of it.
5. Press the **right button** once. The outline closes. The menu bar reads "Polys: 001 Pts: 006".
6. To keep the outline, click **Save** (bottom of the panel), press **Esc**, type `VASE.TMP` and press Return.
7. Click **OK** (bottom left of the panel). The Spin control panel opens. As it starts it is set to a full turn (Full Spin) in 10 segments, which is
   what we want; the Name field reads SPUN.
8. Click in the **Name** field, press **Esc**, type `VASE`.
9. Click **Do Spin**. The panel closes and you are back at the empty screen. The vase is now in memory.
10. **Object > Status** shows 1 object with 60 vertices and 120 faces. Click **OK**.
11. **File > Save 3D File**. Press **Esc**, type `VASE.3D2`, press Return.
12. **Tools > 3D Editor**. You see the vase from the front ("Ft." and zoom 1, which fits it). Click **Active** (top left of the panel), click the
    name **VASE** in the list, then **OK**. Click **All** (in "Select"): every vertex gets a small square, and the edges show solid, with the
    diagonals across each four-sided patch dashed.
13. Click **Color** (right end of the "Attach Detach Glue Color" row), click one of the darker shades, then **OK**.
14. Click **Top** in the view row to look down into the vase: ten-sided rings, one inside another. Click **Exit** (bottom of the panel).
15. **File > Save 3D File**, Return (the box still holds `VASE.3D2`, and it is replaced without a question).
16. **File > Quit**, **OK**, which takes you back to the desktop. Start the program again, answer No, choose **File > Load 3D File**, press **Esc**, type `VASE.3D2`, Return. **Object >
    Status** shows the same counts, and the 3D editor shows the vase.

## Menus

### Desk
**About Cyber Sculpt**: the version and copyright box.

### File
| Entry | What it does |
|---|---|
| New | Removes all objects from memory, after "WARNING: You are about to erase all objects in memory!" [Continue] [Cancel]. Greyed when there are none. |
| Load 3D File | File box "Load 3D file:" (`*.3D?`). It replaces what is in memory; if there is something, it first warns "WARNING: Loading this file will overwrite all objects in memory!" [OK] [Cancel]. |
| Merge 3D File | Adds the objects of a file to those in memory. Greyed when memory is empty (load first). |
| Save 3D File | File box "Save 3D objects as:". Saves **all** objects in memory into one `.3D2` file. An existing file is replaced without asking. |
| Use Mouse / Use Tablet | Which pointing device is used; the tick shows it. |
| Config Tablet | Set-up box for a digitizing tablet (see below). |
| Save Config | Saves the settings (judged from the name). |
| Quit | "Are you sure you want to quit?" [OK] [Cancel]. The question does not mention unsaved objects. |

**Tablet.** Config Tablet shows "Digitizing Tablet Setup": Tablet Baud Rate 4800 or 9600, [Initialize Digitizing Area] and [OK]. By the program's
own texts, initialising asks you to "Click in the upper-left corner of the active tablet area." and then the lower-right one. "Tablet not set!" means
this has not been done.

### Tools
**3D Editor**; **Spin**, **Extrude**, **Sectional**; **Primitives**; **Palette** (greyed on a monochrome screen). Each is described below.

### Object
| Entry | What it does |
|---|---|
| View | Box "View Objects:" with a button for each object's name, plus All, None, OK, Cancel. Names shown in reverse are the ones that are displayed. |
| Kill | Box "Kill Objects:" with the object names, All, None, OK, Cancel: choose what to remove for good. The program warns "Once an object is killed, it is gone forever! Are you sure you want to do this?" (from its texts). |
| Status | Box "Cyber Sculpt Status": maximum vertices and faces, number of objects, vertices and faces in use; then, for one object at a time, its number, vertex and face count and its **name, which you can change here**, with [-] and [+] to step through the objects, [Kill] and [OK]. |

View and Kill are greyed until there is an object.

## Primitives (Tools > Primitives)

The box "3D Primitives" offers **Spheres, Hemispheres, Tubes, Cones, Prisms, Cubes, Discs, Toroids** and Cancel. Each opens a parameters box
with an **Object Name** (already filled in), numbers, and **[Create] [Setup] [Cancel]**. To change a field, click in it, press Esc and type.

A primitive is built by the Spin or Extrude tool, so **Create** first asks "This will replace the spin template and settings!" (for Cube and
Prism, "extrude template") [OK] [Cancel]. Save your template first if you want to keep it. Afterwards the primitive's outline is in that tool's
template, where you can edit it and make a variation. **Setup** loads the template and settings without making the object (by its name and the
program's warning).

| Primitive | Numbers offered | Result (vertices, faces) |
|---|---|---|
| Sphere | diameter 1000, 10 sides | 42, 80 |
| Hemisphere | diameter 1000, 12 sides | 38, 72 |
| Tube | 10 sides, inside diameter 900, outside 1000, height 1000, 1 vertical segment, no caps | 40, 40 |
| Cone | 10 sides, diameter 1000, height 1000 | 12, 20 |
| Prism | 10 sides, diameter 1000, height 1000, 1 vertical segment, no caps | 20, 20 |
| Cube | edge 1000 | 8, 12 |
| Disc | diameter 1000, 10 sides | 11, 20 |
| Toroid | 20 sides, diameter 1000, thickness 500, 20 section segments | 400, 800 |

A prism with 4 sides, caps on and 8 vertical segments (36 vertices, 68 faces) is a handy bar for trying Bend and Magnet. Messages that the
program has for bad numbers: "Parameters out of allowable range!", "Please enter a number of segments divisible by ...!", "The name you have
chosen for this object is not unique. Please re-enter."

## Units and directions

Numbers you type (a cube of edge 1000) are the units in the file and in the coordinate read-out. Zoom "1" is small: a 1000 cube is only about
30 pixels wide in the 3D editor. At zoom 4 it is 125 pixels, and one screen pixel is 8 units.

In the 3D editor's **front view** (Ft.) screen right is x and screen up is z; in the **top view** screen right is x and up is y. **Spin** turns
the template about the vertical axis (z). **Extrude** pushes the template along the depth axis of the front view (y): the template's across and up
become x and z, and a length of 1000 runs from y = -500 to 500.

## The template editor (the flat outlines for Spin, Extrude and Sectional)

A **template** is a set of flat polygons and lines. Spin and Extrude each keep one of their own; every cross-section has one too. The panel's
lower heading says which you are editing: "Spin Template", "Extrude Template" or "Section A Template". The bottom line of the panel has **OK**
(keep, and go on) and **Abort** ("WARNING: Aborting will abandon the changes made to this template!" [OK] [Cancel]).

The panel, from the top:

| Heading | Rows of buttons |
|---|---|
| Operations | Point, Drag, Hdrag, Vdrag / Mirror, Rotate, Hskew, Vskew / Keys, Scale, Hscale, Vscale / Glue, Align, Clone, Delete / Magnet with a strength stepper (99) / Spline 3 to 10 and N, with a stepper for N / Poly 3 to 10 and N, with a stepper |
| Select | All, Points, Lines, One / None, Polygons, Many |
| Options | Snap, Grid, Coords, Global |
| (template name) | + - 1 2 4 8 16 32 / Hide, Unhide, Import, Export / Load, Merge, Save, Clear / OK, Abort |

At zoom 1 one screen pixel is 32 units, and the drawing reaches about 5600 each way from the centre.

### Drawing

- **Point** (the usual mode): each left click adds a point, joined to the one before. **Right click** closes the polygon. The next left click
  starts a new one. A line of two points stays a line.
- **Poly 3 ... 10**: one click on a number draws a regular polygon with that many sides, centred, filling the view (radius 4608). Points on a
  4-sided one are at top, bottom, left and right. **N** uses the number set with the stepper below.
- Outlines may sit inside one another to make holes, but lines may not cross ("Can't have self-intersecting templates!").

### Selecting

Everything that changes a template works on the **selection**. **All** and **None** act at once. To pick by hand, choose **Points**, **Lines** or
**Polygons** and hold **CONTROL**:

- **Points:** CONTROL + drag a box round the points, from top left to bottom right. Edges between chosen points are chosen with them.
- **Lines:** CONTROL + click on an edge, or CONTROL + drag a box, which takes every line with an end inside it.
- **Polygons:** CONTROL + click **on an edge** of the polygon. Clicking inside it does nothing.

A new CONTROL click or box **replaces** the old selection. Selected parts are solid with squares on the points; the rest is dotted.

### Operations

Choose the button, then drag in the drawing (Drag, Hdrag, Vdrag, Rotate, Hskew, Vskew, Scale, Hscale, Vscale, Magnet). The others act at once.

| Button | What it does |
|---|---|
| Drag / Hdrag / Vdrag | Move the selection freely, only across, only up and down. |
| Rotate | Turn the selection. |
| Scale / Hscale / Vscale | Enlarge or shrink: both ways, across only, up and down only. |
| Hskew / Vskew | Slant: top and bottom move opposite ways sideways, or left and right sides opposite ways up and down. |
| Magnet | Pulls the selected points towards where you drag, the nearer ones more. The stepper (starts at 99) is its strength. |
| Mirror | Click a place: a **mirrored copy** of the selection is made on the other side of the vertical line through that point. |
| Clone | Copies the selection exactly on top of itself. Drag it away afterwards; if "All" was used, the original is still selected too, so make a fresh selection first. |
| Align | Straightens a run of selected points onto the straight line between its two ends. Select part of a polygon, at least three points in a row. Messages: "Can't align whole polygon!", "Can't align disconnected point groups!" |
| Delete | Removes the selected points at once, without asking. The polygon closes across the gap. |
| Spline 3 ... 10, N | Redraws the selection as a smooth curve with that many points: a square with **All** and **Spline 10** becomes a rounded 10-point outline. With nothing selected it does nothing. |
| Glue | Joins two line segments into one outline. Exactly two segments must be selected, or you get "Must select two non- intersecting line segments!" A single CONTROL click selects only one, so use a box; every line with an end in the box is taken. (The result is judged from the name and the message.) |
| Keys | The pointer becomes a key, and you click on points to tag them. Used with cross-sections (the Sectional box's **Use Keys**); it is greyed in the Spin and Extrude templates. According to published descriptions the key numbers say which points of different sections belong together. Messages: "Templates ? and ? have multiple occurrences of the same key!", "The keys between templates ? and ? are ambiguous. Please re-edit." |

Other messages from the program that name what some operations need: "Select one entire polygon!", "Can't copy from disconnected point
groups!", "Can't spline disconnected point groups!", "Operation would create too many template points!".

### Options and view

- **Snap**: points go to the grid. **Grid**: shows the dots. **Coords**: shows the pointer's position in the menu bar.
- **+ - 1 ... 32**: zoom. The scroll bars move about the drawing.
- **Hide / Unhide**: hides the selection, shows it again. Hidden polygons are not used: you get "WARNING: Some polygons are hidden and will not be
  used!" [Continue] [Unhide] [Re-edit].

### Files and copies

- **Load** ("Load template file:", `*.TMP`), **Merge** (adds a file's outlines), **Save** ("Save template file:"), **Clear** ("Clear template?"
  [Yes] [No]).
- **Export** asks "Export template to which?" [Extrude] [Spin] [Cancel] and copies the template there, after "Exporting will destroy the target
  template!". **Import** asks "Import template from which?" and copies the other way ("Importing will destroy the current template!"). The two
  warnings are the program's text.

## Spin (Tools > Spin)

Spin turns the Spin template about the vertical centre line. The tool opens in the template editor; **OK** there opens the **Spin Control
Panel**. An empty template gives "Templates must have at least one point!".

| Control | Meaning |
|---|---|
| Full Spin / Partial Spin | A whole turn (starts chosen), or part of one. |
| Partial Spin Control: Turns, Degrees | How far a partial spin goes, for example Turns 00 and Degrees 090 for a quarter. |
| Cap End, Cap Start | Close the two ends of a partial spin with faces (on at start). |
| Use Path | Follow a 3D path. **Double-click** it to open the path editor. |
| # of Segments | Number of steps round (10 when the program is started; making a toroid leaves 20). |
| Name | Name of the new object (starts as SPUN). It must differ from the objects in memory. |
| Do Spin / Cancel / Template | Make the object / leave / back to the template. |

The panel shows what you used last. A triangle spun fully in 20 segments gives 60 vertices and 120 faces; through 90 degrees with caps, 63 vertices and 122 faces.
Messages: "This spin requires at least two segments!" (or three), "Please enter a number of segments divisible by ?!", "WARNING: Multiple turns
with no path will result in an object which self-intersects!" [Continue] [Cancel].

## Extrude (Tools > Extrude)

Extrude pushes the Extrude template out into a solid. Draw the template, click **OK**, and the **Extrude Control Panel** opens.

| Control | Meaning |
|---|---|
| Cap Start, Cap End | Close the two ends (both on at start). |
| Twist Off / Linear Twist / Variable Twist | No twist; an even twist; a twist that follows a graph (**double-click** "Variable Twist" to draw it). |
| Linear Twist Control: Turns, Degrees, Clockwise / Counter-CW | How far and which way a linear twist goes. |
| Use Path | Extrude along a 3D path (**double-click** to draw or load it). |
| # of Segments | Slices along the length (starts at 1). A twist or path needs several. |
| Extrude length | Starts at 1000. |
| Name | Name of the new object (starts as EXTRUDED). |
| Do Extrude / Cancel / Template | Make it / leave / back to the template. |

A triangle extruded plain gives 6 vertices and 8 faces; with 4 segments and a 90 degree linear twist, 15 vertices and 26 faces.

## The 3D Path Editor (double-click "Use Path")

A box with a drawing square on the left. On the right:

| Buttons | Meaning |
|---|---|
| Top, Left, Front / Bottom, Right, Back | The direction you look from. |
| Linear, Spline, Delete | The kind of path, straight pieces or a curve through the points (by their names), and removing a point. With only a few points the drawing may not visibly change. |
| Load, Save, Reset | Path files (`*.PTH`). **Reset** empties the path without asking. |
| Fixed, Contour | Whether the template keeps one direction (Fixed) or follows the curve of the path (Contour, on at start). "WARNING: A fixed template alignment with the current path will result in an odd object!" |
| X: Y: and the stepper below | The current point's position in this view; the stepper sets the **third** coordinate, the one you cannot see. |
| Template Scale % | Size of the template at the **current point** of the path (100). Each point keeps its own, so the object can taper. |
| Exit | Back to the panel. **Return** also presses it. |

Click in the square to add points one after another; an arrowhead and a box mark the last. To make a path climb, draw it in **Top** view and,
still in Top view, set the height of the current point with the stepper (in Left view the stepper moves that point across, not up). Turn **Use Path** on (single click) and set several segments before making the
object. "No path defined!" means Use Path is on with nothing drawn.

## The Variable Twist graph (double-click "Variable Twist")

The box shows "Position: Turns: Degrees:" for the current point and a graph running from 0 to 100 along the object, with **CCW** above the zero
line and **CW** below. It starts flat, with a point at each end. Click in the graph to add a point; its height is the amount of twist at that
position. Buttons: **Reset**, **Delete**, **Spline**, **Linear** (curve or straight pieces), **Exit** (also Return). Leave **Variable Twist**
chosen on the panel to use it.

## Sectional (Tools > Sectional): an object from cross-sections

The box "Cross-Sectional Object Definition" has a long strip for the sections, with **?** at its left end and **\*** at its right, and under it a
scroll bar with **-** and **+** (the strip's scale).

1. **Drag the ? onto the strip.** A section letter **A** appears with its position above it (0). Drag ? again for **B**, which gets position 100.
2. **Double-click a letter** to draw its outline in the template editor; **OK** comes back. All sections must have the same number of polygons
   ("All cross-sections must have the same number of polygons!"); they need not have the same number of points.
3. Set **Length** (starts at 1000) and **Name** (SECTION), then **Create**.

A four-point section joined to an eight-point one gives an object of 12 vertices and 20 faces. Sections are joined straight to one another, not
rounded in between.

Other controls: **Load** and **Save** (cross-section files, `*.CS1`, which hold the sections and their outlines); **Reset** ("WARNING: You are
about to erase the cross-sectional information!"); **Cap Start**, **Cap End** (on at start); **Use Path** (sections along a 3D path); **Use
Keys** (match points by the keys set in the templates); **Cancel**. The program's messages also name "Delete this section?", "No cross-section
defined!" and "Template ? is blank! Please re-edit this template."

## The 3D editor (Tools > 3D Editor)

One view of the object in wire frame, seen from one of six sides. It edits one object at a time, the **active** one, whose name is at the right of
the menu bar. After loading a file it reads "Active: --------": press **Active**, click a name, **OK**. (Typing a new name in "Create:" there
starts a new, empty object.)

The panel, from the top:

| Heading | Rows of buttons |
|---|---|
| Operations | Active, Drag, Hdrag, Vdrag / Vertex, Rotate, Hskew, Vskew / Face, Bend, Mirror, Center / Scale, Hscale, Vscale, Scale3 / Edge, Const., Split, 1-Line / Attach, Detach, Glue, Color / Delete, Del-Fc, Flip, 2-Way / Magnet (stepper, 99) / depth-axis stepper (Y-Axis or Z-Axis) |
| Select | All, Vertex, Line, One / None, Face, Object, Many |
| Options | Snap, Grid, Coords, Global |
| 3D View | + - 1 2 4 8 16 32 / Ft. Bk. Lf. Rt. Top Bot / 3D, M, S, Hide, Unhide / Exit |

The editor starts in **Vertex** mode, with "Vertex" and "Many" chosen under Select, zoom 1, front view.

### Selecting

**All** and **None** act at once. Otherwise choose what to pick, then hold **CONTROL** in the view:

- **Vertex:** CONTROL + drag a box, from top left to bottom right. It takes every vertex inside it at every depth. A click on a vertex is not
  enough; draw a box, and make it roomy.
- **Line:** CONTROL + click near an edge.
- **Face:** CONTROL + click inside a triangle; it fills black.
- **Object:** CONTROL + click the object.

If an operation needs a selection and there is none you get "No vertices selected!" [Sorry].

### Moving and shaping (choose the button, then drag in the view)

| Button | What it does to the selection |
|---|---|
| Drag / Hdrag / Vdrag | Move freely, only across, only up and down. |
| Rotate | Turns it in the plane of the view. |
| Scale | Enlarges or shrinks in the two directions of the view and, for a whole object, keeps its depth. |
| Hscale / Vscale | Stretches across only, or up and down only. |
| Scale3 | Scales in all three directions. |
| Hskew / Vskew | Slants: opposite sides move opposite ways. |
| Mirror | **One click** makes a mirrored **copy** of the selected faces about the vertical line through the click. The original stays. |
| Bend | Drag sideways: the selection is bent round one of its sides. Some selections give "Can't bend that group in the current direction!" Give the object several segments first. |
| Magnet | Drag near the object: the selected vertices are drawn towards the pointer, the nearer ones more. A click alone does nothing. The stepper sets the strength. |

The sizes of a move are exact whole units; use Coords to see where you are.

### Buttons that act at once

| Button | What it does |
|---|---|
| Center | Moves the selection so that its middle is at 0. |
| Delete | Removes the selected vertices and every face that used them. No question, no Undo. |
| Del-Fc | Removes only faces whose three corners are all selected; the vertices stay. |
| Flip | "Make Faces Point:" [Toward Viewer] [Away From Viewer] [Opposite of Current Direction] [Cancel]. A face that points the wrong way is invisible in CAD-3D's solid views; this turns it. |
| 2-Way | Adds to each selected face a second one facing the other way, so it shows from both sides. |
| Color | Box "Face Color" with 15 grey swatches (in monochrome), lightest (a new face) at the top; the "<" mark stayed at the top for faces of darker shades, so it does not show a face's shade. Click one, **OK**. Applies to the selected faces. |
| Split | With a line selected (Line + CONTROL click): puts a new vertex in its middle and divides the faces on it. |
| Edge / Const. | Make the selected lines **edges** (drawn solid) or **construction lines** (drawn dashed). CAD-3D can outline edges when it draws solid views and leaves construction lines out. |
| 1-Line | Needs two selected line segments that share one vertex: "You must pick two line segments with one vertex in common!" It replaces them with a single line: the shared point goes and the faces on it are merged. |
| Glue | Needs two separate selected lines: "Select two separate lines for that operation!" It joins them with two faces. A way to select the two lines: in Vertex selection, CONTROL + drag a box round their four ends. |
| Attach | Box "Attach objects:" listing the objects, with "Create:" for the name of the combined object, [OK] [Cancel]. |
| Detach | Box "Detach Selected Faces", "Create Object:" name, [Detach] [Cancel]: the selected faces become an object of their own. |

A dialog must be finished or cancelled before anything else works. Related messages: "Can't copy from separate objects!", "Vertex not part of the
active object!", "Lines on two separate objects!", "Already 80 objects in memory!", "Object Name Conflict!" (Old Name, New Name, [Ok] [Abandon]).

### Adding vertices and faces

- **Vertex:** each left click adds a **new, loose** vertex. It does not move one; to move vertices, select them and use Drag. The depth of the new
  vertex is set by the **Y-Axis / Z-Axis** stepper, whose arrows step by 1 (the box "Setting ?-Axis Position" [OK] belongs to it; from the program's dialogs).
- **Face:** click three vertices in turn to put a triangle between them ("You have already used that vertex in this face!").
- **Typing coordinates:** **double-click Vertex**. The "New Vertex Position" box has X, Y and Z fields; [Enter] (or Return) adds a vertex and
  the box stays for the next one, [Done] closes it. Each number must be from -5600 to 5600 ("Parameters out of allowable range!").
- **An object from nothing:** press **Active**, type a name in "Create:", **OK**. Then add vertices and make faces between them.

### View

- **1 ... 32** and **+ -**: zoom. At 4, one pixel is 8 units. The scroll bars pan.
- **Ft. Bk. Lf. Rt. Top Bot**: front, back, left, right, top, bottom. To shape something in three dimensions, work in two views in turn.
- **Snap, Grid, Coords**: snap to the dots, show them, show the pointer's position. **Global** is a further option switch.
- **M** and **S**: ordinary and stereo display; S is greyed when no stereo buffers were reserved. **3D** belongs to the same group.
- **Hide / Unhide**: hide the selection to get at what is behind, and bring it back.
- **Exit**: leave the editor. Objects stay in memory; nothing is written to disk until you use File > Save.

## Files

| Kind | Made by | Holds |
|---|---|---|
| `.3D2` | File > Save 3D File | All objects in memory, with names, faces, colours and edge marks. It is the CAD-3D 2.0 ("The Cyber Studio") format, so CAD-3D 2.0 and programs that read it can open it. |
| `.TMP` | Save in a template editor | One template's points and polygons. |
| `.PTH` | Save in the 3D Path Editor | A 3D path, with the template scale of each point. |
| `.CS1` | Save in the Sectional box | A cross-section definition with its outlines. |

The disk comes with samples: `TUTOR1.3D2`, `TUTOR2A.PTH`, `TUTOR2B.PTH`, `WINEGLAS.TMP` (try **Load** on the Spin template editor with
WINEGLAS.TMP, then OK and Do Spin). The disk's `README.DOC` says that converters for other 3D formats were planned, one for Wavefront in
November 1988. A file box lists files on the left; "Filename:" is on the right, with **OK** and **Cancel**. Press **Esc** before typing. The Sectional box's Load
does not check what it is given: a file of another kind with a `.CS1` name brings up a box of nonsense characters; press Return to get rid of it.

## Limits

With 4 MB and no stereo buffers, **Object > Status** shows a maximum of 15000 vertices and 30000 faces; up to 80 objects. Coordinates are 16-bit
whole numbers; "WARNING: This object extends outside CAD-3D's universe!" [Save] [Cancel] warns that an object is too big for CAD-3D.

## Messages worth knowing

All these are the program's own texts, in addition to those quoted above: "That is not a valid 3D object file!", "Partial file read!", "Invalid
file!", "File too large to merge!", "Can't create that file!", "Write error on file!", "Can't open that file!", "No active object selected!",
"Vertex workspace full!", "Face workspace full!", "Not enough workspace for that operation!", "Object too large for available memory!", "You
must provide a name for this object!", "Bad numeric value! Try again.", "Invalid corner selection!", "Must have at least two points!", "Run-time
error # SS1 / SS2 / ST1", "Can't find resource files!" (the two `.RSC` files are not beside the program), "Can't allocate RAM!", "WARNING:
Configuration file corrupted!", "Your printer is not ready to receive data."

## What is saved

Hidden vertices and objects switched off in **Object > View** are saved like any others; only **Kill** and **Delete** remove things. An open
line extruded comes out as a wall with faces on both sides.

## Traps

- **Selecting needs CONTROL.** If "nothing happens", that is usually why.
- **One click on Use Path or Variable Twist only switches it on**; double-click to draw. If the double click is not taken, try again.
- **Vertex** adds vertices; it does not move them.
- **Delete** does not ask, and there is no Undo.
- Making a primitive **overwrites** the Spin or Extrude template and settings (it asks first).
- The file box keeps the last name: **Esc** first. Saving over a file does not ask.
- In the path editor and the twist graph, **Return means Exit**. In the Quit box, Return means **OK**.
- The **Quit** question does not mention unsaved objects: save first.
- A new object needs a name that is not already in use.
- Zoom 1 makes a 1000-unit object tiny; try zoom 4.

## About the program

Cyber Sculpt was written by **Tom Hudson**, who also wrote CAD-3D, and published by **Antic Publishing** in 1988. According to published
histories it cost $89.95 and was followed by a version 1.1 in January 1989; this guide describes 1.0.
