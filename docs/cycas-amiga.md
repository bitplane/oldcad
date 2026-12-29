# Using CYCAS 1.78 (Amiga, 2005)

[![A pump shed with its water tank](pictures/cycas-amiga.png)](https://youtu.be/wXCHfSDPdcI)

CYCAS is an architectural drafting program by Wolfgang Weidner and Verlag Anja C. Frese. Native drawings use `.CYC` or extensionless names in the Amiga release. Draw a plan at full size, give walls and openings heights, and use the same data to make an elevation or isometric drawing. The 2005 Aminet release makes the full 1.78 edition available free of charge. The application identifies itself as the 1997–98 program.

This guide uses the English Amiga release. The drawing walkthroughs and file checks come from the running program. The included English HTML manual, especially chapters 2–8, supplies details on command variants, configuration and printer setup.

There's a [film of drawing a pump shed](https://youtu.be/wXCHfSDPdcI) in it.

## Install and start

- Download [Cycas178_EN](https://aminet.net/package/gfx/3d/Cycas178_EN) or [Cycas178_DE](https://aminet.net/package/gfx/3d/Cycas178_DE), the complete English and German packages. The outer ReadMe contains the public licence code. The older ReadMe extracted from inside the installer dates from 1998 and predates this release.
- The installer requires Kickstart and Workbench 3.0 or 3.1, at least a 68020, 2 MB RAM, and about 3 MB disk space. Unpack the LHA, then double-click **Install** in Workbench. Choose the FFP build for a 68020/30 without an FPU. Choose FPU for a 68020/30 with an FPU or a 68040/60. The maker recommends at least 6 MB and a graphics board.
- Start the program from its installed drawer. For a CLI start, change to that drawer before running `Cycas.FFP` or `Cycas.FPU` so it can find `DAT`. Enter a name and the published code **548200795** in the first-run Registration window, then click **OK**. The generic name `CYCAS` with a blank company worked.
- If it starts in German, set **English** in Workbench **Prefs → Locale** and install the English catalog under `SYS:Locale/Catalogs/english`. For a minimal boot script, set `Assign LOCALE: SYS:Locale`. The screen uses the installed `CycasN.font` by default.
- The bundled manual is `Help/Content.html`. Open it in any browser from the unpacked files. To use the program's **Help** button, run `Help/SetupHelp` once in Workbench to select an Amiga browser. You can also read the HTML files on the host.
- In FS-UAE, the English FFP build worked with an A1200 profile, Kickstart and Workbench 3.1, 8 MB Fast RAM and software OpenGL. Boot your Workbench system and attach a writable hard-drive volume for the installed CYCAS drawer.

## Read the screen

The large blue-grey area is the drawing. The two-column list on the upper right chooses a family of commands. Buttons below it change with the family. The screen title shows drawing and active layer. Hold the right mouse button over the top or side of the screen to show the Amiga pull-down menus. Keep it down while moving to an item, then release.

The bottom left gives X and Y and tells you the current step, such as **Start point**, **Move/End point** or **Move/Confirm**. Read that prompt after each click. The long field below the view controls accepts numbers or text when its background changes to grey. In the drawing, right-click an element to inspect its geometry. Outside the drawing, right-click to leave a drawing command. Choosing a different command also ends the current one. Many drawing commands are ready to draw another object immediately.

### Points, distances and scale

- Place a point with the left button. A cross marks the provisional point. Press Return to confirm its location, or click in the drawing. For a two-point tool, the click that confirms the first point also proposes the second. One more click, or Return, confirms that second point. With the mouse alone, for a single line, click the start, click the end, and click again to confirm the end.
- For exact offsets, propose a point and press an arrow key while the prompt is asking for a point movement. Left/right choose signed X, up/down signed Y. Type the distance, Return to apply it, then Return again to confirm the point. You can apply X and Y offsets in separate steps. Pressing Return at the first point of a two-point tool proposes the second at that same position, a useful starting point for a numeric distance. For tools directly asking for a radius, length or angle, type the value in the active field and press Return.
- X increases rightwards and Y upwards. Coordinates in the status strip become relative to the current construction point. Angle zero points right with positive angles turning anticlockwise. A directional line between two snapped points can supply an angle without typing it.
- Draw full-size. **Project → Scale** on the right controls the paper-scale appearance of lettering, line weights and dashes. The scale beside **Gauge** changes with on-screen zoom. Printing and plotting have their own scale fields. Match the project and output scales when checking paper appearance.
- **Numeric format** changes entry and inspection units. Select metres, centimetres, millimetres, inches or feet and degrees or radians. Dimension figures have independent formatting.

### View, snap and layers

| Control | Use |
|---|---|
| **Gauge** | Place two points to read components, length and angle. It leaves no dimension on the drawing. |
| **+**, **–**, current view ratio | Zoom around the current centre. Clicking the ratio lets you set a new centre at the same magnification. |
| **O**, **A**, **Zoom** | Original 1:500 view, fit all elements, or enlarge a rectangle. A is a useful first step after loading a file. |
| **M**, **R**, arrow, redraw icon | Store and recall a view, pan, and redraw stale display areas. View controls can be used during a drawing command. |
| **Layers** | Work on one of 100 layers, numbered 0–99 in groups of ten. **Active** selects the editable layer, **Back** displays another behind it, and **Name** edits its label. An X beside a row means it contains elements. Off layers are hidden. |
| **Undo** | Reverses the latest change. A second press redoes it. Preferences controls undo memory. |
| **+GL**, **–GL** | Draw in the guide-line colour, or delete all guide elements. +GL stays on, also after New, until clicked again. Guide elements stay out of print and plot output. Edit → Change can give one a normal pen. |
| **Snap**, **?** | Toggle the snap rectangle and configure its radius and eligible points. Endpoints, midpoints, wall and opening corners, text anchors and shape vertices can serve as reference points. Enable costly circle intersections when needed. |
| **I**, **M**, **D** beside Snap | Construct a temporary intersection, midpoint or division point during point input. For I choose two elements. For M or D place the endpoints of an imaginary segment. For D enter the number of parts and the division to use. |
| **Help** | Starts the configured browser for the local manual. |

You can snap to visible background layers while drawing on the active layer. Print and plot use visible layers. DXF output and the normal selection tools work from the active layer, so check **Active** before selecting **All**. To move material between layers, use Symbol/Clipboard Cut or Copy, change layer, then Paste at the same reference point.

### Selection

Commands such as Delete, Change, Save-Part and most exports replace the right panel with **Select**. White indicates selected geometry. **Active** adds, **Passive** removes, and **Switch** toggles. **Element** picks individually, **Range** uses two opposite corners, and **Group** picks a group as a whole. Range tests full containment for ordinary elements, the centre for circles and related curves, and the anchor for text. **All** selects the active layer. **Last** recalls the last selection. **Filter** and its **?** restrict selection by pen or line type. **Point** and **Opening** are available when an operation can work on sub-elements. Click **OK** to apply or proceed, or **Cancel** to leave.

## The pull-down menus

| Menu | Commands |
|---|---|
| **Project** | **Info**, **New**, **Load**, **Save**, **Load-Part**, **Save-Part**, **Load-DXF**, **Save-DXF**, **Quit**. The right-side Project list also saves and loads drawing preferences and sets display scale. **New** clears all layers. Save or discard changes before loading another project. |
| **Clipboard** | **Cut**, **Copy**, **Paste** are the same operations as in Symbol. Choose elements, then their insertion origin. On paste place the origin and confirm it again for zero rotation, or give a direction point. |
| **Output** | **Plot** and its **Preferences**, **Print** and its **Preferences**, **Export-LWOB**, **Export-RPL**, **Export-EPS**. See [Files and output](#files-and-output). |
| **GUI-Setup** | **Font**, **Screenmode**, **Palette**, **Original**, **Venus**, **Ocean**, **Buttons**, **Aspect ratio**, **Save**. Palette edits colours, and the three named entries select palettes. Buttons chooses the Mario, Frank or Egon button style. Keep the UI font small and choose an interlaced or graphics-board mode if it suits the display. Calibrate aspect ratio using the width and height of the visible drawing area and check with a square. Save writes the GUI setup. |
| **Path** | **Drawings**, **Symbols**, **DXF**, **LWOB**, **RPL**, **EPS** select the default drawers for the corresponding file requesters. **Save** keeps those choices. `DAT/prefs/path` holds paths, and `DAT/prefs/gui` holds the interface setup. |
| **Preferences** | **View** switches exact circles, pen weights and line types, black display, guide points, patterns and room outlines. **Numeric format** selects distance and angle units. **Dimension chains** controls linking and offsetting crowded figures. **Undo memory** sets the undo allocation. Project **Preferences → Save** can store a reusable set of these and the tool dialogs. |

The manual lists right-Amiga shortcuts **N**, **L**, **S**, **Q**, **I** for New, Load, Save, Quit and Info, **X/C/V** for the clipboard, **P/D/Y** for plot, print and LWOB, **O** for the original palette and **U** for undo memory. Plain **L/K/W/O/M/T** start line, circle, wall, opening, dimension or text, **V/C/D/S/A** start move, copy, rotate, mirror or change, **U** undoes, **Del** deletes, and **Space** centres on the pointer. Keypad **5** fits all, the other keypad numbers pan, **+/-** zoom, **/** gauges and **\*** opens Layers. **F1–F4** select black/yellow/red/blue pens, **F5** sets weights, **F6–F9** select solid, short dash, long dash or dash-dot, and **F10** sets line patterns.

## Draw and change 2D elements

### Line

**Line** takes two points. The three buttons below it constrain horizontal, vertical or angled lines. The angled tool also asks for angle and then length. **Parallel** offsets a selected line or wall edge by a distance and side, or passes a parallel through a point. **Orthogonal** makes a perpendicular to a chosen edge, through a point and to a specified length. **Frame** draws four independent lines from opposite corners. Its offset variant uses a positive value outside and a negative value inside an existing frame. **N-Polygon** asks for side count, centre and a corner or radius.

For **Join**, select the parts of two lines you want to keep. Its two variants add a mitre of a given length or an arc of given radius. **Attach** selects an extended reference edge first, then lines to extend. **Extend** extends the chosen end to the next intersection. **Erase** removes the interval between two projected points, including a zero-width split. **Delete-Part** removes the segment between intersections at the click. **Cut with** splits selected lines at a reference cutter. **Delete** removes the selected lines.

### Circle

**Circle** asks for centre, confirmation, then radius. For example, click a centre, press Return, type `8`, and press Return for an 8 m radius with default units. **3 Point** uses three points on the circle. **Arc** takes centre, start and end counterclockwise. The alternate **3 Point** arc passes through the middle point on the way from first to last. **Parallel** and **Point** offset an existing arc or circle by distance/side or through a point. **Erase** removes an anticlockwise arc between two positions. **Ellipse** asks for the centre and then a corner point, which gives the two radii; it asks for no rotation. **Frame** uses the opposite corners of its bounds. **Spline** asks, in this order, for Start point, End point, 1st Point and 2nd Point (the two controls of a cubic Bezier curve). **Dissolve** turns a spline into lines. The Line, Circle, 3D and Unit lists share their four pen and line-type buttons.

### Text

Use **0 Degrees** for horizontal text, **90 Degrees** for vertical, or **Text** to supply a direction. Choose an anchor and confirm it. Type one line per Return and press Return on an empty line to finish. **Format** selects left, right, centred or justified alignment. Justification uses a specified width. **Size** is in paper millimetres. The **?** dialog selects font, character width and spacing, line spacing, pen and line type. **Alter → Content** edits one existing line. **Format**, **Size** and **Style** apply new alignment, size or font to selected text. Construction crosses show text anchors if guide points are on. A large view zoom helps with small lettering.

### Patterns

Use **Input → Polygon** for a boundary, or **Range** for a rectangle. For a polygon, continue placing points, then snap back to the first to close it. **?** chooses hatch or dots. A hatch can combine two families of lines with independent angles, spacings, pens and line types. Zero spacing suppresses that family. **Add → Polygon/Range** extends a pattern or cuts holes, with the **+** switch choosing addition. **Alter → Pattern** replaces the style, **Angle** rotates the hatch, **Space** changes spacing and **Origin** sets a new alignment point. **Dissolve** converts the hatch to independent geometry.

### Edit

| Command | What to supply after selection |
|---|---|
| **Move** | Numeric offsets or a reference point and destination. Choose **Point** during selection to move corners or endpoints independently. **Opening** lets you move an opening along its wall. Moving the opening outside the wall plane removes it. |
| **Copy**, **Multi** | A displacement, or one origin and repeated destinations. |
| **Series**, **Polar** | Count including the original, then spacing for a linear series or centre and sweep for a polar one. |
| **Rotate**, **Mirror** | Centre and angle, or two points on a mirror axis. Switch **+** on to retain the original alongside the result. |
| **Stretch** | Fixed point and X/Y factors, or a reference distance. |
| **Change**, **Pen**, **Line** | Choose style first, then select. Change applies both choices, and the other two apply just one. |
| **Delete** | Select the objects to remove and confirm with **OK**. |

## Make a plan and model

1. In **Wall**, click **?**. Set a preset index, material, pen, base and height. There are ten presets. Thickness matters for **Axis**, **Side** and **Angle**. **Wall** itself takes diagonal corners, setting both length and thickness directly: click one corner, then the other, then confirm. An end corner equal to the start gives **Wall thickness was not defined !**. For a simple test, draw a long, narrow rectangle with that command. It already has height.
2. **Axis** puts the wall either side of the axis you give. **Side** asks which side of that line to fill. **Angle** asks for direction, start and length. **Join** trims or extends meeting walls. **Attach** extends selected walls to a reference edge, **Extend** uses the next intersection, and **Erase** cuts a length out. After walls meet edge to edge, **Connect** or **All** cleans out the dividing lines. **Separate** or **All** restores previously removed lines before another cleanup. **Alter height** changes base and height. Right-click a wall to inspect them.
3. Choose **Opening**, **Door** or **Window** in the Opening list. The **?** buttons specify symbol, base relative to the wall, height, and stop width and depth. Select an edge of the wall. With **!** on, use the displayed width, place and confirm the start and choose the direction. With **!** off, give both ends. Indicate the outside face. For a door also choose the leaf orientation. After confirming, the wall lines break and the 3D wall has the opening. **Alter → Opening/Door/Window** replaces the symbol or sets door handing. **Height** changes base/height, **Dissolve** reduces the symbol to lines/arcs, and **Remove** closes the opening.
4. Use **Dim → 0 Degrees** to place a horizontal chain away from the wall. Confirm the location, then catch and confirm each point to measure. A right-click outside ends the chain. **90 Degrees** works vertically and **Dim** takes an arbitrary angle. **Auto** takes a cut line and measures intersections with wall edges along it. **Height** adds a figure under a segment. **+ Point** and **– Point** adjust the chain. The **?** presets govern point markers, units, extension lines and letter size. Use **Alter → Value** to override a figure, **Move** to reposition it, **Size/Style** to adjust lettering, and **Original** to restore computed layout and quantities. An asterisk flags a manual figure on screen. With **Preferences → Dimension chains → Link to elements**, snapped measuring points follow matching geometry during Edit → Move → Point.
5. **Room → Input → Range** describes a rectangular room, and **Polygon** accepts a closed boundary. Place the label, then enter the name and number if enabled. **?** chooses which of description, number, area or volume appear and sets base, height and area factor. Label style comes from Text. **Add** joins or subtracts a rectangle or polygon. **Alter** changes description, number, factor, height, inscription options or label position. A room boundary is editable geometry and can be independent of the nearest wall.
6. Open **3D**. The centre projection button is plan. The four edges of the grid are elevations, and the corners are four isometries. Click an isometry and use **A** if the object is off screen. For a perspective set **Eye** and **Target** with heights before clicking **Pers.**. The live perspective is a wireframe view. Select **Wire** or **Hidden** to compute two-dimensional lines, then choose a destination layer, or **Delete Results** to discard the preview. To see the stored result as editable lines, switch back to plan and make that layer active.

### 3D and Unit commands

The 3D input tools are finished at the prompt below the drawing, not with a button: nothing is added until the last question is answered. **3D-Line**: click the start, the end and confirm, then type **Base** and Return, **Height** and Return; the start gets Z = base and the end Z = base + height. **Polygon** is a flat face: click and confirm each corner, snap to the first corner and confirm to close it, then type **Base** and Return. **Prism** is entered the same way, followed by **Base** and then **Height**. **Tube** asks Center, confirmation, Radius, Base, Height and then the number of segments, each ended by Return. After an object the tool asks for the next one. **Cuboid** takes opposite corners with Z, or two plan points followed by base and height. Enter relative Z with the `Z` key in plan and isometric views. In elevation or isometry, snap to existing corners to recover their depth. Coincident projected points can hide separate points in space. **Material** assigns a name to later geometry and **Alter** changes it on existing objects. **Delete** removes selected 3D objects.

**Unit** provides **Gable Wall** (base, wall height, gable rise, plan corners), **Ceiling** (base, height, footprint), **Beam** (width, base, height, axis), **Pillar/Round Pillar** (section or radius, base, height, positions), **Stairway** (width, riser, nosing, step count, base, height, start and end) and **Profile** (mullion and transom counts, then an opening). The profile adds glazing. Material and its alter command work as in 3D. Geometry can be moved in XYZ via Edit. Two points set a 3D rotation axis, three set a mirror plane, and Stretch accepts a Z factor. Polar arrays can add a vertical offset per copy.

Material names refer to small editable files in `DAT/mat`. `COLOR` has three 0–255 components, `TRANSPARENCY` and `BRILLIANCE` are percentages. A missing material falls back to the default. The files matter for 3D export. `DAT/fonts` supplies vector fonts, separate from the Amiga UI font.

## Symbols and drawing parts

**Symbol → Save** selects elements and asks for an insertion point. **Load** chooses a library file, places its origin, and asks for angle. Confirm the same point again for zero rotation. Loaded symbols become groups of regular elements. **Group → Create/Ungroup** creates or dissolves this selection relationship. The grouped pieces can still be edited separately. **Delete** removes a symbol file. **Library → New/Delete** manages drawers. Library Delete requires the drawer to be empty and closed in Workbench. **Cut/Copy/Paste** uses the same insertion-point idea in memory.

**Project → Save-Part** saves a selected subset of one active layer. Enter a basename, since CYCAS appends `.part`. **Load-Part** adds the geometry to the active layer and starts a move. Leave the move and use **A** to see the part at its original coordinates, or give a displacement to reposition it. The supplied symbols are in `DAT/sym`, the sample projects are in `DAT/draw`, and `DAT/dia/default.prefs` seeds new sessions.

## Files and output

| Format | Use it in CYCAS |
|---|---|
| Native drawing | **Project → Drawing → Save/Load**. Choose the drawer and file in the Amiga requester. A new file starts as `Untitled.CYC`. The bundled 1.78 examples have no suffix. The file contains the whole project, all populated layers, tool settings and project preferences. |
| Part, symbol, preferences | Save-Part/Load-Part, Symbol Save/Load, or Project Preferences Save/Load respectively. They are separate file contents. Name your own files clearly because the requesters will also accept names without extensions. |
| DXF | **Project → DXF → Save/Load**. Export 2D or 3D, use the selection list, and choose the axis/reflection settings when needed. It operates one layer at a time. According to the manual, DXF blocks are unsupported and dimensions export as text and lines. |
| EPS | **Output → Export-EPS**, select elements, then **OK** and name the file. Bounds are computed automatically. EPS is for placing or printing the drawing elsewhere. |
| LightWave LWOB and Real3D RPL | **Output → Export-LWOB/Export-RPL**, choose **All data**, **Visible data** or **Select**, then place and confirm an origin. Save the file. Use geometry with real Z heights. The exports carry 3D surfaces and materials. The Real3D macro uses solids where possible and facet geometry elsewhere. |
| HP-GL | In **Output → Plot → Preferences**, set a disk filename under **Device / Filename** in place of `PAR:` or `SER:`. Set paper width/height, scale, resolution, orientation, origin, pen mapping and any start/end commands. Choose **Plot**, confirm the scale, then place and confirm the origin. Answer **No** at the pen-change prompt to write the disk file in one pass. |
| Printer | Set Workbench Printer and PrinterGFX preferences. CYCAS **Print → Preferences** sets paper, scale, 0°/90° orientation and four pen weights. Choose **Print**, place and confirm the lower-left origin. The Amiga printer device handles the output. Select printable paper limits manually if **Max** is unreliable. The manual's shell example uses `setenv cyscale 1.011` for compensating a measured vertical distortion. |

Keep a native master if you export to another format. Use **A** to regain a drawing after changing layers or projection. Use explicit names in the save requester after **New**, which can leave the previous drawing name displayed. If circles look oval on the emulator, adjust **GUI-Setup → Aspect ratio**.

The bundled extensionless **Kitchen** sample and the saved Amiga 1.78 projects open under **Drawing → Load**. A Linux 2.08 native `CYCV` file gave **File format Error** and left the drawing area empty. Save your current work before trying a file of uncertain origin. Use **DXF → Load** for DXF and click **A** after import to see the added geometry. The 2D export and both 3D variants imported, with 3D faces visible in an isometric projection.

Open `10-cuboid.cyc` to see the wall, window and cuboid. Its reopened 3D view is shown in `10-cuboid-isometry.png`. Native 1.78 projects use the `FORMCYB3001` signature.

## Sources in the release

The 2005 outer AmigaGuide ReadMe supplies installation, attribution and release information. The English installer places `Help/Content.html`, the tutorial, the index and the manuals it links under `Help/`. Chapters 3 and 4 explain the 2D drawing workflow, chapter 5 covers 3D, chapter 7 describes output devices and formats, and chapter 8 covers configuration and shortcuts. The quick triangle, square and garage exercises are in `Help/tut.html`.
