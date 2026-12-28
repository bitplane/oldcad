# Using EasyCAD for Windows 4.07 (Windows 3.1, 1995)

[![A gasket for a cistern](pictures/easycad.png)](https://youtu.be/m-dNv5JtKKQ)

EasyCAD for Windows is a 2D drafting program from Evolution Computing, designed and written by Michael Riddle, Susan Montooth, and Kenneth J. Hill. Draw at full size in the units of your choice, then set a view and scale for printing. This guide covers the English 4.07 demo dated 10 July 1995 and the changes in [4.50](#easycad-450), dated 7 February 1996. The 4.07 demo opens and edits drawings and disables saving and file export. Version 4.50 saves ECW, DXF, and Windows Metafile files.

The controls and command names below follow the shipped `ECAD.MNU`. The shipped `ECAD.HLP` is the command manual and supplies the procedures and options. The walkthroughs marked **Checked in 4.07** were run in the demo. The file compatibility table reports observed results separately from the ranges advertised by the program. The shipped `ECAD.MAC` supplies examples of macro syntax.

[Start](#start-easycad) · [Coordinates and selection](#exact-points-distances-and-selection) · [Files and printing](#file-and-printing) · [Draw](#draw) · [Edit](#edit) · [Layers](#view-and-layers) · [Parts and symbols](#parts-groups-and-symbols) · [Automation](#scripts-and-macros)

There's a [film of drawing a gasket for a cistern](https://youtu.be/m-dNv5JtKKQ) in it.

## Start EasyCAD

Run `SETUP.EXE` from the distribution in a 16-bit-capable Windows environment, then start `ECW.EXE` with its installed directory as the working directory. EasyCAD needs its companion files there, including `ECWCTRL.DLL`, `ECAD.MNU`, `ECAD.HLP`, and its optional `.XP` modules. Use the version of each module supplied with your copy. `ECWSFP.EXE` and modules whose distribution names end in `S` are the software floating-point variants. A recent Wine build with working Win16 support is another way to run the program. The 4.07 demo was distributed on the [Your Computer cover disc](https://discmaster.textfiles.com/browse/18337) in `Demos/Graphics/EASYCAD`.

An empty session starts with `WORK.ECW`. Try **File → Open**, choose **EasyCAD Drawing**, open `SQUARE.ECW`, and use **View → Zoom → Extents** (`ZEXT`). You should see a square with diagonals, a circle, and a smaller arc. `FILLS.ECW` demonstrates fills and hatches. `SAMPLE.ECW` has curves, dimensions and lettering. Its file-text example needs `DEMOTEXT.TXT` in the program directory. If you unpacked the installer files manually, use their installed names. For example, the unpacked `SQUARE.EC` and `ECAD.HL` belong under `SQUARE.ECW` and `ECAD.HLP`.

The twelve menus are across the top. The color bar is on the left and the icon bar on the right. Stay on the bottom prompt while working. `Command:` means EasyCAD is ready for a command. If a different prompt is present, supply the requested value or finish the current operation first.

| Control | What it does |
| --- | --- |
| Left mouse button | Pick a menu, entity, point or value. At some distance prompts the first pick begins a two-point measurement. |
| Right mouse button | Accept a displayed default, end a series, advance from picking entities, or back out when there is no default. |
| Enter | Submit typed input. At many prompts, an empty Enter accepts the default or ends a point list. At a bare command prompt it can repeat the preceding command. |
| Esc | Interrupt a command or redraw. Finish a path, polygon or spline with the right button or empty Enter so the completed entity is committed. |
| Color bar | Set the color for new entities, or answer a color prompt, from slots 0–15. The small rectangle marks the current color. |
| Right icon bar, top to bottom | Zoom In ×2, Zoom Out ×2, Zoom Center, Zoom Window, Zoom Extents, Zoom Last, Layers, Entity Style, Dimension Style, Text Properties, Help. These are view and settings shortcuts. |
| **Tools** | Toggle the scrollbars, the side bars and the tracking/status line. Use the line's mode controls to display absolute, relative or polar cursor positions. |
| **Grid**, **Ortho**, **CsrSnap**, **Snap**, **Unlock** | Show grid dots, constrain point picks to horizontal/vertical motion, show cursor jumps when snapping, round point picks to the snap lattice, and temporarily let you work on individual members of a group. |

Text commands are case-insensitive. This guide writes them in uppercase. Type a command followed by Enter. Then give each input at its prompt. The bottom line may show the last used value in brackets. A placement command often stays active to place another entity. Right-click or check the prompt after each placement. With a dynamic preview, some tools also use Shift to move or change the handle, Ctrl to resize and Shift+Ctrl to rotate. The applicable keys depend on the tool.

## Exact points, distances and selection

Set **Specs → Units** (`UNITS`) before a scaled job. A new drawing starts with one drawing unit equal to one inch, according to Help. The drawing unit is used by coordinates and distances. The distance display format and precision govern reports and tracking. Display rounding can conceal a difference between two points.

| Input | Meaning |
| --- | --- |
| `5,3` | Absolute X and Y, measured right and up from the drawing origin. Negative positions are valid. |
| `@4,2` | Relative Cartesian displacement from the reference point, normally the previous point. |
| `<90,2` | From the reference point, go two units in the absolute direction 90°. |
| `~90,2` | From the reference point, turn 90° relative to the direction of the previous two points, then go two units. |
| `3+1/2` | Three and a half units. The plus joins the whole and fractional parts. Help also describes feet-and-inch inputs such as `3'6"`. |
| Two picked points at a distance prompt | Use the distance between those points as the numeric value. |

Angles are in degrees, measured counterclockwise from the rightward horizontal. A negative angle goes clockwise. Leave spaces out of numeric point tokens. To pick a precise point off an existing entity, choose a modifier from **Mod** while the command is asking for a point. For example, use **F5** and click near the desired endpoint. If your clicks appear displaced, check **Snap** and **Ortho**. Typed coordinates and entity modifiers take precedence over the ordinary snap latch.

Most edit, copy, group and report commands use two selection dialogs. First choose a method, then choose **Do It** in the second dialog to commit. The second dialog also offers **And** to restrict the set, **Or** to add to it, and **Not** to subtract matching entities. A gray highlight marks picks.

| Method | What to supply |
| --- | --- |
| **Each** | Click each entity, then right-click to finish selecting. Zoom in if the pick box hits neighboring geometry. Pick text at its baseline, a wide path on its boundary or frame, and a smooth path on the frame when frames are on. |
| **Window** | Pick opposite corners of a rectangle. An entity qualifies when a significant point is inside the rectangle, according to Help. Watch the highlight before editing. |
| **Layer**, **Type**, **Color**, **Style** | Choose the corresponding named layer, entity type, palette number or style. **Like** can obtain the layer, color or style from an example entity at the corresponding prompt. |
| **All** | Select drawing entities on eligible layers, including those outside the window. Hidden and frozen layers are generally skipped. A locked group spanning multiple layers can affect that boundary. |
| **Prior** | Reuse the entities affected by the last successful operation. After a copy command this selects the copies, so you can change their color or copy them again. |

**Checked in 4.07.** In a fresh drawing enter `BOX`, then `2,2` and `@4,2`. Enter `CIRR`, give the radius `.35` and the center `5,3`, then press Esc. Use `ZEXT`. The hole is nearer the right edge. Run `LIST`, choose **All**, then **Do It**. The box is reported as a closed path and the circle is reported with center and radius. Press OK to return. **Ctrl+Z** runs Undo.

## File and printing

| File menu | Command | Use |
| --- | --- | --- |
| New | `NEW`, Ctrl+N | Start a blank `WORK.ECW` and reset drawing defaults. If a demo keeps the old drawing on screen, restart to get a blank sheet. |
| Open | `OPEN`, Ctrl+O | Replace the current drawing with the selected file. The menu offers ECW and older FCD types, and DXF with its converter. Check the drawing itself because the 4.07 demo can retain the old title. Opening another drawing in the demo can discard the current contents without a save prompt. |
| Save | `SAVE`, Ctrl+S | Save under the current drawing name in an edition with saving enabled. |
| Save As | `SAVEAS`, Ctrl+A | Pick EasyCAD Drawing, Windows Metafile or AutoCAD (DXF), then choose the destination and name. An ECW Save As switches the working name to the new native file. |
| Print | `PRINT`, Ctrl+P | Pick a view and scale, preview the sheet, then print or use the driver's print-to-file option. |
| Print Setup | `PRINTSU` | Pick an installed Windows printer, paper size, orientation and resolution. |
| DXF Open, DXF Save | `DXFIN`, `DXFOUT` | Open an exchange file via `DXFIN.XP`, or export via `DXFOUT.XP` on a save-enabled edition. |
| Restore | `RESTORE` | Reload the last saved version of the active drawing. Protect any changes you need before proceeding. Undo is unavailable after Restore. |
| Rename | `RENAME` | Change the active drawing's name. Commit it to disk with Save in an edition that supports it. |
| Discard | `DISCARD` | Clear the working entities. Help describes using Restore to recover the last saved copy. |
| Delete | `DELETE` | Delete the chosen drawing file from disk. Use on a disposable copy. |
| Update | `UPDATE` | Use the external updater to convert one or more older ECW or FCD files to the current ECW version. Use copies of the inputs and a separate destination. |
| Menu | `MENU` | Load a plain-text `.MNU` file. Copy the shipped menu to a separate filename before customizing it. |
| Script | `SCRIPT` | Run a plain-text `.SCR` file of EasyCAD commands. See [Scripts and macros](#scripts-and-macros). |
| Exit | `EXIT` | Close EasyCAD. In a full edition, respond to the save prompt if the drawing has changes. |

### Drawing compatibility

| Input or output | 4.07 behavior |
| --- | --- |
| ECW 4.02 and 4.07 | Both read successfully through Open. All fourteen bundled sample drawings displayed across fresh runs. `SAMPLE.ECW` and `EXETER.ECW` from the 4.07 package have 4.07 headers. |
| ECW 4.11 and 4.50 | In Windows 3.1 the 4.07 demo displayed the 4.50 package's 4.11 sample and three original 4.50 drawings, including the symbol and wide path examples. |
| EasyCAD DOS FCD | Go to **Specs → Configure XPs → Install**, select `UPDATE.XP`, then confirm the main dialog with **OK**. Use **File → Open → EasyCAD 2.33+ Drawing**. DOS EasyCAD 2.60 and 2.67 samples displayed. The 2.33+ wording is the file filter's advertised range. |
| ASCII DXF | Install `DXFIN.XP` the same way and use **File → DXF Open**. R12 (AC1009) and R14 (AC1014) examples with tables displayed. A minimal R12 input without tables opened to an empty view. Use `ZEXT` and inspect the actual entities. |
| ECW, DXF and WMF writing | The 4.07 demo refused Save and all three Save As formats. DXF Save also failed to write output with the export module configured. WMF is offered as an output type in the Save As dialog. |

In the 4.07 demo, Write Part also raised the demonstration limit. Save Macros does work and can preserve commands that rebuild a drawing.

If Open or a conversion closes the application, start again and open that file first. This recovered earlier ECW and FCD checks. Use a fresh session after configuring a converter if the first attempt hangs. Keep originals and compare the visual extent, geometry, styles and dimensions after an import.

The Print dialog described by Help lets you choose **Entire drawing**, the **Current view**, or a **Named view** saved with `SVIEW`. Hidden entities can still influence the scale and position of **Entire drawing**. Use a named view when that margin matters. Start with **Fit to page** for a proof or set **Paper distance** and **Drawing distance** for a measured scale. For a 1:96 scale, enter distances in the same units with values 1 and 96. **Setup** changes paper orientation and print quality options depend on the Windows driver. **Swap black and white** exchanges palette colors 0 and 15. **Print to file** creates printer-driver output for later printing. In Windows 3.1, 4.50 with an Apple LaserWriter driver on the FILE: port produced a PostScript page. The 4.07 demo displayed the Print dialog but refused the job on confirmation.

## Clipboard

| Clip menu | Command | Use |
| --- | --- | --- |
| Copy | `CLIPCOPY`, Ctrl+C | Select drawing entities, confirm, and give the clipboard origin. Help lists EasyCAD data, a Windows metafile, and a bitmap as the clipboard representations. |
| Cut | `CLIPCUT`, Ctrl+X | Copy the selected entities and remove them from the working drawing. |
| Paste | `PASTE`, Ctrl+V | Place EasyCAD entities copied to the Windows clipboard. In 4.50, enter scale, rotation and insertion point. The clipboard origin becomes the placement handle. Help also describes pasting plain text as a text entity with the current text properties. |
| Options | `CLIPOPT` | Set bitmap width and height in pixels and the metafile's largest dimension in inches or centimeters. Help gives bitmap defaults of 320 × 320 and a metafile extent of 5 inches. |

The 4.07 demo refused Clipboard Copy. **Copy → Copy** is the drawing command for making duplicates at new coordinates in the same sheet. Use **Clip → Copy** when transferring a selection through the Windows clipboard.

## View and layers

| View menu | Command | Use |
| --- | --- | --- |
| Redraw | `REDRAW` | Rebuild the view after an edit leaves screen artifacts. Esc interrupts a lengthy redraw. |
| Background | `BKGND` | Pick a palette color or enter its number. The background applies to the drawing window. Help lists color 16 as the system command-line background. |
| Origin | `ORIGIN` | Give the point that will become (0,0). This changes drawing coordinates and the insertion handle of a saved part. Undo is unavailable after changing the origin. |
| Zoom → Pan | `PAN` | Pick a point and where it should appear in the window. |
| Zoom → Window | `ZWIN` | Give two opposite corners. Typed coordinates can extend beyond the screen. |
| Zoom → Center | `ZCEN` | Give a new center while keeping magnification. |
| Zoom → In, Out | `ZIN`, `ZOUT` | Enter a magnification factor. The icons use a factor of two. |
| Zoom → Width, Height | `ZWID`, `ZHGT` | Set the window's horizontal or vertical span in drawing units. |
| Zoom → Extents, Last | `ZEXT`, `ZLAST` | Fit the drawing or recall the preceding zoom and position. |
| Save View, Select View | `SVIEW`, `VIEW` | Name the current view, or recall, edit or delete stored views. Help lists special Startup and Last views. |
| Layers → Set Current | `SETLAYER` | Choose the work layer. The layer icon or `LAYERS` opens Layer Management. |
| Layers → Hide, Show | `HIDE`, `SHOW` | Remove a layer from the visible and printed drawing or make it visible again. |
| Layers → Hide All, Show All | `HIDEA`, `SHOWA` | Change visibility across the drawing. Check the current layer before editing. |
| Layers → Freeze, Thaw | `FREEZE`, `THAW` | Protect a layer from editing or remove that protection. A visible frozen layer can still serve as a construction reference. |
| Layers → Freeze All, Thaw All | `FREEZEA`, `THAWA` | Apply or remove layer protection across the drawing. |

**Checked in 4.07.** Run `LAYERS`, click **New**, enter `Marks`, click **Set Current**, then **OK**. The arrow marks the current layer. Choose red and place a point or another circle. `LIST` reports its layer separately from its color. Use `HIDE` on Marks to see the base work and `SHOW` to bring the marks back. Existing entities change layers with **Edit → Change → Layer**. Help specifies two built-in layers, Standard for ordinary new work and Merge for part insertion. Entities on a part's Merge layer are brought onto the destination drawing's current layer.

## Draw

Choose the style, layer, and color before drawing. A **path** is a single entity with several connected segments. **Line** creates individual segments. A **polygon** closes the last vertex back to the first. A closed entity can carry a fill. For a continuous contour that combines arcs and straight edges, form a multipoly after drawing its pieces.

### Points, lines, circles and arcs

| Draw menu | Command | Inputs and result |
| --- | --- | --- |
| Point | `POINT` | Pick each position. A point is a single drawing pixel and may be hard to see at some color settings. |
| Line, or Lines → Line | `LINE` | Start, then successive endpoints. Finish at the next-point prompt. |
| Lines → Double Lines | `DBLN` | Separation, starting point, then successive points. Shift changes which side acts as the placement handle. |
| Lines → Perpendicular | `LNPRP` | Pick a reference entity and the endpoint of the perpendicular. Repeat for other endpoints as needed. |
| Lines → Perpendicular at length | `LNPRPL` | Give the length, select the reference entity, then indicate the point or side on the perpendicular. |
| Lines → Tangent to two entities | `TANGENT` | Pick two entities close to the desired tangencies. Two circles can have inner and outer solutions. |
| Circles → Center and Point On | `CIRP` | Center, then one point on the circumference. |
| Circles → Diameter and Center | `CIRD` | Diameter, then one or more centers. |
| Circles → Radius and Center | `CIRR` | Radius, then one or more centers. |
| Circles → 2 Point Circle | `CIR2` | Two opposite points of the diameter. |
| Circles → 3 Point Circle | `CIR3` | Three points on the circumference. Use three noncollinear points. |
| Circles → Tangent to 3 | `CIRTAN3` | Pick three reference circles or arcs where the tangent circle should touch them. |
| Circles → Donut | `DONUT` | Inner diameter, outer diameter, then center. The resulting multipoly can fill the ring. |
| Arcs → Center and Radius | `ARCR` | Center, radius, beginning angle, ending angle. Angle prompts can accept a picked direction. |
| Arcs → Center, Start, End | `ARCS` | Center, start point, end direction. The start point fixes the radius. |
| Arcs → Start, Middle and End | `ARC3` | Start, point on the arc, end. |
| Arcs → Start, End and Bulge | `ARCB` | Start and end first, then a point to set the bulge. |
| Arcs → Chained | `CARCD` | Start, a point defining the first tangent direction, then each arc endpoint. Each arc carries its terminal tangent on to the next. |
| Arcs → Wedge | `ARCW` | Same inputs as `ARCR`. The two radial sides close the arc into a fillable sector. |

### Ellipses, paths and curves

| Draw submenu | Command | Inputs and result |
| --- | --- | --- |
| Ellipses → Center and Axis Points | `ELIPP` | Center, then an endpoint of each perpendicular axis. Either axis can come first. |
| Ellipses → Circle at Angle to Window | `ELIPC` | Center, axis endpoint, and an angle of tilt to the screen plane. The tilt controls flattening and the axis endpoint controls orientation. |
| Ellipses → Center and Inclination | `ELIPI` | Center, inclination of the major axis, then the two full diameters. |
| Ellipses → Elliptical Arc | `ELIPA` | Center, two axis endpoints, then start and end angles. |
| Paths and Polys → Box | `BOX` | Two opposite corners of an axis-aligned closed path. |
| Paths and Polys → Path, Polygon | `PATH`, `POLY` | Give nodes in order. Finish with right-click or Enter. Polygon joins the last node to the first. |
| Paths and Polys → Regular Polygon | `RPOLY` | Number of sides, center, then the first corner, which fixes size and rotation. |
| Paths and Polys → Wide Path, Wide Poly | `WPATH2`, `WPOLY2` | Give the width first and then the nodes down the centerline. Wide Poly closes the path. Use these command names from the 4.07 menu file. |
| Splines and SPolys → Bezier | `BEZ` | Give the two ends first and then the two control points. |
| Splines and SPolys → Cubic B-Spline, Cubic B-SPoly | `SPLINE`, `SPOLY` | Give the control nodes, then finish. The B-SPoly is the closed form. |
| Splines and SPolys → Parabolic Spline, Parabolic SPoly | `PSPLINE`, `PSPOLY` | Give the control nodes, then finish. SPoly closes the curve. |
| Arrows → Path, Arc, Spline | `PATHA`, `ARCA`, `SPLINEA` | Give path nodes, three arc points, or spline nodes. EasyCAD uses the current arrow style at the tip. |
| Double Arrows → Path, Arc, Spline | `PATHDA`, `ARCDA`, `SPLINEDA` | Same construction with heads at both ends. |

The thin frame is a picking aid for wide paths and curves. Use **Specs → Toggle Frames** (Ctrl+F) to show or hide it. A spline's smooth edge typically interpolates the ends and follows the shape of the interior control nodes.

### Text, dimensions, and finishing

| Draw menu | Command | Inputs and result |
| --- | --- | --- |
| Text → Text | `TEXT` | Type the words, enable **Multi line** if needed, confirm and place the insertion point. Use TrueType fonts available to Windows. The fresh drawing defaults described by Help are height 0.20, baseline angle 0°, stretch 1 and left justification. |
| Text → File Text | `TFILE` | Choose an ANSI text file and place it with the current text settings. Keep the external file available to EasyCAD. An absent file can show a missing-file label when the drawing opens. |
| Dimensions → Horizontal, Vertical, Parallel | `DIMH`, `DIMV`, `DIMP` | Pick two points and a position for the dimension line. At the first prompt you can also press Enter and pick an entity. Horizontal measures X, Vertical measures Y, and Parallel measures the distance along the measured span. |
| Dimensions → Angular | `DIMA` | Pick the vertex and a start point that sets the radius, then the first leader, ending direction, and second leader at their prompts. The arc runs counterclockwise from the start. |
| Dimensions → Radius, Diameter | `DIMR`, `DIMD` | Pick a circle or arc, then the leader end. Enter at the leader prompt places the annotation inside without an external leader. |
| Fillet | `FILLET` | Pick the two entities near the sides to keep, enter the radius, and choose whether to trim. Zero radius can bring the entities to their intersection without drawing an arc. |
| Chamfer | `CHAMFER` | Pick the two nonparallel entities, enter the setback from their intersection, and choose whether to trim. |
| MultiPoly | `MPOLY2` | Select existing boundary entities and confirm. A closed inner boundary can form a hole. Use shared endpoints for a closed chain and set the desired current layer, color and fill style before combining. |
| Draw Symbol | `SYMBOLD` | Select and place a stored symbol definition. See [Parts, groups and symbols](#parts-groups-and-symbols). |

A dimension is an editable entity. Use `EDIT` on it to inspect leaders, geometry and style, or **Edit → Change → Dimension Style** to change its formatting in a selection. Update the dimension or inspect its report when you change measured geometry, especially when the dimension was created from two typed points.

**Checked in 4.50.** Draw the corner with `LINE` through `1,1`, `5,1` and `5,4`. Finish the line series. Run `FILLET`, pick the horizontal leg at `3,1` and the vertical leg at `5,3`, enter `.6` and confirm **Yes** to trim. The new arc should join both shortened legs. `CHAMFER` uses a setback in place of the radius.

To hatch a plate, first create the outer closed contour and each hole. Choose an outline and fill in **Specs → Entity Style** and use **Draw → MultiPoly** to combine the boundaries. The result takes the active style. Include every hole boundary in the same multipoly to make the fill cut around it. Use `EXPLODE` when you need the multipoly's original components again.

## Edit

Most multi-entity commands begin with the selection dialog. Several local geometry commands ask for a single object directly. On a trim or join, the side you pick determines which piece survives. Save a checkpoint first when using a full edition. In the demo, keep a script for geometry you will want to rebuild.

| Edit menu | Command | Use |
| --- | --- | --- |
| Undo | `UNDO`, Ctrl+Z | Reverse the last supported drawing or editing action. A repeated placement can count as one action. |
| Edit | `EDIT` | Pick an entity and edit its numeric properties in a type-specific dialog. |
| Dynamic Edit | `DYNEDIT` | Pick the entity and modify its geometry or position using the dynamic cursor and the prompt. |
| Offset Chain | `OFFSET` | Distance, an entity in a connected chain, then the side. The chain joins where endpoints meet. |
| Offset One | `OFFSET1` | Distance, entity, then side. Repeat on another entity or finish. |
| Break | `BREAK` | Select an entity and the two ends of the gap to remove. |
| Split | `SPLIT` | Split an entity at one picked point without a gap. |
| Trims → Trim | `TRIM` | Pick the side of the entity to keep and the new end point. |
| Trims → Trim to entity | `TRIMTO` | Pick the boundary first, then the pieces to trim against it. |
| Trims → Trim to intersection | `TRIMINT` | Pick two entities near their keep sides. Both are trimmed or extended to meet. |
| Trims → Trim to length | `TRIML` | Give the target length, then pick each entity near the end to retain. |
| Node Edit → Insert | `INSNODE` | Pick a segment on a path or curve, then place the extra node. |
| Node Edit → Delete | `DELNODE` | Pick near the node to remove. Its neighbors become adjacent. |
| Arrowhead | `AHEAD` | Toggle an arrowhead on the nearer end of a path or arc. A line can become a path in the process. |
| Erase | `ERASE` | Remove all confirmed entities. |
| Change → Color | `CHANGEC` | Select entities, then choose the new palette slot. |
| Change → Layer | `CHANGEL` | Select entities, then supply a destination layer. |
| Change → Entity Style | `CHANGES` | Apply a named line, fill and arrow style. Create the style beforehand. |
| Change → Dimension Style | `CHANGED` | Apply a named dimension style to dimensions in the selection. |
| Change → Text Properties | `CHANGET` | Apply new text properties to selected text. Review the property choices when changing just one attribute. |
| Drag | `DRAG` | Select entities and a handle, then place the dynamic preview by the handle. |
| Move | `MOVE` | Select entities, then give a from-point and a to-point. At the from prompt right-click to give a single displacement instead. |
| Stretch | `STRETCH` | Window the points to move and give the displacement. Line or path points outside the stretch window stay fixed. Check dimensions, circles and arcs after stretching. |
| Scale | `SCALE` | Select entities, then give a uniform factor and fixed center. |
| ScaleXY | `SCALEXY` | Give separate X and Y factors and the fixed center. |
| Rotate | `ROTATE` | Give the angle and fixed center. Positive angles are counterclockwise. |
| Connect | `CONNECT` | Select the movable entities. Give source point 1, target point 1, source point 2, target point 2. EasyCAD uses both pairs to move, rotate and scale the selection. Use point modifiers for an exact fit. |
| Mirror | `MIRROR` | Give two points on the mirror axis. The selected originals become their reflected forms. |
| Front | `FRONT` | Move the selection to the end of the draw order so it appears above earlier fills and geometry. Help says Undo is unavailable after changing the origin. |
| Explode | `EXPLODE` | Break a complex entity into simpler constituents, such as a multipoly's components, a symbol's instances as geometry, or a dimension as graphics. |

## Copy and arrays

| Copy menu | Command | Use |
| --- | --- | --- |
| Copy | `COPY` | Select entities, choose their copy origin, then give one or more target locations. The original stays in place. |
| Scaled Copies | `SCLCPY` | Select the originals, give a scale factor and fixed center. |
| Rotated Copies | `ROTCPY` | Select the originals, give the angle and fixed center. |
| Mirrored Copies | `MIRCPY` | Select the originals and give two points for the mirror axis. |
| Copy to Layer | `LAYERCPY` | Select the originals, then pick a destination in Layer Management. Overlaid originals and copies can look like one entity. Hide the source to check. |
| Rectangular Array | `REPEAT` | Select the seed, enter total columns and rows including the original, then give the origin and the point in the second row and second column to set both spacings. |
| Circular Array | `CARY` | Select the seed, enter spokes and rings including the original, and give the array center and seed reference point. Then give the angle between spokes and, for multiple rings, the ring spacing. |

After Copy, choose **Prior** in the next selection to work on the duplicates. An array of repeated holes can be one circle or one symbol reference followed by a rectangular or circular array. Fit the view and check the count and spacing before using the pattern in a plate.

## Parts, groups and symbols

A part is another ECW inserted as drawing entities. Its origin is the handle. The inserted entities normally form a group. A group is a selection relationship among entities already in the drawing. A symbol definition is stored by name within the drawing, and each placement is a reference to that definition.

| Insert menu | Command | Use |
| --- | --- | --- |
| Insert Part | `PART` | Choose an ECW, give its scale and rotation, then place its (0,0) at the desired position. Try unit scale and zero rotation first. |
| Part Array | `PARY` | Choose the ECW, scale, rotation, column count and row count. Place the first part, then give the position for the second row and second column to set spacing. |
| Circ Part Array | `CPARY` | Choose the ECW, scale and rotation. Set spokes, rings, array center and first insertion position. Confirm the angle between spokes and give ring spacing if there is more than one ring. |
| Write Part | `WRITE` | Select entities, give the origin to use in the part, and name the destination ECW. Prefer a point you can identify reliably when inserting it. |
| Group | `GROUP` | Select the members and confirm. Groups can be nested. Use **Unlock** temporarily to select members individually. |
| Ungroup | `UNGROUP` | Drop one grouping level from the selection. Repeat for nested groups as needed. |
| Define Symbol | `DEFSYM` | Enter a name without spaces, select the definition geometry, and give its origin. The selection leaves the visible drawing and becomes a definition. |
| List SymDef | `LISTSYM` | Read the definitions and the references in drawing order. The report marks definitions with `def` and placements with `draw`. |
| Delete SymDef | `DELSYM` | Choose the name and decide whether to remove the definition, its references or both. A reference with a missing definition can reappear when that name is defined and the drawing is redrawn. |
| Draw Symbol | `SYMBOLD` | Select the symbol, supply rotation and X/Y scale, then place one or more copies. |

To draw a reusable symbol, give its definition a clear origin such as the center of a hole. Place one copy and use **Prior** in an array command. To edit just one placement internally, use **Edit → Explode** on that reference and edit the resulting entities. To build a library in a save-enabled edition, collect definitions in an ECW and save it. A library with definitions alone looks blank when opened. Help describes inserting a library as a part to transfer its definitions, plus any visible geometry it contains. Reserve the Merge layer for part entities that should take the destination's work layer.

## Specs and drafting standards

| Specs menu | Command | Use |
| --- | --- | --- |
| Select Grid | `SGRID` | Choose a rectangular or circular grid. Edit X/Y spacing or angular/radial spacing, the grid origin or center, and snap divisions. Set display, Snap and cursor options as needed. |
| Align Grid | `AGRID` | Pick or type a grid anchor. Drawing coordinates remain tied to their original origin. |
| Toggle Frames | `FRAMETOG`, Ctrl+F | Show or hide the construction frames of wide paths, smooth polygons and splines. |
| Toggle Crosshairs | `XHTOG`, Ctrl+T | Switch full-screen crosshairs for point picking. |
| Toggle Group Lock | `LOCKTOG`, Ctrl+L | Switch between selecting groups together and selecting their members individually. The **Unlock** button is depressed when grouping is ignored. |
| Entity Style | `STYLES` | Choose, create, edit or delete named combinations of outline, fill and arrowhead. |
| Dimension Style | `DSTYLES` | Set dimension arrowheads, leaders, text position, height, font, prefix, suffix and decimal places. |
| Text Properties | `TSPEC` | Set height, angle, line spacing, stretch, insertion justification, font and character style for new text. |
| Select by | `SELBY` | Choose **Full Dialog**, **Each**, or **Window**. Full Dialog gives the two-stage selection. Each and Window run the operation after the pick without the extra combine dialog. |
| Configure XPs | `MODULES` | Install or remove external procedures. Select the module, then confirm the Installed Modules dialog. |
| Units | `UNITS` | Set inches, feet, millimeters, meters or a custom conversion. Set the separate numeric, inch, feet-and-inches, or metric display format and its precision. |

A grid's display and its snap settings are independent. Start with **Grid** and **Snap** on together to see where picks will land. Use **CsrSnap** if you want the cursor itself to jump to the lattice. For a rectangular grid with a two-unit X pitch, four snap divisions permit half-unit X steps. A circular grid does the analogous job on spokes and rings. `AGRID` changes the grid anchor. Use `ORIGIN` only if you want to change the drawing origin itself.

In **Entity Style**, select the closest existing style and choose **New**. Give it a name, then choose whether the outline and fill are enabled. Line controls include pattern, pixel width, and a repeat length in drawing units or the **Scale to view** option. A transparent hatch shows items underneath. Arrow style sets shape and tip length and width. Edit an existing named style if all its users should change. To affect selected entities only, assign a new style with `CHANGES`. For pen plotters, Help cautions that Windows bitmap fill patterns need a driver capable of reproducing them.

Dimension styles are separate from entity styles. Base a new style on **Standard** and choose text precision and alignment, leader offset and extension, and whether circular dimensions are always drawn inside. Editing a named dimension style can change existing dimensions using it. `TSPEC` controls ordinary text independently. Its height refers to a capital letter, and the justification sets the insertion handle. For a centered upright label, use the appropriate middle or center justification with angle zero. Use `CHANGET` for lettering already drawn.

Help says a drawing stores its named views, grid definitions, layer flags, styles and crosshair state. A save-enabled edition can use a prepared `WORK.ECW` for startup defaults. Keep a separate file for the finished drawing. If **Fillet**, **Chamfer**, or other bundled extension commands are missing, verify that `ECW1.XP` is loaded. For modules that disappeared after moving the installation, use **Configure XPs** to reselect files from the new directory. Setup stores the module list in the Windows-side `ECAD.INI`.

## Modifiers

Use a modifier **while the bottom line is asking for a point or a property**. Pick near the relevant end, segment or side of the reference object. Locator modifiers generally apply to the pending input only. The function keys below are from the stock menu.

| Mod menu | Command | Use |
| --- | --- | --- |
| Ref. Point | `REF` | Set the reference point, then answer the original prompt. Combine with a second modifier to use existing geometry as the origin of an offset. |
| Same X | `SAMEX` | Keep the reference X and choose the Y, for vertical alignment. |
| Same Y | `SAMEY` | Keep the reference Y and choose the X, for horizontal alignment. |
| Center | `CEN`, F4 | Pick a circle, arc or ellipse for its center. Help lists a half-length location for lines and paths. |
| Midpoint | `MID`, F3 | Pick a line or a path segment for its middle, an arc for its angular midpoint, or a circle near a quadrant. |
| Endpoint | `EPT`, F5 | Pick near the required end of an entity. On a circle it can pick a quadrant. |
| ON | `ON`, F9 | Project the pick onto the entity itself. |
| Percent Along | `%`, F7 | Give a percentage, then pick the entity. A line is measured from the end near the pick. A circle starts at 0° and runs counterclockwise. |
| Distance Along | `DIST`, F8 | Give a distance along an entity and pick it. Its meaning depends on the picked end or entity type. |
| Degree | `DEG` | Give the bearing and pick an arc, circle, ellipse or elliptical arc. It measures bearing from the center. |
| Parallel to | `PRL`, F11 | Pick a reference segment, then place a point on the parallel guide through the previous point. |
| Perpendicular to | `PRP`, F12 | Pick a reference segment, then place a point on a perpendicular guide. |
| Angle to | `ANG` | Give an angle to add, pick a reference direction, then place the point along the resulting guide. |
| Bearing | `BRNG` | Give an absolute angle, then place the point along that direction. |
| Tangent to | `TAN` | After placing a start point, pick the curve close to the desired tangent point. |
| Intersection of | `INT`, F6 | Pick two reference entities. EasyCAD can calculate the intersection of extended lines. |
| Like | `LIKE`, F2 | At a compatible layer, color, style or text setting prompt, pick an entity with the desired property. |

To start a line two units from an existing line's midpoint, start `LINE`, choose **Ref. Point**, choose **Midpoint**, pick the existing line and enter `@2,0` at the original first-point prompt. Use `<90,1` as the next point for a one-unit vertical line.

## Info

| Info menu | Command | Use |
| --- | --- | --- |
| List | `LIST` | Select entities, then scroll the report. It gives entity types, layer, color, style, significant coordinates, curve parameters and group information. |
| Count All | `COUNTA` | The menu and Help list a shortcut for counting the drawing. The typed command was rejected in the 4.07 demo. Use Count with All and Do It when it is unavailable. |
| Count | `COUNT` | Count the selected entities. Check layer visibility and group locking if the result differs from the visible items. |
| Coordinate | `ID` | Pick or type a location, optionally with a modifier, to read X and Y in the active distance format. |
| Bearing | `BEARING` | Give two points and read their direction in degrees. This reports an angle. The **Mod → Bearing** command constrains a pending point. |
| Distance | `DISTANCE` | Give two points and read their straight-line separation. |
| Length along | `LENGTH` | Pick an entity and press Enter for its total length, or give two points along it for the length between them. |
| Area | `AREA` | Outline a region with points and finish, or press Enter at the first prompt and choose a closed entity. |
| Calculate | `CALC` | Enter an arithmetic expression with parentheses if needed. EasyCAD reports the result in drawing units. |

## Scripts and macros

**File → Script** runs a plain ASCII `.SCR` once. **Macros → Load Macros** loads named definitions into memory so you can call each one by name. Save script and macro files with Windows-style line endings. Each script line ending counts as a keystroke. An extra delimiter ends a repeating command before the next command starts. Avoid blank lines and read the bottom prompt if a script stops mid-drawing.

| Macros menu | Command | Use |
| --- | --- | --- |
| Load Macros | `LOADMAC` | Replace the macro table with a chosen `.MAC` file. |
| Edit Macros | `EDITMAC` | Edit the current definitions in a text window. Keep each routine between `MACRO name` and `ENDM`. |
| Save Macros | `SAVEMAC` | Save the current definitions as a macro file for later use. |
| Clear Macros | `CLEARM` | Clear macros, macro variables, labels and macro key definitions from the table. |

This small script constructs a two-hole blank in the current drawing. Start with an empty sheet.

```text
BOX 1,1 9,5
CIRR .3 2,2 8,2;
DIMH 1,1 9,1 5,.5;
ZEXT
```

To turn it into a repeatable macro, put `MACRO BracketBlank` on a line above the commands and `ENDM` on a line below them. Save the file as `BRACKET.MAC`, load it and enter `BracketBlank` at the command prompt. The stock `ECAD.MAC` has examples of reading points, spacing copies and setting text properties. Keep a copy of it when experimenting. Help describes looking for a matching `.MAC`, `.SCR` or `.MNU` when a drawing opens. Keep automatic companion files next to drawings only when you intend the associated behavior.

For routines that need interaction, `^D` in a macro or menu action requests live input. `GP` saves a point, `GV` a numeric value, `GN` an integer, `GW` a word and `GL` a line. `GETX`, `GETY`, `GDIST`, and `GBRNG` get coordinates, distance or bearing into variables. Labels begin with a colon at their definition. Use `GOTO`, `IFP`, `IFZ` or `IFN` to branch to the name without its colon. Use unique names to avoid overriding commands. A leading `!` suppresses macro expansion of a name. The 4.07 Help's **Macro Command Reference** documents the full dialog-bypass forms, including `TEXTM`, `SETLAYER`, `SETSTYLE`, `TSPECH`, `PARTM` and `LOADM`. File macros can operate immediately on the current drawing. Run them first in a disposable session.

A customized `.MNU` can call built-in commands or loaded macros. The stock file shows action lines with a menu label, a colon and the action, an optional accelerator separated from the label by a tab, submenu labels ending in `>`, and icon lines beginning with `#`. Use `FRAMEON` and `FRAMEOFF`, `SNAPON` and `SNAPOFF`, or `LOCKON` and `LOCKOFF` in repeatable automation when the desired state is known.

## Help and troubleshooting

| Help menu | Command | Use |
| --- | --- | --- |
| Contents | `HELP` | Open the WinHelp manual and follow its links to commands or drafting concepts. |
| Current command Help | `HELPCON`, F1 | Open the help topic for the operation in progress. |
| Search for Help on… | `HELPSEARCH` | Pick a keyword, select the matching topic and choose **Go To**. Search for **Macro Command Reference** or **Tips and Hints** for material outside the menus. |
| How to Use Help | `HELPHELP` | Open the Windows help viewer's instructions. |
| About EasyCAD… | `VER` | Check the edition, release version and date. |
| EasyCAD Status… | `STATUS` | Show free memory and the Windows system, GDI and user resource indicators. |

- **The view is blank after opening.** Fit with `ZEXT`, show hidden layers, check the background against the entity color, and use List or Count to see if the import yielded entities.
- **A command keeps waiting.** Look for a point, property or default in brackets in the command line. Press the right button to finish a series or Esc to interrupt it. With a selection dialog open, choose **Do It** or **Cancel** first.
- **An edit affects an unexpected member.** Inspect the gray selection and check **Unlock**, layer visibility, and **Select by**. Use Full Dialog when refining a set with And, Or or Not.
- **A hatch crosses a boundary.** Check exact endpoint joins and whether the inner loop belongs to the same multipoly. Use Endpoint, Intersection and List to check the geometry.
- **An edit leaves a hole in neighboring graphics.** Use Redraw. If the hole remains, check the draw order and whether a filled object covers the neighboring geometry.
- **The color bar shows patterns, or lettering appears to change length with zoom.** Help recommends 256 colors or better and explains that the Windows font renderer rounds text to screen pixels at each zoom. Check the lettering at a suitable view or with a print preview.
- **Help does not open.** Verify `ECAD.HLP` is installed and that the Windows environment provides a WinHelp viewer.

## EasyCAD 4.50

The 7 February 1996 build retains the twelve menus and the basic 4.07 workflows. The bundled 4.11 sample and a 4.07 sample opened in this build. The archive name is `ecad45.zip`. It was checked in Windows 3.1 running in DOSBox-X. Its About box identifies version 4.50. On Windows 3.1, the installer places `CTL3DV2.DLL` in the Windows system directory. If you manually unpacked it and see a CTL3DV2 installation error, check that directory as well as the EasyCAD application directory for the program's other support files.

| 4.50 control | Use |
| --- | --- |
| **Attach** button | When you digitize a point on an eligible entity, Attach prefers the closest endpoint or midpoint, or a circle quadrant. Typed points, explicit modifiers and entity selection retain their own behavior. Help gives `ATCHTOG`, `ATCHON` and `ATCHOFF`. |
| **Specs → Style Bitmap Editor**, `EDITSTYLES` | Open the supplied pattern editor. Requires `C_UTILS.XP`, `STYLE.EXE` and `SEDIT.DLL`. Help describes a 16-pixel line cell and an 8 × 8 fill cell. Pick a pattern, use left-click to clear a pixel and right-click to set it, then use **Style → Save Style** to apply and **File → Save** to write the patterns to `ECAD.INI`. |
| **Specs → Set AutoSave**, `C_AUTOSAVE` | Enable periodic saves and choose the interval in minutes. The documented destination is `AUTOSAVE.ECW` in the program's working directory. Use named saves for drawing revisions. |

To keep a drawing, choose **File → Save As → EasyCAD Drawing**, give it an ECW name, and use **File → Open** to check it. 4.50 writes an `ECWin 4.50` header. **Insert → Write Part** also writes ECW. Pick a local part origin before naming the new file, then insert it with **Insert → Insert Part** or **Part Array**. Parts written from an offset origin were verified by reopening and inserting them in a new drawing.

For DXF, use **File → DXF Save** with the 4.50 `DXFOUT.XP` installed. On a two-hole bracket this wrote ASCII DXF with a closed polyline and two circles. The horizontal dimension became line, text, and arrow graphics. Open the result with **File → DXF Open** and inspect the imported geometry. For Windows Metafile, choose **Save As → Windows MetaFile** and enter the largest output dimension in the separate **Metafile Specifications** dialog. A five-inch setting produced a placeable WMF. For PostScript, install a PostScript printer driver on the Windows `FILE:` port, select it in **Print Setup**, and give the output filename when Windows asks for it.

The two added Specs commands opened in Windows 3.1. The 4.50 Help credits FastCAD GIS Ltd. of Bristol for them. Clipboard Copy and Paste also worked in 4.50. On exit EasyCAD can ask whether to preserve clipboard data for other Windows applications.
