# Using Active Dimensions 3 v2.2 (Windows, 2000)

[![A darning mushroom](pictures/active-dimensions-3.png)](https://youtu.be/wRPZPcYU43A)

Active Dimensions 3 ("AD3") is a small 3D modelling program by Robert Lee,
published under the name Micro Instructions. Version 2.2 is dated 18 September
2000. You build a scene from ready-made solids, move them by eye, combine them
with Boolean operations, round blocky "outlines" into smooth shapes, pose
jointed arms and view the result shaded. A second program, **Outline**
(`Outline.exe`), draws 2D profiles that AD3 turns into flat or revolved shapes.

This guide covers the freely distributed **Demo**. The demo of the 3D editor
**cannot save, export or save pictures**. The demo of Outline **does save
`.ad3` files**, with at most twelve points in a profile. The full version was
sold for US$50 with a Parts Library (program's documentation).

Where a statement rests only on the supplied documentation
(`documentation.html`, `Outline Readme.txt`) or on text stored in the program,
it says so.

There's a [film of drawing a darning mushroom](https://youtu.be/wRPZPcYU43A) in it.

## Running it today

- Unzip the whole package into a folder of its own and run `Ad3cad.exe` for
  the 3D editor or `Outline.exe` for the 2D editor. Nothing has to be
  installed, and there is no key or registration step. It runs under Wine 11
  on Linux.
- The package also has an installer, `ad3setup.msi` (documentation).
- Listed systems: Windows 95, 98, ME, NT 4.0 and 2000, 16-bit colour or
  better, 12 MB of disk (documentation).
- If a splash picture appears, click it.
- The 3D editor's window has a fixed, small size. It cannot be maximised.

## First job: draw a cone and look at it in 3D

**In Outline**

1. Start `Outline.exe`. You see an empty white canvas with **File** and
   **Edit** menus.
2. Click at the **very left edge** of the canvas, about a quarter of the way
   down. The left edge is the axis of revolution.
3. Click lower down, about a third of the way across.
4. Click on the very left edge again, level with the point from step 3. You
   now have two lines, a slope and a base. The side along the axis is not
   drawn and does not need to be.
5. Press **Alt+F**, then **S** (**Save As Surface of Revolution...**). Type
   `cone.ad3` and press Enter.

**In the 3D editor**

6. Start `Ad3cad.exe`. Press **Ctrl+O** and open `cone.ad3`. A grey shape
   appears on the left of the black scene. Seen from the front, a cone looks
   like a triangle.
7. Click the first round button under the large round control. The box below
   the buttons now reads **Rotate**.
8. Drag downwards on the shape. It tips towards you and shows that it is
   round.
9. Click red in the colour strip at the lower left. Right-click the cone
   without moving the mouse and choose **Apply Current Color**.

You cannot save the result from the demo. Your `cone.ad3` from Outline is
still there to open again.

## The 3D editor screen

- **Menu bar:** File, Edit, Interactions, Render, Help.
- **Ten shape buttons**, top left, in two columns.
- **Dynamic Transformation Control (DTC):** the large round control with yellow
  arrows and green rings.
- **Four round buttons:** Rotate, Scale, Translate, Inverse Kinematics.
- **Mode box:** shows what the mouse will do, for example `Select`, `Rotate`,
  `Scale`, `Translate`, `Inverse Kinematics`, `Paint Polygons`, `Pick Color`,
  `Position Light` or `Difference`.
- **Colour picker**, lower left: a rainbow square, a strip of fixed colours and
  two boxes showing colour.
- **The scene**, the rest of the window.

There are no rulers, units, dimensions or boxes for typing coordinates or
sizes. Everything is placed by eye.

## Adding shapes

Click a shape button and choose from its menu. The shape appears on the left of
the scene, already selected, in the current colour.

| Button (column, row) | Menu |
|---|---|
| Left, 1: Miscellaneous | Outline Block, Plane, Tiled Plane |
| Right, 1: Cones | Cone, Pyramid |
| Left, 2: Extruded polygons | Extruded Hexagon, Extruded Octagon, Extruded Pentagon, Extruded Triangle |
| Right, 2: Cubes | Cube, Soft Cube, Softer Cube, Softest Cube |
| Left, 3: Joints | Mechanical Joint (inverse kinematics), Organic Joint (inverse kinematics) |
| Right, 3: Cylinders | Cylinder, Soft Cylinder, Softer Cylinder, Softest Cylinder |
| Left, 4: Diamonds | Round Diamond, Soft Diamond, Softer Diamond, Softest Diamond |
| Right, 4: Sphere | Sphere |
| Left, 5: Platonic solids | Dodecahedron, Icosahedron, Octahedron, Tetrahedron |
| Right, 5: Toruses | Torus - Small Pipe, Torus - Medium Pipe, Torus - Large Pipe |

**Outline blocks** are the shapes that can be joined and then rounded: Outline
Block, Cube, Octahedron, Tetrahedron and Pyramid (documentation).

## Selecting and moving

Click a surface to select it. It is drawn with light blue polygon edges while
**Edit → Highlight Selection** is ticked. **Ctrl+A** selects everything,
**Ctrl+D** nothing.

### With the round buttons

Choose a button, then drag on the object in the scene.

| Button | Left drag | Right drag |
|---|---|---|
| Rotate | Turns the object freely | Also rotates (documentation) |
| Scale | Right makes it larger, left smaller, in all directions | Stretches it horizontally or vertically |
| Translate | Moves it across the screen | Drag up to move it away, down to bring it nearer |
| Inverse Kinematics | Drag the free end of a joint and the rest follows (documentation) | |

### With the DTC

The control turns to match the selected object's own axes, so it moves the
object along those axes even after you have rotated it.

- **Left-drag a yellow arrow:** move along that axis.
- **Right-drag a yellow arrow:** scale along that axis.
- **Press and hold on a green ring:** the object turns about that ring's axis
  for as long as you hold. The other mouse button turns it the other way, and
  moving the pointer sideways from where you pressed speeds it up
  (documentation).
- **Right-drag the arrow that points out of a flat surface:** extrude it (below).

### Undo

**Edit → Undo** (**Ctrl+Z**) reverses moves and Boolean operations. It did not
remove an imported part, so be careful with **Import Part**.

## Extruding a flat shape

Only flat shapes made with Outline's **Save As Planar Geometry** can be
extruded (documentation).

1. Open the flat shape.
2. Choose **Rotate** and tilt it well away from the front view, so that the
   arrow pointing out of the surface is easy to reach on the DTC.
3. **Right-drag** that arrow outwards and release. If the shape only stretches
   within its own plane, you had the wrong arrow: press Ctrl+Z and try another.
4. AD3 asks `Would you like to bevel the edges of the selected geometry?`
   **Yes** adds narrow bevelled edges, **No** leaves them sharp.

There is no setting for bevel width. To get a wider bevel, scale the shape down
before extruding and scale it back afterwards; for a narrower one, do the
opposite (documentation).

## The right-click menu

Right-click a surface **without moving the mouse**.

### One surface

| Command | What it does |
|---|---|
| Apply Current Color | Recolours every face on the object that has the same colour as the face you clicked |
| Delete | Removes the object (so does the Delete key, documentation) |
| Duplicate | Makes a copy in exactly the same place. Drag it away with Translate |
| Mirror | Adds a mirror image, reflected across a vertical plane, on top of the original |
| Reset Orientation | Turns the object back to its default orientation |
| Set as Front | Makes its present orientation the default (documentation) |
| Connect to Outline | Joins two outline shapes |
| Create Curved Geometry From Outline | Rounds an outline shape |
| Create More Curved Geometry From Outline | Rounds it more (documentation) |
| Create Most Curved Geometry From Outline | Rounds it most (documentation) |
| Boolean Difference (A - B): Select Operand B | See below |
| Boolean Intersection (A and B): Select Operand B | See below |
| Boolean Union (A + B): Select Operand B | See below |

**Connect to Outline** and the three curved-geometry commands appear only for
outline shapes. A shape saved as a surface of revolution does not offer them.

### With everything selected

Press Ctrl+A first. The menu is then **Apply Current Color**, **Delete**,
**Front View**, **Side View** (from the right), **Top View** and **Set as Front
View**. Colouring asks `Are you sure you want to apply the current color to all
object(s) in your scene?` and recolours every face without matching. Delete
asks `Are you sure you want to delete all object(s) in your scene?`

To define your own front view, rotate the whole selected scene and choose
**Set as Front View** (documentation).

## Boolean operations

1. Position the two objects so that they overlap. **Render → Wireframe
   (orthographic)** shows the overlap clearly (documentation).
2. Right-click the object to be changed (A) and choose the operation. The mode
   box shows its name, for example `Difference`.
3. Click the other object (B).

**Difference** cuts B out of A, **Intersection** keeps only what they share and
**Union** makes one object of both. If the status area reads **Non-Solid
Result** although both objects were solids, undo, move or resize one slightly
and try again. All built-in shapes are solid except the planes and joints
(documentation). The program also holds the message `Please select two
independent objects on which to perform this operation.`

## Outlines and curved shapes

To model a rounded thing, build a rough version from outline blocks, join them
into one outline, then round it.

1. Add outline blocks (or cubes, pyramids and so on) and place them so that
   faces coincide exactly. Orthographic wireframe helps.
2. Right-click one, choose **Connect to Outline**, then click its neighbour.
   Repeat until all are one object.
3. Right-click it and choose one of the three **Create ... Curved Geometry**
   commands. The result has many more polygons.

**Edit → Create Detailed Geometry From Outline** (ticked at start) asks for the
finer mesh. Two supplied files show the method: `connect.ad3` (four blocks to
join; switch to wireframe first) and `car.ad3` (a ready outline of a car
body). For shapes with holes, Boolean operations on blocks also give an outline
surface; combine the tool blocks first and subtract them in one step
(`simple.ad3`, documentation).

## Joints and inverse kinematics

Add a mechanical or organic joint, or open `inverse kinematics.ad3` (a robot
arm). Click the fourth round button and drag slowly on the tip of the smaller
end, or of the arm. Inverse kinematics works only on joints (documentation).

## Colour and light

- Click a colour in the rainbow square or the strip to set the current colour.
  **Edit → Choose Custom Color...** opens the Windows colour dialog for exact
  red, green and blue values.
- **Interactions → Paint Polygon Face:** select an object, then click single
  faces to paint them. It does not work with everything selected
  (documentation).
- **Interactions → Pick Color:** click a face to take its colour. It appears in
  the upper colour box.
- **Interactions → Position Light:** drag in the scene to move the light.
- **Edit → Background Color → Black** or **White**.

## Rendering

| Render menu | Shows |
|---|---|
| Wireframe (orthographic) | Edges only, without perspective or colour |
| Wireframe (perspective) | Edges only, with perspective |
| Flat Shading | Each polygon in one shade |
| Gourand Shading | Smooth shading; the setting at start (the menu's spelling of "Gouraud") |
| Phong Shading | Smooth, with highlights. With fewer than 13 polygons in the scene it draws shadows (documentation; `shadow.ad3` shows one) |
| Phong Shading (Antialiased) | Phong with smoothed edges, for a final view |

Clicking selects according to what Flat Shading would show, even in other modes
(documentation). Render mode and background colour stay as you set them when
you open another file.

## Files

### Menu File

| Command | Key | In the demo |
|---|---|---|
| New | Ctrl+N | Clears the scene. With unsaved changes it asks `Save changes to untitled?` (Yes, No, Cancel) |
| Open... | Ctrl+O | Opens an `.ad3` file of format 2.2 |
| Save As... | Ctrl+S | Refused |
| Save Image... | | Refused (would write a `.bmp`) |
| Import Part... | | Adds the contents of an `.ad3` 2.2 file to the current scene |
| Export → DXF... | | Refused |
| Export → VRML 2... | | Refused |
| Export → Wavefront... | | Refused (would write `.obj`) |
| Exit | | Closes the program. With unsaved changes it asks first |

The question says `untitled` even when you opened a named file.

The refusal reads: `You cannot save or export your work with the demo version.`

- AD3 opens only its own format. It has no DXF or other import.
- Files from releases before 2.2 (format 1.0 or 2.0) need a converter that was
  offered to registered users (documentation).
- A bad file gives `Unable to open the specified file. The file may not be in
  the proper format or version, or the file may be corrupted or too large.`.
- A file can also be dragged from Explorer onto the window (documentation). The
  program holds the message `Please drag and drop a single file.`
- Supplied models: `car.ad3`, `connect.ad3`, `engine.ad3`,
  `inverse kinematics.ad3`, `shadow.ad3`, `simple.ad3`.

The full version's VRML export does not suit painted faces: the documentation
advises against Paint Polygon Face if you mean to export VRML.

### Menu Help

**Help Topics** only says `Please see the HTML-based documentation for help
topics.` **About Active Dimensions 3** shows the splash picture with version
and copyright; click it to close.

## Outline, the 2D editor

### Drawing and editing

- **Click** empty canvas to add a point, joined to the previous one.
- **Click on a line** to insert a point there.
- **Drag** a point to move it.
- The selected point has lines through it right across the window. These can
  hide part of your outline.
- **Delete** removes the selected point. **Edit → Select All**, then Delete,
  removes all.
- The line from the last point back to the first is not drawn. It is assumed
  when you save.
- The demo allows twelve points: `This demo is limited to twelve points.`
- After choosing a menu command with the mouse, look for a stray point where
  the menu was (seen under Wine). Using the keyboard avoids it.

### Menus

| Command | Keys | What it does |
|---|---|---|
| File → New | Alt+F, N | Clears the canvas **at once, without asking** |
| File → Open Background Image... | Alt+F, O | Shows a `.bmp` behind the drawing, for tracing |
| File → Save As Planar Geometry... | Alt+F, P | Saves a flat shape |
| File → Save As Surface of Revolution... | Alt+F, S | Saves the outline turned 360° about the left edge |
| File → Exit | Alt+F, X | Closes Outline **without asking** |
| Edit → Select All | Alt+E, A | Selects every point |
| Edit → Deselect All | Alt+E, D | Selects none |
| Edit → Highlight Selection | Alt+E, H | Tick on or off |
| Edit → Clear Background Image | Alt+E, C | Removes the tracing picture |

There is no command to open an `.ad3` file again in Outline. A profile you have
closed or cleared has to be redrawn.

### What gets saved

- **Planar:** the outline becomes a flat surface made of triangles, two fewer
  than the number of points.
- **Revolution:** the outline is swept round in 24 steps. A profile that starts
  and ends on the left edge gives a closed solid. Click right on the edge: a
  point a pixel away leaves a tiny hole along the axis.
- The size you drew does not matter. The shape is scaled so that its larger
  dimension is 100 units, and it appears on the left side of AD3's scene.
- It is saved in default grey. Colour it in AD3.

### Simple solids

| Shape | Points, in order |
|---|---|
| Cylinder | left edge (top), right, straight down, left edge (bottom) |
| Cone | left edge (top), lower right, left edge (bottom) |
| Cut-off cone | left edge (top), a little right, lower and farther right, left edge (bottom) |

The supplied `Outline Tutorial.bmp` is a lesson in tracing a pulley: open it as
a background image and follow the text in the picture. Keep a profile from
crossing itself.

### Save errors

With fewer than three points, or lines that cross, the file dialog opens as
usual but after you name the file you get `There is no valid geometry to save.
Please create a non self-intersecting outline and try again.` The program also
holds `Unable to save file. There may not be enough free disk space or the
destination drive may be write-protected.`

## Traps in short

- The 3D demo keeps nothing. Closing it loses the scene.
- Outline's **New** and **Exit** do not ask.
- Undo does not take back an imported part.
- Opening a file replaces the scene; **Import Part** adds to it.
- A right-click opens the menu only if the mouse does not move.
- A revolved shape looks flat from the front until you rotate it.
