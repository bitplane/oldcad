# Using ArchiCAD 6.0 R2 demo (Windows, 1998)

[![A honey house](pictures/archicad-6-demo.png)](https://youtu.be/ldXQEAFz848)

ArchiCAD is the architectural modelling program by Graphisoft. You draw walls, slabs, roofs, windows and rooms on a floor plan, and the same elements make the 3D model, the sections, the renderings and the quantity lists. This manual is for the **6.0 R2 demonstration version for Windows** ("ArchiCAD 6.0 for TeamWork", copyright 1984-1998 Graphisoft). The disc also installs **PlotMaker** (layouts for printing) and the parts library.

Version 6.0 differs from 5.0 in its menus, several shortcut keys and tools, so a 5.0 manual will mislead you in places.

There's a [film of drawing a honey house](https://youtu.be/ldXQEAFz848) in it.

## Read this first: what the demo refuses

At start a window titled "Demo version" says:

> "Welcome to ArchiCAD! This ArchiCAD 6.0 Training Software allows you to learn and explore all of ArchiCAD's features without using one of your key-protected sites. Only the Print, Plot, Cut, Copy and Save functions have been disabled." / "This software is intended for use by your company only and should be copied on all computers used for learning ArchiCAD."

In practice:

- **Save**, **Save as...**, **Save Special**, **Plot...**, **Print...** and **Open Recent Documents** are grey in the File menu. Ctrl+S does nothing. **Cut** and **Copy** are grey in the Edit menu.
- When you close a changed project (for example with Ctrl+N), it asks `Save changes to the Project "Untitled" before closing ?` **Yes** even opens a save dialog, "Save Plan as ArchiCAD Solo Project File" (.PLN). **Pressing Save there writes no file and shows no message, and your drawing is gone.** Choose **Cancel** in that dialog to keep the project on screen.
- So finish your session, or take screen pictures, before you close. The demo opens and imports files, but your own work cannot be kept.

No serial number or hardware key is needed.

## Running it today

The demo runs under Wine on Linux (tested with Wine 11.0) with no special settings. Run `setup.exe`, choose **Custom** (ArchiCAD 6.0, PlotMaker, Library, Digitizers, Plotters, Add-Ons and the Explorer extension are all ticked), give PlotMaker any name and company when it asks, and finish. It installs to `C:\ArchiCAD 6.0 Demo`, with `ArchiCAD.exe` and `PlotMaker.exe`.

## Starting

1. The "Demo version" window: **OK** (or **Quit**).
2. "Choose Action": a name field (filled with your Windows user name), **Create a New Project**, **Open** (grey), **Open an Existing Document**, and the box "Don't display this dialog the next time". Choose Create a New Project, **OK**.
3. If you see only a grey area and no plan window, click the **Full Screen** icon on the toolbar (or press Ctrl+\) and press it again, then maximise the small plan window "Untitled / 1. Story".

A new project starts in **feet and inches**, at scale 1:96 (1/8" = 1'-0"), with the grid on and the Wall tool chosen.

## The screen

- **Menu bar:** File, Edit, Tools, Options, Image, Calculate, Display, Window, Help.
- **Toolbar** under it: icons for common commands (new in 6.0).
- **Plan window**, titled with project and story. At its bottom left are the scale, the zoom percentage, **QuickViews**, and icons for zoom in, zoom out, pan, fit and previous/next view.
- **Status bar:** the prompt at the left says what the program waits for. **Read it.** Free disk space and memory are at the right.
- **Floating palettes** (show and hide them from Window > Floating Palettes):
  - **Toolbox:** the tools.
  - **Info Box:** "Default Settings" or "Selection Settings", with the main settings of the current tool or selected element (geometry method, fill, heights, layer and so on).
  - **Coordinates:** x, y, distance r, angle a, height z. The **Δ** buttons switch to values measured from the last point.
  - **Control Box:** drawing aids, **OK** and **Cancel**.
  - **QuickViews** (new in 6.0): tabs Stories, Sections/Elevations, QuickViews; Current View, Home, Go.
  - **3D Navigation** (with the 3D window).

The palettes can lie on top of one another, so that the Info Box seems to be missing: drag the top one away by its left edge.

**While an element or a selection rectangle is half drawn, the File, Edit, Image and Calculate menus turn grey.** Press **Cancel** in the Control Box.

## The toolbox

Two columns, top to bottom. Hover over a button to see its name; some icons are blank until you do. A small black triangle marks a button that holds several tools: **hold the mouse button down on it** and release on the one you want.

| Left | Right |
|---|---|
| Arrow (select) | Marquee |
| Wall | Column |
| Window / Door | Object / Lamp |
| Slab | Roof |
| Mesh | |
| Dimension (Linear, Radial, Level, Elevation, Angle) | Text / Label |
| Zone | Fill |
| Line / Arc-circle / Spline | (blank) |
| Section/Elevation | Camera |

There is no beam, stair or detail tool, and no StairMaker add-on.

**How the settings work:** choose a tool, then press **Ctrl+T** (or Edit > *Tool* Settings) to set what new elements will be like. Select elements first and Ctrl+T changes those instead.

## Units, scale and zoom

Do this first for metric work.

1. **Options > Preferences** (choose an item in the submenu; one dialog opens with a page list at the top: Units, Dimensions, Mouse Constraints, Remote Elements, Imaging and Listing, Data Safety, Miscellaneous).
2. On the **Dimensions** page set **Standard** to **Plain Meter**. This sets dimension and area units to metres. Areas are set separately from lengths: the last of the eight icons, **Area Calculations**, starts as "decimal feet".
3. On the **Units** page set **Length Unit** to **meter**. This controls only what you type and read in coordinates and dialogs.
4. **Options > Floor Plan Scale...**: "Drawing Scale", a list and a "1:" box. Type 100 for 1:100.
5. **Display > Actual Size** shows the plan at 100%.

## Drawing by numbers

The **Δ** buttons in the Coordinates palette are **off at the start**, so typed x and y are measured from the project origin. Press the Δ button left of the x and y boxes to measure from the last point instead. Then: click a first point, press **x**, type the value, press **y**, type the value, press **Enter**. Ctrl+Z undoes the last step.

## A first house, from an empty plan

An 8 x 6 m room with a window, a door, a zone that reports its area, a roof, and a rendering. Set up the units first (previous chapter: Standard **Plain Meter**, Length Unit **meter**, scale 1:100, Display > Actual Size).

1. **Walls.** Choose the Wall tool and press Ctrl+T. Set height **3** and thickness **0.25** (the bottom box), **OK**. In the Info Box hold the **Geometry Methods** button (third from the left) and pick the **rectangle** (third in the top row). The prompt reads "Enter First Corner of Rectangle Wall." The **Δ** button left of the x and y boxes must be in (the boxes then read Δx, Δy). If they already do, leave it: a second click turns it off. Click the lower left corner, press **x**, type 8, press **y**, type 6, **Enter**. The 8 x 6 m is the outside size.
2. **Window.** Choose Window/Door, Ctrl+T: width **1.5**, height **1.2**, sill **0.9** (the head height becomes 2.100), **OK**. "Click on a Wall to Place Window Centerpoint.": click the outer face of the upper wall, then click outside the house to say which side is out.
3. **Door.** Hold the Window/Door button and release on the door. Ctrl+T: width **0.9**, height **2**, **OK**. "Click on a Wall to Place Door Centerpoint.": click the outer face of the lower wall, then "Click at one of two Door Reveal Orientations.": click inside the room, where the leaf should swing.
4. **Zone (the room).** Choose Zone, Ctrl+T: **Zone Name** "Living Room", **Zone Height** 3; in the list below click the **Show Area** row and tick the box at its right end; **OK**. "Click into an Area enclosed by Walls to designate a Zone.": click inside the room, then click where the stamp should go ("Enter Zone Text Position."). The room is tinted and stamped.
5. **The area in square metres.** **Calculate > Create Zone List > Basic** opens the window "*name* / Zones" with one row per room. Maximise it (or scroll right) to reach the columns "Zone Floor Level", "Zone Height" and **"Measured Area"**: here 41.250, the inside of 7.5 x 5.5 m, with a total below. Ctrl+2 returns to the floor plan. With Show Area ticked the stamp on the plan reads "A: 41.250 m2" as well.
6. **Roof.** Choose the Roof tool and press Ctrl+T. The box "to Story 1" (the height of the roof's foot) is already selected: type **3** ("to Project Zero" follows), **OK**. In the Info Box hold the **Geometry Methods** button: the flyout has the single-plane methods (polygon, rectangle, rotated rectangle) in the top row, and **multi-plane**, dome and barrel vault below. Release on the first of the bottom row. "Enter First Node of PolyRoof Polygon.": click the four outer corners in turn and the first one again. In "PolyRoof Settings" press **OK**: a hip roof. (A prompt "Enter First Node of Roof." means the single-plane method is still chosen: pick again. "MISSING" in the Info Box's layer button means you must choose a layer first.)
7. **3D.** **Ctrl+3** opens the 3D window. Maximise it; Ctrl+' fits the model. Change the view with Image > 3D Projection Settings.
8. **Rendering.** **Image > PhotoRender Projection** (F10) makes the picture in a new window "*name* / Picture # 1". It is small (a few hundred pixels across); set a larger size in Image > PhotoRendering Settings > Image Size & Background. It cannot be saved or printed.

## Menus and keys

### File
| Command | Keys | What it does |
|---|---|---|
| New | Ctrl+N | New project (asks about the changed one; see the warning above) |
| Open... | Ctrl+O | Open a project or import a file (see *Opening and importing files*) |
| Merge... | | Add another file's contents |
| Close | Ctrl+W | Close the window |
| Save, Save as..., Save Special | Ctrl+S, Ctrl+Shift+S | **Grey** |
| Project Info... | | Project data |
| New Library Part > | | Object, Window, Door, Lamp, Zone Stamp, GDL Script, Macro Object, Properties (see *GDL*) |
| Open Library Part... | Ctrl+Shift+O | Open a part in the part editor |
| Load Libraries... | | Choose library folders |
| Digitizer Setup..., Turn Digitizer On | | Tablet input |
| Plot Setup..., Page Setup... | Ctrl+Shift+P (page) | Plotter and paper settings |
| Plot..., Print... | Ctrl+P (print) | **Grey** |
| Open Recent Documents | | **Grey** |
| Exit | Ctrl+Q | Quit |

### Edit
| Command | Keys |
|---|---|
| Undo / Redo | Ctrl+Z / Ctrl+Shift+Z |
| Repeat *tool* Settings | Ctrl+B |
| Cut, Copy (**grey**) / Paste / Clear | Ctrl+X, Ctrl+C / Ctrl+V |
| Select All / Find & Select... | Ctrl+A / Ctrl+Shift+A |
| Stretch / Resize... | Ctrl+H / Ctrl+K |
| Split / Adjust | Ctrl+F / Ctrl+- |
| Click Wall to Split... / Click to Trim... / Trim to Roof... | Ctrl+Shift+F / Ctrl+Shift+0 / Ctrl+0 |
| Drag / Rotate / Mirror | Ctrl+D / Ctrl+E / Ctrl+M |
| Drag / Rotate / Mirror a Copy | Ctrl+Shift+D / Ctrl+Shift+E / Ctrl+Shift+M |
| Elevate... / Multiply... | Ctrl+9 / Ctrl+U |
| Edit Selection Set... | Ctrl+Shift+T |
| *Tool* Settings... | Ctrl+T |

There is no Offset command.

### Tools
Group (Ctrl+G), Ungroup (Ctrl+Shift+G), Suspend Groups (Alt+G), Autogroup (Alt+Shift+G); Bring to Front (Shift+F6), Bring Forward (F6), Send Backward (F5), Send to Back (Shift+F5), Reset Default Order; Create Patch... (Ctrl+;); Lock, Unlock, Unlock All Elements >; Magic Wand Settings...; Explode (Ctrl+=); Line Extras > Fillet, Chamfer, Intersect, Create Roof Level Lines; Labels > (automatic labelling); Update Zones...; Load Add-On...; Triangulate Selected Polygons.

### Options
Floor Plan Scale...; Display Options...; Home View & Grids... (Shift+F8); Grid Snap; Grid Display (F8); Clean Wall Intersections (F7); Stories >; Layers >; Pens & Colors...; Line Types...; Fill Types...; Composites...; Materials...; Zone Categories...; Preferences >.

### Image
3D Projection Settings... (Ctrl+Shift+3); Select Image Items... (Ctrl+Alt+A, which elements go into 3D); 3D Window Settings...; 3D Cutting Planes... (Ctrl+Shift+Y) and 3D Cutaway (Ctrl+Y); Block, Wireframe (Ctrl+Shift+F9), Hidden Line (Ctrl+F9), Shading (F9); PhotoRendering Settings >; PhotoRender Projection (F10); Create Fly-Through... (F11); Create Sun Study... (F12).

### Calculate
New Properties, Edit Properties..., Criteria..., Components..., Descriptors..., Keys..., Units... (units of listed components, not of the drawing), List Setup..., Create Element List >, Create Component List >, Create Zone List > (each with **Basic** and a list set).

### Display
Redraw (Ctrl+R), Rebuild (Ctrl+Shift+R), Unlink Section/Elevation, Rebuild & Renew All S/E (Ctrl+Alt+R), Zoom In (Ctrl+/), Zoom Out (Ctrl+Shift+/), Pan (Ctrl+,), Zoom to Selection, Fit in Window (Ctrl+'), Actual Size, Full Screen (Ctrl+\), Home View (Ctrl+Shift+\), Set Home View, Previous View (Ctrl+[), Next View.

### Window and Help
Window: Floating Palettes > (Palette Shapes..., Hide All Palettes, and Hide Toolbox / Coordinates / Control Box / Info Box / QuickViews / 3D Navigation Palette), Floor Plan (Ctrl+2), 3D Window (Ctrl+3), Element List, Component List, Zone List, Project Notes, Project Preview, Report, and the open section windows under Sections/Elevations. Help: About ArchiCAD and the help pages; the GDL syntax and the shortcut list are also HTML files in the program's `Help` folder.

## The tools one by one

Geometry methods are picked from the flyout in the Info Box. All settings dialogs have the layer at the bottom and a **Default** button.

**Arrow and marquee.** Click an element to select it, or drag out a rectangle ("Click an Element or Draw a Selection Rectangle."). The marquee marks an area.

**Wall** ("Enter First Node of Wall."). Methods: straight, chained, rectangle, rotated rectangle; arc by centre, by three points, tangent arc, spline; trapezoid, polygon. Settings have three pages (plan and section, 3D model, listing): height, "to Element Beneath", "to Story 1", "to Project Zero", Gravity, which side the reference line is on and its offset, thickness, line type and pen, fill and its two pens, "Use Line & Fill Colors of Composite", "Use Background Colors of Composite". New walls start 2.438 high and 0.203 thick, Common Brick, layer Exterior walls.

**Column** ("Enter Anchor Point of Column.", one click). Height, levels, Gravity, core 0.305 x 0.305 (Structural Concrete), veneer 0.051 (Gypsum Firecode), wrapping, anchor point of the core (nine choices), layer Columns.

**Window and door.** Placed only in an existing wall. Four settings pages; library part (default "W Awning" window, "D1 Metal" door) with preview; width, height, head and sill height; a parameter list (frame sizes, panes, materials, opening line and so on); how the reveal line is drawn; Flip; dimensioning **Setup...**; anchor point. A door starts 0.914 x 2.134, a window 0.914 x 1.219 with the sill at 0.762.

**Object and lamp.** One click places. Object: part, angle, mirror, levels, Gravity, "Show on: All Stories / One Story Up / One Story Down", layer Furniture & Equipment; the default part is "Detail-Marker", and **Choose Other Object...** picks another (Select Library Browser is grey). Lamp: part ("DeskLamp1"), Light Color, Light Intensity 100, layer Lamps.

**Slab** ("Enter First Corner of Rectangle Slab." or polygon). Methods: polygon, rectangle, rotated rectangle. Thickness 0.305, "to Story 1", Show on, fill Structural Concrete, layer Floors. Close a polygon on its first node.

**Roof.** Methods: single plane (polygon, rectangle, rotated), multi-plane, dome, barrel vault.
- *Single plane:* two clicks for the pivot line, one on the rising side, then the outline, ending on its first node. Pitch is given "in 12'" (another unit can be chosen; 1.219 is shown as 18.43° in the Info Box); thickness, fill Batt Insulation.
- *Multi-plane:* click the outline and close it; "PolyRoof Settings": Levels, level heights, pitches, "to Story 1", three eave-edge choices, Roof Thickness, Eave Overhang.
- *Dome:* click the centre, "Enter Startpoint of Dome Perimeter.", "Complete Dome Perimeter."; "Dome Settings": Height, Horizontal and Vertical Segments, thickness, edge angle.
- *Barrel vault:* "Enter First Point of Vaulted Roof PolyArc Profile.", draw the profile and press **OK**, then two clicks for the extrusion vector; "Vaulted Roof Settings".

**Mesh** (terrain; "Enter First Node of Mesh."). Settings: thickness, three solid types, layer Special constructions.

**Dimension.** Linear: click each point ("Enter Next Dimension Node Point."), press **OK** in the Control Box (a double-click does not end it), then click where the dimension line goes. Radial: click an arc. Level and elevation: one click. Angle: two edges or vectors, then the position. Settings: font, size (3.17 mm), style, text position, three pens, dimension and witness line types, Options..., **Static Dimension**, layer Dimensioning. The units are those of Preferences > Dimensions.

**Text.** Drag a box for fixed width or double-click for a flexible one, type, click outside. Font, style, alignment, leading, size 4.23 mm, angle, nine anchor points. **Label:** arrow point, two more clicks, then "Type Label text".

**Zone.** Category (default "1 Residential and Recreation"), name, number (counts up by itself), Measured Area, switches for what the stamp shows (**Show Area is Off at first**), three ways to make it (drawn by hand, from the walls' inner edge, from their reference line), Zone Height (0.203 at first), Zone Level, Subfloor Thickness, text size, stamp colours.

**Fill, line, arc/circle, spline.** Fill: polygon ending on its first node; pattern, pens, "Show Area Text", link of the pattern to the project origin or to the fill. Line: two clicks. Arc/circle: centre, start, end; click the start again for a full circle. Spline: click the points, double-click to end.

**Section/Elevation** (lower left button): "Enter First Node of Section Line.", click along the line and click the last point again, then "Enter Elevation Orientation and Optional Depth Limit.": click the side to look at. Markers A/1 appear; open the drawing with Window > Sections/Elevations.

**Camera** (lower right button): "Enter Camera Location." Click where the eye is, then the target; further pairs extend the path, which the fly-through follows.

## Editing

Select first (arrow tool, click or rectangle), then give the command. The selected element's settings appear in the Info Box, and Ctrl+T changes them.

- **Drag / Drag a Copy:** "Enter Drag Reference Point.", then the end point.
- **Rotate / Rotate a Copy:** "Enter Rotation Centerpoint.", the start of the arc, then "Complete Rotation Arc."
- **Mirror a Copy:** two points of the mirror axis.
- **Stretch:** click an end point, then its new place.
- **Split:** draw the split line, then "Click on either side of the split line to keep elements selected there."
- **Adjust:** "Click an arc/edge or draw a line to adjust the selected elements to it."
- **Elevate:** one box, "Elevate selection by:". Elevating a column by 1 moves its base from 0 to 1 m.
- **Multiply:** choose Drag, Rotate, Elevate or Matrix; "Number of copies", "Vertical displacement", and how to space them (Increment, Distribute, Spread..., Distribute -1). OK, then give the drag like any drag: two clicks. With Increment, three copies are set one drag distance apart.
- **Resize:** a ratio or percentage, with "Define graphically" (on at first) or without; options to resize wall and column thickness, library parts, text, arrows and markers. With "Define graphically" off, type the percentage (200), press OK, then **click the point to resize about**; until you do, the menus stay grey.
- **Find & Select:** a floating window "Find & Select" with "Selected: N Editable: N". Tick criteria (element type, fill, pen, line type, material, layer, elevation, name, ID, font) and press **Add to Selection** or **Deselect**. With only the type ticked and set to Wall, it adds every wall. It stays open until you close it.
- **Group:** Ctrl+G; one click then selects the whole group.

## Stories

**Options > Stories** (or the QuickViews palette): Story Settings... (Ctrl+7), Go Up a Story (Ctrl+6), Go Down (Ctrl+5), Go to Story (Ctrl+4), and the list of stories. The **Stories** dialog shows No., Label, Elevation and Height to Next (2.743); **Insert Above**, **Insert Below**, **Delete Story**; and Copy from / Clear from / Paste to / Cut from Story, with "Paste Controls" for each kind of element. After Insert Above and OK you are already on the new story. Going up from the top story asks "Attention! This Story does not exist yet." with **Cancel** and **Create Story**.

## Layers

**Options > Layers:** Layer Settings... (Ctrl+L), Show All Layers, Show 2D Elements Only, Show 3D Elements Only, Show All, Lock 3D Elements, Show and Lock All, Show and Unlock All, Show Walls Only. The **Layers** dialog: New, Rename, Clear; a lock and an eye for every layer; Lock, Unlock, Select All, Show, Hide; sort by name or extension; layer combinations (Add, Modify, Clear). Each tool puts its elements on its own layer (Exterior walls, Columns, Floors, Roofs, Zones, Lamps, Furniture & Equipment, Dimensioning, Text blocks, Labels, Fills). If a tool says "The former layer of this tool has been cleared. Please choose another layer.", pick a layer in its settings.

## 3D, cameras and fly-through

**Ctrl+3** opens the 3D window, small at first; maximise it and press Ctrl+'. The **3D Navigation** palette has Editing-Motion, Motion, Look to and Reset.

- **3D Projection Settings** (Ctrl+Shift+3): parallel projection (axis angles and lengths, presets such as "Dimetric axonometry", azimuth, sun azimuth and altitude) with **Perspective Settings...**, **Pre-Sets...**, **More Sun...**. Perspective Settings: camera height, target height, distance, azimuth, view cone (60), roll, sun, with a small plan showing camera and target.
- **Pre-set Projections:** Add Current Projection..., Set to Current Projection, Clear; for fly-throughs, the number of in-between frames, open or closed path, wait frames.
- **3D Window Settings:** hidden line and shaded methods, contours, vectorial 3D hatching, transparency, vectorial sun shadows, window size in pixels, line weight, background.
- **Cameras:** with the Camera tool place two or more viewpoints (eye, then target for each). They form "Untitled Path", with eye and target heights 1.524.
- **Create Fly-Through** (F11 or Image menu): source 3D Window or PhotoRendering Window; "Pre-set Parallel Projections" or "Perspectives from Camera Path"; keyframes only or with in-between frames (two cameras give frames 1 to 11); result "PlayBack's BMS File", 64K colors, frame rate 10. **Show** plays the frames in the 3D window; **Save...** is grey. With neither cameras nor two presets it says "To create a Fly-through of Parallel Projections, store at least two pre-set projections in the 3D Projection Settings dialog box."
- **Create Sun Study** (F12): source, date, sunrise to sunset or given times, interval (30 minutes); Show; Save... is grey.

## Rendering

**Image > PhotoRendering Settings** is one dialog with four tabs: Effects, Image Size & Background, Brightness & Partial Imaging, Memory. Effects: Rendering Engine **ArchiCAD, OpenGL or Z-buffer**; Method Flat Shading, Better, Final, Best; Antialiasing Off to Best; Highlights, Fog, Emission, Transparency, Smooth Surfaces, Textures; light from sun and lamps; shadows from sun and lamps, High Accuracy. Then **PhotoRender Projection** (F10). The picture opens in its own window; Save and Print are grey.

## Lists

**Calculate > Create Element List / Component List / Zone List > Basic** opens a text window "*project* / Elements", "/ Components" or "/ Zones".

- Elements: story, element type (WALL, WINDOW, DOOR...), fill or composite, pen, thickness and more columns.
- Components: the materials in the parts. For brick walls, for example "Masonry 100 brick ... pieces" and "101 mortar type S ... cu ft".
- Zones: story, category code and name, zone number, zone name, area and further columns.

Criteria..., Components..., Descriptors..., Keys..., Units..., List Setup..., New Properties and Edit Properties in the Calculate menu define what is listed and how.

## GDL: your own library parts

GDL is ArchiCAD's scripting language for parts. **File > New Library Part > Object** opens the part window "Untitled-1" and a 2D symbol window. The part window has Preview Picture, 3D View, 2D Full View, 2D Drawing, 16 fragments, "Hotspots on bounding box", "Size to 2D Drawing", and the Parameters / Components / Descriptors tables. A new object has parameters **A** (X Dimension) and **B** (Y Dimension), both 1.000. **Activate Window** (hold the button) opens Master Script, 2D Symbol, 2D Script, 2D Full View, 3D Script, 3D View, Properties Script, Value List Script, Comments, Preview Picture.

A table, typed into the 3D script (press Enter at the end of each line):

```
! small table, A x B, 0.75 m high
ADDZ 0.7
BLOCK A, B, 0.05
DEL 1
BLOCK 0.06, 0.06, 0.7
ADDX A - 0.06
BLOCK 0.06, 0.06, 0.7
ADDY B - 0.06
BLOCK 0.06, 0.06, 0.7
DEL 1
DEL 1
ADDY B - 0.06
BLOCK 0.06, 0.06, 0.7
DEL 1
```

**Check Script** (button under the script) answers "The GDL script is OK." in a box headed "Warning!". The **3D View** button then draws the table in the preview. In the script window the Edit menu has Find & Replace (Ctrl+F), Go to Line (Ctrl+L), Comment (Ctrl+M), Uncomment (Ctrl+U), indent commands and Open Debugger....

**The demo cannot keep a part.** Closing asks 'Save changes to the Library Part "Untitled-1" before closing ?'; Yes opens "Save Library Part as ArchiCAD Object File" (.GSM), and Save writes no file. So a new part cannot be placed in the plan.

Main commands (the GDL help in the program's Help folder has all of them): `ADDX`, `ADDY`, `ADDZ` move the origin and `DEL n` takes back the last n moves; `ROTX`, `ROTY`, `ROTZ` turn, `MULX`, `MULY`, `MULZ` scale; `BLOCK a, b, c`; `CYLIND h, r`; `SPHERE r`; `PRISM n, h, x1, y1, ...`; in the 2D script `LINE2`, `RECT2`, `CIRCLE2`, `ARC2`, `POLY2`, and `PROJECT2 3, 270, 2` to draw the plan symbol from the 3D model.

## PlotMaker

**PlotMaker.exe** is a separate program that puts drawings on sheets. Its window is small at first. It starts with **Layout Size** (width and height, paper list, pages, overlapping, tiling, page sequence, output device, Page Setup..., Plot Setup...); **OK** gives "Untitled / Layout".

**File > Add Drawing...** ("Add PlotMaker File"): types PlotMaker (*.pmk), HPGL (*.plt), Bitmap, TIFF, DXF and more further down; "Show Drawing Frame only". For a DXF it asks "Translate one DXF/DWG Drawing Unit into: 1000.00 mm / inches", which space to read (as defined in the document, model space, paper space) and "Match colors to AutoCAD color table", then for a font file (**Skip** works). Set the unit small enough for the sheet: at 1000 mm per unit an 8-unit drawing is 8 m wide on paper.

The File menu has New, Open, Close, Save, Save as, Save a copy (all three grey), Drawing Usage..., Add Drawing..., Open Selection, Add to Batch, Digitizer Setup..., Digitizer On, Layout Info..., Layout Size..., Plot Setup..., Plot..., Print Setup..., Print (grey), Exit. Other menus: Edit (Undo, Cut, Copy, Paste, Clear, Select All, Find & Select, Merge Overlappings, Explode Fill, Stretch, Drag, Rotate, Mirror, copies, Multiply, Line Settings), Tools (groups and order), Options (Display Options, Grid, Layers, Pens & Colors, Line and Fill Types, Preferences: Drawing Unit, Mouse Constraints, Miscellaneous), Display, Window, Help.

## Opening and importing files

**File > Open** (Ctrl+O), "Open ArchiCAD Solo Project File", with an "Info & Preview / Version" pane. Files of type: ArchiCAD Solo Project File (*.pln, *.pla, *.bpn), ArchiCAD 2D Lines (*.2dl), Bitmap, GIF, TIFF, JPEG, Windows Enhanced Metafile, Windows Metafile, DXF, DWG, Wavefront (*.obj), All image files, All files.

- **DXF:** R12 style and R14 open. **DWG:** R11/R12 (AC1009) is accepted and R14 (AC1014) opens. The dialog "Open DXF/DWG Document: *name* (R-12)" or "(R-14)" offers: open as an ArchiCAD Project (symbols: Explode / Explode but keep grouped / Create library parts) or an ArchiCAD Library; "Translate one DXF/DWG Drawing Unit into" mm or inches (**check it**: one R14 DWG was offered as 1.00 inches, a DXF as 1000.00 mm); Use defaults; Expert.... Then "Select font file: txt.shx": **Skip** works. The project takes the file's name. To type another unit, delete the old number first (Ctrl+A does not select it). An R14 DWG shows its lines, circle, ellipse and text in the plan window (Ctrl+' to fit). Lines, arcs, circles and text arrive; R14 multiline text can show its formatting braces.
- **Pictures:** a BMP opens as a picture window "*name* / Picture # 1".

## Preferences

**Options > Preferences**, one dialog with a page list:

- **Units:** Length Unit (meter, centimeter, millimeter, feet & fractional inches, feet & decimal inches, decimal feet, fractional inches, decimal inches), decimals or fractions, Angle Unit and decimals.
- **Dimensions:** Standard (Custom, DIN, Plain Meter, Plain Millimeter, US Architect, US Builder, US Detailing), Add..., Clear; and a unit for each of Linear, Angular, Radial, Level, Elevation, Window/Door, Sill Height and Area Calculations.
- **Mouse Constraints:** horizontal-vertical, skewed grid, fixed angle 45, custom 30.
- **Remote Elements:** how other stories are drawn (dashed).
- **Imaging and Listing:** 3D rebuild and window behaviour, progress window, sounds, report.
- **Data Safety:** autosave (grey), Undo Limit 20 steps, backup copy, integrity checking.
- **Miscellaneous:** cursor snap range 3 pixels, line drawing, background colour, startup dialog, auto redraw, drag-and-drop, auto ID increase, temporary folder.

## Attributes, settings dialogs and project data

The contents of these dialogs are. The attribute dialogs are in the **Options** menu.

| Dialog | What is in it |
|---|---|
| Pens & Colors | the numbered pens, with colour and **Pen Weight** in mm |
| Line Types | New..., Rename..., Clear; dashed and symbol lines with Dash and Gap; "Scale with plan" or "Scale-independent"; Copy and Paste of line components between plan and dialog |
| Fill Types | New..., Rename..., Clear; "Use with: Fills / Construction elements"; a bitmapped pattern or vectorial hatching with spacing and angle; strokes |
| Composites | layered build-ups for walls, slabs and roofs: Duplicate..., Rename..., Clear; **Add**, **Insert** and Clear a skin; fill, pens and thickness of each skin; which skin is Core; total thickness; "Use Selected Type With" |
| Materials | Duplicate..., Rename..., Clear; Ambient, Diffuse, Specular, Shininess, Transmittance, Emission; texture (Edit Texture...); 3D hatching; "Novice..." and "Expert..." views |
| Zone Categories | code, name and colour of each category, New..., Clear, and default parameter values |

**Grids** (Options > Home View & Grids): snap to the construction grid or the snap grid, with horizontal and vertical spacing for the main and auxiliary grid.

**Dimensions.** Each kind (linear, angle, radial, level, elevation, window/door) has its own settings dialog. **Options...** ("Dimension Options") sets marker size, witness line gap or custom length, "Detailed Window/Door Dimensions", "Display Nominal Height" and "Dimension Core Only of Composite Walls". Radial dimensions can have a prefix.

**Sections and elevations.** "Section/Elevation Settings" has a name and Reference ID, Horizontal Range and Vertical Range (Infinite or Limited) and "Use Elements' Section Colors" for cut elements. **Image > 3D Cutting Planes** ("3D Section") cuts the model at X, Y and Z, with a custom fill and edge pen for the cuts or the elements' own, and "Clear All Cutting Planes".

**Sun** (More Sun...): Set City..., date and time, +1 hr Daylight Savings, azimuth and altitude, Project North, sunlight and ambient light with colour and intensity, fog.

**Magic Wand Settings** (Tools): how many segments arcs and circles get, or the largest deviation from curves, and the tracing method.

**Lists.** **List Setup...** picks a list type and list set (Duplicate..., Rename..., Clear) and filters by story, layer and element type; zone lists filter by category and zone number. **Criteria...**, **Keys...**, component and descriptor dialogs define the properties (keycode, code, name, quantity, unit) that parts and elements carry into lists.

**Project Info:** Project, Author, Revision, Drawing No. Prefix, Keywords, Notes.

## Traps

- **After importing a DXF or DWG, quit and restart before drawing something of your own.** File > New kept the import's layers (only layers such as "0", MERGE and STANDARD): new walls went to layer "0", and the Zone and Roof tools showed layer **MISSING** until another was picked.
- **Saving does not work, even where a save dialog appears.** The work is lost without a message.
- Menus grey: something is half drawn or waiting for a point. Press **Cancel** in the Control Box.
- Areas in square feet although lengths are metres: set Preferences > **Dimensions** > Area Calculations (or Standard Plain Meter).
- **The file type can stick in Open.** If you change "Files of type" after an earlier import, the list shows the new type but the file may be read by the previous importer: a DWG then gives "Error! Unexpected group code at line 3.", and a BMP brings up the DXF/DWG dialog. Restart and open that type first. (Seen under Wine.)
- A linear dimension needs **OK** in the Control Box.
- Typed coordinates are absolute until **Δ** is pressed.
- An imported drawing can sit partly behind the floating palettes: Fit in Window, or move them.
