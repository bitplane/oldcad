# Using Imagine 4.0 (Amiga, 1995): 3D modelling, rendering and animation

[![A pie-contest trophy](pictures/imagine-amiga.png)](https://youtu.be/PEqngKi9T38)

Imagine is a 3D program for the Commodore Amiga from Impulse, Inc. Version 4.0 was written by Zack Knutson and Scott Kirvan.
You build objects in it, give them colours and textures, place them with lights and a camera on a stage, render still pictures
and turn a series of frames into an animation.

This page covers every editor, menu and command, the files it reads and writes, its settings and the things that catch people out.
**Contents:** 1 Running it today · 2 First things to know · 3 Worked example: from nothing to an animation · 4 Project Editor ·
5 Detail Editor · 6 Attributes, textures and brushes · 7 Stage Editor · 8 Action Editor · 9 Forms Editor · 10 Cycle Editor ·
11 Spline Editor · 12 Preferences and settings · 13 Files · 14 Traps and messages

There's a [film of drawing a pie-contest trophy](https://youtu.be/PEqngKi9T38) in it.

## 1. Running it today

Imagine 4.0 came on three disks as an NTSC set. The version that needs a maths coprocessor is `Imagine.fp`.
A setup that works in the **FS-UAE** emulator:

- Amiga 1200, a 68882 FPU (`uae_fpu_model = 68882`), NTSC (`ntsc_mode = 1`), 8 MiB fast memory, Kickstart 3.1.
- Install the three disks to a hard drive (the archives on the disks are `.LZH` files and can also be unpacked with `lha`).
- From a Shell: `stack 40000`, `cd` to the Imagine drawer, then `Imagine.fp`. The stack command matters; a Workbench is not needed.
- Click the title picture. The Project Editor appears.

Imagine needs no dongle or key.

## 2. First things to know

### The editors

| Editor | What it is for | Switch to it from the Project Editor |
|---|---|---|
| Project Editor | projects, rendering, movies | (the starting screen) |
| Detail Editor | making and changing objects | Right Amiga+2 |
| Forms Editor | shaping rounded objects from cross sections | Right Amiga+3 |
| Cycle Editor | jointed figures that repeat a motion | Right Amiga+4 |
| Stage Editor | placing objects, lights and camera in a scene | Right Amiga+5 |
| Action Editor | what each actor does in which frames | Right Amiga+6 |
| Spline Editor | outlines made of curves, letters from fonts | Right Amiga+7 |

The Right Amiga+digit keys switch editors **only in the Project Editor**. In the other editors the digits change the mode; use
their **Project** menu to move to another editor. Leaving the Detail, Forms or Cycle editor asks `OK to quit ... Editor ?`:
unsaved work there is lost, so save first. The Stage and Action editors need an open project; the others do not.

### Mouse, keys and boxes

- Menus are on the **right** mouse button, along the top of the screen: hold it, slide to the entry, let go.
- Most editors show four views: **TOP** (X right, Y up), **FRONT** (X right, Z up), **RIGHT** (Y right, Z up) and **PERSP**. Z is up.
- Buttons along the bottom of the screen repeat the most used commands.
- "A+S" below means **Right Amiga+S**. Right Amiga+N is taken by the Amiga itself (screen to back) and does not reach Imagine:
  use the menu for New.
- In a number or text box, click, then press **Right Amiga+X** to empty it, type, press Return. Typing without emptying it
  inserts your text into the old value.
- Requesters can take a few seconds to come up and operations longer. Clicks made before the screen is ready are lost.

### The file requester

Every load and save uses the same box: a title (such as `Object Filename (Save)`), a **Drawer** field, a list, a **File** field and
**OK**, **Disks**, **Parent**, **Cancel**. After a fresh start the Drawer is empty and the list shows Imagine's own drawer, so
type the drawer first. Imagine saves exactly the name you type; it adds no extension. (This guide uses `.iob` for objects, as
Impulse's own sample objects do.) Saving over a file asks `Overwrite existing file ?`.

## 3. Worked example: from nothing to an animation

A red ball, a light and the camera; first a still picture, then the ball moving across in four frames as an animation.
The example keeps everything in a drawer of its own called `Results:`; use any drawer you like instead.

### 3.1 The project

Start Imagine. In the Project Editor hold the right button on **Project** and choose **New**. In `Project Name (New)` type
`Results:` in **Drawer**, `first` in **File**, and click **OK**. The title bar now reads `Results:first`, and a drawer
`first.imp` exists. Do this **before** you visit the Detail Editor.

### 3.2 The object and its colour

1. Press **Right Amiga+2** for the Detail Editor.
2. **Object > Add > Primitive**, then **Sphere**. In `Sphere Parameters` set **Radius** to `40` (click the number, Right Amiga+X,
   type, Return) and click **OK**. The ball appears, not yet picked.
3. **Pick/Select > Pick All** (A+A). The ball changes colour: it is picked.
4. **Functions > Attributes**. Tick the **Color** box first: until then the sliders are greyed and take nothing. Click the number
   beside **Green**, Right Amiga+X, `0`, Return; do the same for **Blue**. Red stays `255` and the sample turns red. Click **OK**.
5. **Object > Save** (A+S): Drawer `Results:`, File `ball.iob`, **OK**. (If you save it a second time, answer **Yes** to
   `Overwrite existing file ?`.)
6. **Project > Project Editor**, and **Yes** to `OK to quit Detail Editor ?`.

### 3.3 The picture settings

A project renders through a *rendering subproject*, which holds the picture size and format. Under `Rendering Subproject` click
**New**, type `small` as its name and confirm. In `Parameters for Rendering Subproject: small`:

- **Rendering Method**: Scanline.
- **Width** `160`, **Height** `100`, **X Aspect** `6`, **Y Aspect** `7`.
- **File Format** under Path for Stills: **ILBM-12bit**. **Amiga ViewModes**: untick **HAM**.
- **File Format** under Path for Movie: **ANIM**.

Click **OK**.

### 3.4 Four frames

Choose **Action Editor** from the **Editor** menu. A new project has one frame and two rows, CAMERA and GLOBALS. Each coloured bar
says for which frames something applies.

1. Click the number beside **Highest Frame #**, Right Amiga+X, `4`, Return.
2. The bars still end at frame 1. Click the CAMERA's **Posn.** bar: `Position Info` opens. Set **End Frame** to `4`, **OK**.
3. Do the same for the CAMERA's **Align** and **Size** bars and for the **Actor** and **Size** bars of GLOBALS.
4. **Project > Save Changes** (A+S).

### 3.5 The stage: light and ball

1. **Project > Stage Editor**. It asks `Frame Number`, showing 1: click in the field and press Return.
2. **Object > Add > Light Source**. `Light Source Info` already shows **End Frame** `4`. Click **OK**. Add the light before the
   ball: its row then comes first in the Action Editor.
3. **Object > Load** (A+L): Drawer `Results:`, File `ball.iob`, **OK**. In `Layer Number` (0) click in the field and press Return.
   `Object File Info` shows **End Frame** `4`; click **OK**.
4. **Project > Save Changes** (A+S). Click **CView** at the bottom to see the ball as the camera sees it.

The camera of a new project stands at 160, -320, 160 and already looks at the middle of the world, where the ball is. The light
starts in the same place, inside the ball, so move it next.

### 3.6 Placing the light and the ball by numbers

**Project > Action Editor**. In **Info** mode (the normal one) click a bar to read and change its values. There are now four
rows: CAMERA, GLOBALS, LIGHTSOURCE and SPHERE. For the two new ones only the **Actor** bar reaches frame 4.

1. LIGHTSOURCE, **Posn.** bar: **End Frame** `4`, and under `End Frame Position Values` **X** `-200`, **Y** `-300`, **Z** `200`.
   **OK**.
2. LIGHTSOURCE, **Align** and **Size** bars: **End Frame** `4`, **OK**.
3. SPHERE, **Align** and **Size** bars: **End Frame** `4`, **OK**.
4. SPHERE, **Posn.** bar: set **X** to `-60`, leave **End Frame** at `1`, **OK**. The ball is now at the left in frame 1 and has
   no position yet for frames 2 to 4.
5. **Project > Save Changes**.

### 3.7 The still picture

**Project > Project Editor**.

1. Click **Range**, click in the field, type `1,1,1` and press Return. Cell 1 turns orange: it is selected.
2. Click **Generate**, then **Generate All**. While it renders only **Cancel** works. A small x under the cell says it is done.
3. Click **Show** to see the picture: a red ball, lit from the front left. Click the picture to come back. The file is
   `Results:first.imp/small.pix/pic0001`.

### 3.8 The movement

Choose **Action Editor** from the **Editor** menu (just after **Show** the first try may do nothing: choose it again).

1. Click **Add** at the bottom.
2. In the ball's **Posn.** row click the cell of frame 2. The title says `Starting frame is 2. Choose ending frame.`
   Click the cell of frame 4.
3. `Specify Type`: **Tween Position**.
4. `Position Info` shows Start Frame 2, End Frame 4 and the old position. Set **X** to `60` (Y and Z stay 0). **OK**.
   (**Cancel** here still leaves the new bar; to remove a bar click **Delete** and then the bar.)
5. Click **Info** to leave Add mode, then **Project > Save Changes**.

Over frames 2, 3 and 4 the ball now travels from X -60 to X 60.

### 3.9 The animation

In the Project Editor:

1. **Range**, `1,4,1`, Return: all four cells turn orange. Leave **Generate New Cells Only** ticked: frame 1's picture was made
   with the ball where it still is in that frame, so it need not be made again.
2. **Generate**, **Generate All**. Four pictures, `pic0001` to `pic0004`.
3. Under `Movie` click **Make**. `Make a looping ANIM ?` **Yes**. `Delete picture files after using them ?` **No**.
4. Under `Movie` click **Load**: Drawer `Results:first.imp/small.pix`, File `anim`, **OK**.
5. Click **Play Loop**. The ball crosses from left to right, over and over. Press **Esc** to stop.

The same file can be watched with **Show > Show ANIM** at the top of the screen; **Esc** ends it and returns you to the file
requester, where **Cancel** closes it.

To come back another day: **Project > Open** with the same Drawer and name; then **Open** under Rendering Subproject and type
`small`. The stills and their x marks are there, and **Load** under Movie reads the animation.

## 4. Project Editor

The starting screen. It holds the project, the render settings, the finished stills and the movie.

### Menus

| Menu | Item | What it does |
|---|---|---|
| Editor | Detail A+2, Forms A+3, Cycle A+4, Stage A+5, Action A+6, Spline A+7 | switch editor |
| | Preferences | the settings editor (chapter 12) |
| | Memory | shows the memory |
| | About | the exact version |
| | Quit A+Q | leave Imagine |
| Project | New A+N | new project: makes `name.imp` with a `staging` file and an `objects` drawer |
| | Open A+O | open a project: give the same Drawer and name |
| | Close A+C | close it (greyed when none is open) |
| Show | Show Pic, Show ANIM | view any picture or animation; **Esc** leaves it, then **Cancel** in the file requester |

### Rendering Subproject

One project can have several, for example a quick small one and a final large one. Buttons **New**, **Open**, **Delete**,
**Modify**. Opening a project does not open a subproject: click **Open** and type its name. Parameters:

- **Rendering Method**, one per subproject:

| Method | Picture |
|---|---|
| B/W Wire | all edges as white lines |
| Color Wire | edges in the objects' colours |
| B/W Shade | grey shaded faces with the edges drawn (setting `BWLN`) |
| Color Shade | flat-shaded faces in the objects' colours (lines with setting `COLN`) |
| Scanline | full surfaces with textures and brush maps |
| Trace | ray tracing: like Scanline, plus reflections, refraction and shadows; much slower |

  Textures and brush maps appear **only** in Scanline and Trace.
- **Picture & Pixel Sizes**: Width, Height, X Aspect, Y Aspect, and **Presets**. The presets come from the settings file:

| Preset | Size | Aspect | Modes |
|---|---|---|---|
| HAM | 320x200 | 6:7 | HAM |
| HAM Overscan | 352x220 | 6:7 | HAM |
| HAM Quarterscreen | 160x100 | 6:7 | HAM |
| Laced HAM | 320x400 | 12:7 | HAM, LACE |
| Laced HAM Overscan | 352x440 | 12:7 | HAM, LACE |
| Laced HAM Quarterscreen | 160x200 | 12:7 | HAM, LACE |
| Lores | 320x200 | 6:7 | |
| Lores Overscan | 352x220 | 6:7 | |
| Lores Quarterscreen | 160x100 | 6:7 | |
| Hires | 640x400 | 6:7 | HIRES, LACE |

- **Options**: Stereo 3D, Field Rendered and Flip Fields (for single-frame recorders: make a test of about 30 frames, and if it
  flickers or blurs, tick Flip Fields).
- **Motion Blur** (new in 4.0): Extra Frames and Shutter Time (the share of the frame time that the shutter is open).
- **Path for Stills** and **File Format**: RGBN-12bit, ILBM-12bit, RGB8-24bit, ILBM-24bit, Separate R,G,B, DCTV.
  ILBM files open in any Amiga paint program and in most image tools.
- **Amiga ViewModes**: AAcs, HAM, HIRES, LACE.
- **Path for Movie** and **File Format**: Imagine (its own movie format) or ANIM (the standard Amiga animation).

### Stills

A row of numbered cells, one per frame.

- **Range** (`Start, End, Step`): selects frames, which turn orange. Giving a range that is already selected unselects it.
- **Generate**: renders the selected frames. **Nothing happens, with no message, if no frame is selected.** It asks
  `Palette Method:` **Generate All**, **Generate 1st**, **Specify File**, **Use Previous** or Cancel. The title bar reports
  progress; only **Cancel** works meanwhile. A small x marks a finished frame.
- **Generate New Cells Only** (ticked at first): untick it to render a finished frame again.
- **Show** displays the selected frame; click to return. **Delete**, **Info** and **Import** act on the selected cells.
- **Auto Dither**, **Use Firecracker24** (a display card).

Stills are saved as `pic0001`, `pic0002`, ... in the subproject's drawer.

### Movie

- **Make**: joins the stills. For ANIM it asks `Make a looping ANIM ?` and `Delete picture files after using them ?`.
- **Load** a movie, then **Play Once** or **Play Loop**; **Esc** stops the loop. **Drop** frees it from memory (greyed until one
  is loaded). **Edit** edits the movie script in a text editor (setting `EDIT`).

A movie script understands lines such as `PLAY n`, `PLAY n-m` and `PLAY LOOP FOREVER`.

## 5. Detail Editor

Here objects are built from **points**, **edges** and **faces**. Every face is a triangle. An object has its own **axis**
(position, direction and size); you pick an object by clicking the point where its axis lines meet. Picked objects are violet,
others orange or blue. The title bar shows the mode.

### Project menu
Project Editor, Forms, Cycle, Stage, Action, Spline Editor; **Quit** A+Q; **Undo** A+U; **Preferences**; **Quick Render** (renders
the current view with the Quickrender settings); **Show Pic**, **Show ANIM**; **Memory**; **Delete File** (really deletes any file
you choose).

### Display menu
**Coordinates**; **Grid On/Off** A+=; **Grid Size** A+- (20 units at first); **Redraw** A+R; **Zoom In** A+I; **Zoom Out** A+O;
**Set Zoom** A+/; **Re-Center** A+.; **Wireframe** A+W; **Solid** A+H (hidden lines removed); **Shaded**; **NewMode** and
**Perspective** (other views in PERSP); **Set Zone**, **Clear Zone** (limit redrawing to a region); **Load Backdrop**, **Clear
Backdrop** (a picture behind a view to trace over: IFF, TIF, TGA or RGBN, reduced to one colour; it disappears on redraw,
scrolling or changing view size); **Reset Views**.

### Object menu

| Item | What it does |
|---|---|
| Load A+L, Save A+S | object files. A loaded object is not picked. **Save writes only picked objects and says nothing if none is**. A file holds one object or one group: with two ungrouped objects picked it asks `Overwrite existing file ?` for the second, and **Yes** leaves only one of them in the file. Group them first |
| Convert IFF/ILBM | makes an object from a picture |
| Check Obj | checks an object for faults |
| Cut A+K, Copy A+C, Paste A+P | clipboard; pasted objects come in picked |
| Delete A+D | deletes what is picked, **without asking** |
| Add | see below |
| Transformation A+T | exact move, turn and resize |
| Join A+J | the picked objects become one object (points, edges and faces are all kept) |
| Merge, Skin | Merge removes doubled points and edges; Skin covers a series of outlines with faces |
| Slice A+X | cuts two overlapping, picked objects along where they meet; gives a group `PARTS` holding `PART.1`, `PART.2`, ... |
| Fracture | breaks faces into smaller ones; a value below 1, such as .5, halves them and leaves gaps |
| Split | separates the picked part (points, edges or faces) from the rest of an object |
| Make Path, Make Closed Path | makes a path from the object |
| Load DXF, Save DXF | exchange with CAD and other 3D programs |
| Blobs | Generate Mesh, Blob Attribs, Persp Mesh Den: soft "blob" modelling (new in 4.0) |

**Object > Add:**

| Entry | Gives | Asks for (starting values) |
|---|---|---|
| Axis | a bare axis, to group things or to draw outlines into | |
| Sphere | a *perfect* (mathematical) sphere, with no points | |
| Ground | a flat ground plane | |
| Primitive > Sphere | a mesh sphere | Radius 50, Circle Sections 24, Vertical Sections 12, Stagger Points |
| Primitive > Tube | a tube | Radius 50, Height 100, Circle 24, Vertical 1, Stagger, Close Bottom, Close Top |
| Primitive > Cone | a cone | Radius 50, Height 100, Circle 24, Vertical 1, Stagger, Close Bottom |
| Primitive > Torus | a ring | Ring Radius 100, Tube Radius 50, Ring Sections 24, Tube Sections 12, Stagger |
| Primitive > Disk | an upright disk | Radius 50, Sections 24 |
| Primitive > Plane | an upright flat grid | Width 100, Height 100, Sections 10 and 10 |
| Open Path, Closed Path | a curve for objects, camera or extrusions to follow | |
| Deform Tool, Font Object | a deformation helper; lettering from a font | |

New primitives are not picked. A tube of 4 sections without Stagger Points and with both ends closed makes a square block; with
Phong shading on, it renders looking rounded.

### Mode menu

| Item | Key | Use |
|---|---|---|
| Pick Groups | A+1 | whole groups |
| Pick Objects | A+2 | single objects of a group |
| Pick Points | A+3 | click a point; **Shift** adds more |
| Pick Edges | A+4 | `4` alone does nothing |
| Pick Faces | A+5 | |
| Add Points, Add Edges, Add Faces | A+6, A+7, A+8 | build a mesh by hand |
| Add Lines | A+9 | each click adds a point joined to the last one (in the picked object) |
| Drag Points | A+0 | move points with the mouse |
| Hide Points, Edit Path | | hide points in point modes; edit a path's knots |
| Magnetism > On/Off A+M, Setup | | points near the one you drag follow it: Cone, Dome or Bell falloff, Radius of Influence, Percent at Radius; or a random mode with Minimum and Random Radius |
| Pick Method > Click, Drag Box, Lasso, Lock | | how picking works |

Pick the object **before** entering point, edge or face mode. In edge and face modes pick with **Drag Box** (drag a box with the
left button) or with **Pick All**; a single click on an edge or face may not take.

### Functions menu

| Item | What it does |
|---|---|
| Attributes | colour, surface, textures and brushes (chapter 6) |
| Particles | replaces faces or points with small solids: Tetrahedrons, Pyramids, Octahedrons, Cubes, Blocks, Dodecahedrons, Spheres, Random or your own file; Small, Large or Specify size; Inscribed or Circumscribed; To Object or To Faces; Seed |
| Apply | applies what is being previewed |
| Mold A+E | Extrude, Replicate, Spin, Sweep (below) |
| Deformations | Stretch, Twist, Taper, Pinch, Bend, Shear, each with its amount and, for Taper, Pinch, Bend and Shear, a Smooth box |
| Conformations | wraps an object round a Sphere, a Cylinder or along a Path |
| Applique, Wave, Latticize | lay one object's shape on another; ripple a surface; turn edges into a lattice |
| Deform Tool | deform with a helper object |
| Snap to Grid, Taut | put points on grid positions; pull a line of points tight |
| Make | Make Sharp / Soft Edges (stop or restore smooth shading along picked edges; needs Pick Edges mode), Make / Unmake Quick Edges, Make / UnMake Subgroup (name a set of faces), Mk. Big / Sm. Bone Subgrp |
| Set Edge Line, Fill to Edge Line | pick one row of edges and Set Edge Line, pick the facing row and Fill to Edge Line: the gap is filled with triangles |
| Smooth Edge Line | smooths a picked row of edges; asks `Complexity` (3): lower smooths more |
| Quickdraw All, Toggle, None | which objects are drawn in full |
| Cycle Setup, Cycle Shuffle, Cycle Tranforms | prepare objects for the Cycle Editor |
| Quick Attributes | 25 ready-made surfaces (glass, chrome, gold, ...), kept as `attribs/quick/1.atr` to `25.atr` |
| Smooth Fracture | fractures a row of edges and rounds it off |
| Randomize Face Clrs | gives each face a random colour; asks `Random Seed` (click in the box before typing) |
| Apply Stage F/X | applies a stage effect to the object |
| Smoothing Tool | smooths a mesh; iterations, and whether to lock the outline |

**Mold.** Pick an object (usually a flat outline) and choose Functions > Mold, then a method.
To draw an outline: **Add > Axis**, Pick All, **Mode > Add Lines**, click the points in FRONT, then **Pick Groups**.

- **Spin**: turns the outline round its own Z axis into a solid of revolution (a goblet, a bowl). Spin Angle 360, # of Sections 12.
- **Sweep**: like Spin with its own Sweep Angle and # of Sections; it gives a different mesh.
- **Extrude**: pushes the outline along +Y. To Length with Length 100, or Along Path (with Align Y to Path, Keep X Horizontal);
  Sections 1, Mirror Ends, Y Rotation, X and Z Scaling, X and Z Translate.
- **Replicate**: the same settings with **Copies** instead of Sections: that many copies are added along the way.

**Conform to Cylinder**: Cylinder Radius (50) and Object Width (160) bend a flat plane round.

### Pick/Select menu
**Pick All** A+A; **Home** A+Z; **Select Next** A+N, **Select Prev** A+B, **Pick Select**, **UnPick Select**, **UnPick Last** (step
through objects without the mouse); **Sort**; **Find By Name** A+V; **Find Requester** A+F; **Pick / Unpick Subgroup**, **Pick /
Unpick Range**; **Edge Filter** (pick edges by angle, face count, sharp, soft or quickdraw); **Pick Sharp**;
**Pick More** (grows a face pick by one row); **Hide Unpicked**, **Unhide All**, **Unhide Subgroup**.

### States menu
**States** keeps several versions of one object (shape, face colours, grouping, object properties or the entire state), which an
animation can change between; Set To, Tween, Create, Clone, Update. **State Anim**: Make, Free RAM, Play Once,
Play Loop, Play Big previews them.
**Group** A+G makes the picked objects a group (the first one is the parent); **UnGroup** A+Y; **UnHook**, **ReHook** (take a
member out of a group and put it back). **Freeze** sets limits on an object's movement and rotation, in world or local
coordinates, and joint locks; **Constrain** (a check mark) makes dragging obey them; **Release**, **Release All** remove them
(`docs/freeze.txt`, with the sample `objects/hand.bon`).
**Bones Subgrps**, **Bones Update** (skeletons that bend a mesh), **Strip Obj.** (remove chosen data), **Cascade Group**.

**Skeletons**: pick the faces that a bone should move, choose **Functions > Make > Mk. Sm. Bone Subgrp** (or
Big) and click the bone's axis; the subgroups are named after the bone.

### Bottom buttons
Ro Mv Sc (rotate, move, scale with the mouse), Tw Sh Tp Pi Bn (twist, shear, taper, pinch, bend), St, Loc (object's own
directions), X Y Z (which directions may change), Smo, OK and Can (keep or cancel), Shft; Coords, ZI ZO (zoom), Mag, MS, Hld,
Zone; NewMd, Wire, Attrib, Deform, Strip, Rand, QRend, Show.

### Transformation
**Object > Transformation** (A+T). Tick what to do: **Rotate**, **Scale**, **Translate**, **Alignment** (set the angles),
**Size** (set the axis size) or **Position** (set the place); give X, Y, Z; **Perform**. World or Local directions, and
Transform Axes Only. Rotation order is Z, X, Y. Angles are in degrees; Scale is a factor. Ticking the box first matters.

### DXF
**Save DXF** asks: layer name (default `0`, the object's name, or one you give), colour numbers (none, one per object, or one
given), and **"PolyFace Mesh"** (the default, smaller) or **"3D Face"** format (understood by more programs). **Lines that
belong to no face are lost**: 3D Face drops them; PolyFace Mesh writes their points but not the lines.
The choices in this requester stay set until you leave Imagine, so look at them before each export. Colour numbers are the ones you
type (or count up from it), not the objects' colours.
**Load DXF** asks how to split the file into objects (One object; New entity, Layer change or Color change -> new object; One
object per layer or per color) and has **Ignore "2D" data**, ticked at first: lines and circles are then left out. Untick it to
get them; a circle arrives as a filled disk of 36 faces. Imagine reports `Object(s) have been rescaled/repositioned`. If it says
`Too many points in object`, let it split the file into more objects. Most DXF entities are read, including
3DFACE, POLYLINE, CIRCLE and SOLID.

## 6. Attributes, textures and brushes

Pick an object, then **Functions > Attributes**.

- **Obj Name**: the name used in the Action Editor and group lists; up to 17 characters are kept.
- Tick a box before you use the sliders: with no box ticked they are greyed.
- Sliders **Red**, **Green**, **Blue** (or **Value**), 0 to 255, for whichever box is ticked: **Color**, **Reflect** (how much of
  the surroundings it mirrors, by colour), **Filter** (how much light passes through), **Specular** (highlight colour),
  **Hardness** (sharpness of highlights), **Roughness**, **Shininess** (waxy look, uses filter and index of refraction),
  **Brightness** (glows by itself). Click the number to type it; clicking the slider bar only steps by one.
- **Refr.Index** (1.00), **Fog Length** (0.00: more makes the object a fog), **Phong** (smooth shading, on), **Light** (the object
  is a light).
- A new object is white (255, 255, 255) with no reflection.
- **New** (a texture or brush), **Info** (edit the one picked in the list), **Dup**, **Drop**, **Disable**/**Enable**,
  **Priority** (the order they are applied).
- **QRender** previews; **Bounding Box**, **Quick Edges** change how it is drawn; **OK**, **Load**, **Save** (a surface as an
  `.atr` file for reuse), **Cancel**.

### Textures
Calculated patterns. **New > Texture...**, open the `textures` drawer and choose a `.itx` file. `Imagine Texture Info` shows
Filename, Txt Label, Subgroup, LockState, Priority, **Mix/Morph Value** (1.00 = full strength), Apply to Children, the texture's
own numbers (for Checks: Check Size 32 and the second colour's Color, Reflect and Filter), Quick Render, Edit Axes, Transform
Axes (place and size the pattern), Prev, Next, Drop. Textures apply one after another; to blend three equally give them mix
values 1.0, .5 and .333.

Supplied: Agate, Angular, Antique, BathTile, BeamMeUp, Blast, BmpBrnch, Branches, bricks, Brushed, BumpNoiz, Camo, Chaser,
Checks, Checks2, Cloud, ClrNoiz2, CndyAppl, ColrNoiz, Concrete, Confetti, CoolFir, Cracks, Crumpled, DancSprk, DashLine,
DethStar, DinoSkin, Dirt, Disturbed, DithCirc, DithRect, Dots, DripDrop, DrtPaint, EasyWood, Electric, Fakely, FilNoiz2, Fire,
FireBall, FogPaint, FogTop, FrogSkin, Fuzz, GasGiant, Ghost, Grid, HardWood, Hexez, HonyComb, HrdStrip, Inviso, Iris, Jersey,
Leather, Linear, Marble, Metals, Metals2, MntnTop, Monster, Mosaic, Nebula, OldBrick, Pastella, Pebbled, Peened, Plaid, Quilt,
RadCheks, RadComb, RadWind, Radial, Rain, Rainbow, RdDitCir, RdDitRct, RdDthStr, RectChex, RectWind, RefNoiz2, Ribbed, Rivitz,
Scratch, SftStrip, Shingles, Spark, Specular, Splotch, Spots, SprlChex, StainGls, Stamped, Statue, Terra, TieDye, Tracer,
Transpar, TriChex, TriTile, TubeWind, Twinkle, Venitian, Waves, Weave, Wires, Wood, WormVein, Wrinkle, ZBuffer, Zooloo, and the
`lites` drawer for lamps. `docs/TEXTURE.TXT` on the disks describes each one's numbers; lamp effects are in `docs/litetex.txt`.

### Brush maps (pictures on a surface)
**New > Brush...**, choose an IFF picture. `Imagine Brush Mapping Info`:

- **Filename**, **Brsh Label**, **Subgroup** (only those faces), **Lock State**, **Priority**, **Full Scale Value** (255),
  **Max. Sequence #** (for numbered picture sequences), **Mix/Morph Value**.
- **Use RGB as**: **Color**, Reflect, Filter, Specular, Ambient, Environment.
- **Use Red Channel as**: Altitude (bumps), Hardness, Roughness, Fog (from one value to another), Shiny, Bright, R.Index.
- **Wrap Method**: **Flat in X and Z** (projected along Y), Cylinder around X, Cylinder around Z, Sphere around Z.
- **Repeat**, **Mirror**, **Inverse Video**, **Use Genlock** (one colour is see-through), **Apply to Children**.
- **QRender**, **View Brsh**, **Edit Axes**, **Transform Axes**, **OK**, Prev, Next, **Drop**, **Cancel**.

With the settings it starts with (Color, Flat in X and Z) the picture is stretched over the object as seen from the front: on an
upright Plane it fills the plane. An ANIM or FLC file can also serve as a moving brush.

## 7. Stage Editor

The scene: camera, lights and objects in space, frame by frame. It needs an open project. With more than one frame it asks
`Frame Number` on entry; the title shows the frame, its time and the mode. A new project has a camera (position 160, -320, 160,
aimed at the origin) and GLOBALS (sky, ambient light and so on).

The stage refers to object files by their path and does not copy them: keep the files where they are.

### Menus
- **Project**: the other editors, **Save Changes** A+S (nothing is kept otherwise), Quit A+Q, Undo A+U, Preferences, Quick Render,
  Memory.
- **Display**: as in the Detail Editor, plus **Camera View**, **Lightsource View** and **View from Object** (look from a light or
  an object, along its Y axis; you choose it from a list), **Camera lines**, **Light Lines**, **Quick Stage**, **Bluing**,
  **Specify Layers**, **Add Layer(s)**, **Remove Layer(s)**, **Auto Load Backdrp** (loads a backdrop for each frame, for
  rotoscoping). The **CView** button shows the camera's view in PERSP.
- **Object**: **Load** A+L, **Add** (Axis, Light Source, Open Path, Closed Path), **Rename**, **Delete** A+D, **Clone**, **Show
  Path Length** A+P, **Transformation** A+T, **Snapshot** (keep the present placing in the script), **Position Bar** A+7,
  **Alignment Bar** A+8, **Size Bar** A+9, **Camera (Re)track** A+K (asks `Track Object ?`: the name of an object to keep in
  view), **Reset Relative**, **Quickdraw All / Toggle / None**, **Attributes** (change an object's surface here; save the object
  afterwards).
- **Mode**: Pick Groups A+1, Edit Path A+2.
- **Pick/Select**: Home A+Z, Select Next A+N, Select Prev A+B, Pick Select, UnPick Select, UnPick Last, Find By Name A+V, Find
  Requester A+F.
- **Path**: Save Path, Split Segment, Delete Point (in Edit Path mode).
- **Frame**: First, Last A+E, Next, Prev, Goto A+C, Next Brk, Prev Brk (the next or previous change).
- **Animate**: Make, Free RAM, Play Once, Play Loop, Play Big: a quick preview of the movement. The preview window has a slider to run
  through the frames by hand.
- Bottom: Rot Mov Scl Loc X Y Z OK Can Shift, Coords, ZI ZO, CView, Goto.

### Loading objects
**Object > Load**, choose the file, give a **Layer Number** (click in the field, Return), then `Object File Info`: **Start
Frame**, **End Frame**, Filename, State Name, Number of cycles to perform and Initial cycle phase (for Cycle objects), Reverse
cycle motion, Spline Interpolation, Discontinuous Knot, Vel. Scaling #0 and #1. The object is listed by the name **inside** the
file (a tube saved as `box.iob` still shows as TUBE).

A newly loaded object or light is **not picked**: whatever was picked before stays picked, and Transformation moves that. Click
the new object's axis first. **Position** in the Transformation requester shows and sets the exact place.

### Lights
**Object > Add > Light Source**: `Light Source Info` has Start and End Frame, Red/Green/Blue Intensity (255), **Point Source**
(or Parallel Rays), Round or Rectangular shape, **Cast Shadows** (shown by Trace), Diminishing Intensity, Controlled Falloff, No
Lens Flare, Transition frame count. A new light is at 0, 0, 0.

### Globals (the GLOBALS actor)
`Globals Info`, opened from the Action Editor: Global Brush Name, Backdrop Picture (each with Browse and Max Seq., and ANIM or
FLC files are allowed), Ambient colour, Horizon, +Zenith and -Zenith sky colours, Fog Bottom, Top, Length and colour, Star Field
Density, Transition frame count.

## 8. Action Editor

The script of the animation: a table with one row per actor (CAMERA, GLOBALS, each object and light) and one column per frame.
The tracks are **Actor** (what it is), **Posn.**, **Align**, **Size**, **Assoc** and **F/X 1-4**; a coloured bar covers the frames
it applies to. Open it from the Project Editor.

- **Highest Frame #** sets the length. **Raising it does not stretch the bars**; open each bar and change its End Frame, or the
  things stop at the old frame.
- **Looping** (a box): treats the animation as a loop.
- Bottom buttons **Add**, **Delete**, **Info**, **Cancel**; menu **Functions**: Add A+A, Delete A+D, Info A+I, Cut A+K, Copy A+C,
  Paste A+P, Find A+F, Sort A+O, Cancel A+X. Menu **Project**: the editors, Save Changes A+S, Quit A+Q, Undo A+U, Preferences.
- Scroll bars at the right and bottom show more rows and frames.

**Info** (the normal mode): click a bar to open its values: Start Frame, End Frame, then X Y Z of `End Frame Position`,
`Alignment` or `Size`, Spline Interpolation, Discontinuous Knot, Vel. Scaling.

**Delete**: click Delete, then a bar. **Add**: click Add, click the first frame's cell in a track, then the last frame's cell.
For a Posn. bar choose:

- **Tween Position**: move in even steps (or along a smooth curve with Spline Interpolation) from where it was to the End
  Position you type.
- **Follow Path**: travel along a path object. First, in the Stage, **Object > Add > Open Path** (or Closed Path): it says
  `You must specify a filename for the path`, asks for one, and adds an object called `PATH`. Then, after choosing Follow Path,
  `Follow Path Info` asks for Start and End Frame, **Path Name** (type `PATH`), (De)Acceleration frames, Starting speed
  (units/frame), (Ac)Deceleration frames and Ending speed; with the zeros left in, OK is enough. The object leaves its old place
  and travels on the path.

Then click **Info** to leave Add mode, and **Save Changes**.

Stage effects (F/X) are chosen in the F/X tracks. The disks bring AnimBrsh, Baloon, Boing20, Explode, Firewrks, Flash, Grow,
Particle, Ripple, Rotate20, Shredder, Spike, Sway and Tumble (`effects/*.ifx`; `docs/SHREDDER.TXT` and `docs/globalfx.txt`
explain some).

## 9. Forms Editor

Shapes rounded things (bottles, hulls, bodies) from cross sections held between profiles. Right Amiga+3 from the Project Editor.
TOP shows the cross section, FRONT and RIGHT the two profiles, PERSP the result.

**Object > New** asks: `# of Points` (round a section), `# of Slices`, **X-Y** or **Y-Z Cross section**, Two Former views, One
Former view or One Spacer view, **Seal Top End**, **Seal Bottom End**, and Cross Section Symmetry (None, X axis, Y Axis, Both
Axes; it cannot be changed later). 8 points and 5 slices with both ends sealed give a ball.

- **Edit** (A+E): drag a point; the result follows.
- **Add** (A+A): click on a line of the cross section to add a point. **Delete** (A+D): the mode for removing one.
- **Symmetry** menu: Off A+0, Front view A+X, Right view A+Y, Both A+B, 90 degree A+C (buttons NoSym, FS, RS/TS, Both, 90):
  what you drag on one side is repeated on the other.
- **CrossSection** menu (buttons Select, +Key, -Key, Copy, Cancel): normally all sections are alike. **Make Key** (+Key): click a
  level on a profile to give that section a shape of its own; then edit it in TOP. **Select** picks which key section to edit
  (with only one it says so). Unmake Key, Copy From.
- **Object > Save** A+S, **Load** A+L, Snap to Grid. A form file is an ordinary object file with the form data added: Forms
  reopens it for editing and the Detail Editor loads it as a mesh.

Project menu as in the Detail Editor; Display menu as there, without NewMode.

## 10. Cycle Editor

Jointed figures whose movement repeats, such as walking. A figure is a tree of parts from a root axis; its poses are stored in
**cells**, with `*` in the title marking a **key cell**. Right Amiga+4 from the Project Editor.

- **Object**: **New** (a root axis at the origin), **Load** A+L, **Save** A+S. Loading an ordinary grouped object asks
  `Not a "Cycle" object. Convert it ?`; **Yes** turns the parent into the root and the children into limbs. (In the Detail Editor,
  Functions > Cycle Setup prepares objects.)
- **Pick**: Group A+1, Object A+2.
- **Mode** and bottom buttons: **Add** (a limb), **Pivot** (move a joint), **Twist** (turn a limb about its length), **Move**
  (swing a limb). Coords, ZI, ZO, Grp, Obj.
- **Cell**: First A+F, Last A+E, Next Key A+N, Prev Key A+B, **Goto** A+C (asks `Cell number`), Next, Prev, **Make Key** A+K,
  UnMake Key A+J, Copy From, Remove, Snapshot, Load Pose.
- **Animate**: Make, Free RAM, Play Once, Play Loop, Play Big.

The work goes: go to a cell, Make Key, pose the limbs, save. In the Stage, load the `.cyc` file like an object and give the
number of cycles in `Object File Info`.

## 11. Spline Editor

Draws outlines from smooth curves held by **knots**, mainly for lettering, which it extrudes with bevelled edges. Open it from the
Detail Editor's Project menu or with Right Amiga+7 in the Project Editor.

- **Object**: Load A+L, Save A+S, Group A+G, UnGroup A+Y, Cut A+K, Copy A+C, Paste A+P, Add Axis, **Load Font** A+X, Add Points,
  Remove Points, Save Points.
- **Mode**: Pick Group A+1, Pick Object A+2, Pick Knots A+3, Add Knots A+4, Knot Control A+5, Pick Method.
- **Functions**: Delete A+D, Join, Fracture, Break, Make Line, Make Continuous, Make Discontinuous.
- **Pick/Select**: Pick All A+A, Home A+Z, Select Next A+N, Select Prev A+B, Pick Select, UnPick Select, UnPick Last, Pick More,
  Pick Fwrd, Pick Bkwd, Sort. Project and Display menus as in the Detail Editor. Bottom: Rot Mov Scl Loc X Y Z OK Can Shift.

**Fonts:** Imagine uses **PostScript Type 1** fonts, not Amiga bitmap fonts, and none come on its three disks. Set the drawer
with the setting `PSDR`. **Load Font**, **Read**, choose the font file, pick it in the list, type the letters in **Text**, OK.
The extrusion settings are Extrude Depth, Bevel Width, Extra Width, Bevel Depth, Front/Back Faces and the bevel shape (No Bevel,
Round, Route, Raise, Round2).

## 12. Preferences and settings

**Preferences** (in any editor) has tabs **Misc. Stuff**, **Rendering Presets**, **Function Keys**, **User Gadgets** (the bottom
buttons of each editor), and buttons Use, Cancel, Reset, Save, Last Saved, Save As, Load From. The settings are kept in the text
file `imagine.config` beside the program. Each line is a four-letter name and a value. The most useful (with
their starting values):

| Name | Value | Meaning |
|---|---|---|
| PPTH | "" | path for Imagine.pic (the title picture) |
| EDIT | "C:\ed" | text editor for editing a movie |
| QUIK, QURM, QUFF, QPTH | HAM, Scanline, RGBN, RAM: | Quickrender preset, method, format, path |
| PSDR | "" | PostScript font directory |
| STGF, TDIR | "" | default staging file name; drawer for temporary files |
| WARN, WRNO | T | warn about unsaved changes; about overwriting object files |
| GRON, GSIZ | T, 20 | grid on; starting grid size |
| BWLN, COLN | T, F | draw lines in B/W Shade; in Color Shade |
| GNEW, DITH, USFC | T, T, F | starting state of Generate New, Auto Dither, Use Firecracker |
| OPAL, RTNA, REMU, USAA | F, F, F, T | display cards; use the AA chips |
| RTGS | T | show a grey preview while rendering |
| SMOD | 0 | screen width 640, 800, 1024 or 1280 |
| STRT | 1 | start in: 1 Project, 2 Detail, 3 Forms, 4 Cycle, 5 Spline |
| NUMS | 3 | screens used while making a movie |
| EDLE, AARC | 10, 20 | anti-aliasing threshold; rays per pixel limit |
| RSDP | 8 | depth of repeated reflections |
| GNDS, GNDN | 1024, 16 | ground size and divisions |
| OCTD, OTRL, OTFL | 6, -1, 40 | ray-tracing speed-up tree: depth, most memory, memory left free |
| SPHP | 8 | points used for a perfect sphere in Scanline |
| SSLE | 45 | soft shadow detail, 10 to 200 (more is slower) |
| QINT, SCRL, SREV, STAR, QSKY, GENC | | quickrender light, scroll step, reversed stereo, star, sky and genlock colours |
| BGRD, FGRD, REQC, BVLB, BVLD, GRID, PICK, PPNT, SPCK, SPPT, BWLC, COLC | | screen colours |
| ATPT | "attribs\quick" | Quick Attributes drawer |
| DCLR, DREF, DFIL, DSPC, DHRD, DRGH, DSHI, DBRI, DIOR, DFOG | | surface of new objects (white, nothing else) |
| PSET | name,width,height,xaspect,yaspect,modes | the render presets |
| FD01-FD20, FF01-... | codes | what the function keys do |

The function keys, by their comments in the file: in one set F1 Pick Select, F2 Unpick Select, F3 Unpick Last,
F4 Add Axis, F5 Add Primitive, F6 Pick by Click, F7 Attributes, F8 Drag Box, F9 Lasso, F10 Magnetism; with further entries for
the Project, Detail, Forms, Cycle, Stage, Action, Font and Preferences editors. Change them in the Function Keys tab.

## 13. Files

| File | What it is |
|---|---|
| any name (`.iob`) | object: IFF `FORM TDDD`; holds points, edges, faces, axis, surface, groups |
| `.form` | Forms object: the same with form data |
| `.cyc` | Cycle object: a grouped TDDD object with its poses |
| `name.imp/` | a project drawer: `staging` (IFF `FORM ISTG`), `objects/`, one `sub.pix/` per subproject |
| `sub.pix/specs` | a subproject's settings |
| `sub.pix/pic0001...` | stills |
| `sub.pix/anim` or an Imagine movie | the movie |
| `.atr` | a saved surface |
| `.itx`, `.ifx` | textures and effects |
| `imagine.config` | settings |
| DXF | import and export (chapter 5) |

Brushes, backdrops and fonts are separate files that an
object or stage only names: move them together.

## 14. Traps and messages

- **Generate does nothing:** no frame is selected. Use Range.
- **A frame is not rendered again:** Generate New Cells Only is ticked.
- **Save does nothing:** no object is picked.
- **A loaded object cannot be seen as picked, or the wrong one moves:** loading does not pick. Click its axis point.
- **`Can't open object file`:** the Drawer field is empty or wrong. It is empty after every start.
- **A number comes out strange:** the old value was still in the box. Right Amiga+X first.
- **Right Amiga+N does nothing:** the Amiga takes it. Use the menu.
- **A Right Amiga+key types a letter:** a requester with a text field is open.
- **Objects stop at frame 1:** the Action Editor bars were not lengthened.
- **The camera or light is missing from later frames:** the same.
- **A box renders as a rounded blob:** Phong shading is on; make the sharp edges sharp (Make Sharp Edges) or turn Phong off.
- **Loose lines vanish from a DXF:** only faces survive; lines and circles are ignored on loading unless you untick Ignore "2D".
- **Slice says `an edge is too close to an edge, or too near to a face`:** faces or edges coincide. Move one object a little.
- **`The current cross section is the only one defined`** (Forms): make a key section first.
- **`Not a "Cycle" object. Convert it ?`**: you loaded an ordinary object into the Cycle Editor.
- **Keys 2 to 7 do not change editor:** that works only in the Project Editor.
- **Changes lost:** leaving Detail, Forms or Cycle discards unsaved work after `OK to quit ...?`; Stage and Action need
  **Save Changes**.
- **A menu choice does nothing just after Show:** choose it again.
- **Esc** ends Show ANIM, Show Pic and Play Loop.
- **The Project menu's New or Open does nothing** after a visit to the Detail Editor: restart Imagine, and make or open the
  project before going there.
