# Using Plans 3D 3.1 Demo (Amiga, 1994)

[![A footbridge for a garden](pictures/plans-3d.png)](https://youtu.be/j82Qf6sq448)

Plans 3D is Gary Hale Development's 2D drafting and wireframe modelling program. It can combine 2D paths, text, dimensions and 3D polygon models in one drawing, then turn a 3D view into editable linework with hidden edges removed. The screen banner dates this version to June 20, 1994. The bundled `readme` is headed 3.0 and describes both Plans and Plans3D, including features of the full editions. The controls and limits below apply to the 3.1 demo unless stated otherwise.

There's a [film of drawing a footbridge for a garden](https://youtu.be/j82Qf6sq448) in it.

## Start Plans

Boot Workbench with Kickstart 2.04 or later and open the `Plans3DDemo` drawer on the program disk. Double-click the `Plans3DDemo` icon. To install on a hard disk, copy the whole drawer and its icon. The program expects its files relative to its current directory. From the Amiga Shell, for example, use:

```text
CD DF1:Plans3DDemo
Run Plans3DDemo
```

Substitute the actual device and drawer. Keep `Plans-Setup` and `Fonts/Plans-Font` beside the executable and keep the accompanying `Drawings`, `Fonts`, `Parts` and `Rexx` drawers. The readme requires `mathtrans.library`, `diskfont.library` and `icon.library` and says to allow a little over 1 MB of RAM. It runs on Workbench 3.1 with a 68020, 2 MB of chip RAM and 8 MB of fast RAM. Dismiss the five startup notices. The ARexx notice names the port for this instance, usually `PLANS.1`.

## Open a drawing and find your way around

Hold the right mouse button to show the Amiga menus. Point to the menu and item, move across to any submenu, and release the button on the command. A right-click on the canvas during an operation backs out of the current pick. Left-click places a point or selects an object. The prompt immediately above the drawing tells you what the next click will do.

The title strip shows the drawing name, current layer and snap mode. Under it are the coordinates and, during a multi-point operation, relative distances and angles. The second text line doubles as the command input. The red L marks the drawing origin. The crosshair can follow the snapped location while the pointer is somewhere nearby.

Open **Project → Open**, then choose the drawer and file. The program can ask to close the active drawing before the requester opens. Confirm only if it is safe to discard that drawing. Double-click a name or select it and press **OK**. Allow a moment for the title and picture to catch up. Press `f` with the pointer over the canvas to fit the drawing. A drawing can be mostly outside its saved view.

All four supplied drawings open in this release. They are native Plans files, including the ones without extensions.

| File in Drawings | What opens |
| --- | --- |
| `BigBranch` | A branch built from 2D paths and nested groups of leaves. |
| `SalesRoomElevation` | Dimensioned sectional elevations, text, leaders and repeated groups. |
| `QuadraTrike` | 2D drawings of a tricycle, with Presentation and Details layers. |
| `Exhibit.3d` | A mixed 2D/3D project that opens with the 3D layer active and the floor plan and other layers hidden. |

The flat examples use the older `LINE` chunk layout. `Exhibit.3d` uses the later `PATH` layout and contains 3D data. Each has the same `FORM CA2D` signature and none gives a reliable authoring version number.

| Key | Action with focus in the canvas |
| --- | --- |
| Arrow keys | Pan the drawing. |
| Space | Centre the view on the indicated region. |
| `z`, `Z` | Zoom out, zoom in. |
| `f` | Fit the drawing in the window. |
| `u` | Undo a drawing or editing operation. |
| `U` | Update all. |
| Tab, Shift+Tab | Next or previous drawing. |
| Return | Activate the command row. Toggle back to canvas input by moving onto the drawing or ending the command. |
| Esc | Open the Draw variables for the active tool. |
| Backtick, tilde | Layers, Snap variables. |
| Number keys | Choose submodes of the current menu command group, as described in the readme. The status prompt confirms the selected mode. |

The on-screen Amiga shortcut glyph means **Right Amiga**. On an emulator, check its key mapping or use the mouse menus. Uppercase editing shortcuts and lowercase drawing shortcuts can select very different tools.

## Draw a measured shape

1. Open **Project → New**. The initial canvas uses the absolute grid and layer `0`.
2. Select **Draw → Rectangle → Corners** or press `r`. Click two diagonally opposite corners. Watch the X and Y values to see where the grid will place the points.
3. For an exact rectangle, click the command row, clear its previous contents, and type `Rect 0,0 3,2`. Press Return. You get a closed 3 by 2 rectangle with one corner at the origin. Shift+Delete followed by Shift+Backspace clears both sides of the cursor. The command row can retain previous input when reactivated.
4. Move back onto the canvas. `f` fits the result. To change the current snap, use F1 through F8 or **Options → Snap Type**. Use **Options → Draw** to set the appearance of the next object.
5. For linework, choose **Draw → Line → Line**. Click the start and the successive vertices. The status row offers double-click or Ctrl for finishing and `C` for closing. Cancel a live pick with the right button. Use **Edit → Numeric** to inspect a finished object, and select it by an edge or point.

Coordinates in the default setup are real drawing sizes. In PostScript output, one default drawing unit is one inch at print scale 1. **Options → Number Format** changes the display and default dimension format. Pick the desired format before relying on numbers in the status row. Keep enough precision for the intended work. The picture can be stretched by the display setup, so use coordinates, sizes and dimensions to judge accuracy.

### Draw menu

| Command | How to use it |
| --- | --- |
| **Line → Line, Centered, Arrow, Freehand, Hatching, Bezier** (`l`) | Make a vertex chain, a line symmetric about a centre, a line with an arrow, a press-and-drag stroke, hatching, or a Bézier using control points. In Freehand, release the left mouse button to end. Set appearance, arrow size, or hatch angle and spacing with Draw variables where offered. |
| **Arc → C R S E, S C E, Fillet, 3 Points** (`a`) | Pick centre, radius, start and end directions, or start, centre and end. Fillet rounds a corner. 3 Points fits an arc through three indicated points. Read the prompt for the order before picking. |
| **Circle → Center, Radius / Diameter, Center / OD, ID, Center / Diameter, Corner / Diameter / 3 Points** (`o`) | Choose a centre-and-radius method, one of the diameter methods, or three points on the circumference. OD, ID, Center is for concentric outside and inside diameters. |
| **Copies → Copy, Mirror, Linear, Angular, Parallel** (`c`) | Pick an object and position a copy, mirror it about a reference, repeat it along a direction or about a centre, or offset it. Esc brings up the variables for the chosen tool. |
| **Dimension → Linear, Angular** (`d`) | Pick the measured points or directions and place the dimension line or arc. Draw variables control such settings as the dimension format, text and arrows. `Use Default` follows the current number format. The readme describes decimal, metric, feet and inches dimensioning. |
| **Ellipse → Center, Radius / Center, Radius, Angle** (`e`) | Set the ellipse from its centre, with an extra angle pick for the rotated version. |
| **Isometric → Ellipse, Cylinder, Block** (`i`) | Create isometric drafting figures. For an editable 3D mesh, use the separate **3D → Draw** menu. |
| **Rectangle → Corners, Centered, Box** (`r`) | Place opposite corners, draw symmetrically around a centre, or use the box tool for a width and orientation. |
| **Square → Corners, Centered** (`s`) | Start from a corner or centre and give the second pick to size the square. |
| **Text → Left, Center, Right** (`t`) | Set the justification and place or edit text. The status prompt offers new text, picking existing text, or Ctrl for the variables. Choose the font and size before placing multiple labels. |
| **Part** (`p`), **Xref**, **Crosshair** (`.`) | Place a part from the library, reference another drawing, or place a crosshair mark. Manage paths and available parts under **Options → Parts**. Parts can be picked from other loaded drawings as described in the readme. |

### Edit menu

Select the tool first and then indicate the object or its geometry. The program may ask **This one?** when objects are close together. A locked layer or group can prevent an edit, so check the layer state if selection repeatedly fails.

| Command | Purpose |
| --- | --- |
| **Appearance → Pen, Layer, Pattern, Width** (`A`) | Change an existing object's appearance or assign it to another layer. The Draw dialog changes the defaults for future objects. |
| **Transform → Translate, Rotate, Scale, Shear, Slant Horiz, Slant Vert, Distort, Extend, Flip** (`T`) | Transform a picked object. Pick the reference points or enter increments as the mode requests. For 3D geometry use a principal orthographic view for ordinary 2D transformations. |
| **Align → Left, Right, Top, Bottom** | Match the chosen edge of one item's extents to another item's edge. |
| **Center → Horizontal, Vertical, Both** (`C`) | Centre one selected item relative to another. |
| **Erase** (Delete) | Pick the item to remove. |
| **Hook → Point, Segment, Box, Corner, Points** (`H`) | Pick and manipulate a local feature rather than the complete object. The variant determines what goes with the hooked point or region. |
| **Line → Break, Continue, Insert Point, Join, Make Line, Round Corner, Unjoin** (`L`) | Change path topology. Select the path and the vertex or segment indicated. Make Line converts an item to linework where supported. |
| **Move → Move, Center** (`m`) | Reposition the chosen object by a move or a centre placement. |
| **Modify** (`M`) | Enter the modification mode for an existing object, then select the feature requested by the status row. |
| **Order → Back, Front** (`O`) | Change which item is drawn behind or in front of other items. |
| **Size/Spin → Size, Spin, Size&Spin** (`S`) | Resize, rotate, or use the combined operation around the picked reference. |
| **Numeric** (`N`) | Pick an item to edit numerically. The mode prompt also offers Ctrl for variables or typing a number before picking. |
| **Sum Lengths** | Select the linework whose lengths you want to add. |

### Block menu

Block operations act on a set of existing objects. Start with the mode's rectangle, enclosing or selecting the items requested by the prompt. The Group prompt also offers Left Alt for picking single items. Object transforms move the selected objects as wholes. Point transforms affect the points included in the block.

| Command | Purpose |
| --- | --- |
| **New, Open, Save as** | Create or load a working block, or write one in the full edition. |
| **Appearance → Pen, Layer, Pattern, Width** (Ctrl+A) | Apply an appearance change to the selected set. |
| **Group → Group, Ungroup, Lock, Unlock, Join** (Ctrl+G) | Combine objects in a group, unpack a group, protect or unprotect it, or join selected items using the Join mode. Groups can contain other groups and have names. |
| **Transform / Transform Pts → Translate, Rotate, Scale, Shear, Slant Horiz, Slant Vert, Distort, Flip** (Ctrl+T for Transform) | Transform the enclosed items or points using the selected transformation. |
| **Copies → Copy, Mirror, Linear, Angular** (Ctrl+C) | Make copies of the enclosed set or repeat it as an array. |
| **Cut, Add, Paste** (`-`, `+`, `=`) | Cut items into the working block, add items to it, or place the block back in a drawing. |
| **Erase, Move, Part, Zoom** (Ctrl+Delete, Ctrl+M, Ctrl+P, Ctrl+Z) | Erase or move the enclosed items, work with a part as a block, or zoom to a rectangular region. |

## Layers, snaps and setup

| Options command | Use |
| --- | --- |
| **Draw** (Esc) | Edit the current tool variables. The basic Appearance dialog has Layer, Line Pen, Pattern, Width, Count, Space and Offset, plus Fill Pen, Pattern, Factor and Angle. Other tools add geometry or text variables. |
| **Layers** (backtick) | Choose the current drawing layer by name. The State column shows which layers are active or hidden. Click a state to change it. **New** adds a layer and selects its Name field. Type a name, press Return, then **Okay**. **All** changes the collection together. **Load**, **Save** and **Del** manage layer definitions. The demo refused **Save**. Layer locking is described in the readme. |
| **Palette** | Open the Appearance palette for fill and line patterns and pen colours. The RGB controls, Numbers and Reset are in this panel. Pens and drawing layers have separate roles. |
| **Snap** (tilde) | Set grid and angular variables and select the 3D view distance and angles. |
| **Fonts** | Manage drawing fonts. The Amiga screen font in Global Setup controls the interface. Drawing text uses the Plans font settings. |
| **Parts** | Manage part-library options. |
| **Global Setup** | Set application-wide defaults such as paths, screen and font choices, palette, display preferences and plotter parameters. **Save** rewrites the plain-text `Plans-Setup` in the program drawer. **Use** applies the dialog values. Back up `Plans-Setup` before changing display settings. |
| **Current Setup** | Set defaults for the current drawing, including its number format and precision, display and output settings. |
| **Snap Type → None, Abs Grid, Rel Grid, Point, Line, Angle, Rel Angle, Center** (F1–F8) | Choose free input, the drawing grid, a grid relative to the last input, existing geometry, fixed angular increments, relative angular increments, or centre snaps. Check the title strip after changing the mode. |
| **Number Format → Decimal, Inches, Feet, mm, cm, m** | Choose the display format and default dimension format. A dimension override in Draw variables allows a second format on the same drawing. The readme says conversions are relative to the current default. |
| **Set → Grid Size, Grid Origin, Draw Origin** | Set the grid spacing, offset the grid, or change the drawing origin. These are separate settings. |
| **Font → Create drawing, Save drawing as font, Fill current font, Unfill current font** | Turn the font into editable drawing geometry, save such a drawing as a font in the full edition, or toggle its fill. The demo refused **Save drawing as font**. |
| **Ungroup All, Update All** | Unpack groups globally or update the drawing. Consider the loss of grouping before using Ungroup All. |

The readme says you can load Compugraphic outline fonts from `FONTS:_Bullet_Outlines` as `.type` files or from `CGFONTS:` as `.lib` files. Plans also reads its own drawing-font files. The supplied examples are `Plans-Font`, `Arch-Stroke` and `Arrows-Font`.

## Make and view a 3D model

The XY plane is the normal top working plane and Z is up. The same workspace can hold 2D drafting objects and 3D meshes. In the Snap dialog, **3D View Dist** is the projection distance, **Theta** rotates around Z, and **Phi** inclines the view relative to Z. Distance 0 represents orthographic projection. Use a positive distance for perspective and to calculate hidden lines.

Hold Shift and use the **numeric keypad**, as described in the readme.

| Keypad | View control |
| --- | --- |
| 1, 3 | Rotate left and right around Z. |
| 2, 5 | Tilt away from or toward the Z axis. |
| 4, 6 | Select orthographic projection or restore the previous perspective distance. |
| 7, 8, 9 | Set Front, Top or Right orientation. Use Shift+KP4 as well for a reliably orthographic view. The readme gives conflicting statements about whether 7–9 change the distance. |

A quick, reproducible block uses the command row. Enter each command separately:

```text
Block3D 0,0,0 3,2,1
SetView3D 50 35 60
```

The result is a 3 by 2 by 1 block, based at the origin, with a perspective view at distance 50 and view angles 35 and 60 degrees. Try **3D → Hide Lines → Keep Model**. After calculating, Plans shows the flattened visible edges. The menu rejected a view distance of zero and gave the range as greater than 0.001 and less than 100000.

### 3D menu

| Command | Use |
| --- | --- |
| **Draw → Extrude** (`E`) | Draw a closed 2D outline and select a principal orthographic orientation. Use Esc for thickness, elevation and the two face switches. Pick the outline. Thickness is extrusion length and elevation is the base position along the view direction. The readme calls Face 0 the top and Face 1 the bottom and uses `y` or `n` for the switches. |
| **Draw → Cylinder** | Esc opens axis, edge count, diameter, length, cap and placement variables. The readme describes X, Y or Z axis selection with the arrow keys. The number of edges controls polygonal resolution. |
| **Draw → Block** | Esc opens X, Y and Z sizes, cap choices and placement. |
| **Draw → Extrude Path** | Select the profile and then the path as prompted. The executable explicitly asks for the path after the profile. |
| **Edit → Transform Object** | Select one model and set appearance, copies, centre, rotation axis, X/Y/Z scale, angle and translation. The centre is the pivot. Copies are successively transformed. |
| **Edit → Block Transform Pts** | Set the centre, axis, scale, angle and translation, then enclose the vertices to change. This lets you edit part of a mesh in a perspective view. |
| **Edit → Reverse Faces** | Reverse the polygon orientation on a selected model. |
| **Import → DXF 3D, GEO** | Open 3D DXF or VideoScape GEO geometry. An ASCII R12 3DFACE and a VideoScape 3DG1 face both loaded. GEO asks whether to import as multiple objects. |
| **Export → DXF 3D as FACEs, DXF 3D as POLYLINEs, GEO** | Choose face or polyline DXF output, or VideoScape geometry. All three returned the demo notice. |
| **Hide Lines → Keep Model, Replace, Cleanup Lines** | Make a 2D projection with hidden edges removed. **Keep Model** preserves the model. **Replace** is for retaining the projection in place of the source model. **Cleanup Lines** processes linework after projection. Use the preserving operation until the view is right. |

## Project, imports and output

| Project command | Use |
| --- | --- |
| **New, Open, Save as** (Right Amiga+N/O/S) | Start, open or save a drawing. This demo opens native drawings. Its Save as and the script command SaveDrawing bring up the demo notice and write no native drawing. |
| **Switch → Previous, Next** | Cycle loaded drawings using Shift+Tab and Tab. |
| **Output → Print** | Open the Amiga graphics printer dialog. Set scale and centre, gray or colour shading, density, page options and minimum pen width. **Window**, **Full**, **Full Hght** and **Full Scale** are sizing choices. **Print** sends the output to the selected graphics printer and **Dump** uses the screen-dump path. Check the Workbench printer driver first. |
| **Output → Postscript** | Set output scale, centre, offsets, width, height, minimum pen width and shading. Choose Print file, EPS or Illustrator under **Type**. Use **File** to write it. **Window** and **Full** offer size adjustments. All three file types were written by the demo. |
| **Output → Plot** | Plotter output described by the readme. The program setup has fields for X/Y units and bounds, origin, pen range and command strings such as initialization and pen-up/down. The demo displayed its notice for Plot. |
| **Import → DXF File, HPGL Plot File, Draw File, Text File** | Bring in a flat drawing, pen-plot stream, Draw file or text. Imports can be offered as a group. The readme calls DXF support simple. An ASCII R12 LINE and a small HPGL plot both loaded. |
| **Import → ILBM Background, Clear ILBM** | Load an Amiga IFF bitmap to trace over it, and remove it from the background when done. The bitmap is a visual reference. |
| **Export → DXF File, DXF only POLYLINEs, DXF only LINEs, Draw File, Draw File as Lines, DR2D File, ILBM bitmap** | The DXF, Draw and DR2D selections returned the demo notice. **ILBM bitmap** opens the Save Screen as IFF requester and writes the whole Plans screen, like SaveScreen. |
| **Memory, About Plans, Quit** (Right Amiga+Q for Quit) | View free memory, release and ARexx details, or end the session. Close confirmation matters in the demo because the native file cannot be saved. |

### Keep a copy from the demo

To keep vector linework, choose **Project → Output → Postscript**. Click the Type value and use the arrows to select the type. Check the displayed type before using **File**. At scale 1, an object four units wide starting at X=0 can be clipped by the right edge of the default 7.5-inch region. Set **Center X/Y** or fit the output region before writing. The output data uses the paper scale and does not carry the native drawing hierarchy or editable 3D model. For a perspective print, calculate a hidden-line projection first.

The Illustrator selection writes an early Illustrator-flavour EPS stream. It uses Illustrator operators and expects their definitions from the importing application. Use the plain EPS choice for stand-alone PostScript rendering.

To keep a bitmap of the screen, use **Project → Export → ILBM bitmap** or type `SaveScreen RAM:screen.iff` on the command row. It writes an IFF ILBM of the entire Plans screen, including the status area. If you send it through ARexx, the typed path need not appear in the image. This output preserves what you saw, including the projection of 3D geometry. Use a separate path to keep successive views.

## Command row and ARexx

Commands are usable at the command row and, with RexxMast running, by sending them to the port named at startup. Use `ListCommands RAM:PlansCommands` to write the command names and argument forms, then read the file with AmigaDOS `Type RAM:PlansCommands`. `Version` and `Why` are available to scripts. For example:

```rexx
/* Open a drawing, then generate a screen bitmap */
address 'PLANS.1'
'OpenDrawing SYS:Plans3DDemo/Drawings/BigBranch'
'SaveScreen RAM:branch-view.iff'
```

Spaces separate arguments and commas separate the coordinates of a single point. For example, `Rect 0,0 3,2` passes two points and `Block3D 0,0,0 3,2,1` passes two triples. The shorter modes are convenient for known geometry. Tools with a point-list argument have their own parsing rules. Use the argument dialog if the command line reports **Bad arg(s)**.

| Command families from ListCommands | Commands |
| --- | --- |
| 2D geometry | `Arc Arc3P ArcSCE Bezier Box Circle Circle2P Circle3P CSquare Dimension Ellipse IsoBlock IsoCyl IsoEllipse Line Point Polar Rect RLine Square Text TextCentered TextRight` |
| Edit, appearance and placement | `ArrayAngle ArrayLine Back Center CenterH CenterV Copy CopyParallel Distort Erase FillPat FillPen FlipH FlipV Front Hatch Layer LinePat LinePen LineWidth MirrorH MirrorV Rotate Scale Shear Translate TranslateCenter` |
| Drawing and block files | `BlockPart ImportText OpenBlock OpenDrawing PasteBlock QuitAll QuitDrawing SaveDrawing SaveScreen SetDrawing` |
| Defaults and display | `Redraw SetCirclePoints SetDims SetFillPat SetFillPen SetInherit SetLayer SetLinePat SetLinePen SetLineWidth SetText SetView2D WindowToBack WindowToFront ScreenToBack ScreenToFront` |
| 3D | `SetView3D SetSmooth3D HideLines3D Cyl3D Block3D Face3D Extrude3D Scale3D Rotate3D Translate3D` |
| Utilities | `ListCommands Spawn Version Why` |

The supplied readme explains the intended drafting and 3D workflows. The application menus, status prompts and command list supply the command names above. Other menu entries are described from their prompts and the readme where available.
