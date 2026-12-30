# Using Real 3D 1.3 demo (Realsoft, Amiga, 1990)

[![A wooden toy engine](pictures/real-3d.png)](https://youtu.be/JFux131pXfs)

Real 3D is a 3D modeller and ray tracer from Realsoft of Finland. You build a scene from solid primitives, combine them with Boolean operations, give them colours and materials, place lamps, set the camera and render. This page is about the free demo, which calls itself `Real 3D 1.3 demo version / for free non-commercial distribution / © 1990 Realsoft, Finland` (title bar `v.1.3`). Downloads of it have been labelled "Real 3D v2.47"; that is wrong.

There's a [film of drawing a wooden toy engine](https://youtu.be/JFux131pXfs) in it.

## Read this first: the demo cannot save your work

- `Projects > Objects > Save`, `Projects > Animation > Save` and `Projects > Materials > Save` highlight and then **do nothing**: no requester, no message, no file.
- Everything you build is lost when you quit.
- **Loading works** for objects, materials and animations.
- `Save` on the rendered picture's `Control` menu shows a file requester but writes no file.
- The `IFF-24` and `TARGA` rendering options create a file that holds only a header (48 and 18 bytes), with no picture in it.

To keep a picture, take a screenshot in your emulator.

No manual comes with the demo. Words in quotes below are the program's own prompts and messages.

## Running it

It runs in an Amiga emulator such as FS-UAE: an A1200 with Kickstart 3.1 and 8 MB of fast RAM works.

- The program is on disk 1; disks 2 to 4 hold more objects, animations and textures. The disks include an `installHD` program for hard disks.
- It looks for its files on a volume or assign called `Real:` (drawers `Objects`, `Materials`, `Animations`, `Textures`).
- It needs the maths libraries `mathtrans.library` and `mathieeedoubtrans.library` in `LIBS:`, which Kickstart does not contain.
- From a Shell: `cd Real:`, `stack 40000`, `real`.
- Click `OK` on the demo notice.

## The screen

Four panes:

| Pane | Shows |
|---|---|
| top left | front view: X to the right, Y up |
| top right | side view: depth (Z) across, Y up |
| bottom left | top view: X across, depth (Z) down the screen |
| bottom right | the object hierarchy (a list of names) and the tool icons |

The title bar shows the pointer's X, Y and Z, followed by the program's prompts and replies ("Catch hold of object", "Move done", "sphere1 created"). Long messages scroll, so you may see only the end. **Watch it**: it tells you what to click next.

The **right mouse button** does two things: held on the menu bar it opens the menus; clicked in a view while a command is waiting, it cancels the command (`... cancelled`). `Esc` does not cancel.

## A first picture

1. Click the **cube** icon (top row, fifth). Click two opposite corners in the front view. `cube1` appears in the list.
2. Click the **sphere** icon (second row, second). Click the centre, then a point on the edge. The title shows the radius.
3. Click the **lamp** icon (third row, second, a shining sun). Click twice, away from the objects.
4. Press `q` (or `Modes > Solid`). The `RENDERING CONTROL` panel opens.
5. Click `RENDER`. In the default `FAST` mode you see the scene from the front. For light and shade from your lamp, click `NORMAL` first; it takes longer.
6. To get back: move to the very top of the picture, hold the right button on `Control`, choose `Exit`. Then click `EDITOR` to return to the four views.

## The object hierarchy

Everything is in a tree. It starts with one level called `root`. The list at bottom right shows the current level's name at the top and its members below.

- **Click a primitive's name** to make it the current object. The title bar repeats the name. Commands such as delete, colour and material act on the current object.
- **Click the name of a level** (a group) in the list to go into it: it moves to the top and its members are listed below.
- **Click the name at the top** to go up one level.
- Some supplied objects (the teapot in `candlescene`, for one) only become current when clicked and do not open; the program has messages for "Substructure opened" and "Substructure closed".
- `Projects > Objects > Create` makes a new level, names it `obj0` without asking, and takes you into it: what you create next goes there.
- `Projects > Objects > Create root` does **not** start an empty scene. It puts a new level, `newroot`, *above* the old `root`, which becomes one of its members.
- Press `i` (`Extras > Info`) to see the current object: **Name**, **Type** (`PRIMITIVE`, `OBJECT` for a group, or a Boolean type such as `AND NOT`), **Color** (R, G, B, each 0 to 15), **Material**, and the switches `HOLLOW`, `INFINITE`, `UNCOVERED`, `INVISIBLE` and `SCENE`. Close it with `OK` or `CANCEL`.
- `Modify > Hierarchy > Locate` (`l`) moves the current object to another place in the tree: it asks for a destination object. A primitive cannot be a destination.
- `Settings > Drawlevel` chooses what the views draw: `All`, `Parent` or `Current`.

New primitives are named by type and number: `cube1`, `sphere1`, `lamp1`. The Cone primitive makes a `cutcone1`.

## Primitives

`Creation > Primitives`, or the icons in the top rows. The keys shown in the menu are used with the **right Amiga** key.

| Primitive | Key | Clicks |
|---|---|---|
| Triangle | A-t | 3 |
| Rectangle | A-r | 2 |
| Circle | A-d | 2 (centre, radius) |
| Prism | A-i | 3 |
| Cube (a box) | A-u | 2 |
| Pyramid | A-p | 2 |
| Sphere | A-s | 2 (centre, radius) |
| Cone (cut cone) | A-o | 3 |
| Cylinder | A-y | 2 |
| Hyperbol (hyperboloid) | A-h | 3 |
| Cut hyperbol | A-e | follow the prompts |
| Lamp (`Creation > Lamp`) | A-l | 2 |

The corners or centre are set by where you click in a view; the dimension you cannot see in that view gets a default, so check the other views and adjust.

## Tools

`Creation > Tools`, or the icons in the fourth and fifth rows. Each builds primitives from shapes you draw. Prompts are in quotes; "click" means a left click in a view. Messages in the title bar scroll away quickly, so read them as soon as you click.

| Tool | Key | Icon (row, place) |
|---|---|---|
| Lathe | A-z | 4th, 1st |
| Circular tube | A-x | 4th, 2nd |
| Rectangular tube | A-c | 4th, 3rd |
| Fence | A-v | 4th, 4th |
| Pixel tool | A-b | 4th, 5th (`Px`) |
| Polygon | A-n | 5th, 1st |
| Polyhedron | A-m | 5th, 2nd |
| Conical tube | A-k | 5th, 3rd |
| Lathe2 | A-j | 5th, 4th |

Most tools put their parts in a new group (`obj0`, `obj1` ...) and leave you inside it; click the group's name at the top of the list to go back up. To throw the whole group away, press `d` while you are inside it, then click in a view.

**Lathe** (solid of revolution)
1. "Enter the spindle of the lathe": click the two ends of the axis.
2. "Use cutter": click the points of the profile on one side of the axis.
3. Right click. A profile of three points gives two cut cones (`cutcone1`, `cutcone2`) in a new group.

**Circular tube**
1. "Define cross-section": click the centre of the circle, then a point on its edge.
2. "Draw tube": click the points of the path.
3. Right click. You get a sphere at every point and a cylinder for every segment. A right click after only one path point cancels.

**Rectangular tube**
1. "Define cross-section": two clicks.
2. "Draw tube": click the path, then right click. You get a box for every segment and a cylinder at every point.

**Fence**
1. "Draw fence": click the path.
2. Right click ("Fence done"). Each segment becomes one upright rectangle.

**Pixel tool** (copies an object once for every pixel of a picture)
1. First make the object to be copied, for example a small cube.
2. Choose the tool. "Select picture" opens a requester: click a drive, then the picture, then `OK`. An IFF ILBM works. Any other file gives "CAN'T LOAD PICTURE" (`CANCEL` leaves the tool).
3. "Define size": click two points. The line between them gives the picture's width and its direction: a level line from left to right gives an upright picture, a slanting line a tilted one. The first point is at the picture's top left.
4. "Select object": click the object's name in the list, then `OK`.
5. A new group appears with one copy for each pixel that is not colour 0. Use a small picture: every pixel is a separate object (an 8 x 6 picture already gives a long list).

**Polygon**
1. Click the corners.
2. Right click ("Polygon created"). It is a single flat primitive, `polygon1`, in the current level.

**Polyhedron** (an outline pulled out in depth)
1. Click the corners of the outline, then right click.
2. "Fix the first point": click where the centre of the far end should be.
3. "Define the size of the other end": click; the distance from the first point sets the size. A square outline with the point in its middle and a second click close by gives a truncated pyramid. The result is one primitive, `polyhedron1`.

**Conical tube**
1. "Creating conical tube": click the centre of the first end, then a point for its radius. A sphere appears.
2. Click the next centre, then its radius ("Cone created"): a sphere joined to the first by a cut cone.
3. Repeat for more segments; finish with a right click ("Conical tool finished").

**Lathe2** (revolves curves, giving sphere pieces)
1. "Define lathe axis ...": click the two ends of the axis.
2. "Set starting point ...": click where the profile starts.
3. "Define direction": click a point that the curve should bulge towards.
4. Click the end of the curve. It bends from the start to the end.
5. Right click, and right click again if "Define direction" stays in the title bar. The message ends "... primitives created".

## Changing objects

`Modify > Hierarchy`. These keys are pressed on their own, without the Amiga key. They act on the current object, which can be a primitive or a whole group.

| Command | Key | Prompts and clicks |
|---|---|---|
| Move | `m` | "Catch hold of object": click. "Move it": click where that point should go. "Move done" |
| Move to | `k` | "Show a point": one click. The object's handle (the small dot drawn at its first corner) jumps there |
| Size | `s` | "Select sizing center": click. "Catch hold of object": click. Click again: it grows or shrinks equally in all directions ("Sizing factor") |
| Stretch | `g` | "Select the center of stretch": click. Catch hold: click. Click again: it is stretched only along the line from the centre to the point you caught |
| Rotate | `a` | "Select the center of rotation": click. "Catch hold of object": click. "Rotation angle": click to set it. It turns in the plane of the view you click in |
| Mirror | `h` | "Select mirroring axis": two clicks. The object is flipped over that line (it is moved, not copied) |
| Extend | `x` | "Select the extension direction": two clicks. "Extension factor": a third click. It is scaled along that direction; a third click 1.5 times as far from the first point as the second gives 1.5 |
| Explode | `j` | for a group: "Select explosion center", then three clicks (centre, hold, pull). The parts move apart ("Explode done"). A primitive cannot be exploded |
| Copy | `c` | no questions: a second object with the same name appears in exactly the same place. Move one away |
| Rename | `n` | a `Rename object` requester with the old name: edit it, press Return |
| Locate | `l` | "Select object": click the destination group's name in the list, then `OK` ("... moved to obj8") |
| Delete | `d` | "Delete name": left click in a view to go ahead |
| Color | `f` | "Change color of name": left click in a view to go ahead ("Color changed") |
| Material | `b` | pick from the "Select material" list |
| Painting | `v` | changes how a material's picture lies on the object. Without one the answer is "... has no painting" |

A command that is waiting takes your next keys as nothing: if `i` or another key seems dead, look at the title bar.

### Wildcard

`Modify > Wildcard` > `Color`, `Replace`, `Delete`, `Macro`: does one thing to every object that matches. You can match by name pattern, colour or material ("Pattern match", "Match by the color").

## Boolean operations

`Modify > Operations`: `AND`, `EOR`, `AND NOT`, `AND with paint`, `AND NOT with paint`, `DIVIDE`. The bottom row of icons holds operations too.

1. Click the first object's name in the list, so it is current.
2. Choose the operation. The title says `Select object` and `OK` / `CANCEL` buttons appear.
3. Click the second object's name, then `OK` ("... done").

**The operation changes the second object, not the first.** The second object's name is then drawn darker, and `Info` (`i`) shows its **Type** as the operation (for example `AND NOT`) with the colour values left blank. The first object stays as it was. The wireframe views go on showing the whole shapes.

So for `AND NOT` the **first** object is the cutting tool and the **second** is the one that gets cut: the second becomes "itself, minus the first". The tool is still there afterwards as an object of its own and hides the cut until you delete it.

### Cutting a round hole through a box

1. Click the cube icon (top row, fifth), then two opposite corners of a large square in the front view (`cube1`).
2. Click the cylinder icon (second row, fourth), then the centre of the box in the front view and a point a little way out (`cylinder1`). It points towards you.
3. Make the cylinder longer than the box: press `g`; in the side view (top right) click the middle of the cylinder, then a point level with it to the right, then a point about half as far again from the middle.
4. With `cylinder1` still current, choose `Modify > Operations > AND NOT`.
5. Click `cube1` in the list, then `OK`.
6. Click `cylinder1` in the list, press `d`, then left click in a view.
7. Press `q` and click `RENDER`. The box has a round hole right through it.

There is no undo. If you pick the two objects the other way round, it is the cylinder that changes and the box stays whole.

The supplied `candlescene` has a working example: its `bowl` has the type `AND NOT` and renders as a hollow bowl with fruit in it. Read from the scene file, `bowl` is built of two members: first a sphere squashed flat, itself trimmed by two flat circles with `AND`, and second another sphere, set higher, which is taken away from it to hollow it out. Load it with `L` (`Projects > Animation > Load`).

`DIVIDE` can replace the two names in the list with two new ones made from the second object's name (`sphere9_1`, `sphere9_2`, the first of type `AND NOT`).

For pairs it cannot combine the program has the messages "Illegal operands" and "ILLEGAL OPERATION".

## Colours and materials

**Colors** menu: 16 swatches (four rows of four) to pick the current colour, and `Palette` to change the palette. `f` applies the current colour to the current object.

**Materials** (`Projects > Materials`): `Create`, `Modify`, `Delete`, `Load`, `Save` (Save does nothing).

`Load` opens a requester on `real:Materials`. The supplied file `materials` adds, among others, `bumpy`, `fog`, `plastic` and `chequered3` to the built-in `default`, which cannot be changed or removed.

The material requester (`Create` names the first one `mat0`):

| Setting | Start value |
|---|---|
| Brilliancy | 0 |
| Transparency | 0 |
| Speed of light | 100 |
| Turbidity | 0 |
| Specularity | 0 |
| Spec. brightn. | 50 |
| `PICTURE` / `SHOW` | a picture to paint onto the surface |
| Mapping | `NO PAINTING`; other kinds: BALL, CYLINDER, PARALLEL, SPIRAL, and tiled forms |
| `NO 0-COL` | treats colour 0 of the picture specially |
| Options | `UNSHADED`, `SMOOTH` |
| `MAPTYPE` | COLOR, BUMP, CLIP or SPECIAL; BUMP has a "Bump height" |
| Txr.index | 0 |

To apply one: make the object current, press `b`, pick the material, `OK`. The disks have drawers of `Textures` and `Bumpmaps`.

## Lamps

A lamp is an object like any other: create it, move it, delete it. Its light shows in `NORMAL` mode: surfaces are shaded from the lamp's side. `NORMAL` without any lamp stops with "No light sources!" (`OK` / `CANCEL`), even with `AUTOLIGHT` on (its starting state). A lamp takes the current colour when it is made: a red lamp gives red light. `LAMPLESS` renders without a lamp.

## The camera (wireframe view)

Press `w` (`Modes > Wireframe`). A perspective view appears with a control strip:

| Control | Use |
|---|---|
| square pad | drag to swing the viewpoint around |
| `Dist` slider | distance of the observer |
| `Screen` slider | distance of the projection screen (zoom) |
| `Aimp:` | the aim point, the spot looked at (starts 0 0 0) |
| `Pos:` | the observer's position (starts 0 0 1000) |
| `<<`, `>>`, `Frame:` | step through animation frames |
| `REC`, `CLEAR`, `PLAY` | record, clear and play back a wireframe animation |
| `AR`, `RBOX`, `SAVE` | further buttons on the strip |
| `SOLID` | go to rendering control |
| `EDITOR` | back to the four views |

You can also click a number under `Pos:`, delete it, type a new one and press Return: the wireframe turns at once, but renders made afterwards (`LAMPLESS`, `NORMAL`) still showed the front view.

From the editor, `Extras > Observer` (`Position`, `Orbit`, `Rotation`) and `Extras > Aim point` (`Position`, `Orbit`, `Rotation`, `Forward`) set the camera by clicking in the views. `Forward` points it along the direction of movement.

## Rendering

`q` or `Modes > Solid` opens `RENDERING CONTROL`.

**Mode** (one at a time): `FAST` (start setting), `LAMPLESS`, `SHADOWLESS`, `NORMAL` (the full ray trace, with lamps and shadows), `OUTLINE`.

**Options** (on or off): `SINGLE` (on), `AUTOLIGHT` (on), `INTERLACE`, `OVERSCAN`, `GREYSCALE`, `DITHER`, `SAVEMEM` (slower, less memory), `HL-SHADE`, `IFF-24`, `TARGA` (the last two render to a file: see the warning at the top, and turn them off to see a picture).

| Setting | Start value |
|---|---|
| Frame `<<` `>>` | 0 |
| `BOX OFF` | render only a chosen rectangle, or all |
| Name | the current root; used as the output file name |
| `BACKGROUND` / `BASELIGHT` with R, G, B sliders | 0, 0, 0: background colour and ambient light |
| Brightness | 20 |
| Overlight | 1 |
| Antialiasing | 0 |
| Resolution | 1 * 1, width 320, height 256 |
| Recursion depth | how many reflections and refractions a ray follows |

`WIRE` goes to the wireframe view, `EDITOR` back to the views, `RENDER` starts.

On the finished picture, hold the right button at the top on `Control`: `Exit`, `Screen to back`, `Save` (writes nothing in the demo), `Print`, `Set box`, `Box off`, `Fill box`. A left click does not leave the picture.

## Animation

An animation is a set of frames. `Projects > Animation`:

| Item | Key | Use |
|---|---|---|
| Size | | number of frames ("The new animation size") |
| Delete | `D` | delete the animation |
| Insert / Remove | | add or remove a frame |
| De-expose | | remove an object from frames |
| Load | `L` | load an animation |
| Save | `S` | does nothing in the demo |
| Orbit | | move an object, the observer or the aim point along a path |
| Rotation | | turn about a chosen centre over several frames |
| Direction | | set which way an object faces |
| Edit orbit | | change a path |

**A camera flight:**

1. `Projects > Animation > Size`, clear the field, type `5`, press Return.
2. `Extras > Observer > Orbit` ("Draw orbit for observer").
3. In the top view, click the points of the path, then click the right button.
4. A requester offers `From frame: 0`, `To frame: 4`. Click `OK` ("Orbit done").
5. Press `w`, then step through the frames with `>>`: `Pos:` follows your path.

**Loading:** `L` opens `real:Animations`. The supplied `candlescene` is a whole scene (lamp, teapot, bowl, table, fruit, candle) saved as a one-frame animation. When a scene is already there you are asked: `Replace old animation`, `Concatenate animations` or `Join animations`.

The disks also carry `DeltaToIff`, `deltaplay` and `deltaconvert`, separate tools for animation files.

## Loading objects

`Projects > Objects > Load` opens a requester on `real:Objects`: click a name, then `OK`. Supplied objects include `mattlamp`, `ModuleSet` and, from the other disks, letter sets (`ABC`, `123...`, `_abc`, `Realfont`). A file of another kind gives "Not a Real 3D object". The program loads only its own object, material and animation files; it has no import of other formats.

## Other menus

**Projects:** `Objects`, `Animation`, `Materials` (above), `Macro`, `Screen`, `Exit`.

- **Macro:** `Define` `(` starts recording your commands, `End` `)` stops, `Execute` `e` runs it (it asks for frames, start count and increment).
- **Screen:** an entry of the Projects menu for the screen.
- **Exit:** "EXIT REAL 3D", `OK` or `CANCEL`. There is no warning about unsaved work.

**Settings:**

- `Display`: `Scale in` `+`, `Scale out` `-`, `Pan` `.`, `Autofocus` `<`, `Reset` `o` (these zoom and shift the views).
- `Drawmode`: `Normal`, `Reduced`, `None`: how much detail the views draw.
- `Drawlevel`: `All`, `Parent`, `Current`.
- `Coordinates`: `Absolute`, `Relative`, `Abs & Rel`, `None`: what the title bar shows.
- `Attributes`: default depth and name for new objects ("SET ATTRIBUTES", "CUSTOM DEPTH", "CUSTOM NAME"), kept in `Real:attributes`.
- `Alignment`: the direction new objects are built in ("Enter alignment").
- `Grid`: a grid for placing points.

**Extras:**

- `Redraw`; `Info` (`i`); `Avail mem` (free chip and fast memory).
- `Costs`: `Set price`, `Look price`: give objects a price and add them up.
- `Representation`: the wireframe that stands for a primitive: `Add wire`, `Delete wire`, `Move point`, `Obscure`, `Draw wire`, `Rethink`. "Only primitives can be used for this purpose."
- `Show coord`: shows the coordinates of a point you pick.
- `Observer`, `Aim point`: the camera, above.
- `Offset`: sets an offset for an object ("Select offset of").
- `Close WBench`, `Open WBench`: close Workbench to free memory, or reopen it.

## Traps

- While the `Info` panel is open the program seems to stand still: keys and clicks made meanwhile are carried out after you close it with its `OK` or `CANCEL`. The panel does not always open in the same place.
- **Nothing can be saved.** See the top of the page.
- A left click does not close a rendered picture: use `Control > Exit` on its menu.
- With `IFF-24` or `TARGA` on, `RENDER` shows no picture.
- A command keeps waiting for clicks until it is finished or cancelled with the right button. Keys typed meanwhile may not do what you expect.
- The keys for Creation need the right Amiga key; the keys for Modify do not.
- There is no undo in any menu.
- Delete (`d`) and Color (`f`) do nothing until you left-click in a view.
- Copy (`c`) puts the duplicate exactly on top of the original, with the same name.
- `Create root` looks like "new scene" but is not (see the hierarchy).
