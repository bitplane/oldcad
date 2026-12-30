# Using MiniCAD 7 (Windows, 1997), demo version

[![A school bus shelter](pictures/minicad.png)](https://youtu.be/21stt6N_fxM)

MiniCAD 7 is a 2D drafting and 3D modelling program from Diehl Graphsoft, Inc. (the company later became Nemetschek North America and then Vectorworks, Inc.; MiniCAD was renamed VectorWorks). This manual describes the **Windows demo** given away on magazine cover discs. It has the full set of menus and tools, but it cannot save, export or print.

There's a [film of drawing a school bus shelter](https://youtu.be/21stt6N_fxM) in it.

## Contents

1. What the demo refuses
2. Installing and running it today
3. The screen, the mouse and the keys
4. A first drawing: a small house
5. Setting up a drawing
6. 2D tools
7. Snapping, dimensions and attributes
8. Editing objects
9. Layers, classes, symbols and the Resources palette
10. Walls, doors, windows, floors, columns and roofs
11. 3D: tools, modelling, views, rendering and light
12. Records and worksheets
13. MiniPascal
14. Every menu
15. Keyboard shortcuts
16. Files, importing and preferences
17. Traps

## 1. What the demo refuses

The README on the disc says: "The demo version of MiniCAD is save-disabled ... it won't save, export, or print."

- **File > Save** (Ctrl+S), **Save As...**, **Save As Stationery...**, **Revert To Saved** and **Print...** (Ctrl+P) are grey. Pressing their keys does nothing, with no message.
- **File > Export**: every entry is grey (DXF/DWG, Metafile, PICT, QuickDraw 3D, EPSF, Database, Worksheet, Text Format, MiniCad 6).
- Closing a changed drawing shows "Untitled4.mcd has changed.  This demo version does not allow documents to be saved." (OK / Cancel). OK throws the work away.
- **Window > Close All** gives a demo message as well.

So everything you draw is lost when you close it. **File > Open** and all of **File > Import** work, so the demo can be used to look at MiniCAD drawings (`.mcd`) and to bring in DXF and DWG files. The demo asks for no serial number or key.

## 2. Installing and running it today

The disc holds an InstallShield installer. Run `SETUP.EXE`: Next, Next (past the README), enter any name and company, Typical, keep the folder `C:\MC7Demo\` (about 34 MB), Finish. A separate folder `QDINSTAL` holds Apple's QuickDraw 3D; the program runs without it.

**Too much memory crashes it.** On a modern machine the program can die at once with "Runtime Error! Program: C:\MC7Demo\MINICAD.EXE abnormal program termination". It asks how much memory is free, the number for a machine with gigabytes does not fit what it expects, it concludes that there is none and crashes. It needs to see a small machine: an emulator or compatibility layer made to report about 256 MB works, and a virtual machine given little memory should too. No program file needs changing, and changing the Windows version or colour depth does not help.

It runs in **Wine 11.0** on Linux when Wine is made to report 256 MB of memory.

**At every start, and at every New or Open**, a box appears if the system has no default printer: "Initialization Error": "We're unable to initialize printer information because there is no default printer selected. Please select a default printer in the Printer Control Panel." Click OK and carry on. Making a new worksheet raises it too.

The program window opens small: maximize it, and maximize the drawing window inside it. The **Resources**, **Attributes** and **Obj Info** palettes may be open at start and cover the drawing; close each with its X (Ctrl+R brings back Resources, Ctrl+I Obj Info, Window > Attributes the third).

The folder `C:\MC7Demo` holds `MINICAD.EXE`, the help `MINICAD.HLP`, `MINICAD.RSR`, `Overlays\` (menu and tool sets), `ToolKit\` (symbol libraries and sample drawings), `External\`, `Notes\` and `README.TXT`.

## 3. The screen, the mouse and the keys

From the top:

- **Menu bar:** File, Edit, Tool, Organize, Page, Text, Model, View, Window, Help.
- **Data bar:** the pointer's X and Y; while you draw it also shows values such as ±X, ±Y, L (length), A (angle), Ratio, and in 3D ±I, ±J, ±K. At its right end are the **class** list, the **layer** list and the zoom percentage.
- **Mode bar:** names the current tool and holds its mode buttons. The last button is usually the tool's settings. It also shows the prompts of commands ("Click to select point.").
- **Drawing window** with rulers. Grey rectangles show the page.
- **Views bar** at the bottom left: zoom in and out, "100", the page button, fit buttons.

**Palettes** float over the drawing and can be turned on and off in the Window menu:

| Palette | What it is |
|---|---|
| 2D Tools | two columns of drawing and editing tools (chapter 6 and 8) |
| 3D Tools | two columns of five (chapter 11) |
| Constraints | eight snapping buttons (chapter 7) |
| Attributes | fill, pen, line weight, arrows (chapter 7) |
| Obj Info (Ctrl+I) | tabs **Shape** (the selected object's type, class, layer and measurements, which can be typed over) and **Data** (records) |
| Resources (Ctrl+R) | symbols, hatches, record formats, worksheets, scripts (chapter 9) |
| Dimensioning | **Window > Tools > Dimensioning** |
| Working Planes | **Window > Working Planes** (chapter 11) |

**Flyouts.** A button with a small triangle holds several tools: press and hold it, slide right, release on the one you want. The one you pick moves to the front of the button and the others follow in a fixed order, so their places change.

**Clicking.** Tools work by **click, move, click**, not by dragging: click the start point, move, click the end point. (The preference "Click Drag Drawing" is off; turning it on is in File > MiniCad Preferences.) A few tools, such as Freehand, are dragged. Where the help says "press and hold the button and drag", two separate clicks do it.

**Unfinished shapes.** After the first click of a shape, the menus do not open and a click on a palette counts as a point. Finish the shape first. Moving the pointer outside the drawing window while a shape is unfinished scrolls the drawing far off the page; to get back, click the page button in the views bar and then "100".

**Escape** does not cancel a shape or a wall chain.

**Dialogs** ignore Escape. Return presses OK; click Cancel to back out. Click in a box (or double-click it, to select what is in it) before typing: it is often not preselected.

**Messages** that stay until you click OK block everything, for example "There is no symbol currently selected."

## 4. A first drawing: a small house

A one-room house, 16' x 12' inside, with 6" walls 8' high, a door, a window, a floor, a dimension, a 3D view and a shaded picture. Start the program (or File > New) and close the Resources, Attributes and Obj Info palettes if they are open: they cover the drawing, and a click meant for the drawing that lands on a palette is lost. Maximize the program window and the drawing window.

1. **Scale.** Page > Scale..., choose the architectural scale **1/4"** (1/4" on paper to one foot, 1:48), OK. Do this first: library doors are refused in a 1:1 drawing.
2. **Grid.** Page > Set Grid... (Ctrl+8). Double-click the **Snap Grid X** box, type `1'` (with Symmetrical ticked, Y follows), OK. Clicks now land on whole feet.
3. **Wall height.** Organize > Layers.... **Double-click** in the box **±Z**, type `8'`, OK. (After a single click the old `0"` stays and what you type is added to it.) Walls take this height from their layer; with 0 they are flat.
4. **Walls.** Click the Wall tool (2D Tools, bottom row, right-hand button). Click the settings button, the last one on the mode bar, type `6"` in **Separation** (double-click the box first if its contents are not selected), OK. Watch X and Y in the data bar. Click once at each of X -8', Y -6'; then 8', -6'; then 8', 6'; then -8', 6'; then once more at the first corner, -8', -6'. Wait a moment and press **X** (the key of the selection arrow). That ends the chain: there are four walls with mitred corners and nothing follows the pointer. With the control mode the program starts in, the walls lie outside the line you clicked when you go round anticlockwise as here: the room is 16' x 12' inside and 17' x 13' outside. Do not end the chain with a double-click: the program does not always take it (the wall goes on following the pointer), and a double-click where a chain has already ended has crashed it.
5. **Door.** Press Ctrl+R. In the Resources palette, go to the program folder `MC7Demo` and double-click `ToolKit`, `5_AEC`, `08_DR&WN`, `RESDOR3D.MCD`, `2Panel`. Click `2P1668H` (or another door) and click **Import** (the top button).
6. In the drop-down box at the top of the palette choose your own drawing (`Untitled...mcd`, at the bottom of the list; this is after the drive letters). Click the door's name, then the small **<<** button below the list: the preview appears in the left-hand box. This is the step that *selects* the symbol; without it the insertion tool says "There is no symbol currently selected." Close the palette.
7. **Put the door in the wall.** Press **A**, which switches Snap To Grid off: with it on, the point jumps to the whole foot on the inner face, and a door placed from inside the room only lies on the line, with the wall running unbroken through it. Click the **2D Symbol Insertion Tool** (a cross-hair icon, sharing its button with Symbol Paint and 2D Locus). Point **between the two lines** of the bottom wall, click, wait a moment, and click again without moving (the second click sets the rotation). The wall is now broken at the door, which swings into the room. Press **X** so that further clicks do not place more doors. If the wall's lines still run through the door, select it, press Delete and place it again.
8. **Window.** Ctrl+R again, pick the folder `08_DR&WN` in the drop-down box at the top, open `RESWIN3D.MCD` > `ArchTop`, click `AT2040H`, **Import**, choose your drawing in the drop-down, click `AT2040H`, **<<**, close, and place it with the symbol tool between the two lines of the top wall, two clicks in the same spot, Snap To Grid still off. Finish with the second click before going to a palette or menu. Then press **X**, and **A** to switch Snap To Grid on again.
9. **Floor.** Click the Rectangle tool, click at -8', -6' and at 8', 6'. With the rectangle selected choose Model > Floor.... Double-click the **Bottom Z** box and type `-6"`, double-click **Thickness** and type `6"`, OK. (The corners may catch on wall edges; that does no harm here.) The floor now lies over the door in plan: with it still selected press Ctrl+B (Tool > Send > to Back).
10. **Dimension.** Window > Tools > Dimensioning. Take the Constrained Linear Dimension tool (top row, right). Click the bottom left outside corner of the house, click the bottom right outside corner, move down below the wall and click again. The outside of the house is 17' wide. The dimension goes into the class "Dimension".
11. **3D view.** Press **X** first: the dimension tool is still in use, and a click with it on an empty spot starts another dimension (X is then not taken until that one is finished). Now click an empty spot so that nothing is selected (Ctrl+6 fits only what is selected, if anything is). Then View > Standard Views > Right Isometric and Ctrl+6.
12. **Rendering.** View > Rendering > Shaded Solid: white and grey walls, with the window in the far wall. View > Standard Views > Front shows the green door in the front wall. View > Rendering > Wireframe and then Ctrl+5 (Top/Plan) bring back the plan.

Remember that none of this can be saved.

## 5. Setting up a drawing

**Scale** (Page > Scale..., "Layer Scale"): Architectural 1/16" to 3"; 1" = 10' to 1" = 100'; Engineering 1:1, 1:2, 1:4, 1:5, 1:10, 1:25, 1:50, 1:100, 1:200, 1:500; Enlargement 2x to 200x; Paper Scale 1:n; boxes **All Layers** and **Scale Text**. Scale belongs to the layer. A new drawing is 1:1.

**Units** (Page > Units..., "Set Units"): units for display and primary dimensions, unit name (Feet & Inches at first), decimal or fractions, display precision (1/8), dimension precision (1/8), angular precision (0°).

**Grid** (Page > Set Grid..., Ctrl+8): Snap Grid X and Y (1/8" at first), Reference Grid (1/2"), Symmetrical, Show Grid Lines, Print Grid Lines, Grid Angle (Next Mouse Drag, or Enter Angle).

**Drawing size** (Page > Drawing Size...): a grid of page cells to switch on and off; Printable Area: size "One Page" or your own width and height (8 x 10), inch or mm; Show page breaks.

**Origin** (Page > Set Origin..., Ctrl+9): no dialog; the mode bar says "Click to select point." and the next click becomes 0,0.

**Moving around:** the Pan tool drags the view and the Move Page tool moves the page on the drawing. Zoom In and Zoom Out tools; Ctrl+1 and Ctrl+2 zoom in by 2 and by 4, with Shift out. **Page > ViewBar:** Normal Scale (Ctrl+3), Fit to Window (Ctrl+4), Fit To Objects (Ctrl+6), Save Sheet.... Clicking "100" may ask "Center on off-screen object?" (Yes / No).

**Saved sheets** (Page > ViewBar > Save Sheet...): Sheet Name; Save View; Save Class Visibility (active class and, for each class, Visible / Invisible / Gray / Don't Save); Save Layer Visibility (layer option, active layer and the same marks for layers). A saved sheet is recalled from the views bar.

**Stationery**: a drawing saved as a template with File > Save As Stationery, grey in the demo.

**Overlays** (File > Overlays) switch the whole set of menus and tools: 7STANDRD (the one described here, in use at first), AEC, ELECTRIC, LG_MON, MC6_STD, MECH, SM_MON, TERRAIN, TOOLKIT. They are files in `Overlays\`. A tool or command that the help mentions and you cannot find may belong to another overlay.

## 6. 2D tools

The names are the program's own. The 2D Tools palette, row by row; tools after a slash share the row or the button.

| Row | Left button | Right button |
|---|---|---|
| 1 | Pan / Move Page | 2D Selection |
| 2 | Zoom In | Zoom Out |
| 3 | Text | Single Line / Double Line / Leader Line |
| 4 | Quarter Arc / Arc | Rectangle / Rounded Rectangle / Rotated Rectangle |
| 5 | Polyline / Freehand | Ellipse |
| 6 | Single-Line, Double-Line and Regular Polygon | 2D Symbol Insertion / Symbol Paint / 2D Locus |
| 7 | Trim / Offset / Extend | 2D Reshape / Resize / Shear / Clipping |
| 8 | Fillet / Chamfer | Eyedropper |
| 9 | 2D Mirror / Duplicate Along Path | 2D Rotate |
| 10 | Property Bounds, Parking Space | Straight Stair, Fancy Door, Shutter |
| 11 | Number Stamp, Revision Cloud | Wall, Duplicate Symbol in Wall, Butt-Join, Y-Join |

### Selecting and text

**2D Selection** (X): click an object; handles appear and Obj Info fills in. Shift-click adds; drag a box round several; Control-drag also takes those the box only touches. Drag to move, drag a handle to resize, Control-drag an object to duplicate it. Arrow keys pan; with modifiers they nudge.

**Text** (1): click, type, then click the selection arrow. Obj Info shows Text, Width, Rotation. Dragging first makes a text block of that width. Format it with the Text menu; with characters marked, only those change.

### Lines and arcs

**Single Line:** click the start, click the end. Two mode buttons: constrained (to the angles set in Constraints) or free. Double-click the tool for **Create Line**: Cartesian (±X, ±Y) or Polar (L, A), placed at the next click or at an X, Y position.

**Double Line:** mode buttons: constrained or free; four control modes (which line you draw along); settings **Double Line Preferences**: Separation, Control Offset, Create Lines / Create Polygons / Create Lines and Polygons, Cavity Lines.... Set Separation (with 0 the dialog opens by itself), click the start, click each point, double-click to end.

**Leader Line:** a line with an end marker for notes: first part, then a second part. In the demo two clicks gave a plain line; switch arrowheads on in the Attributes palette if none appears.

**Quarter Arc:** click one corner, click the opposite corner: a quarter of an ellipse, filled with the current fill.

**Arc** (3): modes: by radius, by three points, by tangent, by two points and centre, by two points and radius. By radius: set the radius and start angle with the first action, then the sweep; the data bar shows StartA and ArcA. Double-click the tool for **Create Arc**: width, height, start angle, arc angle, position.

### Shapes

**Rectangle** (4): two opposite corners. Double-click the tool for **Create Rectangle**: Width (x), Height (y), Use Next Click or X and Y, Align Point To. Click in each box before typing.

**Rounded Rectangle:** two corners; its mode button sets the corner diameters.

**Rotated Rectangle:** drag along the first side, release, move across, click. Obj Info then calls it a polyline.

**Ellipse** (6): two corners of the enclosing box; a square box gives a circle. Other modes: circle by radius, by diameter, by three points.

**Polyline** (5): click each point, double-click to end; the shape is left open.

**Freehand:** drag.

**Single-Line Polygon** (8): click each corner, double-click the last: a filled polygon.

**Double-Line Polygon:** like Double Line, with four control modes and the same settings. Click back on the start to close it.

**Regular Polygon:** mode buttons Inscribed (draw the radius), Circumscribed, and Edge-drawn, and **#** for the number of sides (6 at first). Click the centre, click the radius point. Ctrl toggles inscribed and circumscribed.

**2D Locus** (0): one click leaves a point marker (a small cross), used to snap to and as a centre for Sweep.

**2D Symbol Insertion** and **Symbol Paint:** see chapter 9. Symbol Paint repeats the selected symbol as you drag; modes "No replace" and "Replace".

**Property Bounds** draws a property line from bearings and distances, and **Parking Space** lays out parking bays. **Straight Stair**, **Fancy Door** and **Shutter** make parametric stairs, doors and shutters from their settings dialogs; choosing Fancy Door crashed the program under Wine. **Number Stamp** places numbered tags and **Revision Cloud** draws an oval or polygon cloud round a change.

## 7. Snapping, dimensions and attributes

### Constraints palette

Eight buttons in two columns; several can be on at once. Double-click a button for its settings. While they are on, hints ("Point", "Corner", "Bottom Right", "Angle", "Datum"...) appear beside the pointer (the "SmartCursor").

| Row | Left (key) | Right (key) |
|---|---|---|
| 1 | **Snap To Grid** (A): **Set Grid** | **Snap To Object** (Q): snaps where objects touch |
| 2 | **Constrain Angle** (R): **Angle Snaps**: angles "30, 60" and "45", an alternate coordinate system, extension lines | **Snap To Intersection** (W) |
| 3 | **Snap Points** (X and Y extensions): **Smart Points**: Horizontal/Vertical Extensions, Extension Lines, Use Floating Datum, Datum Offset | **Snap To Distance** (D): **Snap Distance**: Multiple Divisions, or snap by Fraction (1/4), Percent (25) or Distance |
| 4 | **Snap To Edge**: **Edge Snaps**: Use 2nd Vector, Use Floating Edge, Snap to Offset, Snap to Bisector, Snap to Extension Lines | **Constrain Tangent** (T): lines tangent to arcs, circles and ovals |

The floating datum is a temporary reference point set with the **G** key, and the floating edge with **T** (the program's own notes in the dialogs). In a 3D view the last row changes to **Constrain Working Plane** (project points onto the working plane) and **Constrain Perpendicular**.

### Dimensions

**Window > Tools > Dimensioning** opens a palette of two by three buttons:

| | Left | Right |
|---|---|---|
| 1 | Unconstrained-Line Dimensioning (M) | Constrained-Line Dimensioning (N) |
| 2 | Angular Dimension (.) | Circular Dimensioning (,) with Center Mark |
| 3 | Protractor | Tape Measure |

- **Linear:** click the first point, click the second, move off, click where the dimension line goes. Modes: single, chain, base-line; the constrained tool also has ordinate and "selected objects" dimensions. A constrained dimension measures horizontally or vertically, an unconstrained one along the slope.
- **Circular:** choose diameter or radius, inside or outside (mode buttons); click the circle or arc, click where the leader ends. A 2" circle reads ⌀ 2".
- **Angular:** click one line, click the other, click to place. It can also measure between a reference line and an object.
- **Center Mark** marks the centres of circles, ellipses and rectangles. **Protractor** ("Drag between two segments to define angle.") and **Tape Measure** report an angle or distance without drawing anything.

Dimensions are put in the class "Dimension". The dimension standard (Arch, or Custom...) is in MiniCad Preferences.

### Attributes palette

Window > Attributes. **With something selected it changes that object; with nothing selected it sets the default for new objects.**

Top to bottom:

- **Fill style:** None, Solid, Pattern, Hatch. Hatch adds a second list with the hatch's name ("Default").
- **Fill colour** (foreground and background for patterns).
- **Pen style:** none, solid, pattern or dashed.
- **Pen colour.**
- **Line weight list:** Set Thickness..., 0, 1 (the default), 28, 42, 70, 98; below them a line sample, the solid line and about ten dash and dot-dash styles.
- **Arrow boxes** for the start and end of a line, and the **arrow style** list: filled, open, "< >", filled dot, open dot, slash, X, Edit....

So to hatch: choose Hatch as fill style before drawing, or select the object and use **Tool > Hatch...** ("Select Hatch": the list of hatches, a preview, New..., Edit..., Duplicate, Remove). Hatch fill drawn that way is diagonal lines.

The **Eyedropper** (2D Tools) copies attributes: one mode picks them up, the other puts them on; its filter settings choose pen, fill, line and class and record information.

**Edit > Edit Attributes** edits the lists themselves:

- **Arrow Heads...** ("Set Arrow Attributes"): style, arrow number, angle (15°), length (0.125 inches), Revert.
- **Color Palette...** ("Edit Color Palette"): 256 colours; Pick Color..., Import..., Lighten, Darken, RGB Blend, HSV Blend, Undo.
- **Dash Styles...** ("Edit Dash"): dash style number, inches or mm, sliders on a ruler, Scale with line thickness, Add, Delete..., Revert this Style.
- **Line Thickness...** ("Preferred Line Thicknesses"): five presets (1, 28, 42, 70, 98) in points, mils or mm.
- **Patterns...** ("Edit Pattern"): an 8 x 8 dot editor, Revert.

## 8. Editing objects

The general way: **select first, then choose the command or tool**. Undo (Ctrl+Z) has **one level**: a second Ctrl+Z redoes.

### Editing tools (2D Tools palette)

- **Trim:** select the cutting object, choose Trim, click the part of the other object that is to go.
- **Extend:** two modes. "Extend to selected boundary object(s)": select the boundary, choose this mode, click the line: it grows to the boundary. "Extend object to boundary object": click the object, then the boundary; under Wine this mode did nothing, and it was followed once by a crash.
- **Offset:** settings (**Offset Tool**): Offset distance, Multiple Objects. Select, set a distance above 0, click outside or inside the object. Each further click offsets from the last copy. The copy is filled and lies on top, so a smaller original seems to vanish under it. "Offset by point" mode places the copy where you click. Messages: "Select object to offset.", "In offset by distance mode, the offset distance must be non-zero".
- **Fillet:** three modes: place the fillet only; split the objects; trim or extend the lines to meet it. Settings **Fillet Settings**: radius. Then click the first line, click the second.
- **Chamfer:** settings **Chamfer Settings**: First and Second Lines, or First Line and Angle; the lengths and angle. Choose the trim mode, click one line, move, click the other. Click in each box of the settings before typing. "Two or more unlocked objects must be selected." means the two clicks did not both count.
- **2D Mirror:** modes "Mirror" and "Mirror and Duplicate". Select, click the two ends of the mirror axis. A mirrored rectangle becomes a polygon.
- **2D Rotate:** select, click two points (a handle line), move to turn it, click. A rectangle turned off the square becomes a polygon.
- **Clipping:** modes: remove what is inside the box, remove what is outside, or split at the box. Select, click two corners.
- **2D Reshape** works on polygons and polylines, not on rectangles (use Tool > Convert to Polygons first). Modes: move handles, change vertex type (corner, Bezier, cubic, arc), add a vertex, delete a vertex, hide or show an edge; a settings button.
- **Resize:** select, click a fulcrum point, then stretch the objects about it. **Shear:** select, click the point to hold, then skew.
- **Duplicate Along Path:** select, choose an existing path or draw one, and set in its settings a fixed distance or a number of copies, with or without turning them to follow the path.

### Tool menu

- **Move > Move...** (Ctrl+M): **Move Selection**: X Offset and Y Offset, or Distance and Angle. Click in the first box before typing. **Move 3D...** (Ctrl+Shift+M) moves 3D objects by X, Y, Z; **Nudge** (Ctrl+,) moves by small steps.
- **Send:** Forward, Backward, to Front (Ctrl+F), to Back (Ctrl+B): stacking order.
- **Align > Align Objects...** (Ctrl+=): X: Left Sides / L-R Centers / Right Sides; Y: Tops / T-B Centers / Bottoms. **Align to Grid** (Ctrl+-).
- **Rotate:** Rotate..., Rotate 3D... (grey in plan view), Rotate Left 90° (Ctrl+L), Rotate Right 90°, Flip Horizontal, Flip Vertical.
- **Scale Objects...:** X Factor, Y Factor, Scale text, Entire drawing.
- **Hatch...**: see chapter 7.
- **Join** (Ctrl+J): extends two lines to a corner; they stay two lines.
- **Trim** (Ctrl+T): trims selected lines at where they cross.
- **Add Surface:** two overlapping selected shapes become one outline. **Clip Surface:** the front shape is bitten out of the back one (move the front one away to see it). **Intersect Surface:** a new shape of the overlap; both originals stay. **Combine Into Surface:** makes a filled shape from the area enclosed by several objects.
- **Convert to Lines / to Polygons**, and the "Convert Copy" forms that keep the original.
- **TrueType To Polyline** turns text into outlines, **Trace Bitmap...** traces a picture, **Engineering Properties**, **Structural Shapes** and **Cam Construction** are engineering helpers.

Join and Fillet in one step is Ctrl+Shift+J.

### Edit menu

- **Cut, Copy, Paste** (Ctrl+X, C, V), **Paste In Place** (Ctrl+Shift+V, at the same position), **Paste As Picture**, **Clear**.
- **Duplicate** (Ctrl+D): a copy 1/2" right and up, selected.
- **Duplicate Array...** (Ctrl+Shift+D), dialog "Duplicate": Linear Array (Number), Rectangular Array (Rows, Columns) or Circular Array (Number, Angle); offset by Next Mouse Click or Manual X, Y; Resize (X, Y scale); Rotate (angle). Rows go upwards from the original, columns to the right.
- **Select All** (Ctrl+A).
- **Smoothing:** No Smoothing, Bezier Spline, Cubic Spline, Arc, for polylines and polygons.
- **Lock / Unlock:** a locked object's fields are grey and Delete leaves it.
- **Purge** removes unused symbols, hatches, records and the like.

## 9. Layers, classes, symbols and Resources

### Layers

A layer is a sheet with its own scale, view and render setting and its own height above the ground, so layers can be storeys.

**Organize > Layers...** ("Layers Setup"): layer name and list; Top, Up, Down, Bottom (stacking order); **Active Layer**; Normal / Grayed / Invisible; **Z** (height of the layer's floor) and **±Z** (the height of the layer, used by walls; the help calls it DZ); Transfer Mode (Paint); Description; **New**, **Remove**; **Colors...**, **Scale...**. There is no Cancel button. A new layer starts at the previous layer's Z + ±Z and takes its ±Z: with ±Z 8' on Layer-1, New makes Layer-2 at Z 8'.

**Organize > Layer Options** says what you see of the layers that are not active: **Active Only** (hidden), **Gray Others** (pale; the default), **Show Others**, **Show/Snap Others** (can be snapped to), **Show/Snap/Modify Others** (can be edited). Change the active layer in the data bar.

**Align Layer Views** gives the other layers the view of the active one.

**Layer links** (**View > Create Layer Link...**) show other layers inside the active one, for a whole building from its storeys: make the layer that is to show everything active, choose the command, pick the layers under "Choose layer(s) to link:", tick "Project 2D Objects" if wanted, OK. In Top/Plan the walls of the linked layer then show in the active layer as black lines, over the pale picture that Gray Others gives anyway; with the box unticked the 2D parts (a dimension, a door's swing) are not linked. Changes in the originals follow at the next redraw, one way only. With one layer it answers "You do not have another layer with which to create a Layer Link."

### Classes

Classes group objects by kind across layers. **Organize > Classes...**: the list ("None" and "Dimension" at first), Normal / Invisible, **Rename...**, **New...** ("Give a name to this class:"), **Remove**. Set an object's class in Obj Info or the data bar; the data bar's class box shows "?" when selected objects differ.

### Symbols and the Resources palette

A symbol is a named object stored once and placed many times. **Organize > Create Symbol...**: select the objects, choose the command, give a name, and choose the insertion point (the centre of the object, or the next mouse click). The objects leave the drawing and the symbol appears in Resources. 2D plus 3D parts make a "hybrid" symbol. **Symbol to Group** turns a placed symbol back into ordinary objects, **Shallow Symbol to Group** only one level of it, **Symbol Edit** opens a symbol for changing; leave with Exit Group.

**Window > Resources** (Ctrl+R) is a small file browser. The drop-down at the top lists drives, the folder path and the open drawings. Double-click a folder or a drawing file to look inside. A row of five buttons shows and hides kinds of resource (symbols first). Buttons at the right change with what is listed: Run, Enter, Open, Import, Find..., New..., Rename..., Delete, Edit..., Move..., Attach....

**To use a library symbol:** browse to the library file, select the symbol, **Import**; then go to your own drawing in the drop-down, click the symbol and click **<<**; the left preview box shows the selected symbol. Then use the 2D Symbol Insertion Tool: click the place, then move to rotate and click again. If the drawing's scale is too different: "The symbol is too large to fit into the current document.  Try setting your scale to match the source document and import again."

Libraries are under `MC7Demo\ToolKit\`. Doors and windows are in `ToolKit\5_AEC\08_DR&WN\`: `COMDOR2D`, `COMDOR3D` (commercial doors), `RESDOR2D`, `RESDOR3D` (house doors, folders 2Panel, 4Panel, 6Panel, Entrance), `RESWIN2D`, `RESWIN3D` (windows: ArchTop, Awning, Casement, DblHung and more). The names carry the size: `2P1668H` is a two-panel door 1'6" by 6'8".

**New...** makes a Symbol Folder, Record Format, Command Palette, MiniPascal Command, Worksheet or Hatch.

## 10. Walls, doors, windows, floors, columns and roofs

These are "hybrid" objects: a plan in Top/Plan view and a solid in 3D views.

### Walls

The Wall tool is at the bottom right of the 2D Tools palette. **Set the layer's ±Z first** (chapter 9), or the walls have no height; a single wall's height can be changed later.

Mode bar: create walls, **Join Wall**, **Remove wall breaks/caps**; four control modes saying which line you are clicking along (back edge, centre, front edge, or an offset); settings **Wall Preferences**: **Separation** (thickness), Control Offset, Caps (None...), Type (Flat...), Auto Join (on), **Cavity Lines...**. Set Separation, click each corner and end the chain with **X**, the selection arrow's key (the help says double-click, which is not always taken). In the control mode in use at first the wall lies to one side of the line you click, outside it when you go round anticlockwise; in the centre-line mode it is centred on your clicks. Corners are mitred, each piece is a separate **Wall** (Obj Info: X, Y, ±X, more...). Double-clicking the tool gives "Create Wall".

- **Join Wall:** drag a dashed line from one wall to the other; makes T, L or X joints.
- **Remove breaks/caps:** draw a box round walls to clean them up.
- **Butt-Join** (drag from the non-bearing wall to the bearing wall) and **Y-Join** (three walls) need the AEC overlay, says the help.
- With the 3D Reshape Tool you can drag a wall's height and length, and add points to make a gable peak.

At 1:48 a 6" wall looks like a thin line in plan until you zoom in.

### Doors and windows

Place a door or window symbol from the libraries (chapter 9) **on a wall** with the 2D Symbol Insertion Tool: it sits on the wall's control line, turns to its angle and breaks the wall. Point at the wall itself, between its two lines; if Snap To Grid pulls the point elsewhere, press **A** to switch it off first. The library windows carry their own height above the floor. To take one out, drag it off the wall and the wall heals. To move one in 3D, drag its edge with the 3D Reshape Tool.

**Duplicate Symbol in Wall** places several copies: choose the symbol, choose not flipped or flipped, then in its settings the start offset (Next Click or a distance), the spacing and the number of copies, and click the wall.

### Floor, Column, Roof

- **Model > Floor...**: draw and select a closed 2D shape; **Create Floor**: Bottom Z, Thickness. The object becomes a **Floor** (a slab).
- **Model > Column...**: select a circle or other shape; **Column Preferences**: Height. Double-click the box before typing, or the column gets height 0.
- **Model > Roof...**: draw and select the roof's outline; **Create Roof**: Roof Slope as **Angle**, **Rise over Run** or **Peak Height above Axis**; Axis Z (height of the eaves line); the angle, rise and run, or peak height; Vertical, Horizontal or Double Miter and its Thickness; OK. Then the mode bar says "Drag a single line to define the roof axis.": click one end of the axis, move, click the other. It then says "Click on the side of the axis which will represent the high side of the roof.": click that side. The result is a **Roof** object (Obj Info: Axis Z, Angle, Rise, Run); its pitch can be changed with the 3D Reshape Tool between 0° and 85°.
- **Model > Wall Framer:** select walls; it works out studs, draws framing elevations and makes the worksheets "Frame TakeOff" and "Frame Wall Info".

## 11. 3D

### 3D Tools palette

| Row | Left | Right |
|---|---|---|
| 1 | Light Creation | 3D Selection |
| 2 | Walkthrough / Translate View | Flyover / Rotate View |
| 3 | Set Working Plane | 3D Reshape |
| 4 | Extruded Rectangle / 3D Polygon / Extruded Polygon | 3D Symbol Insertion / 3D Locus |
| 5 | 3D Mirror | 3D Rotate / Align Plane |

A 3D tool on a layer in plan view asks "The 3D tools are not available while the active layer is in plan projection.  Would you like to switch this layer to orthogonal projection?"

- **3D Selection:** select in 3D; five view buttons.
- **Walkthrough:** works only in perspective. In another projection it asks "This tool works only in perspective projection. Would you like to change projection to perspective?" (No / Yes Always / Yes). The drawing stays in perspective afterwards, even through View > Standard Views; View > Projection > Orthogonal goes back. Drag from the middle of the window to move forward, back, left and right; mode buttons reset to face the model, raise or lower your eye and look up or down; Shift shows only an outline while moving.
- **Translate View:** the same kind of movement in any 3D projection.
- **Flyover / Rotate View:** drag to turn the model; mode buttons choose the centre (working plane, ground plane, selected objects) and the direction; Shift shows outlines.
- **Set Working Plane:** click a face of a rendered object, or give three points.
- **3D Reshape:** one object at a time: drag the height of extrudes, the height, length and peaks of walls, symbols in walls, roof pitch.
- **3D Polygon:** click each corner, then the first one again. Obj Info shows type **3D** with a list of vertices and their X, Y, Z.
- **Extruded Rectangle:** click a corner and wait a moment for the "Set Z Height" box; type the height, OK; move and click the opposite corner. The result is a **Mesh**, so its vertices can be edited. **Extruded Polygon:** the same for a polygon, double-click to end.
- **3D Locus:** a 3D reference point.
- **3D Symbol Insertion:** places the selected symbol in a 3D view.
- **3D Mirror:** flip an object, or add a mirrored copy.
- **3D Rotate:** "Rotate Only" or "Rotate and Duplicate", each standard (drag a handle line on the object, turn, click) or by alignment to a point on another object. **Align Plane** brings a face of an object onto the working plane; it does not work with walls or roofs.

### Modelling (Model menu)

Everything here needs a selection.

- **Extrude** (Ctrl+E): select 2D shapes, "Set Z Height", type "Height (Z):", OK. Obj Info: **Extrude** with ±X, ±Y and Extr (height). Without a dialog the layer's ±Z is used; Ctrl+Shift+E asks.
- **Multiple Extrude:** two or more shapes, joined into one tapering solid (**Multiple**). Include a 2D locus to end in a point: pyramid or cone.
- **Sweep:** select a profile and a 2D locus: the profile is turned about a line through the locus parallel to the drawing's Y axis. Obj Info **Sweep**: Height, Pitch, Radius, more... (360° in 10° steps at first). Without a locus it turns about itself; it does not work on groups.
- **Add Solids, Intersect Solids:** two overlapping extrudes (or sweeps) become one **Solid**. **Subtract Solids...:** a box with "Back |< < > >| Front" steps through the objects; the one drawn thick is the one that is cut; OK. Walls cannot be used. Selecting a finished solid with other things again can give "There were objects selected which are illegal in 3D solids. They have been deselected."
- **Convert to Mesh:** an extrude becomes a **Mesh** whose vertices can be edited. **Convert to 3D Polys:** it becomes a group of 3D polygons.
- **Terrain Modeler:** New DTM..., Recalculate, Settings..., View Options..., Go to Data View, Display Area, Volumes..., Float 3D Objects, Delete..., Filter 3D Polygons...: a landscape model from survey points, described in a separate printed supplement.
- **Floor, Column, Roof, Wall Framer:** chapter 10.
- **Cut 2D Section, Cut 3D Section:** drag a line across the model to slice it; the 2D form makes a flat section.
- **Rotate to Zero:** stands a turned symbol, extrude or sweep upright again.

There are no sphere, hemisphere, cone or mesh drawing tools.

### Views

**View > Standard Views:** Top/Plan (Ctrl+5, the drafting view), Top, Front, Right, Bottom, Back, Left, Right Isometric, Left Isometric, Right Rear Iso, Left Rear Iso, and four lower isometric views.

**View > Projection:** Top/Plan, Orthogonal, Perspective, Oblique Cavalier 45 or 30, Cabinet 45 or 30.

**View > Perspective:** Set Perspective... (a number, 9.76 at first), Narrow, Normal, Wide.

**View > Set 3D View** (Ctrl+0): choose a camera on the plan. The mode bar says "Draw the view line starting at the viewer location." Draw the line from where you stand to what you look at. **Set 3D View**: Viewer Height, Look Toward Height, Perspective (Current Setting...). OK shows that view.

**View > Rotate 3D View...:** turn the view by typed angles or in steps, with a preview.

**Working planes:** View > Move Working Plane... (X, Y, Z or I, J, K offsets) and Rotate Working Plane... (axis and angle) are grey in plan view. **Window > Working Planes** opens the palette "WP": a list with "Ground Plane" in it, arrow buttons, Add, Delete, Rename and three mode buttons. Add saves the current plane, double-click goes back to one, and the last ten are remembered.

### Rendering and light

**View > Rendering:**

| Setting | What you see |
|---|---|
| Wireframe | all edges |
| Quick | fast surfaces, grey sides |
| Solid | white surfaces, hidden parts removed |
| Shaded Solid | white and grey by face |
| Shaded - No Lines | grey faces only; white faces vanish on the white paper |
| Final Shaded Solid | like Shaded Solid |
| Final Hidden Line | lines only, hidden ones removed |
| Dashed Hidden Line | hidden lines dashed |

The shading is in flat greys and fill colours; there are no textures. Rendering belongs to the layer. Go back to Wireframe before heavy editing.

**Lights.** The **Light Creation** tool makes a directional, point or spot light (three mode buttons). A click brings up **Light Preferences**: all lights On / Off, Brightness (75 %), Color, Cast Shadows; for point lights a distance falloff; for spots Spread (30°), Beam (15°), distance and angle falloff. A selected light shows in Obj Info as **Light** with On/Off, Brightness, Color, Cast Shadows, its position and kind.

**View > Lighting > Set Layer Ambient...** ("Set Ambient Light"): On/Off, Brightness (25 %), Color, for the active layer.

**View > Lighting > Set Sun Position...:** Latitude (39° N), Longitude (77° E/W), Time Zone Meridian ("Eastern 75° W"), Page North (the top of the page is north), Month, Day, Time with AM/PM, Daylight Savings; it shows Azimuth, Elevation and True Solar Time. OK puts a **light object** for the sun into the drawing, selected (Obj Info: Light, On/Off, Brightness, Color).

Lighting is seen only in a rendered view.

## 12. Records and worksheets

A **record format** is a set of named fields that you attach to objects; a **worksheet** is a spreadsheet inside the drawing that can also list objects and add up their fields.

### Making and filling a record

1. Window > Resources > **New...** ("Resource Types"), choose **Record Format**, Create.
2. **Create Record Format:** type the name. **New...** for each field (**Edit Field**): Name; Type: Integer, Boolean, Text, Number; Default. **Format...** ("Number Format") for numbers: General, Boolean, Fractional (round to 1/n), Angle, Dimension, Decimal (places, commas), Scientific, Date; Leader and Trailer text (such as `$`). Edit..., Remove, Up, Down change the list. OK.
3. Select an object; in **Obj Info > Data** tick the format. It is attached at once and the fields show their defaults.
4. Click a field, click the box below, type, press Tab.

The default record for new objects and records on symbols are set in the same places. **Organize > Link Text to Record** ties a text inside a symbol to one of its record fields, so each copy shows its own label.

### A database worksheet

**Organize > Create Database Worksheet**: Title; List all **Objects with a record** or **Symbols**; the record format; move the wanted columns into **Worksheet Columns** (Add >, Add All >, < Remove, Up, Down); **Summarize items with the same** (a field); **Options...**: New worksheet or Append to existing, Search in symbols. OK.

The worksheet opens in a small window; drag its lower right corner. Row 1 holds the headings. The row marked with a diamond is the **database row**: it shows the number of objects under a text column and the sum under a number column, and under it one sub-row (2.1, 2.2...) for each object. For example two panels costing 12.5 and 20 show 2 and 32.5. The line under the menu bar shows the cell's address and contents. The sheet is then listed in Resources with an **Open** button and an **On Dwg** tick box, which puts it on the drawing.

The **worksheet menu** (the arrow button at the top left): Recalculate, Paste Criteria..., Paste Function..., Database Headers, Number..., Alignment..., Border..., Column Width..., Preferences..., Insert..., Delete..., Print Setup... and Print... (grey). Click a row number for **Spreadsheet** or **Database** (changes the row's type), **Set Criteria...**, **Edit Criteria**, **Select Data Items**. Click a column letter to select the column.

A plain worksheet: Resources > New... > Worksheet (**Create Worksheet**: name, rows, columns).

### Formulas and criteria

A cell formula begins with `=`; cells are addressed as A1, B2. Operators: `+ - * / ^` (or `**`), `= <> < <= > >=`, and `:` or `..` for a range of cells.

Functions: `Sum`, `Average`, `Min`, `Max`, `If(test, ifTrue, ifFalse)`, `Int`, `Round`, `Sqrt`, `Exp`, `Ln`, `Log`, `Sin`, `Cos`, `Tan`, `Asin`, `Acos`, `Atan`, `Deg2Rad`, `Rad2Deg`; and functions that measure drawing objects picked by *criteria*: `Count`, `Area`, `Perim`, `Length`, `Width`, `Height`, `Angle`, `XCenter`, `YCenter`, `LeftBound`, `RightBound`, `TopBound`, `BotBound`.

Criteria codes: `N` object name, `C` class, `L` layer, `FP` fill pattern, `LW` line weight, `LS` line style, `T` object type, `S` symbol name, `Sel` selected, `R` record, `PP` pen pattern, `FF` fill foreground. The **Paste Criteria** dialog writes them for you; a database row's **Set Criteria...** uses the same codes to choose which objects it lists.

**Warning:** under Wine, typing a formula into a cell and pressing Return left the program unresponsive both times it was done, and it had to be closed. With nothing savable, that loses the drawing.

## 13. MiniPascal

MiniCAD has its own Pascal-like language. It can draw and change almost anything, including 3D.

### Ways to run it

- **From a text file** (works in the demo): write a program in any editor, save it as `.txt`, then **File > Import > Import Text Format** and pick it. It runs at once. This is also the quickest way to build a 3D model.
- **A command stored in the drawing:** Window > Resources > New..., choose **MiniPascal Command**, Create. In a drawing with no command palette it asks "Name this palette:" and then "Name this command:" (`command` is offered). The **MiniPascal Editor** opens: a text box "Edit Commands:" (Return starts a new line) and the buttons **Procedures**, **Criteria**, **Tool/Attr**, **Functions**, **Get Text**, **View Errors**, **Cancel**, **OK**. Under Wine a quick click on OK can be ignored: hold the mouse button for half a second. Resources then shows the palette as a folder holding the command; there is no Run button there, and double-clicking the command opens the editor again. To run it, open its command palette with Window > Commands and double-click it.
- **Organize > Custom Selection...**, **Custom Visibility...** and **Custom Tool/Attribute...** write macros for you: a command (select or show or hide), Execute Command or Create Command Macro, and a Criteria dialog.

A file has the form `PROCEDURE Name; [VAR ...;] BEGIN ... END; RUN(Name);`.

On a mistake you get "A MiniPascal error has occurred.  Refer to the file \"Error Output\" for a further explanation." The file is `ErrorOut.txt` in the program folder, with the line number, a caret and a message such as "{ Error: Identifier not declared. }". One bad line and nothing is drawn.

Plain numbers are in the drawing's units (inches by default, real-world size).

### Three programs that ran

A 2" square extruded 1":

    PROCEDURE BoxTest;
    BEGIN
      BeginXtrd(0,1);
        Rect(-1,1,1,-1);
      EndXtrd;
    END;
    RUN(BoxTest);

A 16' x 12' room with 8' walls 6" thick and a floor slab, at 1:48 (`SetZVals` must come before the walls):

    PROCEDURE Walls48;
    BEGIN
      SetScale(48);
      SetZVals(0,96);
      SetWallWidth(6);
      Wall(-96,-72,96,-72);
      Wall(96,-72,96,72);
      Wall(96,72,-96,72);
      Wall(-96,72,-96,-72);
      BeginFloor(6);
        Rect(-99,75,99,-75);
      EndGroup;
    END;
    RUN(Walls48);

A small model with a symbol, a named layer, walls, a floor and a 3D triangle:

    PROCEDURE House;
    BEGIN
      BeginSym('OurWindow');
        BeginXtrd(0,0.6); Rect(-0.4,0.1,0.4,-0.1); EndXtrd;
      EndSym;
      Layer('Walls'); SetZVals(0,1.5); SetWallWidth(0.2);
      Wall(-2,-1.5,2,-1.5);  Wall(2,-1.5,2,1.5);
      Wall(2,1.5,-2,1.5);    Wall(-2,1.5,-2,-1.5);
      BeginFloor(0.2); Rect(-2.5,2,2.5,-2); EndGroup;
      Poly3D(2.5,0,0, 3.5,0,0, 3,0,1.5);
    END;
    RUN(House);

Two calls written as the program's reference gives them were refused by the demo: `AddSymToWall(h,'OurWindow',1,0.5)` (with `h := LNewObj`: "Invalid parameter.") and `BeginRoof(-2,-1.5,2,-1.5,0,0,1,3,0.1,1,0)` ("Incorrect symbol after statement.").

Some signatures from the program's built-in reference:

    Rect(X1,Y1,X2,Y2: REAL);                 top-left and bottom-right corners
    Wall(X1,Y1,X2,Y2: REAL);
    Poly3D(X1,Y1,Z1, ..., Xn,Yn,Zn: REAL);
    Layer(LayerName: STRING);                makes it active, creating it if needed
    BeginSym(SymbolName: STRING); ... EndSym;
    BeginXtrd(StartDistance, EndDistance: REAL); ... EndXtrd;
    BeginFloor(Thickness: REAL); ... EndGroup;
    SetScale(ActualSize: REAL);              48 = 1:48
    SetZVals(BaseZ, DeltaZ: REAL);
    SetWallWidth(Width: REAL);

### Routine names by group

The program's resource file (`MINICAD.RSR`) holds a reference to about 400 routines; the help has no such list. The grouping here follows its order.

**Menus and selection** (5)
DoMenu, DSelectAll, SelectAll, SetSelect, SetDSelect

**2D objects and dimensions** (24)
Arc, ArcTo, CurveThrough, CurveTo, DimArcText, DimText, AngularDim, CircularDim, LinearDim, EndObject, Layer,
LayerReference, Line, LineTo, Locus, Locus3D, Move, MoveTo, Oval, PenLoc, Poly, Poly3D, Rect, RRect

**Groups, worksheets, symbols, folders, text** (14)
BeginGroup, UnGroup, SprdSheet, SprdAlign, SprdBorder, SprdFormat, SprdWidth, LoadCell, BeginSym, SymLocus, Symbol,
BeginFolder, TextOrigin, BeginText

**3D objects** (8)
BeginMesh, BeginXtrd, BeginMXtrd, BeginSweep, BeginPoly, BeginRoof, BeginFloor, AddPoint

**Walls** (7)
Wall, WallTo, BreakWall, WallPeak, WallCap, AddCavity, ClearCavities

**Arrows, fill, pen, names, visibility, text style** (31)
ArrowHead, ArrowSize, ClosePoly, OpenPoly, CopyMode, NameObject, NameClass, FillPat, FillFore, FillBack, PenFore,
PenBack, LckObjs, UnLckObjs, PenPat, PenSize, PushAttrs, PopAttrs, Smooth, ShowLayer, HideLayer, GrayLayer,
ShowClass, HideClass, TextFace, TextFlip, TextFont, TextJust, TextRotate, TextSize, TextSpace

**Drawing settings and units** (28)
GetUnits, SingleTolerance, DoubleTolerance, DoubleFixedTolerance, LimitTolerance, AddDashStyle, Absolute, Relative,
AngleVar, DoubLines, DrwSize, GridLines, Marker, PenGrid, Redraw, SetOrigin, SetScale, Snap, SetUnits, Units,
SetTool, SetConstrain, SetActSymbol, SetZVals, SetZoom, SetVCenter, SetWallWidth, SetLScale

**Editing and moving** (13)
DeleteObjs, Duplicate, FlipHor, FlipVer, Forward, Backward, MoveFront, MoveBack, MoveObjs, Move3D, Rotate,
Rotate3D, Scale

**Views, date, waiting, colour** (11)
DelClass, DelName, VSave, VRestore, VDelete, SysBeep, FndError, Date, Wait, ColorIndexToRGB, RGBToColorIndex

**Dialogs** (26)
AngDialog, DistDialog, IntDialog, PtDialog, RealDialog, StrDialog, YNDialog, AlrtDialog, AngDialog3D, PtDialog3D,
DidCancel, BeginDialog, EndDialog, AddButton, AddField, GetDialog, ClrDialog, DialogEvent, GetField, SetField,
SelField, SetItem, ItemSel, ValidNumStr, ValidAngStr, GetScreen

**Files and running** (13)
Open, GetFile, Read, ReadLn, EOF, EOLN, Rewrite, PutFile, Append, Close, Write, WriteLn, Run

**Loops, cells, measuring objects** (23)
ForEachObject, CellString, CellValue, Angle, Area, Count, Height, Length, ObjectType, Perim, SelectObjs,
DSelectObjs, Width, XCenter, YCenter, LeftBound, TopBound, RightBound, BotBound, GetFont, GetSize, GetStyle,
GetLVis

**Maths, strings, geometry** (32)
Trunc, Round, Abs, Sqr, Sin, Cos, Exp, Ln, Sqrt, ArcTan, ArcSin, ArcCos, Rad2Deg, Deg2Rad, Ord, Chr, Len, Pos,
Concat, Copy, Delete, Insert, Str2Num, Num2Str, Num2StrF, UprString, PtInPoly, Distance, PtInRect, UnionRect,
EqualRect, EqualPt

**Finding objects (handles)** (21)
FObject, LObject, FActLayer, FSActLayer, LSActLayer, ActSSheet, GetObject, FLayer, LLayer, ActLayer, FSObject,
GetLayer, FSymDef, FInGroup, FIn3D, FInSymDef, FInLayer, FInFolder, PickObject, LNewObj, ActSymDef

**Reading object properties** (34)
GetType, GetName, GetClass, GetBBox, GetFillFore, GetFillBack, GetFPat, GetLW, GetLS, GetPenFore, GetPenBack,
GetTextJust, Selected, GetText, GetSegPt1, GetSegPt2, HasDim, GetDimText, GetSymName, GetSymRot, GetLocPt,
GetRRDiam, GetArc, GetVertNum, GetPolyPt, Get3DCntr, Get3DInfo, SprdSize, CellHasNum, CellHasStr, GetCellStr,
GetCellNum, GetCWidth, GetCAlign

**Layers, document, defaults** (34)
HArea, HPerim, HLength, HWidth, HHeight, HAngle, HCenter, WallWidth, WallHeight, GetLName, NumObj, NumSObjs,
GetLScale, GetSDName, GetFName, NumLayers, SymDefNum, NameNum, NameList, ActiveClass, ClassNum, ClassList, GetCVis,
GetOrigin, FMarker, FFillPat, FPenSize, FPenPat, FPenFore, FPenBack, FFillFore, FFillBack, GetWallWidth, GetPref

**Changing objects** (34)
SetName, SetClass, SetFPat, SetLW, SetLS, SetBBox, SetPenFore, SetPenBack, SetFillFore, SetFillBack, SetSegPt1,
SetSegPt2, SetPolyPt, SetArc, Set3DRot, Set3DInfo, Move3DObj, SelectSS, CloseSS, SetText, SetTextFont,
SetTextStyle, SetTextSize, SetTextJust, HMove, HRotate, HWallWidth, HWallHeight, AddSymToWall, AddWallPeak,
DeleteWallSym, DelObject, SetView, SetCursor

**Walking lists, vectors** (21)
NextLayer, PrevLayer, NextObj, PrevObj, NextSObj, PrevSObj, NextDObj, PrevDObj, NextSymDef, PrevSymDef, Norm, Perp,
Vec2Ang, Ang2Vec, UnitVec, Comp, AngBVec, GetRect, GetLine, GetPt, GetPtL

**Keyboard, mouse, records** (18)
GetKeyDown, MouseDown, KeyDown, AutoKey, GetMouse, Option, CapsLock, Shift, Command, NewField, SetRecord,
SetRField, Eval, EvalStr, NumRecords, NumFields, GetRecord, GetFldName

## 14. Every menu

Grey items light up when something suitable is selected. "Ch." points to the chapter with the details.

### File

| Command | What it does |
|---|---|
| New... (Ctrl+N) | a new, empty drawing `Untitled2.mcd` at once |
| Open... (Ctrl+O) | Windows file box "Open MiniCad File" (`.mcd` drawings, `.sta` stationery, `.bpt`) |
| Recover... (Ctrl+Shift+O) | recovers a damaged file; not on the demo's menu |
| Close (Ctrl+W) | closes the drawing |
| Save, Save As..., Save As Stationery..., Revert To Saved | grey in the demo |
| Overlays > | switch menu and tool set (chapter 5) |
| Import > | DXF/DWG, Metafile, Metafile as Picture, PICT, PICT as Picture, EPSF, Text Format, Worksheet (chapter 16) |
| Export > | all grey |
| Print Setup... | printer and paper |
| Print... (Ctrl+P) | grey |
| Document Preferences..., MiniCad Preferences... | chapter 16 |
| Recent files | the last four |
| Exit (Ctrl+Q) | quits |

### Edit

Undo (Ctrl+Z) · Cut (Ctrl+X) · Copy (Ctrl+C) · Paste (Ctrl+V) · Paste In Place · Paste As Picture · Clear · Purge Unused Objects... · Edit Attributes > (Arrow Heads..., Color Palette..., Dash Styles..., Line Thickness..., Patterns...; ch. 7) · Duplicate (Ctrl+D) · Duplicate Array... · Select All (Ctrl+A) · Smoothing > · Lock · Unlock. Ch. 8.

### Tool

Move > (Move..., Move 3D..., Nudge) · Send > · Align > · Rotate > · Scale Objects... · Hatch... · Join (Ctrl+J) · Trim (Ctrl+T) · Add Surface · Clip Surface · Intersect Surface · Convert to Lines · Convert to Polygons · Combine Into Surface · TrueType To Polyline · Trace Bitmap... · Engineering Properties... · Structural Shapes... · Cam Construction.... Ch. 8.

### Organize

| Command | What it does |
|---|---|
| Layers... | the layer list and settings (ch. 9) |
| Layer Options > | how other layers show (ch. 9) |
| Align Layer Views | same view on all layers |
| Group (Ctrl+G), Ungroup (Ctrl+U) | make or break a group; Obj Info calls it "Group" |
| Edit Group (Ctrl+[), Exit Group (Ctrl+]), Top Level | work inside a group and leave it; Top Level leaves all nesting |
| Classes... | ch. 9 |
| Create Symbol..., Symbol to Group, Symbol Edit... | ch. 9 |
| Link Text to Record | ch. 12 |
| Create Database Worksheet | ch. 12 |
| Custom Selection..., Custom Tool/Attribute..., Custom Visibility... | macro builders (ch. 13) |

### Page

Scale... · Units... · Drawing Size... · Set Grid... (Ctrl+8) · Set Origin... (Ctrl+9) · Grid Creator (draws a grid of lines as objects) · Guides > (turns objects into guide lines and handles them) · ViewBar > (Normal Scale Ctrl+3, Fit to Window Ctrl+4, Fit To Objects Ctrl+6, Save Sheet...) · Tablet (digitizing tablet). Ch. 5.

### Text

Font > (the computer's installed fonts) · Size > (Set Size..., 6, 9, 10, **12**, 14, 18, 20, 24, 28, 36, 48, 72, 96, 144) · Style > (Plain Text, Bold, Italic, Underline) · Left, Center, Right · Single Space, 1-1/2 Space, Double Space, Other... · lower case, UPPER CASE, Title Caps.

### Model

Add Solids · Subtract Solids... · Intersect Solids · Extrude (Ctrl+E) · Multiple Extrude · Sweep · Convert to Mesh · Convert to 3D Polys · Terrain Modeler > · Floor... · Column... · Roof... · Wall Framer · Cut 2D Section · Cut 3D Section · Rotate to Zero. Ch. 10 and 11.

### View

Standard Views > · Projection > · Rendering > · Perspective > · Lighting > (Set Layer Ambient..., Set Sun Position...) · Create Layer Link... · Move Working Plane... · Rotate Working Plane... · Set 3D View (Ctrl+0) · Rotate 3D View.... Ch. 11.

### Window

Tools > (2D Tools, 3D Tools, Dimensioning) · Constraints · Attributes · Object Info (Ctrl+I) · Working Planes · Resources (Ctrl+R) · Tile · Cascade · Arrange Icons · Close All (a demo message) · Use Full Screen · the open drawings.

### Help

Contents... · Keys... · How to Use Help... · About MiniCad.... The help (`MINICAD.HLP`) has some 650 topics on every tool and command.

## 15. Keyboard shortcuts


| Keys | Action | Keys | Action |
|---|---|---|---|
| Ctrl+1 / Ctrl+Shift+1 | zoom in / out by 2 | Ctrl+J / Ctrl+Shift+J | Join / Join and Fillet |
| Ctrl+2 / Ctrl+Shift+2 | zoom in / out by 4 | Ctrl+L | Rotate Left 90° |
| Ctrl+3 / Ctrl+4 | Normal Scale / Fit To Window | Ctrl+M / Ctrl+Shift+M | Move / Move 3D |
| Ctrl+6 | Fit To Objects | Ctrl+N / Ctrl+O | New / Open |
| Ctrl+7 | Snap To Locus | Ctrl+P / Ctrl+S | Print / Save (grey) |
| Ctrl+8 / Ctrl+9 | Set Grid / Set Origin | Ctrl+Q / Ctrl+W | Quit / Close |
| Ctrl+Shift+9 | Shift Drawing | Ctrl+T | Trim |
| Ctrl+A | Select All | Ctrl+U | Ungroup |
| Ctrl+B / Ctrl+F | Send to Back / Front | Ctrl+V / Ctrl+Shift+V | Paste / Paste in Place |
| Ctrl+C / Ctrl+X | Copy / Cut | Ctrl+Z | Undo |
| Ctrl+D / Ctrl+Shift+D | Duplicate / Duplicate Array | Ctrl+0 | Set 3D View |
| Ctrl+E / Ctrl+Shift+E | Extrude / Extrude by dialog | Ctrl+I / Ctrl+R | Object Info / Resources |
| Ctrl+G | Group | | |

**Tools, without Ctrl:** X selection arrow, Z pan, C zoom in, V zoom out, 1 text, 2 lines, 3 arcs, 4 rectangles, 5 polyline and freehand, 6 ellipse, 7 fillet and chamfer, 8 polygons, 9 wall, 0 symbol and locus, - reshape and clip, = rotate and mirror. **Dimensioning:** N constrained, M unconstrained, comma circular, period angular. **Constraints:** A grid, D distance, E parallel, F perpendicular, G symmetrical, Q objects, R angle, S surface, T tangent, W intersection, Y screen hints. **Mode bar:** U, I, O for the first three groups of buttons, P, [ and ] for the fourth to sixth.

A number typed while no box is active therefore switches tools.

**In the Layers Setup dialog**, Ctrl with: A activate, N new, R remove, S scale, C or K colours, T to top, B to bottom, D down one, I invisible, M or U normal.

## 16. Files, importing and preferences

### Files

| File | What it is |
|---|---|
| `.mcd` | a MiniCAD drawing; the library files under `ToolKit\` are drawings too |
| `.sta` | stationery (template) |
| `.OVL` in `Overlays\` | a set of menus and palettes |
| `MINICAD.HLP`, `MINICAD.RSR` | help; program resources |
| `ErrorOut.txt` | the last MiniPascal error |

**Open** reads drawings, including the samples on the disc. The help says MiniCAD 7 opens drawings from earlier versions, and that older versions cannot read version 7 drawings except ones exported as "MiniCad 6" (grey in the demo).

### Importing

**File > Import > DXF/DWG** (file box "Import AutoCAD File"): then **DXF Import Options**: "Try to center drawing on page", "Try to convert 3D objects to 2D" (both on). A drawing not made in feet and inches asks "Do you want to convert the file to Feet and Inches or cancel?" Choose Convert: one drawing unit becomes one inch.

- **DXF R12** (ASCII): lines, circles, arcs and text arrive with their layers and colours.
- **DWG R12** (AC1009): lines, circle, arc, rectangle, point (as a locus), ellipse, polyline and text arrive. A dimension in such a file did not show.
- **DWG from AutoCAD 2000** (AC1015) is refused: "An error was encountered while importing the DXF/DWG file.  Can not continue. (AD:8, Unsupported AutoCAD version)". The help gives release 13 as the newest supported.

**Text Format** runs a MiniPascal program (chapter 13). **Metafile**, **PICT** (as objects or as a picture), **EPSF** and **Worksheet** are also offered.

### Preferences

**File > MiniCad Preferences...** has tabs Edit, Display, Session and 3D. On **Edit**: Click Drag Drawing (off), Screen Hints (on), Use Floating Datum (on), Eight Selection Handles (off), Offset Duplications (on), Snap To Loci (off), Full Screen Cursor (off), Constrain Angle (0°), Snap Radius (6 pixels), 2D Conversion Res (Low), Dimension Standard (Arch, Custom...). A description box explains the item under the pointer.

**File > Document Preferences...** has tabs Display (Black And White Only, Use Layer Colors) and Render.

## 17. Traps

- **Nothing can be saved.** Closing with OK discards the drawing.
- Crash at start on a machine with much memory (chapter 2). The "Initialization Error" printer box at every start and New is harmless.
- **Scale before symbols:** library symbols are refused in a 1:1 drawing.
- **Layer height before walls:** with ±Z 0 walls are flat.
- A library symbol must be imported, then selected with **<<**, before it can be placed.
- Tools are click, move, click. Finish a shape before going to a menu or palette, or the drawing scrolls away.
- Click or double-click a dialog box before typing; Escape does nothing in dialogs.
- End a wall chain with **X**. A double-click is not always taken, and a second double-click where a chain had already ended crashed the program (under Wine).
- A door or window placed beside a wall, or only on its face, leaves the wall unbroken: point between the wall's two lines, with Snap To Grid off (**A**) if need be.
- Ctrl+6 (Fit To Objects) zooms to the selected object if one is selected.
- A floor drawn over walls hides door swings in plan: send it to the back (Ctrl+B).
- If Ctrl+A or Delete seem to do nothing, the keys are going to a box in the data bar: click in the drawing.
- Undo has one level. It did not take back a solid operation after the rendering had been changed: keep the originals if you may need them.
- An Offset copy covers the original.
- Objects on inactive layers are pale or hidden (Layer Options), and cannot be edited unless "Show/Snap/Modify Others" is chosen.
- A missing command may belong to another overlay.
- Under Wine: choosing the Fancy Door tool ended the program with a Visual C++ "Runtime Error"; so did a click after using Extend without a selection; typing a worksheet formula left the program unresponsive; dragging a floating palette by its title bar once did the same.
