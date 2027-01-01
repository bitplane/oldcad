# Using Draw4D-Pro 1.0 (Amiga 3D modelling and animation, 1991)

[![A toy train engine](pictures/draw4d-pro.png)](https://youtu.be/hDO8zuYdZBo)

Draw4D-Pro is a 3D drawing, rendering and animation program for the Amiga, by **Adspec
Programming**, 1991. You build objects out of flat polygons, give them colours, make some of
them into lights, let them travel along paths, and render still pictures or animations. The
"fourth dimension" is time.

The program has no built-in help. A printed manual existed: the hard disk install script on
disk 1 mentions one.

There's a [film of drawing a toy train engine](https://youtu.be/hDO8zuYdZBo) in it.

## Read this first

- **Right-click every icon.** The left button uses a tool, the right button opens its
  settings. This is where most of the numbers are.
- **A change made by dragging, or typed in Manual Entry, must be ended with a right click in
  the drawing.** Until then the screen shows the new shape but Save writes the old one.
- **There is no undo.** Save under a new name before you try something.
- **The view spins when the program starts.** Press **Space** to stop it.
- **An open requester blocks everything** else until you answer it. The pointer turns into a
  "WAIT" sign over the drawing.
- **Typing when no text field is active runs shortcuts.** Some are single letters (`n` is New).

## Running it today

It runs in FS-UAE set up as an Amiga 1200 with Kickstart 3.1 and 8 MB of fast memory. Put the
files of disk 1 on a hard disk volume named `Draw4D-Pro`, with `dctv.library` also in `libs/`,
and start it from the Shell:

    stack 40000
    Draw4D-Pro:Draw4D-Pro

Workbench isn't needed. The program takes a while to appear. Disk 2 has example drawings
(`Drawings`, `Movement`, `EyePath`, `Deform`), backgrounds and textures.

## The screen

- The **title bar** shows the name of the drawing. The menus are there: hold the right button,
  move along the titles, and release on an entry. The titles are **Project, Tools, Paths,
  Light/Texture, Text, Defaults, Preferences**.
- The large **drawing area**.
- On the right, the **panel**: three view angles, the **X Y Z** buttons, 26 tool icons in 13
  rows of two, and at the bottom the **space** selector `< 1 >`.

The three **axes** are drawn from the origin: **X black, Y white, Z red**. Z is the vertical
axis. A polygon is what everything is made of: two points make a line, three or more make a
closed face.

## Views

- **Space** stops the spinning view in a square-on view; the angles then read 90, 180, 0. In
  this front view X runs across and **Z increases downwards**.
- **Set an exact view:** right-click the crosshair icon (top right of the tools), or
  Defaults > View Angle - Set. The requester *Set View Angle* has View X, View Y, View Z,
  CANCEL and ACCEPT. 60, 0, 210 gives a good three-quarter view.
- The **X, Y, Z** buttons choose one of the three axes; a small red **v** marks the chosen one.
- **Zoom in / out:** the two chevron icons (row 3). The **Up** arrow key zooms out.
- **Zoom window:** left icon of row 5, then drag a box. A tiny box zooms enormously.
- **Pan:** right icon of row 2 (four arrows), then drag. Pan and zoom don't change the drawing.
- **Perspective:** right-click a chevron icon, or Defaults > Observer Position: *Window Dist*
  (2500) and *Image Dist* (100000).

At the starting zoom the drawing area is about 45,000 units wide. New starts the view
spinning again.

## Selecting

- **Tools > Select All** selects everything, polygons and paths. Selected lines turn dotted or
  white.
- **Escape** deselects.

## The way the changing tools work

1. Select what you want to change.
2. Left-click the tool's icon. The pointer changes shape.
3. Hold the left button in the drawing and drag. The old shape stays dotted, the new one is
   drawn solid. Movement is relative: it doesn't matter where you press.
4. Let go, then **right click in the drawing** to accept. Accepting also deselects.

The drawing area is also live when you haven't chosen a tool. A drag there, wherever you start
it, moves the **current point** by the distance you drag, and a right click keeps the change.
The current point is the corner you clicked to select a polygon. To move a particular corner,
press **Escape**, click that corner, drag, and right click. If a corner follows your mouse by
accident, don't save; load the drawing again. The same current point is the one icon 7R
deletes.

### Selecting part of a drawing

- **Box select:** left-click the icon with the overlapping triangles (row 5, right), drag a
  box around what you want, then right click. Only what is inside the box is selected.
- **Click selection:** with no tool chosen, click exactly on a **corner** of a polygon or an
  end of a line. That one polygon or line is selected and drawn highlighted. Clicking the
  middle of a line does nothing. Where corners lie on top of each other you get one of them.
- When a command asks you to choose something (*Choose Path to assign*), click on one of its
  points in the same way.

## The icons

Rows are counted from the top; L is the left column, R the right. "Left" and "right" are the
mouse buttons. A dash means the button opens nothing or its use isn't known.

| Row | Picture | Left button | Right button |
|---|---|---|---|
| 1L | red and white pencil | Draw points by dragging | **Manual Entry** panel |
| 1R | upright red line on a white level line | Nothing visible happens | **Set View Angle** |
| 2L | arrowheads pointing in to a centre line | With everything selected the lines turn white, as for a changing tool (see below) | — |
| 2R | four arrows | Pan the view | — |
| 3L | double chevron up | Zoom in | **Observer Position** |
| 3R | double chevron down | Zoom out | **Observer Position** |
| 4L | hammer and nail | Deselects; the drawing doesn't change (the picture suggests *Meld Polys*) | — |
| 4R | claw pulling a nail | Deselects; the drawing doesn't change (the picture suggests *UnMeld Polys*) | — |
| 5L | nested rectangles | Zoom window: drag a box | — |
| 5R | overlapping triangles | **Box select**: drag a box, right click | Selects |
| 6L | circular arrow | Rotate the selection | **Rotate Requester** |
| 6R | arrow from one bar to another | With everything selected the lines turn white, as for a changing tool (see below) | — |
| 7L | octagon with X and a line | **Delete** the selection (asks first) | — |
| 7R | octagon with X | **Delete the current point** (at once, no question) | — |
| 8L | upright stripes | Deselects; the drawing doesn't change | — |
| 8R | scattered strokes | Deselects; the drawing doesn't change | — |
| 9L | diagonal hatching | **Show** hidden polygons again | Show hidden polygons again |
| 9R | checkerboard | **Hide** the selection | Hide everything that is **not** selected |
| 10L | diamond and copy | **Extrude** | **Extrude Defaults** |
| 10R | L-shaped band | **Extrude along a path** | **Extrude Defaults** |
| 11L | joined ovals | **Lathe** | **Sweep Defaults** |
| 11R | frame in a frame | **Scale** | **Scale Defaults** |
| 12L | two diamonds | **Clone** | **Clone Defaults** |
| 12R | slanted parallelogram | *Slant*, going by its settings; can answer *No polys selected* | **Slant Defaults** |
| 13L | nested curves | *Stretch*, going by its settings; can answer *No polys selected* | **Stretch Default** |
| 13R | two triangles point to point | **Mirror** the selection, a path included | **Mirror Defaults** |

**7R** takes one corner away from a polygon: click the corner, then the icon. A triangle
becomes a two-point line. (7L, its neighbour, deletes whole polygons and asks first.)

**2L and 6R:** on flat drawings seen from the front, with everything selected, a drag and a
right click after either icon left every point where it was, whether the X or the Y axis was
chosen.

Above the icons, **X, Y, Z** choose an axis. Below them, left click on `<` or `>` steps
through the drawing's spaces, and **right click on `<`** opens **Change Space**: *Current
Space* with UP and DOWN, CREATE, DELETE, MoveSelected, ACCEPT, CANCEL. A new drawing has one
space, and it can't be deleted. *Project > Append Spaces* adds the spaces of another file.

## Making things

### Pencil

Left-click the pencil, then hold the left button in the drawing and move: a line stretches
from the current point. Movement is relative. A right click fixes it. Choose the pencil again
to add another segment to the same line. Draw in a square-on view (press Space first).

### Manual Entry (exact points)

Right-click the pencil, or *Preferences > Manual Entry* (F10). A panel opens under the
drawing: **Point X, Point Y, Point Z**, **Current Point** with `<` `>`, and the buttons
**(n) New Pnt**, **(N) New Poly**, **(m) Move Pnt**, **(M) Move Poly** and **DONE**.

- **New Poly** starts a new polygon; its first point appears at 0,0,0.
- Type X, Y and Z and press **New Pnt** to add a point there.
- **Move Pnt** moves the current point to the typed place. **Move Poly** shifts the whole
  polygon so that the current point lands there.
- Press DONE, then **right click in the drawing**. Without the right click Save keeps the old
  shape, although the screen shows the new one.
- The same goes before **New Poly**: a first point placed with Move Pnt was saved as 0,0,0 when New
  Poly was pressed next. Finish each polygon with DONE and a right click.
- The Point fields take **whole numbers only**; the decimal point is ignored (1.5 becomes 15).

Just after loading a drawing the current point reads NA until you use New Poly or New Pnt.

### Rectangle and arc

*Tools > Make A Rectangle* (ALT m): **Length X, Y, Z** (10000, 0, 10000), **Center X, Y, Z**
(0, 0, 0), **Grid** (Off) and **Segments X, Y, Z**, then ACCEPT. A length of 0 leaves the
rectangle flat in that direction.

*Tools > Make An Arc* (SH m): **Angle**, **Segments**, **Center X, Y, Z** and **Set Radii**, which opens
*Arc Radii* (*Sigrad* and 16 radii). With Angle 360, Segments 12 and the radii left alone
you get a 12-sided polygon of radius 10000; 90 degrees gives a quarter arc closed by its chord. A
negative angle made nothing. The requesters keep what you last typed.

### Extrude, lathe, extrude along a path

- **Extrude** (10L): select a polygon, left-click the icon, drag a short way in the drawing,
  right click. A rectangle becomes a closed box of 6 polygons. The depth and direction are
  the Offset in *Extrude Defaults* (right button, CTRL e), 10000 along Y to start:
  Offset X, Y, Z (0, 10000, 0), Final X, Y, Z % (100: smaller tapers the far end), Segments (1). A taper shrinks the far end
  towards the current point, not towards the middle.
  Last Poly (On: closes the end), Swell (Near) and Power (0).
- **Lathe** (11L): select, left-click, drag to the right, right click. The outline is swept
  round in steps. *Sweep Defaults* (right button, CTRL l): Angle (360), Segments (12),
  Connect Last (On), Solid (On), Type 1 to 4 (3), Final X, Y, Z % (100), Offset X, Y, Z (0).
  A flat outline turned within its own plane stays flat. The axis chosen with X, Y, Z runs through the
  **current point**, so leave that point on the intended axis: a line from (3000,0,-3000) to (0,0,3000),
  axis Z, 4 segments, gives a square pyramid. A line lying along the axis gives only copies of itself.
- **Extrude along a path** (10R): select the path, left-click the icon. The message *Click OK,
  then choose shape to extrude* appears: click OK, then click the shape near one of its points.

## Changing things

Select first. See "The way the changing tools work" above.

- **Rotate** (6L): drag sideways; a fairly short drag to the right gives about 90 degrees and
  turns about the origin. *Rotate Requester* (right button): Rotate X, Y, Z in degrees;
  ACCEPT turns the selection at once, about the **current point**; right click to keep it.
- **Scale** (11R): each axis separately, about the centre of the object. Across changes the
  width, up and down the height. Dragging far past zero makes the factor negative, which
  mirrors the shape. *Scale Defaults* (CTRL s): Scale X, Y, Z (50) and Radial (Off), in percent; with something
  selected, ACCEPT scales it at once (200, 100, 50 doubles the width and halves the height).
- **Mirror** (13R): needs exactly one path in the selection; without it the message is *One
  path must be selected*. Make a path (see "Paths and animation"), use *Tools > Select All*,
  left-click the icon: the mirrored shape is drawn at once. Right click to accept. With all
  three axes On and a path starting at 0,0,0, every point of the shape and of the path came
  out with X, Y and Z reversed: (8000, 8000, 8000) became (-8000, -8000, -8000). *Mirror
  Defaults* (right button): Mirror X, Y, Z Axis (all On).
- **Slant** (12R): *Slant Defaults*: Shear Type (Linear).
- **Stretch** (13L): *Stretch Default*: Type (Linear), Magnet (Off; the type is ignored),
  Factor (2.000), Mag Range (10000).
- **Clone** (12L): one click copies the selection. The copy lies **exactly on the original**
  (*Clone Defaults*, Offset X, Y, Z = 0, CTRL c), so you see no change until you move it. Set
  an offset to see it.
- **Delete** (7L): asks *Delete Selected Polygons?* OK / NO.
- **Hide and show** (9R, 9L): hidden polygons aren't drawn but are still saved.
  *Project > Information* (i) counts the polygons and points shown and hidden, and the free
  memory.
- **Join Polys** (F3), **Cleanup**, **Match Points**, **Triangles**, **Meld / UnMeld Polys**,
  **Move to First / Last**: in the Tools menu; see the menu list.

## Colour

Select, then *Tools > Set Reflectivity* (SH r). The requester *Poly Attributes* has **Red,
Grn, Blu** and **Ref** (all 200 to start), **Trn** and **Hrd** (0), *Value Random* and *Color
Random* (each with Low and High), a **Poly Color** swatch, CANCEL and ACCEPT. For plain red,
type 255, 0, 0 in Red, Grn, Blu. The wireframe in the editor doesn't change; the colour shows
in the rendering.

## Lights

A light is a polygon that you turn into one. Select it, then *Light/Texture > Make Poly A
Light* (CTRL i). *Light Attributes*: **Red, Grn, Blu** (255), **Start Strength** and **End
Strength** (1.0), **Cycles** (0), **Range** (100000), **Type** (Cyclic), **Highlights** (On),
Start Color and End Color, ACCEPT. The polygon is no longer drawn in the rendering.

*Alter A Light* (ALT i) reopens these, *Unmake A Light* turns it back into a polygon, *Assign A
Light* (SH i) and *Unassign A Light* tie a light to polygons.

## Textures and shading

1. *Light/Texture > Load/Alter Texture* (F8) opens **Textures**, a list of numbered slots with
   **Load New**, **Attributes** and **DONE**. Press Load New and pick an IFF picture in the
   *Load IFF* requester (disk 2 has some in `Textures`, for example `Checks.bru`). Press DONE.
2. Select polygons, then *Light/Texture > Set Texture* (SH F8). **Texture Assign** has
   *Antialiasing*, *Texture Scroll* arrows to choose the texture, **Free**, **Cancel** and
   **ACCEPT**.
3. In *Defaults > Fill Defaults* turn **Textures** On (with Fill Mode and Light Mode) and
   render.

The drawing remembers where the texture file is; the picture itself stays in its own file, so
keep the two together. If it can't be found the program asks *Texture not found, choose
replacement?*.

A texture's *Attributes* include Axis, Map, Affect and Texture Strength, the modes Blend,
Additive, Solid and Shingles, and Projection or Wrapping. *Set Shading* (ALT F8) sets Phong,
Gouraud Color or Gouraud Value for chosen polygons.

## Text

1. *Text > Load Font*. Open the drawer `D4Dfonts` and pick `Block.4df` or `Times.4df`.
2. *Text > Write Text* (t): **Current Font**, **Spacing** (200), **Position**, **Text**, ABORT,
   WRITE. Type in the Text field and press WRITE.

The letters become ordinary polygons (outlines and holes) at the position given, about 2100
units high. They are not saved as text. *Save Font*, *Flush Font* and *Define Letter* (ALT t)
are for making fonts of your own.

## Paths and animation

A **path** is a line (a polygon) that other objects travel along.

1. Draw the line.
2. Select it by clicking near one of its points (it turns white).
3. *Paths > Make Poly A Path* (CTRL p). The requester *Path Defaults* has **Rotation** (X, Y, Z:
   Start, Rotate, start frame, Cycles, Ease in and out, delays, Type), **Movement** (**Status**,
   Last, Move, Type, PLock, with their timing), **Transparency** and **Align** (Status, Reverse,
   Axis). Turn **Movement Status On** and press ACCEPT. The path is drawn **red**.
4. Select the objects (Select All will do), *Paths > Assign A Path* (SH p). At *Choose Path to
   assign*, click close to an end point of the path.

The other entries: **Unmake A Path**, **Alter A Path** (ALT p), **Reverse
Order of Points**, **Choose A New FirstPoint**, **Show Assigned Polys** (ALT o), **Show
Assigned Paths** (SH o), **UNassign A Path**. All polygons you assign together must have the
same path assignment; a polygon with deform levels can't take some operations.

**Eye Path** makes the camera travel: *Make Path Eye Path* (e), *Alter EyePath* (ALT e: Lock X,
Y, Z angle and their values), *Alter EyePath Node* (SH e: Pitch, Yaw, Roll), *Alter Node View*
(ALT F9), *Unmake Eyepath*. There can be only one.

**Deform** records shapes over time, and levels belong to a **path**: *Begin Level* with only
a polygon selected answers *Selected is not a path*. The entries are *Begin Level* (SH k), *End Level* (CTRL k), *Edit Levels*
(ALT k), *First Lev Position* (ALT j), *Delete All Levels* (j), *Show Level Only* (k). Disk 2 has an example in `Deform`.

### Making the animation

*Tools > Preview Animation* (F9) opens **Generate Sequence**:

- three **Start** angles with a **Rot** for each, which turn the view during the sequence;
- **Number of Frames** (30) and **From / to**;
- **Save to** (`Ram:Draw4D.anim`) and **Save** (Off);
- **Accuracy**, **Individual**, **24 bit**, **Looping** (all Off);
- **ABORT** and **BEGIN**.

To keep the result, turn **Save On**, give a name and press BEGIN. It writes a standard Amiga
animation (IFF ANIM), here drawn as wireframe. Nothing moves unless a view angle turns or an
object is assigned to a path with Movement on. Looping needs at least 3 frames.

## Rendering

*Tools > Show Filled* (SH F9) draws the picture on its own screen.

**To start with it draws a wireframe.** The settings are under *Defaults > Fill Defaults*,
each Off or On: **Light Mode, Fill Mode, Fog (Depth Cue), DCTV Filter, Reverse Value, Visible
Lights, Soft Edges, Dither, Textures, Gouraud, Transparency, Phong, Rounding, Pal Match
(HAM), Dual Pass Filter, Fade**, with **Set Screen Mode** and **ACCEPT**. They are saved with
the drawing, but may read Off after loading: if *Show Filled* gives a wireframe, turn **Light Mode**
and **Fill Mode** On again.

- **Fill Mode** and **Light Mode** On, with at least one light: solid faces in their own
  colours, shaded by the light. This is what you usually want.
- **Fill Mode** On, **Light Mode** Off: solid faces shaded in greys and white.
- **Phong** makes little difference to flat faces.
- **Textures** On draws the textures.

The rendering screen has its own right-button menus:

- **Project:** Redraw, Redraw Frame #, **Save IFF**, Save Anim, **Save PDraw Clip** (a
  Professional Draw clip: outlines), **Save 24 Bit**, Hide Unshown, **Return** (back to the
  editor).
- **Preferences:** Set Mode, Light, Light Attenuation, Image Control (Brightness, Contrast and
  Color level), Palette, Fog (Depth Cue), Rounding, Fade, Highlights, Ham Dither Level,
  Transparency, Alter Textures, Load Background, Screen Mode, Screen to Back, 24 Bit Size.

**Save IFF:** the requester has a list of devices, the Path, the drawers and files, the
Filename (`Untitled.pic`) and LOAD, CANCEL, SAVE. It writes the picture on the screen as an
IFF ILBM, 320 x 200 at the starting screen mode.

**Save 24 Bit:** first open *Preferences > 24 Bit Size*: **Width** (736), **Height** (482), a
**Current** button, **Hires** and **Lace** (both On), CANCEL, ACCEPT. With these starting values
the file stayed an empty 80-byte header for a long while. With Width 160, Height 100, Hires and
Lace Off, a 320 x 200 24-bit ILBM was written within seconds. After the name it asks *Draw
Display?*; answer OK. If memory runs short the program says so and asks whether to go on.

## Files

| File | What it is |
|---|---|
| `.4d` | the drawing, with its paths, lights, view and render settings (starts `APRO`) |
| `.4d.info` | its Workbench icon, when *Preferences > Save Icons* is ticked |
| `.4df` | a font |
| `.pic` | a rendered picture, IFF ILBM (*Save IFF*) |
| `.anim` | an animation, IFF ANIM |
| `.clip` | a Professional Draw clip |

- A drawing that can't be opened gives *Unable to open drawing*.
- **Project > Load** (F5) and **Save As** (SH F6) open a requester: device and drawer buttons,
  a name field, and LOAD or SAVE. **Save** (F6) writes under the current name. Saving over a
  file asks *File Exists, Overwrite?* The program adds nothing to the name: type `.4d` yourself.
- **New** (n) and Load over a drawing ask before they throw it away. **Quit** (SH q) warns
  *Unsaved Work will be lost*.
- There is no import or export of other 3D formats.

## Menus

- **Project:** New (n), Load (F5), Append Spaces (SH F5), Save (F6), Save As (SH F6),
  Information (i), About, Quit (SH q).
- **Tools:** Axis On/Off (SH a), Set Reflectivity (SH r), Make An Arc (SH m), Make A Rectangle
  (ALT m), Select All, Set Quick, Triangles, Join Polys (F3), Cleanup, Match Points, Record
  View, Restore View, Move to First, Move to Last, Space Control (SH space), Meld Polys
  (CTRL m), UnMeld Polys (m), Toggle Trace Mode (~), Preview Animation (F9), Show Filled
  (SH F9).
- **Paths:** Make Poly A Path (CTRL p), Unmake A Path, Alter A Path (ALT p), Reverse Order of
  Points, Choose A New FirstPoint, Show Assigned Polys (ALT o), Show Assigned Paths (SH o),
  Assign A Path (SH p), UNassign A Path, the Eye Path entries and the Deform entries above.
- **Light/Texture:** Load/Alter Texture (F8), Set Texture (SH F8), Set Shading (ALT F8), Make
  Poly A Light (CTRL i), Alter A Light (ALT i), Unmake A Light, Assign A Light (SH i),
  Unassign A Light.
- **Text:** Write Text (t), Load Font, Save Font, Flush Font, Define Letter (ALT t).
- **Defaults:** Observer Position, Stretch, Mirror, Lathe (CTRL l), Clone (CTRL c), Scale
  (CTRL s), Extrude (CTRL e), Attach Point - Set (CTRL a), View Angle - Set, MatchPoints,
  Quick Move (CTRL q), Canon (SH c), Group (CTRL g), Fill Defaults.
- **Preferences:** Track ATP (CTRL t), Quick Move (q), Borders, Coordinates (SH F10), Manual
  Entry (F10), ATP Length (SH F4), Close Workbench, Open Workbench, CanonClip (c), Isometric
  (F7), Screen Ratio, Save Icons, Pal Editor.

The requesters behind some Defaults entries: **Observer Position** (Window Dist, Image Dist),
**Attach Point** (Current X, Y, Z), **MatchPoints** (*Match Point Range*, 10: type and press
Return), **Quick Move** (Polys, Pnts, at least 2), **Canon** (*Clipping Planes*: Near, Far),
**Group** (*Auto Group Control*, Groups Created: press Return in the field to close).

## A worked example: a lit red box, then make it move

Start the program and wait for the empty drawing. To put a number in a field, click the field,
erase what is there with Backspace and Delete, type, and press Return.

**Model and light it**

1. Press **Space**. The view stops; the angles read 90, 180, 0.
2. *Tools > Make A Rectangle*: Length X **6000**, Length Y **0**, Length Z **4000**, centre left
   at 0. ACCEPT.
3. *Tools > Select All*, then *Tools > Set Reflectivity*: Red **255**, Grn **0**, Blu **0**.
   ACCEPT.
4. *Tools > Select All* again. Left-click **Extrude** (row 10, left), drag a short way in the
   drawing, then right click. You have a box, 10000 deep along Y.
5. *Tools > Make A Rectangle*: Length X **2000**, Y **0**, Z **2000**; Center X **-8000**,
   Y **-15000**, Z **-8000**. ACCEPT. A small square appears up and to the left.
6. Left-click **Box select** (row 5, right), drag a box round the small square only, right
   click. Then *Light/Texture > Make Poly A Light*, ACCEPT.
7. Right-click the **crosshair** (row 1, right): View X **60**, View Y **180**, View Z **210**.
   ACCEPT.
8. *Defaults > Fill Defaults*: **Light Mode** On, **Fill Mode** On. ACCEPT.
9. *Tools > Show Filled*. You see a solid red box with its faces in different shades. To keep
   the picture use *Project > Save IFF* on this screen. Then *Project > Return*.

**Save and load**

10. *Project > Save As*: choose a drawer, give the name `walk.4d`, SAVE.
11. *Project > Quit*, OK. Start the program again, *Project > Load*, pick `walk.4d`, LOAD. The
    box, the light and the view are back; *Show Filled* gives the same picture. If it comes out as a wireframe,
    turn **Light Mode** and **Fill Mode** On again in *Defaults > Fill Defaults*.

**Animate it**

12. Right-click the **pencil** for Manual Entry. Press **New Poly**. Type X **12000**, Y **0**,
    Z **-8000** and press **New Pnt**. Press DONE, then right click in the drawing. A line now
    runs from the middle to the upper left.
13. Click exactly on the far end of that line, so that the line is highlighted.
14. *Paths > Make Poly A Path*, turn **Movement Status** On, ACCEPT. The line turns red.
15. *Tools > Select All*, *Paths > Assign A Path*, and click the far end of the red line.
16. *Tools > Preview Animation*: Number of Frames **10**, to **10**, **Save** On, type a drawer
    and name such as `Ram:walk.anim` under *Save to*, then BEGIN. The box and its light travel
    along the line; the file plays in any Amiga animation player.
