# Using Anim8or 0.9 (Windows, OpenGL, 2005)

[![A mailbox with its flag](pictures/anim8or.png)](https://youtu.be/C4i84p1bWtw)

Anim8or is a 3D modelling and character animation program written by R. Steven Glanville. This page is about version 0.9, the build of 29 January 2005. In one window it has an object editor for modelling, a figure editor for skeletons, a sequence editor for movements and a scene editor that puts them together and renders still pictures or AVI films.

There's a [film of drawing a mailbox flag](https://youtu.be/C4i84p1bWtw) in it.

## Getting and starting it

The program is a zip archive holding `Anim8or.exe` and the manual, `anim8or_manual_v09.pdf`. There is no installer: unpack it into any folder and run `Anim8or.exe`. It needs Windows 95 or later and OpenGL.

On Linux it runs under Wine (Wine 11 works). Two settings help:

- If the 3D views stay black, turn EGL off: `wine reg add "HKCU\Software\Wine\X11 Driver" /v UseEGL /d N /f`
- If there is no graphics card available, Mesa's software renderer is enough: set `LIBGL_ALWAYS_SOFTWARE=1`.

The window opens small; maximise it. The menu **About** holds *OpenGL Info*, *System Info* and *About*. *About > Help* is greyed out: the manual is the PDF.

## A first picture, from an empty project

This goes from a new project to a rendered, saved picture of a red block.

1. Start Anim8or. You are in the object editor, looking at an empty `object01` from the front.
2. In the left toolbar click the **cube** button (the one beside the sphere) and drag a box in the view.
3. With the arrow (select) tool on, double-click the block. In *Cube Editor* set **Size** to 40, 40, 40 and **Location** to 0, 0, 0; leave Divisions at 1. OK.
4. **Edit > Locate > Stand on Ground.** The block moves up to Location 0, 20, 0, resting on the ground.
5. Press Ctrl+M for the material bar and **double-click New**. In *Material Editor* type the name `red`. Click the **Diffuse** colour patch and type R 255, G 0, B 0 in the boxes at the bottom (Ambient follows, because the **=** button between them is on). OK.
6. A red ball appears in the bar. With the block still selected, **click the ball, then Apply**. The block turns red.
7. **Mode > Scene.** **Build > Add Object**, click `object01` in the list, OK.
8. **View > Camera** (numeric pad 1). You see the red block standing on the checkered ground.
9. **Render > Render to File.** Type a full file name without an extension in *File* (the **...** button browses); choose **JPG** and Quality 90; Width 400, Height 300; **Image**; tick **Antialiased**; choose **Range** 0 to 0. OK. The picture appears in the Render Preview window and the file is written as `name0000.jpg`.
10. **Mode > Scene** to leave the preview.
11. **File > Save As**, name it `first` (the type adds `.an8`). **File > Exit**.
12. Start the program again, **File > Open** `first.an8`. It opens in the object editor showing the red block; **Mode > Scene** and **View > Camera** bring back your set.

## How the program is organised

Everything you make lives in one **project**, saved as one `.an8` file. A project holds four kinds of thing, each with its own editor, chosen in the **Mode** menu:

| Mode | what you make there |
|---|---|
| Object | 3D models ("objects"), built from primitives, splines and meshes. The program starts here. |
| Figure | skeletons of bones, with objects hung on them |
| Sequence | short movements of one figure: key poses over a number of frames |
| Scene | the set: objects, figures, lights, cameras; its own timeline; rendering |
| Browser | four views and a Project / Disk list of objects, for looking through them |

The order of work for an animation is: model the parts (Object), build a skeleton and attach the parts (Figure), pose it (Sequence), place it in a world and render it (Scene). For a still picture of a model you need only Object and Scene.

The title bar says where you are, for example `Sequence: sequence02`. Each editor has a menu named after its kind of thing (**Object**, **Figure**, **Sequence**, **Scene**) with *New*, *Import*, *Export* and a list of the project's items; pick a name there to edit that one. There are no scripts or plug-ins in this version: the menus have no such commands.

## The screen and the mouse

At the top is the menu bar and under it a toolbar. The tool buttons run down the left side; the lower part of that column changes with the mode. The status bar at the bottom shows the name of what is selected, values while you drag, and after an undo what was undone ("Undo peak faces").

**Mouse:**

- Left button selects one thing and drops the previous selection. Right button adds to the selection. Middle button (or Alt + right) removes from it.
- Move, rotate and uneven scaling: left button works in X (left-right) and Y (up-down), right button in Z.
- Double-click a thing to open its dialog of numbers. In the object editor this works while the Select (arrow) tool is on.
- To give up on a drag, carry on until the mouse is outside the view and release there.

**Top toolbar**, left to right: Undo (Ctrl+Z), Redo (Ctrl+Y), Cut (Ctrl+X), Wireframe (Ctrl+W), Flat shading (Ctrl+F), Smooth shading (Ctrl+S), Material bar (Ctrl+M), Arc Rotate (Ctrl+R), Snap to Grid (Ctrl+G), List of items (Ctrl+L). Ctrl+F, Ctrl+S, Ctrl+R, Ctrl+G and Ctrl+L are given by the manual.

Note that Ctrl+S is *smooth shading*, not Save.

**The top of the left toolbar**, in the editors that have these:

| buttons | what they do | key |
|---|---|---|
| arrow / eye / pivot / dots | Edit mode, Viewpoint mode, pivot (Axis) mode, Point Edit mode | capitals A, V, O, P |
| X Y Z | unlock or lock movement and rotation along each axis (lit = free) | x, y, z |
| three small axis icons | coordinate system: world, object, screen | w, o, k |

Hold Ctrl+Shift to switch to the Select tool for a moment. White markings on a button mean "on", black "off", grey "not available". **Options > Tool Tips** is meant to name a button in the status bar when you rest on it; do not count on it.

## Looking around

Each editor shows one view (Front at the start) or four. **View** menu:

| command | key |
|---|---|
| All (four views) | 4; 1 returns to one large view |
| Front, Back, Left, Right | numeric pad 5, 7, 4, 6 |
| Top, Bottom | numeric pad 8, 2 |
| Ortho, Perspective | numeric pad 9, 3 |
| Camera (scene editor) | numeric pad 1 |
| previous view; switch 1/4 views | numeric pad 0 and . |
| Frame (fit everything), Frame Selected | f, F |
| Reset, Reset All | |
| Wire, Full (solid) | Ctrl+W, Ctrl+F |

The View menu of the scene editor also has *Stereo* and *Other* (a list of the cameras).

In **Viewpoint mode** (eye button) you pan, turn and zoom a view with the mouse. **Arc Rotate** lays a green guide over the view: the left button turns it (centre: about X and Y; outer ring: about Z; the small squares: one axis only), the right button pans (outer ring: into and out of the screen), the middle button or Alt + right zooms.

**View > Preferences** (Viewport Editor): for the working views choose Lines, Flat or Smooth, and Textures, AntiAliased, MipMaps, Shadows, Transparency, Fog, Backside; a second set of the same boxes governs file output; Frame Rate 24, 25, 30 or other (24 to start with; AVI files get this rate), and *Limit playback* **(manual for the meaning)**.

**Options**: *Materials* (Ctrl+M), *Backside* (draw the backs of faces), *Grid*, *Info*, *Tool Tips*, *Debug* (the author's diagnostic switches; you can leave them alone). **Options > Grid** sets the spacing (Auto or Fixed, separately for objects and scenes), Show Grid, Black Lines, Show Wireframe Axis, and Snap to Grid with its spacing.

**File > Configure GUI**: Show Grid, Fast Focus (the first click in another view already acts), Show Labels, Show Creases, Show Axis, Transparent Faces and Bounding Boxes in wireframe, outlines and points over flat or smooth views, Show Progress while previewing **(manual for the meanings)**.

## Files

| File menu | what it does |
|---|---|
| New | a new, empty project. The one you had stays open; switch with the **Window** menu. |
| Open | dialog "Pick a File:", type Anim8or (*.an8) |
| Close, Save, Save As, Save All | Save As asks "File already exists. Do you want to replace it?" before overwriting |
| Browse | look through files (the Object Browser) |
| Configure | the Project, Texture, Import and Images directories; *Start in Previous* (reload the last project); *Associate .3DS*; *Undo Buffer (MB)* |
| Configure GUI | see above |
| Render Preview | a software-rendered picture of the current view, which can be saved as .jpg or .bmp or printed |
| Page Setup, Print Preview, Print | print a rendered picture; the printed bitmap is 1024 x 768 unless changed |
| Exit | |

**Window** has *New*, *Project Info* (a free-text description of the project) and the list of open projects.

**Save often**, under new names.

## The object editor

A project starts with one object, `object01`. An object is a set of **components**: parametric shapes (kept as numbers), meshes (points and faces), splines, text, groups and modifiers. **Object > New** adds another object; the list in the Object menu switches between them.

### Toolbar

Below the common rows: arrow (select), drag-select box; move, rotate; uneven (non-uniform) scale, scale; line, curve spline; UV (texture placing); sphere, cube; cylinder, solid; N-gon, text; modifier.

| key | tool | key | tool |
|---|---|---|---|
| a | select | S | sphere |
| d | drag select | C | cube |
| m | move | Y | cylinder |
| r | rotate | M | solid ("primitive mesh") |
| n | non-uniform scale | G | N-gon |
| s | scale | T | text |
| l | line | W | warp (modifier) |
| p | path (curve) | v | UV editor |

The arrow keys move, rotate or scale the selection in small steps, according to the tool.

### Primitives

Click the button and drag in the view. With the left button the program goes back to Select after one shape; with the right button you can add several. Then double-click the shape to type exact values.

| shape | its dialog |
|---|---|
| Sphere | Diameter; **Lon/Lat** (longitude and latitude divisions, 12 x 8) or **Geodesic** (Divisions); Name; Material; Location. For Geodesic type a number in *Divisions*, or OK answers "Bad integer value". |
| Cube (rectangular block) | Size X Y Z (full edge lengths, around the centre); Divisions on each axis; Name; Material; Location |
| Cylinder | two diameters (Start, End: make them differ for a cone or taper); Lon and Lat divisions; Length; Cap Start and End (clear for an open tube). The drag gives the axis, and the location is that of the starting end. |
| Solid | the shape chosen under **Build > Primitives**; a dodecahedron until you choose |
| N-gon | a polygon **spline** (a hexagon by default; set the number of sides under Build > Primitives > N-Gon) |
| Text | click in the view and type. Double-click for Font (any TrueType font; Arial), Size (100), Bold, Italic. Each letter is a spline and the word is a group. |

**Build > Primitives** lists Sphere, Cylinder, Rect. Solid; Tetrahedron, Cube, Octahedron, Dodecahedron, Icosahedron; Tr.Icosa. (truncated icosahedron); Gr.Dodeca., Gr.St.Dodeca., Gr.Tr.Icosa. (the "great" star solids); N-Gon.

A parametric shape shows yellow outlines; a mesh shows white. Only meshes can be edited point by point: **Build > Convert to Mesh** turns a shape into one, and there is no way back except Undo.

### Selecting and transforming

- Click to select; right-click adds; drag select takes what lies wholly inside the box. **Edit > Select All** (Ctrl+A).
- The List button (Ctrl+L) lists the components by name.
- Move, rotate and scale act around each object's **pivot**, shown as red-green-blue axes in wireframe. Move the pivot itself in pivot mode.
- **Edit > Rotate**: X 90, Y 90, Z 90, Custom (three angles), None. **Edit > Scale**: by 2, by 0.5, Custom (a factor). **Edit > Locate**: Stand on Ground, Stand on Origin, Center about Origin.
- **Edit**: Cut, Copy, Paste, Undo, Redo, Hide (h), Show All (H), Delete Object, Check for Missing. Hiding is not saved in the file: a reopened project shows everything.

### Splines, and solids made from them

To start a spline, deselect everything, choose the line or curve tool and drag the first piece; drag from the red end box to add more. The spline stays **extendable** until you double-click it with the arrow and clear *Extendable* (the dialog also has Open / Closed and Location). With the curve tool selected, click a knot to show its handles and drag them; double-click a knot to make it Smooth or Corner or delete it; double-click a segment to set how many straight pieces draw it.

| Build command | what it does |
|---|---|
| Fill | makes a flat mesh from a closed spline that does not cross itself. Inner loops of a joined spline become holes. |
| Extrude | sweeps the spline into a solid. Axis X, Y, Z or **Path** (after OK you then pick the path spline); Length (20); Segs (10); Cap Start / End; Texture Coords; Don't Tesselate Caps. The sweep starts from the spline's own origin, so draw around the origin. |
| Lathe | spins the spline around an axis. Sections (12); Axis X, Y, Z; Start and End each **Closed** (add a flat cap on the axis), **Point** (move the end onto the axis) or **Open**; Texture Coordinates. |
| Join Splines | makes one compound spline of several |
| Convert to Spline | turns text into ordinary splines; then Ungroup (u) to get the letters |

### Building commands

| Build | |
|---|---|
| Group (g), Ungroup (u) | a group moves as one and has its own origin |
| Convert to Mesh | see above. It does nothing to text; Extrude does turn text into meshes, one per letter. |
| Convert to Subdivided | a mesh that is shown smoothed while you edit its coarse cage. Its dialog: Divisions **Working** (2, on screen) and **Final** (3, in renders), Smooth Angle (45), Name, Material, Location |
| Join Solids | makes one mesh of several, without adding faces |
| Mirror | a reflected copy across X, Y or Z, with a name |
| Subdivide Faces | rounds the whole mesh and multiplies its faces by four each time; dialog "Smooth Parameters": Tension |
| Reference Image | a picture in the background to model against |

A mesh's own dialog (double-click) has its **Smooth Angle**: edges whose faces meet at less than this are shaded smoothly, the rest creased.

### Modifiers

A modifier is a box that reshapes what is bound inside it, without changing the object itself until you say so.

1. Make the object.
2. Pick the modifier tool and drag along the line the box's axis should follow (for a standing cylinder, from bottom to top, a little past each end). In "Choose a Modifier" pick **bend, curvature, skew, taper** or **twist**.
3. **Bind it:** Edit > Select All (the box and the one object), then **Build > Modifiers > Bind Modifier**. Drawing the box is not enough: unbound, the box changes shape and the object does not. ("Must select exactly 1 modifier and 1 object" means the selection is something else.)
4. Double-click the box. *Modifier Editor* has Name, Type with a **Change** button, Location and the amounts: bend **angle** (in degrees; 90 turns a cylinder into a quarter circle), **curvature**, skew **skew** and **angle**, **taper**, or **twist** (degrees). All start at 0.
5. **Build > Modifiers > Effect Modifier** makes the new shape permanent: the result is a plain mesh and the box is gone. **Unbind Modifier** takes it off instead.

### Morph targets

A morph target is a second shape of the same object (a smile for a face). Finish the base model first: changing it later can spoil the targets. **Build > Morph Targets > New**, name it, move points in the point editor, then **Build > Morph Targets > None** to return to the base shape. In a scene you animate from one to the other.

## The point editor

Press the fourth mode button (four dots; key P, that is Shift+P) with a mesh selected or present. The view turns to wireframe (View > Full shows it solid). The toolbar now has:

- **point, edge, face** selection (p, e, g);
- **Front, Back**: whether front-facing and back-facing items can be picked ([ and ]);
- arrow, drag select; move, rotate; uneven scale, scale; **add points**, **UV**;
- twelve modelling tools, below. Click one and drag in the view.

Selected faces are filled even in wireframe, yellow from the front and blue from behind. Faces can be deleted (Cut) and extruded but not moved directly: move their points.

| tool (in toolbar order) | key | what it does |
|---|---|---|
| Extrude faces | X | each selected face moves out (or in) on its own, with new side faces |
| Extrude connected | Y | neighbouring selected faces stay joined; sides are made only at the border of the selection |
| Rotate faces | R | turns each face about its centre |
| Scale faces | K | resizes each face |
| Peak faces | P | replaces each face by a pyramid |
| Bevel | b | cuts off edges and corners, at the border of a selection; with every face selected nothing happens |
| Inset | I | a smaller face inside each face, joined to the old edges |
| Shell | u | gives walls thickness; the mesh needs at least one face missing |
| Bump | B | raises the selected faces in a bump |
| Cut faces | C | drag across the model to slice faces; or drag from vertex to vertex to split a face (Shift turns snapping off) |
| Slide | S | drag a point along one of its edges |
| Extrude edges | E | grows new faces from selected edges that have only one face |

On a plain cube with all six faces selected, for scale: Extrude gives 32 points and 30 faces, Peak 14 and 24, Inset 32 and 30.

**Add points**: drag from a point to make a new point and edge; release on an existing point to join them; hold Shift after pressing to avoid snapping, or before pressing to start a new mesh. This makes edges only; select the closed loops of edges and use Fill Holes to make faces.

Double-click a point to type its position; double-click an edge for **Edge Properties**.

In edge mode the colour of a selected edge tells how many faces share it: red none, green one, white two, violet three or more.

### Edit commands for meshes

| command | key | what it does |
|---|---|---|
| Select > Invert Selection, Grow Face Selection, Select Connected | i, G, c | |
| Select > Select by Material, Select Face Edges | , t | |
| Select > Quad Loop Select, Quad Ring Select | q, Q | follow a chain of four-sided faces from the selected edge |
| Flip Normals, Fix Normals | N, X | turn faces over; make them all face outwards |
| Merge Points | L | joins selected points closer than a distance you give |
| Edge Properties | | edges Smooth, Creased, or Rounded with a level (stays sharp through that many smoothings) |
| Fill Holes | J | faces inside closed loops of selected edges |
| Detach Faces | D | |
| Bridge | = | joins two selected faces with the same number of edges |
| Flatten | | projects selected faces onto a plane: average direction, X, Y or Z |
| Merge Faces | M | one face from several; keep it convex |
| Connect Edges | j | new edges between the middles of selected edges that share a face |
| Cut Edges | Z | splits each selected edge in the middle |
| Subdivide Faces | U | adds a point in the middle of each selected face |
| Loop Cut | l | splits the mesh along closed loops of selected edges |

To join two meshes: put them close, Build > Join Solids, then in the point editor add edges across the gap, select them with the border edges and Fill Holes; or select one face on each and Bridge.

## Materials and textures

Turn on the material bar with **Options > Materials** (Ctrl+M). It has two tabs: **Object** (materials of the current object) and **File** (materials shared by the whole project), an **Apply** button, **New**, and a ball for each material.

- Double-click **New** to make a material, or a ball to edit one.
- Select components (or, in the point editor, faces), click the material's ball, then **Apply**. One mesh can carry any number of materials.

**Material Editor.** *Name*; four colour patches beside **Ambient** (colour in shadow), **Diffuse** (the ordinary colour), **Specular** (highlights) and **Emissive** (its own glow). Click a patch to edit that colour: on the colour cube and sliders, or as R G B or H S L numbers. Each has a weight: Ambient 0.3, Diffuse 0.7, Specular 0.2, Emissive 0 to start with. The **=** button keeps ambient and diffuse the same (on to start with). *Rough* (32; higher is shinier), *Brilliance* (1), *Trans* (1 = opaque, 0 = invisible: it is really opacity). *Two Sided* with *front* / *back* buttons gives the two sides different looks. *Delete* removes the material, warning if it is in use. Weights outside 0 to 1 are accepted and give special effects.

A new ball is not chosen by itself: click it before pressing Apply.

The manual's suggestions (colour R G B; ambient, diffuse, specular weights; Rough; Brilliance):

| look | R G B | amb. | diff. | spec. | rough | brill. |
|---|---|---|---|---|---|---|
| copper | 228 123 87 | 0.3 | 0.7 | 0.6 | 6 | 1.8 |
| rubber | 3 139 251 | 0.3 | 0.7 | 0.0 | | 1 |
| brass | 228 187 34 | 0.3 | 0.7 | 0.7 | 8 | 2 |
| glass | 199 227 208 | 0.3 | 0.7 | 0.7 | 32 | 1 |
| plastic | 0 19 252 | 0.3 | 0.9 | 0.9 | 32 | 1 |
| pearl | 255 138 138 | 1.5 | -0.5 | 2.0 | 99 | 1 |

### Textures

In the Material Editor press **Textures** to open *Surface Textures*, with a row each for ambient, diffuse, specular, emissive, transparency (*Trans.*), **bump map** and **environment map**. The **...** button on a row opens the **Texture Selector**: **Load Texture**, choose a picture (a .bmp works; .gif with a transparent colour gives an alpha channel), pick it in the list, OK. There you can also rename it, delete it or *Invert Image(s)*. Use sizes that are powers of two. A small **T** beside a weight shows that the colour has a texture.

The **md** button of a row sets the texture mode: blend **Decal** (replaces the colour), **Darken** (multiplies) or **Lighten** (adds); alpha **None**, **Layer** (mixes texture and material colour) or **Final** (alpha becomes the transparency); Repeat U and V.

An environment map is either six square pictures of one size (a cube map) or one latitude-longitude picture, which shows only in renders. It is added to the base colour, so make chrome black underneath.

**Placing a texture:** the **uv** tool lays a guide over the view (left button turns, right moves, middle or Alt + right scales; the yellow square is one copy of the picture). **Settings > Component > Texture UV** gives numbers: Scale U V, Offset U V, Axis X Y Z, Angle, Apply Interactively.

A project stores a texture's **full path**, not the picture. On opening, the program looks in the project's own folder, then the Texture directory, then the stored path: keep pictures beside the `.an8` file.

## The figure editor (Mode > Figure)

A figure is a tree of bones starting at **root**, with shapes hung on the bones. **Figure > New** makes another; Figure > Import / Export move figures between files.

Tools: arrow, drag select; move, rotate, scale (these three act on **attached objects**, not bones); **rotate bone** (R: sets the joint's zero position), **bone length** (L: drag the tip, or double-click and type), **new bone** (N: click the tip of a bone, drag out the child; if the bone was not selected the first click only selects it), **skin** (S); and buttons showing axes and joint limits (X), bones (B), objects (O) **(manual for the keys and dragging)**.

| Build command | what it does |
|---|---|
| Insert Bone | a bone between the selected one and its *Parent* or its *Children* (the default); Name, Length (20) |
| Add Object | hang one of the project's objects on the selected bone. It is a reference: edit the object and every copy changes. |
| Add Sphere, Add Cylinder | simple stick-figure shapes for trials; colour them under Settings > Component |
| Joint Limits | |
| Weight Brush | brush strength (0.0 to 1.0) and radius (1 to 50) for painting weights |

A new bone points the same way as its parent: turn it with *rotate bone*. Delete a selected bone with Edit > Cut; its objects go too and its children move up.

**Bone Editor** (double-click a bone): Name; Length; Dia. (drawn thickness); *Locked* (protects position and length); for each of **X, Y, Z**: *Free*, Min, Default, Max, *Lckd* (holds that axis while animating); *No Limits*. X and Z bend a joint, Y twists it.

**A new bone cannot turn.** To make a joint, tick the axis and type Min and Max (for example -90, 0, 90). Ticking alone leaves the range 0 to 0. The root bone cannot hold objects, and Add Object needs a selected bone.

### Skinning

To bend one object with several bones: add it to its *base bone* (only that bone's descendants can bend it), press the skin button, click the object, then click further bones and confirm. Each bone has an influence volume, an inner zone of full effect and an outer limit, for each end: drag its control points or double-click the bone (Inner, Outer, % Offset for Base and End). Points outside every volume follow the base bone. For finer work double-click the object, choose *Weights* instead of *Bone Influences*, right-click a bone and paint with the left button. Bending is seen in the sequence editor, not here.

## The sequence editor (Mode > Sequence)

A sequence is a short movement of one figure (a walk cycle) as **key poses**; the program fills in the frames between.

1. **Sequence > New**.
2. **Settings > Sequence**: Name; **...** beside *Figure* to choose the figure (none is chosen on a first new sequence); Frames (for example 40); Current.
3. Click a frame on the time ruler along the bottom (numbers like :01 are seconds).
4. Click a bone with the arrow tool to select it. Then take the **rotate joint** tool (R) and press the **key** button (K), which turns green.
5. Drag from the **tip** of the bone. The status bar shows the angle, for example `Z-Axis 90.0`, and stops at the joint's limit. A key appears at this frame.
6. Go to another frame, pose again. Press **play**.

With the key button **off**, a change applies to the whole sequence; **on**, only to the current frame. Which mouse button turns which axis: left turns X (or Z if the joint has no X), right turns Y (move left-right), middle turns Z. If a joint has both X and Z and you have no middle button, lock X in the Bone Editor.

Toolbar: arrow, rotate joint, IK (greyed: the manual says it was not finished); play, stop, rewind, pause, fast forward; show axes, bones, objects, ghosts; key. Keys: Enter play, Space pause or continue, Esc stop, a select, R rotate, X B O G show, K key. Left and right arrows step through frames.

**Bones > Key Selected Bones** and **Key All Bones** (Edit menu) make keys without moving anything. **Edit > Frames**: Insert, Insert Selected, Delete, Delete Selected; drag along the ruler to select a range. **Edit > Delete Sequence**.

**Track window** (Options > Track Window): the ruler, with small black squares on key frames. The **+** at the left opens one row per turning joint. Double-click a key there for the **Key Joint Editor**: Value, Frame No, + and - to step, Add Key, Delete Key, the joint's limits.

**Options > Loop Sequence** repeats playback. **Options > Ghost Settings** shows other frames faintly: Key Frames or a Fixed Step, and how many. **Sequence > Import / Export** move sequences between projects.

Free joints (No Limits) accept -360 to +360 degrees, so that you can say which way round a turn goes.

## The scene editor (Mode > Scene)

A new project already has `scene01`, 72 frames long (3 seconds at 24 a second), with a camera (`camera01` at 150, 100, 200, looking at the middle, field of view 60) and a checkered ground grid. Until you add a light, two built-in lights that cannot be changed light the scene; your first light replaces them, so the picture may turn much darker.

The toolbar has: arrow, drag select; move, rotate; scale, **edit path**; rotate joint; play controls; show axes, figure objects, cameras and lights, paths; **key**.

### Adding things

| Build | what you get |
|---|---|
| Add Object | choose one of the project's objects; it is placed at 0, 0, 0 (a reference, not a copy) |
| Add Figure | choose a figure |
| Add Sequence | first select **one figure** with the arrow (otherwise: "Must select one figure"), then choose the sequence. It starts at the current frame. |
| Add Light | `light01`, straight overhead (0, 200, 0) pointing down, colour 204 204 204, Infinite |
| Add Camera | `camera02`, at 0, 0, 0; number 2; not active |
| Add Target | `target01`, an invisible point to aim at or to parent things to |
| Attach to Path | make the selected element follow a path; greyed until it can be used |
| Face Target | turn an element to keep facing another |

With the move tool, the left button moves in the plane of the view and the right button in depth.

### Element dialogs

Double-click an element (or select it and use **Settings > Element**). All have Name, Location, Parent, Orientation as **PYR** (pitch, yaw, roll) *relative to* Parent, Path, Other or Facing Other, Enable Roll, Locked and Hidden. A **...** button beside a value opens its animation controller; a greyed value is animated.

- **Object / figure:** which object or figure, Visible, casts and receives shadows.
- **Camera:** FOV, Active, Camera Number.
- **Light:** colour; **Infinite** (parallel, like the sun), **Local** (a lamp) or **Spot** (a cone); *Advanced*.
- **Target:** Visible.

**Advanced Light Parameters:** for local and spot lights an inner and outer radius (fading); for spots inner and outer angle; **Casts Shadows** with **Volume** (fast, hard edges) or **Ray Trace**; Percent Dark; for ray-traced shadows *Soft*, Size, Ordered or Monte Carlo sampling, minimum and maximum samples **(manual for the meanings)**.

**Shadows** appear only in rendered pictures and need all of: a light of your own with Casts Shadows; *casts* on the elements that throw them and *receives* on those that show them. Soft shadows need Antialiased.

### Settings

**Settings > Scene:** Name, Length in frames, Current frame.

**Settings > Environment:** Background **Solid** (grey 153), **Image** or **Panorama** (with Left -90, Right 90, Low -30, High 30 degrees); **Ground Grid** on or off; **Fog** (Enable, Start 500, End 1000, Max % 100, Radial); shadow **Bias** 0.0010 (normally leave it); *Advanced*. Background and fog show only in the camera view.

### Animating

1. Press the **key** button (it turns green).
2. Click a frame on the time track.
3. Move, turn or scale an element.

The program keeps the values at frame 0 and at your frame and fills in between; a moved element gets a path, drawn as a spline that you can reshape with *edit path*. With the key button off, a change applies to the whole scene. Camera position and FOV, light colour, visibility and so on can all be animated. To cut between cameras, animate each camera's *Active* value.

A sequence in a scene stays linked to the sequence editor: change the sequence and the scene follows. To alter its keys in the scene itself the program asks to turn it into ordinary keys, which breaks the link.

**Keys** are Smooth (the default), Corner (a sharp change of direction) or Step (a jump). Double-click one in the track window to edit it, or use **Options > Graph Editor**, a separate window: names of the selected element's controllers on the left (left click selects, right adds, middle removes), curves on the right with handles to drag; buttons All, Lock Scale, Sec. Ease in and ease out ("Edit Seg") did nothing in this release.

**Edit > Delete Elements** and **Delete Scene**; **Scene > New / Import / Export**. **Options > Loop Scene** repeats playback.

### Looking through the camera

**View > Camera** (numeric pad 1). The frame drawn in the view marks what the picture will take in. Only this view shows the background.

## Rendering pictures and films

**A film or numbered stills:** **Render > Render to File**. In *Movie Spec Editor* choose **AVI**, **BMP** or **JPG**; Width and Height; **Image**, **Alpha Channel** or both; Antialiased; **All** frames or a **Range**; Quality (0 to 100, best 100); the file name. It offers AVI, 400 x 300 and All frames. BMP and JPG write one file per frame, `name0000.bmp`, `name0001.bmp`, ... (or `.jpg`). AVI then asks which video codec to use. Esc stops a long render. Frames per second come from View > Preferences.

Afterwards you are in the **Render Preview** window (Close, Pg. Setup, Print, Image, Save, and Color / Alpha / Depth channel). Choose *Close* or **Mode > Scene** to go back.

**One picture:** **Render > Preview**, or **File > Render Preview** in any editor, then Save as .jpg or .bmp or print it.

**Render > AA Filter** chooses the smoothing filter: Bicubic (3 x 3), Pyramid (2 x 2 or 1.5 x 1.5) or Box.

The **alpha channel** is a mask of the background: 0 where your things are, white where they are not. *Image + Alpha* also gives the picture with the background black, ready to composite.

**Stereo** pairs: View > Stereo.

## The object browser (Mode > Browser)

Four views and a list of objects, switched between **Project** and **Disk**. The manual's chapter on it says only "Coming soon!".

## Import, export and using other files

Any `.an8` file is a library: **Object > Import**, **Figure > Import**, **Sequence > Import** and **Scene > Import** take single items from it, and the matching **Export** writes one out.

| Object > Import reads | notes |
|---|---|
| 3D Studio `.3ds` | keeps materials and textures |
| LightWave `.lwo` | the old LWOB form reads, with surface colours as materials |
| Wavefront `.obj` | arrives without materials |
| Anim8or `.an8`, or Any | |

| Object > Export writes (choose in "Files of type") | notes |
|---|---|
| 3D Studio `*.3ds` | keeps material and texture; faces become triangles |
| Wavefront `*.obj` | shape only, **no .mtl file** |
| Vertex `*.vtx` | a text list of the shape |
| C source `*.c` | the shape as C program text |

There is no LightWave export.

### What is in an .an8 file

Plain text: `name { values ... }` blocks. In order: `header` (version "0.9", build "2005.01.29"), `environment` (grid, framerate), `texture` blocks, `object` blocks (materials, then components: `sphere`, `cube`, `cylinder`, `mesh`, `subdivision`, `pathcom` splines, `textcom`, `group`, `modifier`), then `figure`, `sequence` and `scene` blocks. Parametric shapes keep their numbers. It can be read and repaired in any text editor. In a material, `alpha { 127 }` is half opacity, and the program spells ambient "ambiant".

## Traps

- **Ctrl+S does not save.** It switches to smooth shading.
- **File > New** does not close your project; old ones pile up in the Window menu.
- Double-click only edits a component when the Select tool is on.
- A modifier box does nothing until it is bound with Bind Modifier.
- A dialog left open behind the window can swallow clicks: close it.
- Geodesic sphere: enter *Divisions*.
- A new bone cannot turn until you give its axis a range; the root bone cannot hold objects.
- To pose a joint: select the bone with the arrow **first**, then the rotate tool, then drag from its tip.
- Add Sequence needs the figure selected.
- Your first light removes the built-in ones.
- Textures are kept by path, not inside the project.
- OBJ export loses materials.
- Undo history is per editor and limited in memory: save often under new names.

