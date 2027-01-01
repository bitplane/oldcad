# Using Inquire Design 2.05 (Windows, 1999), a 3D surface modeller

[![A knob for a gatepost](pictures/inquire-design.png)](https://youtu.be/4E3dA93cHPs)

Inquire Design is a 3D polygon-mesh modeller from Inquire GmbH / Inquire Software Technologies AG of Munich, written for Windows NT, 95, 98 and 2000. It is made for reshaping and recombining existing shapes: you insert or import meshes, move and deform them, mark "feature lines" on them, and build new variants from several models. It can also make simple new objects from a library of shapes or by extruding a drawing. It is not a 2D drafting program and has no dimensions or text.

The About box reads "Inquire Design v2.0.4.0, Copyright '97 - '99 Inquire Software Technologies AG". The download is labelled 2.05 and the installer says 2.0.

There's a [film of drawing a gatepost knob](https://youtu.be/4E3dA93cHPs) in it.

## Contents

Getting it running · The screen · A first project · Looking at the model · Selecting · Project menu · Edit menu · Tools menu · Extrusion · Feature lines · Reshaping and combining tools · Display, Viewing, Windows and Help menus · Files, import and export · Settings · Traps

## Getting it running

The download is a self-extracting archive, `ID_v205.exe` (inside `id_v205.zip`). It runs on a current Linux system with Wine 11:

1. Unpack `ID_v205.exe` with 7-Zip into an empty folder.
2. Run `wine Setup.exe` from that folder. Choose English, accept the licence, give any name and keep the default folder. You can leave the README box unticked. At the end choose "No, I will restart my computer later".
3. Start `Inquire Design 2.0.exe` from `Program Files (x86)/Inquire Design 2.0/program/bin` in the Wine folder.

**If clicks are ignored.** Under Wine, buttons, lists and the viewer can stop answering the mouse although menus and keys still work. An invisible window that Wine lays over the screen to hold the pointer takes the clicks (seen when the program is driven by an automation tool such as xdotool). Turn the pointer grab off and start the program again: `wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f`. Do this before the first project.

**If the 3D view is partly black.** Under Wine only about the top 400 pixels of the view were repainted, so a model, or the small drag handles, could be hidden in the black part. Make the program window small (about 900 x 480, so that the view is no more than 400 pixels high) and the whole view is drawn.

**The trial reminder.** A "Registration Reminder" box says "You have 0 days left before the Trial Key expires and the program becomes inactive." Press **Continue** and the program works, saves and exports. The box comes back every few minutes, and its two buttons (**Continue** and **Order online**) swap places between appearances, so read before clicking. A `License Manager.exe` is installed beside the program for entering a key.

The help file is `Inquire Design Help.chm` in the installation; a sample project, `Rings.ipf`, comes with it.

On real Windows the makers ask for working OpenGL (very old Windows 95 needs `OpenGL32.dll` and `GLU32.dll` added) and recommend 1280x1024 in true colour.

## The screen

* **Menu bar:** Project, Edit, Tools, Display, Viewing, Windows, Help.
* **Toolbar:** New, Open, Save, Print, Undo, Cut, Copy, Paste, View Model Set, View Model, Multiple Views, **ESC** (cancel the current operation; same as the Esc key), the green arrow (**Accept**; same as Enter) and the **Hand Tool / Selection Tool** switch. Some tools add their own second bar below it.
* **Project Browser** (top left): the tree of the project. A *project* holds *model sets*; a model set holds *models*; a model is built from *items*, which may be gathered in *groups*. Each entry shows its name and, in brackets, its "fitness" (a score used by the Interchange tool). Selected entries are red.
* **Toolbox** (below the browser): the selection buttons, then the manipulation buttons. Rest the pointer on a button to see its name in the status bar. The last four are *Mirroring selected objects*, *Build and manipulate Feature lines*, *Insert simple shape* and *Extrude objects from drawings*.
* **Create** (bottom left): *Create new models*, *Number of models*, *Use Auto Scaling* (on), *Use Feature Lines* (off), *Subdivide Mesh* (on). These apply to the reshaping and combining tools.
* **Viewer:** the 3D view, with the name of the projection in its top left corner.
* **Status bar:** the button name or, with something selected, the size of its bounding box ("X: 1.000 Y: 1.000 Z: 1.000 METERS"); a message field with instructions for the current tool; a progress indicator.

## A first project

1. **Tools > Insert Simple Shape.** In the list choose **Cube1**, set *Surface Triangulation* towards Coarse, press **OK**. A 1 x 1 x 1 cube appears with one corner at the origin.
2. **Viewing > Isometric.**
3. **Tools > Selection > Select All.** The cube is drawn with red edges. Most commands stay grey until something is selected.
4. **Tools > Move.** A bar with X, Y and Z appears. Double-click in the X box so that 0.000 is highlighted, type `2` and press Tab; the cube moves at once, often out of sight. Accept with the **green arrow** on the toolbar. Enter does nothing while the cursor is still in a number box.
5. **Tools > Selection > Select All** again, then **Edit > Properties** (Ctrl+T). Click the small arrow beside *Diffuse Color*, click a red square and press **OK**.
6. **Project > Save As** (Ctrl+A). Type a name and press Enter; `.ipf` is added. The dialog starts in the installation's `samples` folder.
7. To hand the shape to another program: Select All, **Project > Export** (Ctrl+E). Open *Files of type* and click for instance *AutoCad (\*.dxf)* in the list, then type the name and press **Save**. Picking the type by typing its first letter can leave no file.
8. **Project > Exit** (Ctrl+Q). Start the program again and open the project with **Project > Open** (Ctrl+O) by double-clicking the `.ipf`, or from the recent-file list at the foot of the Project menu. **Viewing > Views > Home** fits the model to the window.

## Looking at the model

The **Tab** key, with the pointer over the viewer, switches between the *Selection Tool* (arrow) and the *Hand Tool* (hand; the toolbar button shows a magnifying glass). With the Hand Tool, which only moves the camera, never the objects:

| Action | Effect |
|---|---|
| drag with the left button | turn the view around the model; a flick keeps it spinning, click once to stop |
| drag with the middle button, or Ctrl + left | pan |
| drag with left and middle together, or Ctrl + middle | zoom: up moves away, down moves closer |

**Viewing > Views** jumps to Home, Top, Bottom, Front, Back, Left or Right and fits the model to the window. Top and Bottom look along the Y axis, Front and Back along Z, Left and Right along X; Home returns to the last standard view. Y is up.

## Selecting

Commands act on the selection. With nothing selected, Export, Print and Print Preview are grey. **Tools > Selection** has:

* **Select Model, Select Group, Select Item** — what a pick in the viewer selects; Item is the default.
* **Select All**, **Unselect All**.
* **Advanced Selection** — a dialog that picks by *Name*, by *Type* or by a *Fitness* range (*From*/*To*), with *By Name*, *By Type* and *Fitness* boxes to say which tests apply.
* **Group** / **Ungroup** — gather the selected items into a group, or break it up. A selected group is outlined in orange, single items in red. To ungroup, choose **Select Group** and click the object so that it turns orange (Select All in Item mode does not select the group as such). Groups did not nest: grouping a group together with another object gave one group of all the items (and left an empty group in the file).

Right-clicking in the viewer opens a menu with **Select** (a submenu running from the whole model, through any groups, down to the item under the pointer), **Selection Mode** (Models, Groups, Items), Cut, Copy, Paste, Duplicate, Delete, Import, Export, View > Home and Properties; these act on what is under the pointer. The Project Browser has a similar menu with Select, New and View added; its View shows just that model, or every model of a set in its own viewport. A left click in the browser only highlights an entry, it does not select the object.

If a tool or **Export** is grey, nothing is selected. **Tools > Selection > Select All** is the quickest remedy.

## Project menu

| Command | Key | What it does |
|---|---|---|
| New > Project | Ctrl+N | empty project; asks "Do you want to save the project?" |
| New > Model Set, New > Model | | adds a model set or model to the project |
| Open | Ctrl+O | opens an `.ipf` project |
| Save | Ctrl+S | saves without asking; a new project gets the Save As dialog. **Read the warning below** |
| Save As | Ctrl+A | saves under a new name |
| Import > Model Set, Model, Item | | brings in a file, see *Files* |
| Export | Ctrl+E | writes the selection to a file |
| Print, Print Preview, Print Setup | Ctrl+P | prints the selected objects; with no printer installed Print and Print Preview only say that you must install one |
| Milestones | Ctrl+M | the Milestone Manager |
| Preferences | Ctrl+R | settings |
| recent files | | the last four projects; pick one to open it |
| Exit | Ctrl+Q | asks whether to save if something changed |

**Colours can look swapped.** With several coloured objects, the 3D view right after Save As, or after opening a project again, may show each piece in another piece's colour. The files hold the right colours; switch the view (Viewing > Views > Front, then Viewing > Isometric) and they are drawn right.

**Warning: Save can lose a mirroring.** If you have used **Save As** (or saved a new project for the first time) and *then* use **Mirroring**, a following **Save** (Ctrl+S or the menu) appears to work but keeps the old, unmirrored shape. You find out only when you open the project again. Safe ways: use **Save As** after mirroring; or close and **Open** the project before mirroring; or make another change, such as a Move, after mirroring and then Save. Move, Scale, Rotate and colour changes made after a Save As are saved normally by Save.

### Milestones

A milestone is a saved state of the project that you can go back to. With *Use Milestones* on (the default), every Save makes one; closing a changed project, or going back to an older milestone, also makes one. The **Milestone Manager** shows the *Name* and *Date* of the current one, a tree of boxes (older to the left), and a text box where you can describe the selected milestone. **Open** goes back to it, **Delete** removes it (not the first one, nor the open one), **Close** leaves. With milestones off no new ones are made, and old ones are kept but cannot be reached. Milestones make the project folder grow, since changed objects are stored again.

## Edit menu

All except Undo need a selection; Paste needs something on the clipboard.

| Command | Key | What it does |
|---|---|---|
| Undo | Ctrl+Z | takes back the last action. One step only; the help says that a second Undo redoes, but in the program the command turns grey after one |
| Cut | Ctrl+X | removes to the clipboard |
| Copy | Ctrl+C | copies to the clipboard |
| Paste | Ctrl+V | inserts the clipboard. The copy can land exactly on the original, so nothing seems to happen |
| Duplicate | Ctrl+B | a copy set slightly to one side, selected |
| Delete | Ctrl+D | removes the selection **without asking** |
| Properties | Ctrl+T | the *Selection properties* dialog |

**Selection properties:** *Name*; *Type*; *Fitness* slider; material colours **Ambient**, **Diffuse** (the object's own colour), **Specular** (highlights) and **Emmisive** (light given off; spelled so), each with a palette and an *Other...* button; **Shininess** and **Transparency** sliders (0 to 100); and, for information, the number of polygons and the size of the bounding box. With several objects selected, the settings apply to all of them.

## Tools menu

### Insert Simple Shape

A list, a preview, and a *Surface Triangulation* slider from Coarse to Fine. The shapes: **Cone** (InventorCone, Cone1–3, Trunc_Cone1–3), **Cube** (InventorCube, Cube1–3), **Cylinder** (InventorCylinder, Cylinder1–3), **Ellipsoid** (1, 1_1, 1_2, 2, 2_1, 2_2, 3, 3_1, 3_2), **Sphere** (InventorSphere, Sphere1–2), **Torus** (1, 1_1, 1_2 to 3_2) and **Tube** (1–6). The shape is added to the current model. A model or model set made with **Project > New** does not become the current one by itself: a shape inserted straight afterwards still went into the first model. Cube1 runs from 0 to 1 on each axis; a sphere is centred on the origin. A coarse Cube1 has 48 triangles, the default one 432.

### Move, Rotate, Scale

Select, then choose the tool. A bar with number fields appears above the viewer, and the status bar says what to do ("Drag and drop dragger for moving. Press Enter to accept or ESC to cancel."). There are two ways to give the value:

* **Type it:** double-click a box, type, press Tab.
* **Drag a handle:** three **very small** coloured handles sit at the centre of the selection, red for X, green for Y, blue for Z, round a yellow one (arrows for Move and Scale, balls for Rotate). Hold the left button on one, move slowly and let go; the number boxes and the status bar follow ("Move: X: 0.430 Y: 0.000 Z: 0.000 METERS"). The handles are drawn in the model's space, so they grow when the view zooms in. Dragging the object itself does nothing. A Rotate drag on the red ball turned the object about all three axes at once (X 19.7, Y 4.6, Z 7.4 degrees); type the angles when you want one axis only.

**A negative Scale factor does not mirror:** typing -1 gave a factor of 0.001, which leaves a flat slab. Use Mirroring.

The **green arrow** accepts; **Enter** also accepts, but not while the cursor is in a number box. **Esc** cancels.

* **Move:** X, Y, Z distances in the current unit.
* **Rotate:** X, Y, Z angles in degrees, about a *Center Pt.* that starts at the middle of the selection.
* **Scale:** X, Y, Z factors (1.000 = unchanged), a *Relative Scale* box, and the *Center Pt.*

### Mirroring

Select, then choose **Mirroring**. The status bar says "Select a plane to use as mirror", and three see-through planes are drawn through the middle of the selection. Click one: the object is flipped at once, with no Enter. Change to Isometric first so that the planes can be told apart. A mirrored object stays in the same place; a shape that is symmetrical in that direction looks unchanged. Then save as described in the warning under *Project menu*.

## Extrusion

**Tools > Extrusion** (Ctrl+G) makes a new surface from lines drawn on a movable *drawing plane*. The help file has no page on it.

A grid plane appears with "Drawing plane positioning mode active." The second bar holds, from the left: **Switch between positioning and drawing mode**, **Draw a freehand lineset**, **Draw a NURBS curve**, **Move vertices from drawing**, **Insert vertex into drawing**, **Delete vertex from drawing**, **Connect end vertices from drawing**, **Select and manipulate drawing**, **View the Drawingplane**, a **Manipulation Range** slider and **Toggle between translational and rotational sweep**.

A straight (translational) extrusion:

1. Click **View the Drawingplane** so that you look straight at it.
2. Click **Switch** to leave positioning and start drawing. If dragging turns the view instead of drawing, press Tab over the viewer.
3. Draw. With the freehand lineset **each drag makes one straight segment**; a drag that starts at the last end joins on. The status bar shows the position ("X: 0.500 Y: -0.505 (METERS)"). One grid cell is 0.1 m. For a curve, choose the NURBS tool and click the control points.
4. Press **Enter**: the lines turn green.
5. Press **Enter** again: a preview appears ("Extrude items."), with a *Surface Triangulation* slider marked "coarce" to "fine".
6. To set the depth, change to Isometric and drag the red cones. Each moves its own end; the default is about 0.1 m each way.
7. Press **Enter** to make the object.

For a **rotational** extrusion, press the translational/rotational toggle. The axis, drawn red, runs along the right edge of the plane; the preview reads "Extrusion: 90.0 Degrees", with a handle for the angle.

What to expect of the result: it is **walls only, with no end caps**. If you draw two closed outlines, for instance to make a hole, they are joined by an extra wall instead of giving a solid with a hole.

## Feature lines

A *feature line* is a named path along the edges of a mesh. The reshaping tools use them to know which part of one object corresponds to which part of another. They are saved with the object.

Select an object and choose **Tools > Feature Lines** (Ctrl+F). The object is shown as wireframe, with a second bar. **Esc** leaves. The buttons:

| Button | Use |
|---|---|
| Select an existing feature line | click a line; it turns red and its name is shown |
| Create a new feature line by picking | click mesh edges in turn; the path is filled in along the mesh between your clicks. Type a name in *Name* and press Enter |
| Draw a feature line | drag across the surface; the mesh is redivided so that your stroke becomes the line |
| Draw a mapped to mesh feature line | drag across the surface; the nearest existing edges are chosen |
| Edit selected feature line | click mesh edges to add or remove them, change the name; Enter keeps, Esc reverts |
| Close feature line in progress | joins the two ends by the shortest way ("The feature line is closed.") |
| Delete selected feature line | removes it |
| Reverse direction of selected feature line | open lines have a direction; a small dot marks the start. No visible change on a closed line |
| Create feature lines by intersecting objects | with two or more objects of a model selected before entering the mode, makes a line where they cross |

*Edge detection angle* marks as "detected edges" the mesh lines where neighbouring faces meet within that angle (0 marks none, 180 all); *Work only with detected edges* limits the display to them. **Display > Feature Lines** (Ctrl+L) shows the defined lines in green in the ordinary view.

## Reshaping and combining tools

These are in **Tools > Manipulation** and on the toolbox buttons. Which are available depends on the selection: for example, with a cube and a sphere selected, Deform by Drawing, Exchange, Snap and Stretch to Fit are grey. Except where noted, the descriptions in this section are from the help.

With a single cube selected all the buttons are lit, and the status bar (bottom) tells what a tool still needs:

| Tool | What happens with one plain cube |
|---|---|
| Combine, Stretch to Fit | "The selected object has no feature lines !" |
| Snap | "The selected item has no closed feature line !" |
| Substitute, Exchange | "Please select the other object !" |
| Interchange | "Please select the models with which to interchange !" |
| Extraction, Glue | no visible effect |
| Deform by Drawing | a grid (the drawing plane) and its tool bar, with *Manipulation Range*, appear |
| Polymesh Manipulation | wireframe with marked vertices; a bar with eight operation buttons, *Smoothing Range* and *Restrict Manipulation Area*; "Click on one of the buttons, to perform operation." |
| Simplify Polymesh | a slider from *fine* to *coarse* and a round green button; drag the slider, press the button, then accept with the green arrow |
| Smooth | a slider from *rough* to *smooth* and a round green button; drag the slider, press the button, then accept with the green arrow. **Start with a small setting** (see below) |

The usual pattern: select the **target** (the thing to change), choose the tool, move the pointer to a **source** object until a box shows that it is acceptable, click it, and press Enter. With *Create new models* ticked and a *Number of models* set, the tool can produce several variants.

* **Combine** — makes the target's surface resemble the source's. Both need named feature lines. After you pick the source and press Enter you are in *Feature Line Matching*: pair lines by hand (Enter after each pair), or use **Automatch feature lines by name**, **Match selected feature line by name** or **Break selected match**. Press Enter again, then adjust **Source Influence** (how like the source) and **Deformation Range** (how strongly the whole target is deformed). *Use Auto Scaling* keeps the target's size.
* **Deform by Drawing** (Ctrl+I) — redraw a cross-section or a feature line of an object. With *Use Feature Lines* off, position the drawing plane through the object; the outlines where they cross appear on it. Select one and draw its new shape with a single element (closed if the old one was closed). With *Use Feature Lines* on, first pick the feature lines and press Enter; they are projected on the plane and you redraw one while the others stay fixed. Enter applies. A **Deformation Influence** slider runs from local to global, and a **2D / 3D** button extends the deformation through the whole length of the object.
* **Interchange** — builds new variants by taking matching parts from several models. Parts that correspond must have the same names (and feature line names). In the dialog, choose *Best* (the parts of highest fitness; one model), *Average* or *Random* (several models), and whether to swap models, items or both.
* **Substitute** — replaces the selected objects by copies of the source, which itself stays unchanged.
* **Exchange** — target and source swap places. With *Use Auto Scaling* and *Use Feature Lines* both off only the positions change; otherwise the shapes are altered to fit. *Use Feature Lines* exchanges just the lines.
* **Snap** — turns and moves the target, without deforming it, so that a closed feature line on it lies over a closed feature line of the source. Pick the pair of lines and press Enter.
* **Stretch to Fit** (Ctrl+J) — deforms the target so that its chosen feature lines fit those of the source. With two objects that each have one closed line it happens straight away; otherwise pair the lines and press Enter.
* **Extraction** — splits items off an object: separate pieces of mesh become separate items, and picked feature lines cut the mesh along them. Pick the lines and press Enter.
* **Glue** — joins the selected objects into one.
* **Polymesh Manipulation** (Ctrl+Y) — click the operation button you want first, even if it looks pressed already; for moving, the status bar then says "Select vertex to move !" (under Wine a click on a vertex of a wireframe cube did not pick it). It edits the mesh itself: move a vertex, move vertices symmetrically, delete a vertex, bisect an edge, divide a polygon, divide all polygons, quadruple a polygon, quadruple all; a *restricted manipulation area* can limit the effect.
* **Simplify Polymesh** — reduces the number of polygons. It is slow: at the *coarse* end a cube of 11,532 triangles came down to 9,250 after a couple of minutes, with "Simplifying ..." and a percentage in the status bar. Wait for it to finish.
* **Smooth** — smooths the surface; a slider from *rough* to *smooth* appears with a round green button. It moves the points and keeps the number of triangles, and it changes the size: a few steps from *rough* a 1 m cube of 48 triangles bulged to 1.06 m, and at the *smooth* end a 1 m cube of 48 triangles collapsed to a speck 2 cm across, which looks like an empty view.

## Display menu

| Command | Key | What it does |
|---|---|---|
| Surfaces | Ctrl+U | shaded surfaces (the start-up setting) |
| Hidden Line | Ctrl+H | mesh lines, only those facing you |
| Wireframe | Ctrl+W | all mesh lines |
| Feature Lines | Ctrl+L | shows the defined feature lines |
| Fog | | on/off: farther parts are dimmer |
| Grid | | on/off: the grid, spaced as set in Preferences |
| Axes | | on/off: axis indicator at the origin; red X, green Y, blue Z |

## Viewing menu

**Parallel**, **2-Point Perspective**, **3-Point Perspective** (the default) and **Isometric** set the projection of the active viewport. **Views** holds Home, Top, Bottom, Front, Back, Left and Right. **Model Set** shows every model of the set in its own viewport, **Model** shows one, and **Multiple Views** splits the window into four views of the same model, each with its own camera; click a viewport to make it active.

## Windows menu

Ticks show or hide the **Toolbar**, **Status Bar**, **Project Browser**, **Selection Functions**, **Manipulation Functions** and **Create Bar**. **Message History** opens a *History* window listing the program's messages ("Saving project...", "Exporting ..."), with *Clear* and *Close* buttons; it can stay open while you work.

## Help menu

**Help Topics** opens the help file. **About Inquire Design** gives the version and the maker's address.

## Files

### The project

A project is **two things, and you need both**: the file `name.ipf` and, beside it, a folder `.name` (with a leading dot, so hidden on Unix-like systems). The `.ipf` is a few lines of text; the folder holds a text description of the project tree for each milestone and one binary Open Inventor 2.1 file per stored object. Copy, send and back up both together. The folder contains a lock file (`lock`; the help writes `LOCK`) while a project is in use; if opening says "The Project is locked by ... !" after a crash, delete that file from the folder.

Only `.ipf` can be opened and saved. To open one, pick it in the file list. (Under Wine, typing a full path into the Open box gives "File not found"; go to the folder first and then choose the file.)

### Export

Select something, then **Project > Export** (Ctrl+E). The *Geometry* group chooses what to write: **Polymesh**, **Surfaces (Nurbs)**, **Cloud of points**, **Feature Lines**, **Slices**. For slices choose the axis (X, Y, Z), the number of slices (10) and *Control points per line* (Coarse to Fine; this also tunes exported feature lines). Which boxes can be ticked depends on the file type: for `.idi` only Polymesh; for `.iv` Polymesh, Cloud of points, Feature Lines and Slices. If the file exists you are asked "Overwrite it?".

With the default settings (Polymesh only), units are whatever you modelled in, and axes, position and scale are unchanged, **except in TrueSpace `.cob`** (see the table). If you leave the extension off the file name, the program adds the one that belongs to the type.

| Type | What the file holds |
|---|---|
| InquireDesign `*.idi` | binary Open Inventor: points, faces, material (colours, shininess, transparency), object name |
| OpenInventor `*.iv` | the same bytes as `.idi` |
| VRML 1 `*.wrl` | text; mesh, material and name |
| VRML 2 `*.wrl` | text; mesh with material, plus viewer settings |
| 3D-Studio `*.3ds` | mesh, object name and a material |
| TrueSpace Caligari `*.cob` | binary; mesh, name and a material. **Position and size are lost:** the model is centred on the origin and scaled evenly so that its longest side is 6 |
| Pov-Ray `*.pov` | text scene with camera, two lights, textures and the mesh |
| AutoCad `*.dxf` | `3DFACE` triangles on a layer named after the object, one colour number (1 for a red object, 5 for a blue one, 250 for the default grey); no header settings. In layer names spaces and accented letters become `_`, and long names are cut to 127 characters |
| Stereolitography `*.stl` | text STL: triangles only |
| Alias\|Wavefront `*.obj` | points and faces only, no material file |
| Haines NFF `*.nff` | text; points and faces with the object name |
| Simple Polygons `*.raw` | text; one triangle per line under the object name |
| Ascii Point Cloud `*.txt` | the points only, one "x y z" per line; no faces |
| Windows Bitmap (2D) `*.bmp` | a 24-bit picture of the view, not geometry |
| Pov-Ray `*.inc` | the same text as `.pov`, **if you type the name with `.inc`**. Typed without the extension, it writes an empty `.inc` and, beside it, a full `.pov` |
| RenderMan `*.rib` | **faulty**: writes an empty file |
| IGES 5.3 `*.igs` | **refused**: "Export to igs not supported in this version!" (an empty file is left behind) |

**IGES cannot be written by this copy.** For exchange with CAD programs use DXF or STL.

### Import

**Project > Import > Model Set, Model** or **Item**. The *Import File* dialog has *Surface Import Options*: a *Surface Triangulation* slider (Coarse to Fine) and *Create one Item for each Patch*. A missing file gives "Inventor Read Error: Can't open file ... for reading."

| Type | Notes |
|---|---|
| InquireDesign `*.idi`, OpenInventor `*.iv` | the program's own exports come back |
| VRML 1 & 2 `*.wrl` | both come back |
| 3D-Studio `*.3ds`, AutoCad `*.dxf` | come back with position and colour |
| TrueSpace `*.cob` | comes back with colour, but centred and resized as described under *Export* |
| Stereolitography `*.stl`, Alias\|Wavefront `*.obj`, Simple Polygons `*.raw` | come back; these carry no colour, so the default material is used |
| Haines NFF `*.nff` | comes back, with its colour |
| Pov-Ray `*.pov`, `*.inc` | come back with colour |
| IGES 5.3 `*.igs` | listed; the program itself cannot write one |
| All files `*.*` | |

The help's format table also mentions Alias `.wire`, but the Import list of this version does not offer it.

## Settings

**Project > Preferences** (Ctrl+R), tabs **General** and **Color**, with OK, Cancel and Apply.

General:

* *Automatically load last project on startup* — off.
* *Default Directory* — where the file dialogs start; installed as `..\..\..\samples`.
* *Use Milestones* — on.
* *Size of grid units* — 1.
* *Unit of Mesurement* (spelled so) — METERS. The list holds KILOMETERS, METERS, CENTIMETERS, MILLIMETERS, MICROMETERS, NANOMETERS, MILES, YARDS, FEET, INCHES, POINTS, NAUTICAL_MILES, ANGSTROMS and MICRONS. Changing it does not resize anything: the model stays in metres inside, and the number boxes and status bar **convert** to the unit chosen (a 1 m ball reads 39.370 with INCHES, and values typed are inches). The choice is kept from one run to the next.
* *Surface* slider, Coarse to Fine — only how surfaces are shaded: coarse shows each flat polygon, fine shades smoothly. The mesh is not altered.

Color: *Background* and *Default Material* (used for imported objects without a colour); selection colours for *Model*, *Group* and *Item*; feature line colours for *Detected Edges*, *Defined*, *Selected*, *in Progress* and *Matched* lines.

**If the Color tab will not open** and you see "Invalid directory or directory not found!", the *Default Directory* on the General tab points nowhere (the installed `..\..\..\samples` is relative). Type the full path of an existing folder there, then click **Color**.

## Traps

* **Save after Mirroring can keep the old shape** — see the warning under *Project menu*.
* **Everything is grey:** select something first.
* **Wrong colours after Open:** a project with objects of several colours can be drawn all grey. Choose **Viewing > Views > Front**, then **Isometric**; the file is not changed.
* **Very long names:** with an object name of 300 characters the project saves and opens, but exporting it to VRML 1 or DXF ends in a program error.
* **Preferences will not close:** after a file has been saved or exported in another folder, **OK** can answer "Invalid directory or directory not found!", because the installed *Default Directory* is a relative path. Type a full path there.
* **Clicks do nothing** (Wine): see *Getting it running*.
* **Enter does not accept** Move, Rotate or Scale while the cursor is in a number box: use the green arrow.
* **Dragging turns the view instead of drawing or picking:** press Tab over the viewer.
* **A project is the `.ipf` and the `.name` folder.** The `.ipf` alone is useless.
* **Delete asks nothing**, and Undo goes back one step only.
* **The reminder box appears at any moment** and swallows keys typed at that time.
* **Extrusions are open at both ends.**
* **The 3D view shows black areas or is not repainted** (seen under Wine): choose a view from the Viewing menu again, or make the window small (see *Getting it running*). For a black border at start-up the help advises **Viewing > Multiple Views** and then **Viewing > Model**.
* **The program crashes when a project is loaded** (some OpenGL drivers): set the *Surface* slider to Coarse in Preferences.

## If you have a SpaceBall or SpaceMouse

Its buttons are fixed: 1 surfaces, 2 hidden line, 3 object coordinates on/off, 4 grid on/off, 5 Esc, 6 Enter, 7 Hand/Selection Tool, 8 View Home.
