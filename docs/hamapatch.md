# Using hamaPatch 2.9 (Windows, 2002)

[![A mortar and pestle](pictures/hamapatch.png)](https://youtu.be/pF1C4cDZIC4)

hamaPatch is a freeware 3D modeller from Japan. You draw smooth spline curves
through control points; where curves enclose an area they form a patch
surface. You can give objects materials, add lights, and export the scene to
a renderer or to other modellers. The About box reads
"hamaPatch 2.9, Copyright (C) 2000 / 2001 / 2002". Neither it nor the program
file names an author. The download has no manual or help file.

There's a [film of drawing a gold mortar and pestle sign](https://youtu.be/pF1C4cDZIC4) in it.

## Running it

- The download is one file, `hamapatch.exe`, a self-extracting ZIP. Unpack it
  and run `hamaPatch.exe`. There is no installer.
- It needs `MFC42.DLL` (Microsoft's C++ library). If it does not start, put
  that DLL beside `hamaPatch.exe`.
- At the first start "Select Resource Type" asks Japanese or English. If the
  program closes right after you choose, start it again.
- It runs in Wine 11 with OpenGL. If it dies
  with an `X_ShmPutImage` error, turn off the X server's MIT-SHM extension. If
  views stay black, set the string `UseEGL`=`N` under
  `HKCU\Software\Wine\X11 Driver`. In Wine, black rectangles may be left where
  a menu or dialog was; they are only repainting faults. Enlarging a view and
  putting it back redraws them.

## The screen

- Menu bar, then the tool tabs **Main, Camera, Patch, Multi Obj, Light,
  Mat. Axis, Render**, each with its own toolbar.
- Four views: **A** top left (looks from above: X right, Z up), **B** top right
  (perspective), **C** bottom left (front: X right, **Y up**), **D** bottom
  right (side: Z right, Y up). The X axis is red, Y green, Z blue. One grid
  square is 1 unit. **Y is up.**
- Each view has its own **View**, **Show** and **Light** menus and three small
  buttons. The third button fills the whole view area with that view; press it
  again to get four views back.
- On the right, tabs **Object, Light, Material**.
- Along the bottom, three boxes say what the Left, Middle and Right mouse
  buttons do now. **Click a box to choose something else** from a menu. At the
  start: L (Patch) Translate, M (Camera) Pan, R (Camera) Rotate1.

Picking a tool in a toolbar changes what the **left** button does. Changing
tabs alone does not: the last tool stays on the button until you click another.

## First model: a vase

1. Start the program (or File > New). Click the **Patch** tab.
2. Click **Add Point** (the 8th icon; the tooltip names it).
3. In view C (front) press the left button 1 square right of the green axis
   on the red ground line, drag to 1.5 squares right and 1 up, release. You
   now have a curve with two points.
4. Click **Add Point** again (it switches off after each use). Press **on the
   last point** and drag to 0.6 right, 2.2 up.
5. **Add Point** once more; press on that point, drag to 1 right, 3 up.
6. **Select > All**.
7. Click **Lathe** in the Patch toolbar (the tooltip names it). The profile is
   spun round the Y axis in 8 sections: 32 points, 4 rings and 8 upright
   curves.
8. To see it solid, open view B's **Show** menu and tick **Surface** (or press
   F while working in that view). For shading with light and shadow, view B's
   **Light** menu > **Enable Light(for preview)**. Drag with the right button
   in view B to turn it.
9. File > Save As, type a full name such as `C:\work\vase.hmp`. Replace the
   whole default name; typing into it only inserts text.
10. File > Export > Wavefront(*.obj) if another program is to read it.

A cup is made the same way: start the profile on the axis, go out along the
base, then up, and stop at the rim.

## How things are built

- **Turned shapes** (vase, cup, bottle): draw half the outline in view C,
  select it, **Lathe**.
- **Tubes and beams**: make the cross-section (for example Model > Insert >
  Circle(4)), Select > All, click **Extrude**, then drag. The click alone shows
  no change, because the new copy lies on the old one; the drag pulls it away,
  joined to the original by straight curves. The new ring stays selected, so it
  can be moved, scaled or extruded again.
- **Repeats**: **Clone** works like Extrude but without the joining curves:
  click, then drag the copy off. For evenly spaced copies use **Array**
  (below).
- **Ready shapes**: Model > Insert, then Translate, Scale, Rotate.
- **Lettering**: Model > Text.
- **Sharp edges**: select points and click **Peak**; **Round** makes them
  smooth again.

## Curves and points

- **Add Point**: drag in empty space for a new two-point curve; drag starting
  on an end point to extend that curve. A plain click makes a single loose
  point, which is easy to leave behind without seeing it. Do not click first
  and then drag: you get two points on top of each other. The tool switches
  off after one use.
- **Free Hand**: hold the left button and draw. On release you get one smooth
  curve with evenly spaced points. A stroke can leave a few points lying on top
  of each other; they look like one.
- **Knife**: drag a short stroke **across** a curve. A new point is put into
  the curve where the stroke crosses it. A click without a drag does nothing.
- **Peak**: select a point, click Peak. The curve gets a corner there.
  **Round** makes it smooth again.
- **Translate CP** (two tools) move the curve handles at a point, and **reset
  CP** puts them back. The handles may not be visible.
- **Set Curve Weit** sets the curve weight (how full the curve swells), and
  **Noise** shakes the selected points at random.
- **Delete Select Points**, **Delete Select Edge** (the piece of curve between
  selected points) and Model > Delete Select Curve remove things.
- Model > Subdivide Select Curve adds points along a curve; Model > Create
  Point puts a point at typed coordinates.
- Model > Text: press **Font** and choose a font first (OK stays grey until you
  do), type the text, OK. The letters become closed curves in the XY plane.
- Model > Insert: **Sphere, Cylinder, Cone, Circle(4), Circle(8), Box, Plane,
  Square, Star**. The solids are 1 unit across and centred on the origin (the
  star is about 3.8 across). The shapes are the files in `Clip Shapes/`.

## Selecting and editing

- Tools: **Select** (drag a rectangle), **Select with Rope** (free outline),
  **Select Curve**. Selected points are green, others red. Enter unselects
  everything. A rectangle drawn over points that are already selected (as a
  newly inserted shape is) unselects them, so press Enter first.
- **Select** menu: All, None, Inverse, Invisible, Connected (the points joined
  to the selected ones), Spline, Select Curve, Hide Selection, Show All.
- **Translate, Scale, Rotate** tools change the selection when you drag in a
  view with the left button. The 4th icon shows or
  hides the arrows of the manipulator. **X, Y, Z on/off** (also keys X, Y, Z)
  lock the axes.
- Exact values: Model > Translate, Rotate, Scale open boxes for X, Y, Z
  (Translate starts at 0, Scale at 1). The Translate boxes stop at 10000 and
  -10000: 100000 typed becomes 10000.
- **Model** menu also: Flip X, Flip Y, Flip Z, Toggle Invisibility, Shift
  Position, Align Points, Extrude(select curve), Peak and Round (Around Select
  Curve).
- **Shift Position** shows the selection's bounding box (Max, Min, Size for X,
  Y, Z, a handy way to read coordinates) and moves it so that the centre, the
  minimum or the maximum is at 0, on the ticked axes. On some flat shapes OK
  answered "Please enter a number"; Align Points did the same.

## The Edit menu

- **Undo** names what it will undo, for example "Undo (Patch) Peak". **Redo**.
  **Undo Setting** sets how many steps are kept and **Clear Undo Info** drops
  them. **There is no undo key**: use the menu or the arrow on the Main
  toolbar.
- **Cut, Copy, Paste**; **Paste(Center of select Vertex)** and **Paste(Around
  Select Curve)** put the copy at the selected point or along the selected
  curve.
- **Array** (after Copy): a box titled "??" with **Count**, and **Rotate**,
  **Scale** and **Translate** in X, Y, Z. Count is the number of added copies,
  each one step further than the last. Example: a tube selected and copied,
  Count 3, Translate Y 2, gives three more tubes at heights +2, +4 and +6.

## The Patch toolbar

Left to right: Translate, Scale, Rotate, show/hide manipulator, Select, Select
with Rope, Select Curve, Add Point, Free Hand, Knife, Set Curve Weit, Noise,
Lathe, Extrude, Clone, Delete Select Points, Select Curve, Delete Select Edge,
Peak, Round, Translate CP, Translate CP 2, reset CP, X, Y, Z on/off. Tooltips
name them.

## Looking at the model

- **Middle drag** pans, **right drag** turns (as shown in the bottom boxes).
- Click the M or R box to set that button to one of: (Camera) LocationX,
  LocationY, LocationZ, Look_atX, Look_atY, Look_atZ, angle, Zoom, Pan,
  Rotate1, Rotate2. The right button can also be set to **Popup Menu**.
- The **Camera** tab has the same as icons: camera position X, Y, Z; the point
  looked at X, Y, Z; lens angle; zoom; pan; two kinds of rotation.
- Ctrl+Z puts camera zoom on the right button, Ctrl+R rotate, Ctrl+T move,
  Ctrl+A angle.
- F1 top, F2 front, F3 right, F4 perspective/ortho, F5 full screen. These act
  on the view you are working in: click in it first.
- A view's **View** menu: Ortho, Perspective, Top, Front, Right, Setting (type
  the camera position, target and angle), Undo and Redo (of view changes).
- The popup menu of the views adds Fit (look at the centre of the selection,
  the selected object or all objects), Memo (save and load four camera
  positions) and **Save Clipboard** (copy the picture of the view).
- A view's **Show** menu: Point, Curve, Surface, Axis, Grid, Grid(XY plane),
  Grid(XZ plane), Grid(YZ plane), Grid Setting, Grid Lock (All, None, X, Y, Z),
  background_image, Set background_image, Curve Set and Set Surface (how
  finely curves and surfaces are drawn), Window, Window Size Max, Document.
  Points, curves and surfaces are switched per view. Keys V, E, F do the same
  for points, curves, surfaces.
- **Tracing a picture**: Set background_image takes pictures for the top,
  front, right and other views, each with a centre position and a scale. Only
  24-bit BMP is read.
- A view's **Light** menu: **Enable Light(for preview)** shades the surfaces;
  Use Default Light, Use All Light, Use Selected Light choose which lights the
  preview uses. The preview shows the object's colour, not its material.

## Objects

The **Object** tab lists the objects (`patch_obj_00`, ...). Click one to work
on it; the others are drawn faintly in brown. **New**, **Copy**, **Delete**,
and **etc.**: Show Only Select Object, Show All Objects, Enable Edit Only
Select Object, Enable Edit All Objects, Export Only Select Object, Export All
Objects, Blend All Objects (merge).

Below the list: the name (the **...** button opens Change Name), a colour chip
(click it for the usual Windows colour box; each new object gets a random
colour), the boxes **show, export, no_shadow, disable edit, smooth**, and
**Material**: layers 1 to 5, **Use this material** with a **...** button, and
**Set Position**.

The **Multi Obj** tab (translate, scale, rotate icons) and the **Multi
Object** menu (Translate, Scale, Rotate, Shift Position) are for working on
several whole objects at once. The menu stays grey while only the one
current object is selected.

The program's texts also hold menus for a "Polygon Object" (Edit Vertex, Edit
Edge, Edit Surface, and more import formats) beside the patch object.

## Lights

1. Open the **Light** tab of the side panel and press **New**. A point light
   `light_00` appears at 5, 5, 5, drawn as a white star.
2. Type its X, Y, Z in the Position boxes, or use the **Light** toolbar tab
   (translate, select, X/Y/Z on/off) and drag it.

Types: **Point, Spot, Cylinder, Area**. Options: Shadowless,
Media_Interaction, Media_Attenuation. Spot and cylinder lights have further
settings, among them Look_At, the point they aim at. Name and colour are at
the top of the panel. **Copy** and **Delete** work on the listed light.

## Materials

Materials follow the structure of POV-Ray.

1. **Material** tab, **New**: `material_00`.
2. Click the + signs to open the tree: the material holds **[Texture]**, which
   holds **[Pigment]**, which holds **[Solid Color]**.
3. Click an entry to get its settings below the list:
   - Material: Type Normal or Include; Use Texture, Use Interior.
   - Texture: Use Pigment, Use Normal (bumps), Use Finish (shine).
   - Pigment: **Solid Color, Checker, Hexagon, Brick, Color Map, Image Map,
     Include**; Use Noise; MegaPOV Option.
   - Color: **R, G, B** from 0 to 255 (white at first), F (filter) and T
     (transparency). In Wine the boxes may show only two digits of a
     three-digit number.
4. To use it: **Object** tab, tick **Use this material**, press **...**, choose
   it in "Select Material", OK.

The **Mat. Axis** tab places the material on the object: translate, scale,
rotate, show/hide manipulator, X/Y/Z, and plane, sphere, cylinder or torus
mapping.

## Rendering

The **Render** tab hands the scene to an outside renderer: render, its
settings, render a part of the view or a window, and buttons for POV-Ray,
MegaPov, BMRT and Lightflow. None of these is included. Their paths are
in `hama.ini`; the defaults are
`\Program Files\POV-Ray for Windows v3.1\bin\pvengine.exe` (and `megapov04.exe`),
`\BMRT2.5\bin\rendrib.exe`, `\Lightflow` and
`\Program Files\Python\python.exe`. The preset picture size there is 640 x 480.

**Without the old renderer**, export with File > Export > POV-Ray(*.pov) and
render the file yourself. Two things to change for POV-Ray 3.7:

- Delete the whole `radiosity{ ... }` block inside `global_settings`; 3.7 stops
  with a parse error on it.
- The exported camera is on the minus Z side (`location < 0, 5, -20 >`) while
  lights keep their coordinates, so a light with positive Z lights the back.
  Change the sign of the light's Z if the picture comes out nearly black.

Then `povray +Iscene.pov +Oscene.png +W640 +H480`.

## Menus at a glance

- **File**: New, Open, Save, Save As, Insert, Import, Export, sPatch Plug-in
  (only a `dummy` entry, as `Export Plugins/` is empty), recent files, Exit.
- **Edit, Select, Model, Multi Object**: above.
- **Window**: Tool Window, Dialog Window, Status Window, StatusBar, Menu
  Window(Left), Menu Window(Right), Menu, FullScreen, Document, OpenGL Setting,
  Synchronize Views. The ticked entries are parts of the screen you can hide.
- **Layout**: Dialog Window Left or Right.
- **Help**: Version, Help, Edit Shortcut Key.
- **Main tab**: New, Open, Save, Cut, Copy, Paste, Undo, version.

## Keys

As set when delivered. Help > Edit Shortcut Key draws a keyboard: pick None,
+ Ctrl, + Shift or + Ctrl + Shift, click a key to see its function, **edit** to
change it. No Shift combinations are set.

| Key | Does | Key | Does |
|---|---|---|---|
| A | add point (left button) | F1 | view from top |
| T | translate | F2 | view from front |
| R | rotate | F3 | view from right |
| S | scale | F4 | perspective / ortho |
| G | select | F5 | full screen |
| C | select connected points | Tab | select curve |
| V | show/hide points | Enter | unselect all points |
| E | show/hide curves | Delete | delete selected points |
| F | show/hide surfaces | D | show document |
| X, Y, Z | that axis on/off | Ctrl+N, O, S | new, open, save |
| Ctrl+X, C, V | cut, copy, paste | Ctrl+R, T, A | camera rotate, move, angle (right button) |
| | | Ctrl+Z | camera zoom (right button), **not undo** |

## Files

- Own format: **`.hmp`** (binary; curves, points, objects, lights, materials,
  views and camera). It reopens what it saved.
- **File > Insert > hamaPatch(*.hmp)** adds another model to the open one. After
  choosing the file, "Select Insert Info." asks what to take: Patch Object,
  Light and Material are ticked; Include File, Global Settings, Radiosity,
  MegaPOV Version, Memo Camera, Post Process and Background Image are not. An
  object whose name is taken gets a number added.
- **File > Import**: sPatch `.spt` and AnimationMaster `.mdl`. First comes
  "Import Setting" (Shift Center, and a colour for each of layers 1 to 8), then
  the file box. The model arrives as a new object named after the file, such as
  `vase[Layer1]`. An `.spt` written by hamaPatch comes back at the same size.
- **Export**: AnimationMaster `.mdl`, DirectX `.x`, DXF `.dxf`, Lightflow
  `.py`, MegaPov and POV-Ray `.pov`, Metasequoia `.mqo`, Pygmalion `.pyg`,
  RenderMan `.rib`, sPatch `.spt`, VRML 2.0 `.wrl`, Wavefront `.obj`.
  Lightwave 5.x, 6.x and TrueSpace are greyed for a patch model.
- Some exports first ask **Export Setting** (selected object only or all,
  subdivision, scale). `.mdl` asks **Setting**: Original, or your own
  magnitude for round and peak.
- **Scale trap:** the `.obj` file has coordinates 10 times the model's; the
  `.dxf` and `.spt` have the model's own.
- `.dxf` holds only 3D faces, one layer per object.

## Settings

Beside the program:

- `hama.ini`, Shift-JIS text, one setting per line with Japanese names:
  screen colours (`bg_color`, `select_vertex_color`, ...), renderer paths,
  mouse buttons, for each view what is drawn, smoothness (4) and grid
  (10 lines, spacing 1.000), `回転体 8` (number of lathe sections),
  `頂点の大きさ 4.000` (point size), `カメラの回転スピード 5.000` (camera
  turning speed), the render settings, and switches for inverting zoom,
  rotation and movement. Its first line asks you not to change the file; keep
  a copy before you do.
- `hama_shortcut.ini`: the key table.
- `hama_opengl.ini`: `curve_type`, `surface_type`, `use_displaylist`,
  `draw_curve_on_surface`.

## Traps

- Add Point turns itself off after one point: click it again every time.
- Lathe, Extrude, Clone, Peak and the transforms act on the selection: select
  first.
- Extrude and Clone look as if nothing happened until you drag the copy away.
- Surfaces are not shown until you switch them on (Show > Surface, per view).
- Ctrl+Z does not undo.
- With nothing drawn, Save writes a valid empty model.
- Hidden points and the views' Surface setting are not saved.
- A single closed curve (the Circle or Square shape by itself) has no surface:
  exported, `.obj` has only points and `.dxf` has faces without corners.
- Ticking **disable edit** on an object greys Extrude, Clone, Delete, Peak and
  Round until it is unticked.
