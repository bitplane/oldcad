# Using Metasequoia LE 2.1a (Windows, 2003)

[![A wooden owl](pictures/metasequoia-le.png)](https://youtu.be/C7rdgRtJnX8)

Metasequoia (メタセコイア) is a Japanese polygon modeller: you build 3D shapes
out of points, lines and three- or four-cornered faces, colour them, and save
or export them. **LE** ("limited edition") 2.1a, shown as "MetasequoiaLE
R2.1a", is the freeware edition. It is by **O. Mizno**, Copyright (c)
1998-2003 (Help > About reads "R2.1 ... 1998-2001"). The menus are in English or Japanese; the HTML help is mostly
Japanese.

There's a [film of drawing a wooden owl](https://youtu.be/C7rdgRtJnX8) in it.

## What LE does not have

These are only in the shareware
Metasequoia:

- the four-view screen (LE shows the perspective view only; the top, front and
  side directions are reached with F1-F3)
- display of background images
- vertex colour and curved-surface weights (there are no buttons for them)
- the fractal terrain maker
- some file input (the help names 3DS) and output (LWO, 3DS, VRML, OBJ)
- the standard plug-ins (text, lathe solids and so on) and the plug-in SDK

## Running it

- Unzip `mqle21a.zip` into a folder and run `Metaseq.exe`. There is no
  installer; deleting the folder removes it.
- Windows 95 to XP, 32 MB of memory. Direct3D view needs DirectX 5 or
  later, OpenGL view needs `OPENGL32.DLL`.
- It also runs under Wine. If the OpenGL
  view stays black, set the string `UseEGL`=`N` under
  `HKCU\Software\Wine\X11 Driver`. If clicks and drags do nothing, set
  `GrabPointer`=`N` there.
- At the first start choose a language. "Other Language" gives English.
- Settings are kept in `metaseq.ini`. Delete it to get the defaults
  back.

## First things to do

1. The first start says **"Now basic mode is set."** Press OK, maximise the
   window, and untick **File > Basic mode**.
2. In the **View** group of the command panel, click **GL**. The default,
   **GDI**, draws wireframe only, so faces and colours do not show.

Close the program with File > Exit and it remembers all three (window, basic
mode, GL). If it is killed, it forgets.

**What basic mode hides:** the UV, Map, Bevel, Blob, Paint and BkImg tools;
the Rc, Rp, CObj, Grid and Sym buttons and the YZ ZX XY Ax buttons; Insert;
the Paint and Edit panels; "in a current object / material" and Lock selection
in Edit; Fix, Store, centre of rotation and Fit to view in Attribute; Shift the
position, Join closed vertices, Delete overlapped faces, Attach current material
and UV-Wrapping in Object; background images and the "Show" ticks in View.

## The screen

- **Menu bar:** File, Edit, Attribute, Selected, Object, View, Panel, Help.
- **Status line** under it: what the mouse buttons do with the current tool
  (a few messages stay Japanese). At its right end the number of selected
  vertices (**V:**) and faces (**F:**), and **Sel Lock**.
- **Command panel** on the left, in six folding groups: **System**, **Edit**
  (the same things as the File and Edit menus, and hiding faces), **Command**
  (the tools), **Edit Option**, **View**, **Lighting**. If it does not
  fit, drag an empty part of it to scroll.
- **The view**, with a small title bar: **Pers**, then Pt Ln Fc Si Fr Img and
  three view icons.
- **Floating panels** for the current tool's options and for objects,
  materials and painting.

The axes are X (red, to the right), Y (green, **up**) and Z (blue, depth). The
ground grid is the ZX plane. Each face has one front side; it is not seen from
behind.

### Mouse and view

| To | Do |
|---|---|
| Turn the view | drag with the right button |
| Move the view | drag with the middle button |
| Zoom | hold right, then left, and drag; or the wheel; or the **View** tool's Zoom (drag up to zoom in) |
| Side / front / top view | F2 is top, F1 left, F3 front (changeable in Configuration > Keyboard). The view's title changes from **Pers** to **Ortho** for a parallel view |
| The same from the back | Shift+F1 to F3 |
| Parallel or perspective | F4; if it does nothing, use Set View, below |
| Remember a view | Shift+F5 to F8; F5 to F8 brings it back |
| Frame the selection or everything | Ctrl+F |
| A lost view, or back to perspective | View > Set View, press Initialize. Shift+View > Set View resets without the dialog |

The **View** tool has Zoom, Move, Rotate, Perspective and Dolly (zoom and
perspective together).

### The View group of the command panel

| Button | Meaning |
|---|---|
| GDI | plain Windows drawing, wireframe only |
| MQR | the program's own renderer |
| D3D | Direct3D (right-click shows free video memory) |
| GL | OpenGL |
| YZ ZX XY | show a ground mesh on that plane |
| Ax | show the axes |

**Lighting** turns the light's direction.

### Edit Option buttons

| Button | Meaning |
|---|---|
| X Y Z | which axes a move or scale may use |
| W / S | work in world axes or in screen directions |
| Pt Ln Fc | whether vertices, lines, faces can be picked |
| Rc / Rp | drag a box or a lasso to select while in Select or Move, without changing tool |
| CObj | pick only in the current object |
| Grid | snap to the grid (spacing in View > Grid) |
| Sym | symmetrical editing |

In world mode, holding Ctrl while moving goes along Y (or Z, as set in
Configuration).

## A first model: a cup

Positions of buttons are by name; use a maximised window.

1. Start `Metaseq.exe`. Leave basic mode and click **GL** as above.
2. **File > New**. Click **Primitive** in the command panel. In the Primitive
   panel click the cube (top row, middle), then the **Create** button at the
   bottom of that panel.
3. Click **Select**. Press **Ctrl+D** (the new box is still selected), then
   click the middle of the top face. The status line shows F:1.
4. **Selected > Extrude faces** (Ctrl+E): Type **Normal**, **Offset 0**, untick
   **Select side**, OK.
5. Click **Scale**, then **Number** in the Scale panel. With **Proportionally**
   ticked type **0.8** in X and press Tab (Y and Z follow). Leave Center as
   offered (0 / 100 / 0). OK. The top now has a rim.
6. **Ctrl+E** again: **Offset -160**, Select side still unticked, OK. The box
   is a cup.
7. **Ctrl+M** (Material Panel): **New**, then **Prop**. Set **H 200**, **S 70**
   (V stays 100), OK. Ctrl+M closes the panel.
8. **Object > Attach current material to non-material faces**: the cup turns
   blue.
9. **Object > Mesh smoothing**, Segment **4**, OK: the cup is rounded.
10. **File > SaveAs**, name `cup`, type **Metasequoia Document (*.mqo)**.
    **File > Exit**.
11. Start again, **File > Open**, `cup.mqo`. Type the name with its ending:
    plain `cup` can get "File does not exist".

## Selecting

The status line shows how many vertices and faces are selected. **Edit >
unselect all** is Ctrl+D, **select all** Ctrl+A. Clicking a selected thing
unselects it.

**Select** tool, with a mode in its panel:

| Mode | Does |
|---|---|
| Normal | click a vertex, line or face. Shift+click adds. Shift+drag picks or unpicks a run of them |
| Joined face | click: all faces joined to that one |
| Belt | click a line: the ring of faces running from it (on a box's upright edge, the four sides) |
| CurObj | click something to make its object the current one |

**Rect** selects by dragging a box, **Rope** by drawing a freehand outline.
Shift adds, Ctrl takes away. A box dragged round part of a shape takes the
vertices inside it and the faces that lie wholly inside.

Edge selection works only in Normal mode.

## The tools of the command panel

### Changing what is selected

| Tool | Use |
|---|---|
| **Move** | Drag on the selection, or type in the panel: **Rel** is a distance from where it is, **Abs** a position. OK applies. |
| **Scale** | Drag on the selection to scale all round. **Number** opens a dialog with Scaling and Center for X, Y, Z and a **Proportionally** tick. Panel buttons: Proportional, Screen, X, Y, Z. |
| **Rot** | Drag for free (trackball) turning. **Number** asks for one axis, the Angle and the Center. Panel: Trackball, Screen, X-axis, Y-axis, Z-axis. Shift turns in steps of 15 degrees. |
| **UV** | Shifts the texture coordinates of the selection: tick U, V, type the amounts, OK. Or drag. |
| **Map** | Gives selected faces texture coordinates (see Materials and textures). |

Screen scaling and screen rotation in perspective distort the shape.

A drag on empty space with Move, Scale or Rot unselects. After Ctrl+Z of a
move nothing is selected.

### Faces

| Tool | Use |
|---|---|
| **Primitive** (P) | Ready-made shapes, below. |
| **Create** (F) | Click points one by one. Choose Line, Tri or Face: a line is made at the 2nd point, a triangle at the 3rd, a quad at the 4th (right-click after 3 makes a triangle). **Front / Back / Both** says which side faces you. **Ctrl+click** snaps to the nearest vertex. Right-click cancels. **Undo** takes back a point. |
| **Del** (D) | Click a face to delete it. Its vertices stay. |
| **Invert** (I) | Click a face to turn it over. |
| **Extrd** (E) | Drag on a face, right to pull out, left to push in. **Normal** keeps neighbouring faces joined; **Bevel** narrows the top (and separates neighbours). |
| **Mat** | Click a face to give it the current material. |

Del, Invert and Mat act on the face you click, not on the selection.

### Lines and vertices

| Tool | Use |
|---|---|
| **Pull** (H) | Drag from a line: a new quad grows from it. Pressing the right button during the drag shares a corner with an existing vertex. |
| **Bevel** | Click a line, type a width, OK: the edge becomes a flat strip. Holes are left at the corners; use **Selected > Round** to avoid that. |
| **Magnet** (B) | Drag a vertex and its neighbours follow, less the farther they are. Choose one of 4 falloff shapes, **Range** (100.00; on a 200 box only the dragged vertex moves at 100, neighbours follow at 300), **Set Range** (drag to set it), **Only selected**, **Joined distance** (measure along the surface, not through space). Current object only. |
| **Wire** (W) | Five buttons, top to bottom: **make a triangle** (drag between the far ends of two lines that share a vertex, or drag an edge), **split a quad** (drag its diagonal), **insert a vertex** on a line (click it), **swap** the shared edge of two triangles (click it), **remove** the shared edge of two triangles to make a quad (click it). |
| **Knife** (K) | **Cut with a knife:** drag right across faces, they are split along the line. **Cut straight faces:** drag from one edge of a quad to the opposite edge; the neighbouring quads are cut too. **Erase chained lines:** click a cut line to undo such a ring. |

Pressing a tool's key again while it is active steps through its
options (S in Select, for instance).

### Misc

| Tool | Use |
|---|---|
| **Blob** | Metaballs, below. |
| **Paint** | Paints on the texture, below. |
| **BkImg** | Moves and sizes background images; LE shows none. |
| **View** | Zoom, Move, Rotate, Perspective, Dolly. |

## Primitives

The Primitive panel has nine shape icons (top row: flat, cube, sphere; middle:
cylinder, torus, tube; bottom: cone, rounded box, rounded cylinder), a **Property** button, X Y Z fields
for the position and **Create**. Property has one tab per shape. All tabs have
**UV-Mapping**, **Attach current material** (on) and **Create as new object**
(off). The new shape is left selected.

| Shape | Default size and division | Faces |
|---|---|---|
| Flat | 200 | 1 |
| Cube (box) | 200 | 6 |
| Sphere | U 8, V 8, radius 100 | 64 |
| Cylinder | U 8, V 1, radius 100, height 200 | 24 |
| Torus | U 8, V 8, radii 80 and 100 | 64 |
| Tube | U 8, V 1, radii 80 and 100, height 200 | 32 |
| Cone | U 8, V 1, radius 100, height 200 | 16 |
| Rounded box | | 182 |
| Rounded cylinder | | 88 (the dialog says 80) |

The default box runs from -100 to 100 on each axis. With X set to 150 it runs
from 50 to 250.

## Objects

A document holds several **objects**, which work like layers. **Panel > Object
Panel** (Ctrl+Q) lists them: eye = visible, lock = not editable, then the name.
The highlighted one is the **current object**; new faces go into it and the
Object menu acts on it.

| Button | Does |
|---|---|
| New | an empty object |
| Clone | a copy of the current one |
| Delete | remove the current one |
| Prop | Object Property |
| Misc | Show only current, Show all, Lock non-current, Unlock all, Merge all |

Shift+click a name selects the object's parts, Ctrl+click unselects
them; Alt+click an eye shows only that object, or all; drag a name onto
another to merge them, Shift+drag to reorder.

### Object Property

Name, line colour (an × on the swatch means the colour from
Configuration; right-click brings the × back), Visible, Lock, and counts of
vertices, faces, lines, triangles, quads and patches. Then four settings that
change **what you see, not the mesh**:

- **Patch** (curved surface): Flat, Spline Type1, Spline Type2, with Segment
  (4). It works on quads; a triangle is curved only when all its three
  neighbours are quads, otherwise a hole appears. On an open surface Type1
  stays away from the edges and Type2 keeps close to them.
- **Mirroring:** None, Separated, Joined, with an Axis. You model one half and
  see both. Joined also makes faces between the halves; **Restrict distance**
  (100.00) stops it for parts farther than that from the mirror plane.
  On a box standing clear of the plane the two look the same.
- **Lathe:** tick it, set Seg. (12) and the axis X, Y or Z: the object's
  **lines** are spun into a surface. Draw the profile with Create > Line.
- **Smoothing:** the "E" tick and an Angle (59.5). Edges flatter than the angle
  are shaded smooth. It is display only and needs View > Smooth
  shading.

**Object > Freeze** turns patch and mirror into real faces. Shift
while choosing it freezes every object. Other formats than MQO are
usually frozen on output.

## Mirror, symmetry, lathe: which to use

- **Object Property > Mirroring:** live, one half of the data.
  Recommended by the author for symmetrical figures.
- **Selected > Mirror:** makes a real, mirrored copy of the selected faces
  across YZ, ZX or XY. The copy does not share vertices; join them with
  Object > Join closed vertices.
- **Sym** button: edits the matching vertex on the other side at the
  same time, in Create, Move and Magnet and some others, not Rotate. A vertex
  with no partner is held at X=0.

## Blobs (metaballs)

**Blob** opens a panel of shape buttons. A click places a blob; blobs near each
other melt into one surface. **Polygonise**, with "Interval of Grid" (smaller is
finer), makes a new mesh object and removes the blobs. Polygonise before
exporting to any format but MQO.

The other buttons delete, copy, move, rotate and scale a blob by
clicking it (Shift scales evenly), and open its settings: position, angle,
size and density. A negative density dents the other blobs.

## Materials and textures

**Panel > Material Panel** (Ctrl+M). The highlighted material is the current
one.

| Button | Does |
|---|---|
| New | a new material ("mat1") |
| Clone | copy the current one |
| Delete | delete it |
| Prop | Material Property |
| Misc | Delete unused materials, Delete all, Load from file, Save to file (`*.mqm`) |

Shift+click a material selects its faces, Ctrl+click unselects; drag
one onto another to merge, Shift+drag to reorder.

To put a material on faces: **Object > Attach current material to non-material
faces**, or select faces and **Selected > set material to faces**, or the
**Mat** tool.

**Material Property:** name, a colour wheel (HSV) with a **Color library**, and

| Setting | Default | Meaning |
|---|---|---|
| alpha | 1.00 | opacity, 0 is invisible |
| diffuse | 1.00 | brightness where the light falls |
| emission | 0.25 | brightness regardless of the light |
| specular | 0.00 | highlight strength |
| power | 5.00 | how tight the highlight is |
| ambient | 0.25 | share of the scene's ambient colour (View > Document Information) |

Under **Mapping**: **tex** (picture), **alpha** (transparency picture) and
**bump**, each with Ref and Show.

Picture names are relative to the folders set in Configuration >
System (`Texture`, `Alpha`, `Bump` beside the program), on the same drive as
the program, at most 63 characters. A name that does not exist, with its
extension, makes a new picture. Bump mapping shows only on the preview ball.
The file holds only the name, so keep the picture with the model.

### Giving faces texture coordinates

- **Map** tool: pick plane, cylinder or sphere; use **Select face**; place the
  shape with Move, Rotate, Scale, InvU, InvV, **Fit selected** or **Fit
  CurObj** (or type in **Property**), then **OK**. **Realtime** previews.
- **Object > UV-Wrapping** maps the whole current object: tabs "Cylindical"
  [sic] and Spherical. The cylinder has a Center Point and a Height (100): one
  copy of the picture covers that much height, so a 200 box gets two.
- Primitives made with **UV-Mapping** ticked already have coordinates.

### Painting

**Paint** works on faces whose material has a texture. It opens the Paint panel
(menus File, Edit, View; Brush, Palette, Color, zoom) and asks "Are you sure to
begin drawing?". Then drag on the model: "L=Paint Shift+L=Spoit color". **Undo
painting from the Paint panel's Edit menu**, not with the main Undo.

Paint panel menus: File: reload from file, save to file, resize (only
powers of two, 64 to 4096), scroll. Edit: undo, store to and restore from a
buffer, copy and paste. View: show on the model while drawing.

**Trap:** in LE, Save to File, Resize, Scroll and Effect are greyed. The
painting shows on the model but the picture on disk does not change.

## Menus

Items are greyed when they have nothing to act on.

### File

| Item | Key | |
|---|---|---|
| New | Ctrl+N | empty document with one object "obj1" |
| Open | Ctrl+O | replaces the document; all supported types |
| Save | Ctrl+S | save over the current file |
| SaveAs | | also the way to export |
| Insert | Ctrl+I | add a file's objects to this document. On a clash of names, "Overwrite Object" offers Merge, Create as new object, Merge all, Create as all new objects |
| Configuration | | below |
| Basic mode | | show fewer commands |
| Latest Files | | recent files |
| Exit | | |

### Edit

| Item | Key |
|---|---|
| Undo, Redo | Ctrl+Z, Ctrl+Y |
| select all | Ctrl+A |
| invert all the selection of vertices / of faces | |
| unselect all | Ctrl+D |
| select all in a current object | Ctrl+B |
| invert the selection of vertices / faces in a current object; unselect all in it | |
| select / unselect all the faces in a current material | |
| Lock selection | Space |

**Lock selection** stops Select, Move and some other tools adding or removing
selection; menus are not affected.

### Attribute

| Item | Key | |
|---|---|---|
| Hide selected faces | Ctrl+H | out of the way for now; edges stay drawn |
| Hide unselected faces | Shift+Ctrl+H | |
| Show hidden faces | Ctrl+G | |
| Fix / Unfix selected faces and vertices | | meant to stop fixed parts moving; see below |
| Fix selection | | clicking no longer unselects what is selected now (Ctrl+D still does); more can be added |
| Store selection, Restore selection | Shift+Ctrl+1 to 4, Ctrl+1 to 4 | four slots, "Part 1" to "Part 4" |
| Set center of rotation | Ctrl+W | turn the view about the selection (the origin with nothing selected). Works with the centre of rotation set to "Fix" in Configuration |
| Fit to view | Ctrl+F | frame the selection, or everything |

**Fixing is not a safe lock.** A fixed face dragged by itself with Move stays
where it is. But with the whole box selected, dragging moved the fixed face
along with the rest, and so did a typed move. To protect parts, hide them or
put them in another object and lock it.

### Selected (acts on the selection)

| Item | Key | |
|---|---|---|
| Cut, Copy, Paste | Ctrl+X, C, V | Paste puts the faces in a new object. It works between two running copies of the same version |
| Delete | Del | a deleted face leaves its vertices |
| Invert | | turn faces over |
| double side face | | add a back face to each |
| set material to faces | | give them the current material |
| Extrude faces | Ctrl+E | Type Normal or Bevel, Offset (negative pushes in), Select side. Offset 0 then Scale makes an inset |
| Mirror | | YZ, ZX or XY |
| Move faces to a new object | | |
| Merge two triangles | | two selected triangles become a quad |
| Triangulate selected faces | | quads become pairs of triangles |
| Symmetry | Ctrl+R | move two selected vertices to mirror-image places across X = 0; unequal heights are averaged |
| Join vertices | Ctrl+J | selected vertices of one object meet at their midpoint, at once |
| Align vertices | | set the selected vertices to one X, Y or Z. Tick **Apply** for each axis; the Min and Max buttons fill in Position. **X is ticked when it opens**: untick it unless you want every X moved too |
| Flatten | | "Weight" 0.50, slider Rough to Flat; pulls the selected vertices toward one another (on a whole box the corners move inward) |
| Round | | "Length": chamfers the edges (10 on a whole box: 24 vertices, 26 faces) |

The full Metasequoia adds plug-in items here.

### Object (acts on the current object)

| Item | |
|---|---|
| Freeze | make patch and mirror into faces (ticks for each) |
| Shift the position | shows the Bounding Box; "Move center / min / max to 0" on chosen axes |
| Join closed vertices | weld vertices nearer than "Closed distance"; "Apply selected parts only" |
| Reduce polygons | "Vertices after reduction". The result is all triangles; texture coordinates are lost |
| Mesh smoothing | "Segment": divides faces and rounds the shape (a box with 4 becomes 98 vertices, 96 faces) |
| Align faces | make all faces point the same way. The surface must be closed, and it may choose inward: then Invert |
| Delete overlapped faces | where two faces lie in the same place, remove one |
| Unify faces | remove one side of two-sided faces |
| Attach current material to non-material faces | |
| UV-Wrapping | see Materials and textures |

### View

| Item | |
|---|---|
| Document Information | counts, ambient colour, light direction |
| Set View | Head, "Pich" [sic], Bank, Zoom, Pers, Initialize |
| Grid | snap Interval (10) and its axes; Mesh Size (500), mesh Interval (50), "Auto interval of mesh" |
| Set background images | takes a path, but LE shows no image |
| Show precisely | accurate colour and light (on) |
| Show textures | |
| Smooth shading | |
| Show only faces in a current object | |
| Show only lines and vertices in a current object | |
| Show selected parts only | unselected vertices and lines are not drawn; faces stay |
| Lines overwrite faces | draw edges and points even when a face is in front |

Turning the first three off makes drawing faster.

### Panel

Paint Panel (Ctrl+P), Object Panel (Ctrl+Q), Material Panel (Ctrl+M), Edit
Panel. The Edit Panel moves, scales and turns the selection axis by
axis without changing tool; Shift turns in 15 degree steps. A panel dragged to
the edge of the window docks there; hold Ctrl to prevent it.

### Help

Index (the help pages, also in the `help` folder), About, Homepage.

## Configuration (File > Configuration)

| Tab | Settings |
|---|---|
| Screen | Language (English, Japanese), Style (button layout; `DefLarge.style` for bigger buttons), Command Panel left / right / off, Status bar, panels "Show in main window" |
| View | colours, point size |
| Preview | Direct3D and OpenGL options, maximum texture size (512) |
| System | Max Undo (100), Max memory (8.0 MB), Tex / Alpha / Bump folders, drag and drop, import size multiply or divide, file types to relate |
| Mouse | right button = Rotate view, middle = Move view, both = Zoom, cursor, wheel (1.60) |
| Action | XY or XZ work plane, unselect on empty click, pick distances (vertex 7.2, line 6.4), view speed (100), centre of rotation, symmetry distance (5.00) |
| Keyboard | what F1, F2, F3 show (Left, Top, Front) |

## Files

The native format is **`.mqo`** (Metasequoia Document), a plain text file with
everything: objects, faces, materials, texture coordinates, blobs, the view.
Materials alone go to `.mqm`.

**Open** also reads DXF (3DFACE entities only), SUF (DoGA CGA System),
LWO (not the layered 5.x-and-later kind fully), ROK (Rokkaku Daiou), COB
(trueSpace, binary only) and OBJ (materials ignored). Faces with more than four
corners are split.

**SaveAs** types and their options:

| Type | Options (defaults) | Carries |
|---|---|---|
| `.mqo` | | everything |
| `.suf` DoGA CGA System | Attribute file (on; writes `.atr` too), Normal (Smooth) on, UV Mapping on | faces, smoothing, colour, mapping |
| `.dxf` AutoCAD | Object's name as layer (off), Triangles have four points (off), Return code (CR/LF) | shape only; all objects merged unless layers |
| `.cob` Caligari trueSpace | Scale x0.01, Texture and Bump folders, Unit cm | nearly everything but blobs |
| `.x` Direct3D Retained Mode | Scale x0.01, Normal vector (off), UV Mapping (off) | text file, one object |
| `.sce` SoftF/X | UV Mapping (off), Texture folder | |
| `.rds` Ray Dream Studio | Scale x0.1, UV Mapping (on) | |
| `.pov` POV-Ray | "pov" or "inc" (inc also writes a scene file that includes NAME.inc) | |

Every export dialog also has Multiply and "x 0 digit", an Axis preset, Swap XY
/ YZ / ZX, Invert X / Y / Z, **Flip Right and Left** and **Invert Face**.
Import dialogs have the same plus "Move to center".

SUF and COB files read back with the default settings give the right shape, but
a textured box shows no texture afterwards: check the material. **DXF does
worse:** written and read back with the defaults, a box comes back inside out,
and ticking "Flip Right and Left" at import did not cure it. DXF has no face
direction; after import use Object > Align faces or turn the faces
over.

Seen in exports made with the default settings:

- **SUF writes whole numbers only.** A corner at 100.78 becomes 101 and 0.34
  becomes 0. For fine detail set Multiply in the export dialog, or use another
  format.
- Hidden objects are exported like the others.
- Lines (two-point faces) are left out of SUF, DXF, X and POV files. RDS keeps
  them.
- Mirroring, Lathe and Patch are written as the finished surface, not as the
  setting.

The COB export writes the texture folder's full path into the file:
check it in the dialog if that matters.

## Keys

| Key | Tool | Key | Tool |
|---|---|---|---|
| S | Select | M | Material panel/command |
| R | Rect | H | Pull |
| G | Rope | B | Magnet |
| V | Move | K | Knife |
| Q | Scale | W | Wire |
| C | Rotate | X | View move |
| U | UV | Z | View zoom |
| P | Primitive | A | View rotate |
| F | Create | Del | delete selection |
| D | Delete face tool | Space | lock selection |
| I | Invert face tool | | |
| E | Extrude tool | | |

The list is from the program's `Data\shortcut.txt`, which also says
how to change keys: copy it to `shortcut.dat` and edit that. Ctrl keys are
given with the menus above.

## Traps

- "Nothing is shown but lines": the view is GDI. Click GL.
- Commands are missing: basic mode is on.
- A new primitive is already selected, so clicking it *unselects*. Press
  Ctrl+D first.
- "Document has changed. Do you want to save the changes?" has **Yes** as the
  default: Return overwrites the open file.
- SaveAs remembers the last file type. Look at it before pressing Save.
- Patch, mirroring, lathe and smoothing only change the display until Freeze
  (smoothing never becomes geometry).
- Extrude faces starts with "Select side" ticked; once unticked it stays so for
  the session.
- Paint cannot save its picture in LE.
- Align vertices has X ticked when it opens.
- Some messages stay Japanese in English mode, and show as garbled letters on a
  system without Japanese support.
- DXF comes back inside out (see Files).
