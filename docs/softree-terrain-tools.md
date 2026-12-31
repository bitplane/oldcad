# Using Softree Terrain Tools 3.11 Freeware (Windows 3.1, 2000)

[![A ditch beside a farm lane](pictures/softree-terrain-tools.png)](https://youtu.be/oPyiCg-VgJg)

Terrain Tools is a survey mapping and drafting program from Softree Technical Systems Inc. Use it to enter named lines and survey points with elevations, import existing mapping, place aerial photographs or scanned plans in project coordinates, and print a plan at scale. It calls each editable group of points a **feature**. The program in `TER311.ZIP` calls itself Terrain 98 in Setup and reports **Terrain 3.111B** in **Help → About Terrain**. Its startup notice says **V3.111**.

The freeware edition can create, edit, save and reopen native Terrain drawings. Its enabled function groups are **Mapping and Drafting** and **Import**. Softree marks the other groups as demo-only in **Module → Setup → Menus**. The included Terrain help covers the commercial features as well. The sections below identify procedures taken from Help, particularly for those optional groups.

There's a [film of drawing a ditch beside a farm lane](https://youtu.be/oPyiCg-VgJg) in it.

## Install and start

Unzip `TER311.ZIP`. The distribution README directs Windows users to run the outer `TERRAIN.EXE` installer. Under Windows 3.1, extract that self-extractor with a CAB-capable archiver if Windows cannot run the outer launcher, keep all the resulting files together and start the extracted **SETUP.EXE** from Program Manager's **File → Run**. This also works under DOSBox-X with Windows 3.1. Choose **Metric**, accept the default **Typical** installation into `C:\Terrain`, and leave the password field empty. The README also lists Windows 95, 98 and NT. Wine 11 starts neither the installer nor the unpacked program.

Restart Windows after Setup. Open **Terrain 98** in Program Manager or run `C:\TERRAIN\BIN\TERRAIN.EXE`. Acknowledge the beta notice, then select **No** at the invitation to view the Internet tutorial. The installed **Help → Terrain** (`F1`) opens the local WinHelp manual. The installation includes help, examples, and layouts. Browse examples from the Terrain installation's **Data\Samples** and **Tutorial** directories. Make a copy of an example before experimenting with commands that write the current file.

## Get oriented

- **Plan** is the top view of the current drawing. X increases east and Y north in the unrotated plan. Z is elevation. The red cross marks the current point. Selected features highlight in the plan.
- **Status** lists values derived from the current point and feature. The default layout displays station, X, Y, elevation, area and length. A station is accumulated horizontal distance along the feature. The area statistic for an open connected feature assumes a closing segment for the calculation.
- The bottom **Status Bar** shows command hints, the cursor coordinates and current feature name. The coordinate readout there follows the cursor. Use the left Status window to read the coordinates of the current vertex.
- A name consists of up to eight alphanumeric characters and a numeric sub-ID, such as `ridge-0`. Terrain gives another feature with the same name a new sub-ID. A layer can match a set of feature names. The **Select Features → By Layer** dialog manages the layer descriptions and match strings.
- **Connected** joins successive vertices. Clear it for a set of independent points. A connected feature can be open or closed. **Elevations** gives the feature explicit Z values. With it off, the feature is draped. With no surface from which to derive a height, Terrain uses `-9999` for an undefined elevation.
- The triangle cursor is **Select**, the pencil is point entry, and the edit cursor moves existing points. Use **Edit** or the toolbar to choose the mouse mode. By default the right mouse button cycles editing modes. The right-button menu setting in **Module → Setup** changes this behavior.
- **Tab** and **Shift+Tab** step between features. **Ctrl+N** and **Ctrl+B** step forward or back through the current feature's points. **Shift+arrow** pans in small increments. **Page Up/Down** pans vertically by a page and **Shift+Page Up/Down** pans horizontally.
- **View → Magnification** doubles, halves, or lets you drag a zoom window. **End Zoom** (`Ctrl+A`) restores 100%. For a measured plan use **View → Active Window (Plan) Options → Scale**. Magnification enlarges labels along with the geometry. Changing plan scale leaves the paper-size labels at their configured size.
- The window that has focus determines what **View → Active Window Options** and **File → Print Active Window** apply to. Click its title bar first. **Window → Cascade**, **Tile Horizontally**, **Tile Vertically**, and **Arrange Icons** help when several child windows overlap.

## Draw your first feature

1. Choose **Edit → Digitize/Draw New Feature** (`Ctrl+F`). Type `ridge` as its name, keep **Display**, **Connected**, and **Elevations** checked, and choose **Keyboard**.
2. In **Modify Current Point Coordinates**, fill the first X, Y, Z and Comment fields with `100`, `200`, `10`, and `Toe`. Click **Add** (`Alt+A`) to commit that row and start another.
3. Enter `140`, `200`, `22`, `Crest`. Click **Add** and enter `150`, `230`, `18`, `Shoulder`. Click **OK** to finish. In this dialog the default button can remain **Add**, so use the actual **OK** button or tab to it and press **Space**. If an extra row appears, select it and use **Delete**.
4. Pan the plan to the feature if it falls near the edge, or use a wider plan scale to locate it. Step through its records with `Ctrl+N` or `Ctrl+B`. The status readout for the third point is X 150, Y 230, Elev 18 and station approximately 71.6.
5. **File → Save As** takes a short DOS-style name such as `RIDGE.TER`. Keep its matching `RIDGE.TLT` with it. The X and Y values in the TER are relative to the `offset=X,Y` line of the TLT, so with large coordinates a TER on its own is in the wrong place. Reopen the TER with **File → Open**.

To sketch with a mouse, use **Draw** in the New Feature dialog. Click in the plan for each vertex, then switch back to **Select** when the feature is complete. **Insert Points with mouse** adds vertices to the current feature. **Edit Points with mouse** adjusts existing vertices. **Snap to point** and **Snap to grid** can be configured independently in Plan Options. The `+` beside grid snap controls spacing and origin. The regular display grid has its own settings. Terrain Help's **Tracing with the Mouse** topic covers tracing existing features and entering elevations during mouse work.

For exact corrections, select the feature and use **Edit → Modify Current Point → Coords**. Choose a row, type the replacement values, then use **Update List** or **OK**. **Prev/Next**, **Add** and **Delete** work on the row list. **Survey Format** switches entry to survey measurements such as azimuth, distance and slope. **# Decimals** sets the precision shown in the list. Terrain Help describes extra curve controls for the enhanced mapping group.

## Select and edit features

In **Select with mouse** mode click near a point or segment. The current feature and point are the ones used by the point-editing commands. Operations under **Modify Selected Feature(s)** can act on several selected features at once. Use the menus when features overlap or lie outside the current view.

| Edit command | Use |
| --- | --- |
| **Undo** (`Ctrl+U`) | Reverses the last undoable edit. |
| **Select Feature(s) → All / By Range / By Layer / By Name / By Boundary / By Property** | Select everything, use coordinate limits, use the layer table, match feature names and sub-IDs, use a boundary feature, or filter by attributes such as display, connectedness and elevations. |
| **Delete Selected Feature(s)** | Deletes selected features after confirmation. |
| **Modify Selected Feature(s) → Properties** (`Ctrl+E`) | Change name, visibility, connectedness, elevations, breakline spacing and negative area. For a single bitmap it opens **Bitmap Image Options** instead. |
| **Labels** | Set which feature labels show and how they are formatted. The plan's Labels switch also has to be on. |
| **Linetypes** (`Ctrl+L`) | Set colour, line style, width, symbols and fill or hatching. |
| **Move/Size** (`Ctrl+M`) | Drag inside the frame to move the selection, drag a side to stretch along one axis, or drag a corner for proportional sizing. |
| **Duplicate** (`Ctrl+D`) | Makes an editable copy and starts Move/Size. |
| **Move/Size/Rotate** | Apply numeric translation, scale, or rotation about a chosen origin. |
| **Shuffle Display Order** | Send features forward or back. Put opaque images and filled features behind linework. Floating labels draw in front. |
| **Break → At Current Point** | Split one selected feature at the current vertex. **At Current Feature** is the enhanced mapping command for splitting at intersections. |
| **Join Two Features** (`Ctrl+J`) | Select two features. Terrain joins the nearest endpoints and preserves the direction of the current feature. |
| **Reverse/Close** | Reverse the order of vertices or close the selected linework. |
| **Interpolate Points** | Add vertices at regular intervals by linear interpolation. |
| **Shape** | Change the shape of the selected features through the shape dialog. |
| **Intersect with Current Feature** | Insert vertices in other features where they cross the current feature. With only the current feature selected, Terrain considers displayed features. With additional selections, it limits the operation to them. |
| **Modify Current Point → Coords / Add Comment / Labels / Symbols** | Edit exact coordinates, the point comment, its label formatting, or its symbol. |
| **Edit Labels with Mouse / Add Labels with Mouse** | Move and edit existing annotation, or place annotation. A floating label has its own position. A point comment moves with its vertex. It holds at most 25 characters, and longer text in an imported ASCII file is cut. |
| **Copy to Clipboard → Active Window Graphics** | Copy a graphic of the active drawable window for pasting into a Windows application. Help also describes copying selected features as Terrain ASCII with the export group enabled. |

For contour/elevation labels, feature names, slope, station, azimuth and point numbers, use the label list accessible from **View → Active Window (Plan) Options → Labels +**. Help describes formatting in paper units, placement along a line or at a point, angle offsets, optional connector lines, and keeping text upright. **View → Default Font** changes the general font used by the windows.

## Import coordinates, drawings, and survey records

Use **File → Import**. Import adds features to the active drawing and selects the new features. For a clean drawing, use **File → Clear** first. **File → Open** is for replacing the current terrain with a saved TER.

| Import type | What to supply |
| --- | --- |
| **Softree-Terrain File** | A native `.TER` to append. For a complete view and its saved settings, use Open on the TER instead. |
| **Softree-Terrain ASCII (ID,Stn,X,Y,Z,Comment)** | Named features as rows, for example `ridge-0,0,100,200,10,Toe` and `ridge-0,40,140,200,22,Crest` on separate lines. Consecutive rows with the same ID make a feature. Station is horizontal distance along that feature. This import was verified with two IDs and five distinct positions. |
| **ASCII (X,Y,Z,comment)** | A plain coordinate list. Select **Options** to choose how records and feature names are parsed. This list has a different field order from Terrain ASCII. |
| **DXF Import File** | Choose **Options** to specify 2D draped or 3D elevations, a minimum elevation to treat as 3D, layer-based feature names, and whether to combine consecutive POINT entities, expand block inserts, or include attributes. Set the source drawing scale if importing text with automatic paper-height conversion. Simple ASCII DXF files labelled AC1009 (R12) and AC1014 (R14) both imported a 3D LINE and a POINT with their elevations. |
| **Bitmap Image Files** | BMP, JPG or TIF shown in the file dialog. A 24-bit BMP was verified. Follow the placement steps below. |
| **Softree-Map Document / Softree-Traverse Document** | RoadEng Survey/Map data. Help describes choosing whether to include cross-section shots and retain ground-type attributes. Keep companion database files together for a traverse. |
| **Lasersoft 2D C/L / Lasersoft 3D Points / Total Station Data** | Use the matching receiver export and choose parsing options. The Total Station preset expects index, ID, X, Y, Z. |
| **Unit Survey / Polycorder ROADS / HP 48 QTRAN** | Help documents the input variants, survey angle formats and side shots for each. |

**Coordinates** in the Import dialog applies rotation about an XY origin and then adds X, Y, Z offsets. Verify these settings before appending another file. Some input types also offer **Import from clipboard**. **Save All Options as Default** preserves import settings. The shipped `FILEINP.PRM` defines the import list and the **EFS** (External File Specification) presets. Help's EFS chapter explains record and field parsing, delimiters, feature ID changes, matching, filtering and the creation of custom presets.

## Place a scanned plan or photo

1. Choose **File → Import → Bitmap Image Files** and open the bitmap. The new feature appears as a rectangle with the image inside. The tested import used a default upper-left reference of (0, 0), one project unit per pixel and zero rotation.
2. Keep the bitmap feature selected and use **Edit → Modify Selected Feature(s) → Properties**. **Reference Coordinate** is the project X/Y of the corner named in the list. **X Size** and **Y Size** are the project dimensions of one pixel. Divide the known plan width and height by the image width and height in pixels. Enter **Rotation** in degrees and use a visible landmark to check the result.
3. Choose **Display All**, **Border Only**, or **Hide**. **Washout** fades the raster. Move it behind the vector work with **Shuffle Display Order**. Terrain uses the calibrated footprint when displaying the image. You may have to pan or zoom out after moving it a long way.
4. Save the terrain and keep the original image with it. The TER stores placement and the image filename. If a file has moved, browse to it again in **Bitmap Image Options**. A bitmap referenced by its basename was reopened from the same folder as the TER.

The separate **View → Background** facility displays other terrain drawings behind the current one. Use it to compare surveys without importing and editing their features. Help describes per-background display options and selection of background terrain layers for uses such as traverse export.

## Plan, status, and drawing layouts

**View → Active Window (Plan) Options** holds scale, counterclockwise plan rotation, fixed pane, scrollbars, north arrow, TIN point display, labels, grid, point snap, grid snap, and background display. If the file has a surface, **Triangles** can show all triangles, its boundary, or neither. **General Options** sets the azimuth display and the general font. **View → Repaint All** redraws the windows. **Toolbar** and **Status Bar** toggle the corresponding strips.

**View → Active Window (Status) Options** lets you select the fields and format for the status readout. Use X/Y/Z and point count to check imported points. Use bearing, slope and horizontal or slope distance for survey work. Surface area, average slope and volume fields require the relevant calculations. Only one Status window is available.

**Window → New Window** offers the window types permitted by the enabled feature groups. Plans and the status readout are available in the freeware setup. Help also describes profile and multi-plot windows. If the next feature or point keystrokes seem to do nothing, switch focus back to the Plan.

**File → Save Screen Layout** writes an `.ILT` for reuse. **Retrieve Screen Layout** applies an ILT and **Delete Screen Layout File(s)** removes saved layouts. The toolbar layout list draws from the installation directory. A layout can be saved elsewhere after acknowledging the toolbar warning, then retrieved by pathname. `NORMAL.ILT` is the startup layout. Save a custom layout under its own name first. A same-stem `.TLT` is saved with each TER to store the drawing's window and presentation settings.

## Save, open, and print

| File command | Behavior |
| --- | --- |
| **Clear** | Empties the drawing and prompts about unsaved edits. This is the File menu command for starting over. |
| **Open** | Opens a native `.TER`. Supply the full DOS pathname if its folder is elsewhere. The drawing is named in the title bar when loading finishes. Keep its companion files together. |
| **Save** | Writes TER and same-stem TLT, replacing the current saved copy. For an untitled drawing it asks for a name. |
| **Save As** | Makes a separate saved copy. The tested freeware file type list offered only **Terrain File (*.TER)**. |
| **Delete File(s)** | Deletes selected drawing files. |
| **Import** | Appends one of the supported sources described above. |
| **Retrieve Screen Layout / Save Screen Layout / Delete Screen Layout File(s)** | Manage reusable ILT settings. |
| **Print Active Window** (`Ctrl+P`) | Prints the active window through the Windows driver. For a plan choose **No** when asked about multi-page montage to print one page around the plan's current centre. Choose **Yes** to tile the plan over pages. |
| **Print Preview Active Window / Printer Setup** | Preview the active plot or choose Windows printer, paper and orientation. |
| **Recent files / Exit** | Reopen a recently used drawing from the numbered list, or close Terrain. |

A plan printed to a PostScript file with the Windows 3.1 **Apple LaserWriter** driver assigned to the `FILE:` port. The application draws the page through the driver. The graphic uses the plan scale. For repeatable single-page prints, pan the plan to centre the items you wish to plot and set the scale before printing.

The bundled version-9 `EXCAV.TER` and newly saved 3.111B files use the same native family. If a file uses an optional function group, Terrain may ask how to continue. **Yes** opens with those functions disabled, **No** opens in Demonstration Mode, and **Cancel** stops opening. Choosing **No** for EXCAV displayed its saved contours. Terrain Help and the installed README say Terrain/98 reads earlier Terrain files. The README says version 2 cannot open a Terrain/98 TER and recommends partial exchange through DXF. It also warns about shifted large coordinates in older executables. Those earlier-version compatibility statements come from the maker's documentation.

## Setup and Help

**Module → Setup** selects metric metres or English feet, slope-ratio convention, print margin, dialog background and right-button menus. **Save As Default for all Modules** applies defaults beyond the current drawing. Check the units against the incoming survey rather than using the display scale to compensate for an input-unit mismatch.

- **Menus** lists function groups and governs which commands appear. A check mark marks a selected group. Red **Demo mode only** entries can be explored in a demonstration session. Save your work before enabling any of them. Help says the session then suspends file saving and hardcopy and cannot be switched back to full function in place.
- **Edit Symbols** manages the symbol table. Standard symbols at the top of the list are fixed. Duplicate an editable entry, name it, and add line or text items. Lines have per-item offset, thickness, scale and optional fill. Check **Rotatable** or **Sizeable** if symbols should follow feature transforms. **Open/Save** read and write symbol libraries such as `NORMAL.SYM`.
- **Edit Linetypes** manages the style table. Configure strokes, colour, width and symbols or patterns, then assign it through **Modify Selected Feature(s) → Linetypes**. **Open/Save** maintain libraries such as `NORMAL.LIN`. Give a custom library its own basename.
- **To Survey/Map Screen** and **To Location Design** require the other RoadEng modules. Both were grey in this Terrain-only installation.
- **Help → Terrain** opens local contents. **Survey/Map** is for that companion module. **Softree on the Web** opens browser links. **About Terrain** shows the exact build and whether the session is in demonstration mode.

Other installed configuration includes `ROADENG.INI` in the Windows directory, import and digitizer presets `FILEINP.PRM` and `DIGITIZE.PRM`, attributes `ATTRIB.PRM`, and optional layer-name matches in `NORMAL.LYR`. The **Files** chapter in Help explains what is stored in each. Start with copies when experimenting with shared defaults.

## Optional Softree functions described in Terrain Help

These commands belong to demo-only groups in this freeware distribution. Triangulation and contouring on an original set of spot elevations were exercised in Demonstration Mode. The resulting on-screen contours ranged across a model with elevations 10 to 27 metres, and Save As reported that demonstration saving was unavailable. The remaining optional workflows below come from Terrain Help and the README. Use the functional group list to see which commands your installation provides.

### Triangulation, contours, and volumes

- **Edit → Calculate Terrain Model** makes a triangular irregular network (TIN) from known elevations. Choose which points to include and set minimum/maximum triangle side lengths to filter small facets or spans across gaps. Contours come from the surface and can be generated alongside the triangles. Set interval and start/end elevations, line style, label spacing and optional smoothing. **Remove All Existing Contours** controls whether older contours at other elevations remain.
- Mark a surveyed ridge or ditch edge as an elevation feature with **Breakline** checked and a spacing in project units. Terrain inserts intermediate points when calculating the triangulation. If triangles still cross a sharp break, try a smaller spacing and recalculate. A closed feature named `TBND` constrains the model extent. A `TBND` with **Negative Area** excludes its interior.
- A **draped feature** takes its elevation from the surface and can acquire extra points where it crosses triangle edges. Turn on **TIN Points** in the plan to inspect those crossings. Resulting surface elevations and intermediate points can differ from the original user vertices.
- **Edit → Volumes → Calculate** compares the current model (Surface A) with a second TER (Surface B). Set the optional intersection output to create `SSCT` features where the surfaces cross. **Volumes by Polygon** uses boundaries named with the `VBND` prefix. **Volumes → Display** reports quantities above and below A and can copy the table to the clipboard. If A is the proposed excavation and B the original terrain, above A is cut and below A is fill. Help gives cubic metres for a metric project and cubic yards for a feet project.
- For surface area, mean slope and direction inside an area, make a `VBND` boundary, choose **Calculate Surface Properties** during terrain calculation and add those fields to the Status window.

### Profiles and multi-plot sheets

- **Window → New Window → Profile** creates a profile pane. Select an alignment as the current feature and use **View → Current Feature to Profile** (`F5`). Use horizontal and vertical scale, grid, labels and elevation bounds under **Active Window (Profile) Options**. Projected features are drawn relative to the alignment. Intersected features show where they cross it. **Modify Profile Linetype** allows a separate line treatment. The profile drafting group adds edits in the profile view.
- **Window → New Window → Multi-Plot** creates an output sheet. **Edit → New Sub-View** places plan, profile, rectangle/text, image, legend, scale bar or another terrain on the sheet. **View → Multi-Plot Sub-View Options** changes the selected item. **View → Multi-Plot Options** controls overall grid, snapping, rulers and drawing. Use **Edit → Delete Selected Sub-View**, **Shuffle Front to Back** and **File → Merge Multi-Plot Layout** to work with overlapping frames and reusable title blocks.
- In the export group, **File → Save As** adds DXF and Terrain ASCII. **Export Feature(s)** sends selected features to ASCII or survey data. Help distinguishes a drawing's model DXF from **Export Active Window Drawing**, which writes a two-dimensional representation of the paper plot. Use **Print Preview** to check the latter's extent and scale. Export uses different options from DXF import.

### Tablet digitizing, enhanced drafting, and cables

- The **Options** menu appears with digitizing enabled. **Digitizer Config** sets a Wintab or supported serial tablet and button assignments. **Mapsheet Setup** aligns the physical map to project coordinates. **Digitizing Options** selects discrete point or track mode, sets sampling parameters, and toggles coordinate digitizing. **Sound** controls feedback. **Edit → Append to Current Feature** extends a feature in digitize mode. Help includes serial-tablet settings, calibration, and digitizing lengths, areas and profiles.
- Enhanced mapping adds **Buffer**, intersection splitting and curve editing. Buffer makes offset features. **Break → At Current Feature** cuts other features where they cross the current one, and which pieces remain selected depends on its direction.
- The cable group uses terrain profiles to assess cable lines, loading, tension and clearances. Use the separate installed **Cable Analysis Help** (`CABLE.HLP`) and the `TERCAB` tutorials for that module's procedure and data tables.

## When a drawing looks wrong

- Check the drawing title and whether **Plan** is active. Press **Tab** and read the Status fields. At a large coordinate offset an object can be loaded outside the visible window. Halve magnification, pan, or restore its own TLT.
- If a known height shows `-9999`, check **Elevations**, the import coordinate order and the DXF 2D/3D option. A plan of draped features without a surface can still draw normally.
- A bright raster can cover a line. Send it behind the features or use **Border Only** while selecting. If the footprint draws but the image is absent, check the referenced image file.
- The app can report **Nothing to save** on an empty drawing. When a Save operation is unavailable on an existing drawing, check **Help → About Terrain** and the selected function groups.
- In the tested 640 × 480 Windows guest, some screen layouts and redraws took several seconds to settle. Wait for the filename to appear in the title before starting a second file operation. The menus, tab order, button mnemonics and scrolling keys provided a complete keyboard route for the saved examples.

Sources for version-specific behavior are the installed application, the distribution `README.TXT`, the installed Softree release notes and `TERRAIN.HLP`. The coordinate, raster placement, native-save and print examples above were exercised in the application.
