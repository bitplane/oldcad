# Using Easymodel 2.1 (Windows 95 3D modeller, 2000)

[![A ring stacking toy](pictures/easymodel.png)](https://youtu.be/B9t4HXKaBdk)

Easymodel is a small 3D modelling program by J. Thesing. You draw shapes such as boxes,
spheres and tubes, or build your own out of triangles, colour and light them, walk through the
scene in perspective, and save it or export it as DXF, VRML or 3D Studio. The About box says
"Version 2.1 (Beta version)" and "By J.Thesing"; the files are dated 2000.

**It saves**, in its own `.emd` format, and opens what it saved. It also writes DXF, VRML 1,
VRML 2, 3DS, BMP and JPEG, and loads DXF, VRML and 3DS.

Positions are in Easymodel's own units: the `x:` `y:` readout on the toolbox.

There's a [film of drawing a ring stacking toy](https://youtu.be/B9t4HXKaBdk) in it.

## Read this first

- **File > New wipes the scene at once, without asking.** Save first.
- **Undo takes back only the last change.** Choosing it again does not go further back.
- After New the title bar still shows the old file name.
- Saving over a file asks "Overwrite ?" (Yes / No).
- **Drawing is click, move, click.** Don't drag to draw a shape.
- **Choose "Files of type" before you type a name** in the save box. The program adds the
  extension, so `x.wrl` saved as a bitmap becomes `x.wrl.bmp`.
- **A bitmap or JPEG can't be loaded back.** Keep an `.emd` as well.
- Editing works on what is **selected**. Select first.

## Getting it running

The program needs Windows 95 or later. There is no installer: unzip into a folder
of its own and run `Easymodel.exe`. Keep the files that come with it together: the help
(`EASYMODEL.HLP`), sample scenes (`engine.emd`, `skyface.emd`), material bitmaps (`*.jpg`)
and the modeller's sample (`facemodel.mdd`, `frontface.bmp`, `sideface.bmp`). The readme calls
this a free beta that may be freely distributed and asks users to register for the final
version. There is no time limit or key.

On a current Linux system it runs in Wine (version 11). Use a Wine virtual desktop, because in
a plain window mouse clicks can stop working after a file box:

    wine explorer /desktop=em,1024x768 Easymodel.exe

At the start an About box appears. Click OK and maximise the window.

## The screen

- **Front view** (top left), **Top view** (below it) and **Side view** (bottom right). You can
  draw and edit in all three.
- **Survey view** (top right): the whole scene seen at an angle. You can't draw in it. A right
  click in it lets you save that picture as a JPEG.
- **The toolbox**, a floating panel. Drag it by its blue title bar, by "Move toolbox" at the
  bottom, or by any empty part.
- A small black four-way cross in the views marks the **centre position** (see below).
- Cross-hair lines follow the mouse (View > Cross turns them off).

Each view has radio buttons for how it is shaded: **w** wired (outlines only, the quickest),
**f** flat (one shade per triangle), **g** Gouraud and **p** Phong (the smoothest and slowest).
The Survey view has f, g and p.

Under the Degree and Resize lists the toolbox shows a small picture of how the chosen shape is
drawn, with mouse symbols showing which button to click at each step.

### The centre position

The centre position is the point that rotation turns round and that zoom enlarges round. A
right click in a view moves it, except while you are drawing a polygon or an array.
It also sets the depth of what you draw next: a shape drawn in the Front view takes its z from
the centre position, one drawn in the Top view takes its y, and one in the Side view its x. In a new scene it is at about x 450, y 370, z 370.

Coordinates run x to the right, y **downwards**, z for depth.

## A first drawing

1. In the toolbox click the **box** button (a red cube; its tooltip says "Cube").
2. In the Front view click where one corner goes. Move to the opposite corner and click.
3. Move the mouse away to set the depth, and click. The depth is the distance from your second
   click; the toolbox shows it as "Distance". The box appears in all four views.
4. Click the **sphere** button. Click the centre, move **diagonally**, and click.
5. Click **g** above the Front view to see smooth shading.
6. Choose **File > Save...**, leave "Files of type" at Easymodel files, type a name, save.

To check it, choose File > New, then File > Load... and pick the file.

## Drawing shapes

Pick the button, then work in the Front, Top or Side view. Every click is a left click unless
it says right.

| Shape | How |
|---|---|
| Triangle | Click three points. With **D** ticked, every click takes the nearest point that is already there, however far off it is. |
| Box ("Cube") | Corner, opposite corner, then move and click for depth. 12 triangles. |
| Sphere | Centre, then move and click. |
| Point (a cone) | The tip, then move down and to the right and click for the base. |
| Tube | Top left, then bottom right. An upright cylinder with both ends closed. |
| Circle (a cylinder or disc) | Centre; click the radius; then move and click for depth. |
| Ring | Centre; click the size of the ring; then move and click the thickness of the tube. |
| Multi-surface | Two corners of a flat rectangle divided into small squares. |
| Multi-tube | Click the points of a path, **right** click; then click the centre of a circle and click its radius. The circle is carried along the path. |
| Polygon | Click the points of a line, **right** click, then move and click for depth. |
| Array | See below. |

**Sphere sizes.** The width and height are taken separately from how far you move sideways and
up or down, so a diagonal move gives a ball or an egg shape and a level move gives a flat disc.

**Polygon: Open or Closed.** The two radio buttons beside the polygon button wake up when you
choose it. Open only pushes your line into depth (a folded strip). Closed also covers the area
inside the points, giving a solid prism.

**Degree** is the angle of each step round a curved shape: smaller is smoother and makes more
triangles. It can be picked from the list or typed (select the old value first). A sphere has
54 triangles at 45, 550 at 15 and 1258 at 10. A circle or tube has 92 at 15. For a
multi-surface it sets how many squares there are (15 by 15 at 15). The help suggests about 20,
and warns that very small values slow everything down and make large files.

**Array, x/y/z.** Tick **z** (ticked to begin with), **x** or **y** beside the array button.
Click the points of a line, right click, then move to the point to turn round and click. The
line is repeated round that point and the copies are joined into a surface.

**Array, lin.** Tick **lin**. Click a first line (the shape) and right click. Click a second
line (the shape in depth), for instance in the Top view, and right click. A window "Preview
line array" opens, with rotate buttons, - and +, and a list of angles, in which you can turn
each segment. Click Ok to make the surface.

## Selecting

- **One object:** press the **select** button (the dotted rectangle) and click the object. A
  rectangle shows round it. Clicking another adds it to the selection.
- **Deselect:** tick **off** on the toolbox and click the object. Tick **On** to select again.
  These radio buttons are greyed until the select button is down. Press the button again to
  leave selection mode.
- **Everything:** Edit > Select all.
- **An area:** Edit > Select area > **Objects**, then click one corner, move, and click the
  opposite corner. Objects wholly or partly inside are selected.
- **Points:** Edit > Select area > **Points**, same two clicks. Only the points inside are
  selected, so Move then reshapes the object.
- **One triangle:** Edit > Select area > **Face**, then click it. The **Faces** box on the
  toolbox does the same for the select button.

The selection colour can be changed in Settings. Selection is saved in `.emd` files.

## Changing what is selected

| To | Do this |
|---|---|
| Move | Press **Move** (the large blue four-way arrow beside select), then drag in a view. |
| Copy | Press **copy**, click a reference point, then click where that point should go. The copy is offset by the same amount. |
| Delete | Press **delete** (the crossed rectangle) or choose Edit > Delete. |
| Resize by steps | **><** (upper) shrinks, **<>** (lower) enlarges, by the Resize percentage (10 is 10 %), about the middle of the selection. The help says the upper button enlarges; it shrinks. |
| Resize by dragging | Press the resize button (four-way arrow next to the x, y, z boxes) and drag: down enlarges, up shrinks. |
| Resize in some directions only | Untick **x**, **y** or **z** first. |
| Keep a material's size while resizing | Untick **Texture**. Ticked, the picture stretches and shrinks with the object. |
| Fit into a rectangle | Press the **resize rectangle** button, click the top left and then the bottom right. In the Front view it sets width and height, in the Top view width and depth, in the Side view depth and height. |
| Recolour | Click a colour in the grid. |
| Undo | Edit > Undo. |

### Rotating

The grey ball marked **Rotate** has six places to click. Rest the mouse on it and a label
under it says which you are on. Each click turns by the **Degree** angle round the centre
position.

| Where | Label | What it does |
|---|---|---|
| top, bottom | y+, y- | tips about a level left-to-right axis |
| right, left | z+, z- | turns about an upright axis |
| upper right, lower left | x+, x- | spins flat in the Front view |

With **All** ticked everything turns. Untick it to turn only the selection.

### Punch

Punch presses the points of one object onto another. Press the punch button; a rectangle marks
the object under the mouse. Click the object to be **shaped**, then the object to punch with.
The punch is done at once and the button is released.

- **Punch in** moves the first object's points onto the second where they lie further back in
  z; **Punch out** where they lie nearer. It works by depth, so objects that differ mainly in x
  or y are not changed.
- **Auto edge** (ticked) turns the objects to get the biggest depth difference.
- **Remove** (ticked) deletes the punching object afterwards.
- **Glue** sticks points of one object to the nearest triangles of another: all of them, or
  with **Glue selected** only the selected ones.

Don't expect a neat imprint. A sphere punched with, or glued to, a flat square can have points
drawn far out sideways into a tail, and a flat square punched with a sphere can stay flat while
the sphere is removed. Save first.

### Drag along

Pulls selected points into a bump or a spike.

1. Select the points (Select all, or Select area > Points).
2. Choose Edit > Drag along, or press the drag-along button.
3. Click the start point, move, and click the end point.

A point at the start moves the whole distance, the selected point farthest from it stays put,
and those between move in proportion. The slider beside the button, at the top to begin with,
gives this even slope; lower it and the pull gathers into a sharper point. Normally distance is
measured only in the view you drag in, so a flat square facing the Front view, dragged in the
Top view, rises in a **ridge**. Tick **R** (relative) to measure in all three directions, the
third taken from the centre position: the same drag then makes a **round** bump.

### More editing commands (Edit menu)

- **Turn selected faces:** a triangle has a front and a back, and only the front is lit. This
  swaps them; a face that looks dark turns light.
- **Smart turn selected faces:** turns each triangle that disagrees with more than half of its
  neighbours, and can take a while on a big scene. It can get it wrong: on a plain box
  whose faces are all correct it turns a triangle inside out, and running it again can turn
  another. Check the result in the f view. Turning single faces (Select area > Face, then Turn)
  is safer.
- **Collect selected faces into new object:** makes them one object, so that they select
  together and smooth together. The selection is cleared.
- **Mirror selected faces:** flips them left to right about the **centre position** (the help
  says the object's centre), so right click where the mirror line should be first. The mirrored
  faces are inside out and look dark: choose Turn selected faces while they are still selected.
  For a mirrored pair, copy the object first, then mirror the selected original.
- **Face smoothing > Smooth / Unsmooth selected faces:** Gouraud and Phong round off every edge.
  Unsmooth the faces that should keep sharp edges, such as the sides of a box. New faces are
  smooth.
- **Copy selected items around center position:** a box (titled "Form4") with X-, Y- and
  Z-direction (Z ticked), the X, Y and Z position to turn round (filled in from the centre
  position) and **Radians**, which is in fact the angle in **degrees** between copies. Copies go
  all the way round: 90 adds three, each a separate object. With Z-direction they go round an
  upright axis.
- **Center:** moves the objects to the centre position. Use it when something has landed
  outside the views.
- **Extend faces:** breaks each selected triangle into more. Point at Simple, Normal, Complex or
  Complex2 to see the pattern in the toolbox, then choose "Do ..." beside it. One triangle
  becomes 3 with Simple, 4 with Normal, 7 with Complex and 5 with Complex2 (whose picture shows
  a pair of triangles). There is also a **User** item.
- **Glue selected points:** joins the selected points of several objects. With two
  triangles selected, the corners of the first jump to the nearest corners of the second.

## Colour, materials and light

**Colour.** Clicking a colour in the grid sets the colour for new shapes, and also colours
whatever faces are selected. Options > Color offers more colours.

**Materials** are ordinary pictures. Select faces, choose Edit > Material > **Apply...**, and in
"Choose material" pick drive, folder and file. Under **Wrap around** choose Width && height,
Width or Height and press **Wrap around** to wrap the picture round the object, or press **Flat**
to project it straight on. The `.emd` file stores only the picture's **path**, so keep the picture where it
is. Other commands under Material: Resize Larger / Smaller, Move Left / Right / Up / Down,
Resize and move..., and Materials used, which lists the pictures in the scene and lets you
edit their names.

**Shading** is chosen per view with w, f, g and p (see The screen).

**Light position** (Options) has X, Y and Z position, 450, 370 and 800 to begin with. Lower X
moves the highlight to the left.

**Reflection** (Options > Reflection selected faces) is set per triangle: **Max** (what new
shapes have), **Normal**, **Min** or **None**. None gives flat, unshaded colour. It is saved
in the file.

**Shadow** (Options > Shadow): **Max**, **Normal** or **None**. The idea is how much other light
there is: with Max there is none, so unlit sides are darkest.

## Looking at the scene

- **View > Zoom:** 25, 50, 75, 100, 125, 150, 175, 200, 300, 400 % or **Other...** (type any
  percentage). Zoom is round the centre position, so move that first.
- **View > Windows:** **Front- Top - Side window**, **Only front window** (one larger view), and
  **Survey view** to show or hide that view.
- **View > Cross:** On or Off, for the cross-hair lines.
- The scroll bars move about within a view.

### Walk through

View > Walk through... opens a perspective view.

- Hold the **left** button in the picture and push the mouse up to go forward, pull it down to go
  back. You can pass right through the scene and end up looking at nothing.
- Left button, sideways: rotates about z.
- **Right** button: moving sideways or up and down turns the view.
- The four blue arrows shift the scene up, down, left and right.
- **Quick / Normal / Slow** set the speed. **Study** rotates the scene without moving closer. **Larger screen** and **Smaller screen** change the size of the picture.
- **Restore** goes back to the start. **Save as bitmap** saves what you see. **Close** leaves.

## The modeller (Edit > Modeling...)

For shapes of your own, triangle by triangle. The window has a left pane for x and y and a
right pane for depth (z). Every point has to be placed in both.

**Menus.** File: Load, Save, New (modeller files, `.mdd`). Color: white or black points and
lines, for tracing over a dark picture. Points & Faces: Make matrix (Faces and points, or
points only), Set matrix-xy position, Replace position, Matrixpoints x,y (left image),
Matrixpoints z (right image), Facepoints, Points x,y,z, and Faces (Auto or User calculate).

**Buttons.** Ok, Cancel, Del faces, Refresh, Picture (load a picture to trace, one for each
pane), Picture up, Picture down, Matrix: points z, Apply matrixline. **Fill faces** shows
triangles filled yellow; **Auto calculate face** lets the program propose triangles; **Cross**
shows cross-hairs. **Grid** is the spacing of a matrix and **Matrix xy-width** how wide a strip
"Apply matrixline" changes.

**Points one at a time.** Choose Points x,y,z and place each point in one pane, then the other.
**Facepoints** works the same but every third point makes a triangle, and a point placed very
close to an existing one is joined to it. If you place a second point in the left pane
before giving the first its depth, you get "Define z-position".

**Making triangles from points.** With Auto calculate face ticked a yellow triangle follows the
mouse; click to accept it. Unticked, click three points one after another.

**A grid with a profile.** This is the quick way to a curved surface.

1. Set **Grid** (say 50), choose Make matrix > Faces and points, and click two opposite corners
   in the left pane.
2. Set **Matrix xy-width** wide enough, choose **Set matrix-xy position** and click in the left
   pane. A red line marks the position and a green one the reach: points within half the width
   on each side will change.
3. Press **Matrix: points z**, click the points of the depth profile in the right pane, and
   right click.
4. Press **Apply matrixline**. The points take their depth from the profile.
5. File > Save to keep the model, then **Ok** to copy the triangles into the scene as one
   object.

Points placed with Matrixpoints x,y all take the x of the first one until you choose the
command again, which is handy for modelling half a face and mirroring it.

The new object may land outside the Front view: use Edit > Center. If Ok asks "Would you like
to save first" and the window will not close afterwards, save the model, restart Easymodel,
load the `.mdd` in the modeller and press Ok.

## Files

| File > | What it does |
|---|---|
| New | Empty scene, without asking. |
| Save... | One box for saving and exporting. "Files of type": Easymodel files (`.emd`), DXF files, VRML#1 worlds, VRML#2 worlds, 3D studio files, Bitmap, Jpeg. The name offered is "noname". |
| Load... | `.emd` replaces the scene. DXF, VRML and 3DS are **added to the scene you have**, so choose New first if you want them alone. |
| Import Easymodel-file... | Adds another `.emd` scene to this one. |
| Save selection as object... | Saves the selected faces as one object in an `.obq` file ("Files of type: Objects"). |
| Import object... | Places an `.obq`: pick the file, move the rectangle that shows its size, and click. The object arrives selected. |
| Print setup... | Printer settings. With no printer installed it says "There is no default printer currently selected." |
| Print | Prints the Front view. |
| Exit | If the scene has changed: "Scene is modified", "Do you want to save ?" with Yes, No and Cancel. |

**Exports.**
- BMP and JPEG are a picture of the Front view only.
- DXF holds only 3DFACE triangles with a colour number. Its Y is Easymodel's depth and its Z is
  height.
- VRML holds one IndexedFaceSet for each object, with y reversed.
- Coordinates are shifted in exports, and an imported file can land outside the three views.
  Look in the Survey view, then use Edit > Center.
- Coming back in, DXF and VRML become a single object; 3DS keeps objects separate.
- Easymodel does not support everything in VRML, so VRML files from other programs may give
  trouble. The readme says import has "some limitations".

## Settings

Options > Settings...:

| Setting | Meaning |
|---|---|
| Degrees (15) | Step angle for rotation and curved shapes. |
| Resize (10) | Percentage for the >< and <> buttons. |
| Scale 1: (1.00) | Scale of the scene. |
| Grid (5) | Grid spacing. |
| Selection color (orange) | Marks what is selected. |
| Background color | Background of the views. |
| Survey view X, Y, Z-rotation (0, 0, 30) and Scale (0.30) | The angle and size of the Survey view. Above 1 enlarges. |
| Default search path (C:\) | Where the file boxes start. |

**Save settings** writes `easymodel.cfg`, which is read at the next start.

Beside itself the program keeps `undo.fil`, which is what Edit > Undo restores.

## All menus

- **File:** New, Save..., Load..., Import Easymodel-file..., Save selection as object...,
  Import object..., Print setup..., Print, Exit.
- **Edit:** Undo; Select area (Objects, Points, Face); Select all; Delete; Turn selected faces;
  Smart turn selected faces; Collect selected faces into new object; Mirror selected faces;
  Face smoothing (Smooth, Unsmooth); Copy selected items around center position; Center; Drag
  along; Extend faces (Simple, Normal, Complex, Complex2, User); Material (Apply..., Resize,
  Move, Resize and move..., Materials used); Modeling...; Glue selected points.
- **Options:** Reflection selected faces (Max, Normal, Min, None); Shadow (Max, Normal, None);
  Light position...; Color...; Settings...
- **View:** Walk through...; Zoom; Windows; Cross.
- **Help:** Help... (the help file); About... (version, and the number of objects and
  triangles in the scene).

## When something seems wrong

- **The shape came out flat.** You moved level when sizing a sphere, or clicked the depth of a
  box in the same spot as its second corner.
- **Nothing was drawn.** A circle needs all three clicks.
- **The toolbox buttons for On/off, Open/Closed or Punch are grey.** Press the button they
  belong to first.
- **A move or resize changed the wrong things.** Check what is selected; for rotation check the
  **All** box.
- **Part of an object is dark in shaded views.** Its triangles face backwards: use Turn selected
  faces (Smart turn can make it worse).
- **A box looks rounded in g or p.** Unsmooth its faces.
- **A material is missing after loading.** The picture is no longer at the stored path.

The author's address in the help and readme is jthesing@hotmail.com, from 2000.
