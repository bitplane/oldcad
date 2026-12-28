# Using PatternMaker 7.5 (Windows, 2016)

[![A seed pocket for an apron](pictures/patternmaker.png)](https://youtu.be/krLrY3s0xHY)

PatternMaker is a flat drafting program for sewing patterns from PatternMaker Software. It can run a designer's pattern generator, called a macro, and save the resulting full-size pieces. The higher editions can draft, grade and arrange patterns for a cutting layout. The maker dates the project to 1992. The About box dates build 7.5.2.3 to February 15, 2016, and credits Eugenie Naber, Thea Botter, Brian, Jim and Gary Pickrell, Tamara Vlasuk and Lane Holdcroft. It shows a 1994–2016 copyright. The installer includes Leena Lähteenmäki's Fitting Bodice, Basic Pants and Interchangeable Collars macros. [PatternMaker history](https://patternmaker.gitlab.io/about.html) · [Installer and manuals](https://patternmaker.gitlab.io/downloads.html)

The drafting, grading and marker sections cover the registered editions and come from the built-in **Help Contents**, the edition manuals and Gary Pickrell's Macro Language manual. The 7.5 Help includes commands from every edition. [Basic Viewer](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_Basic.pdf) · [Deluxe](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_DeLuxe.pdf) · [Professional](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_Professional.pdf) · [Grading](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_Grading.pdf) · [Marker](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_Marker.pdf)

There's a [film of drawing a seed pocket for an apron](https://youtu.be/krLrY3s0xHY) in it.

## Install and start

1. Run `PatternMaker7_5_Setup.exe` and choose Full Installation. Start PatternMaker 7.5 from the Start menu, or run `PatVer7_5.exe` in `PatternMaker Software\PatternMaker 7_5`. On 64-bit Windows the installer uses Program Files (x86).
2. Pick a working unit. Inches without fractions is convenient for typed decimal distances. The other choices include fractional inches, feet and inches, metres and centimetres. You can change the display later by clicking the coordinate readout or using Settings.
3. At Welcome, choose **Open a blank drawing area**, **Open a saved pattern**, or **Use a pre-designed garment (macro)**. The other choices open the Quick Start manual, show what's new, or quit. Tick **Do above by default on start** if you want to skip this form and clear **Display Tip of the Day** to suppress the tips.
4. The installer starts in Basic. For a paid or demo serial, open **Settings > Register**, enter the name, email and serial issued by the maker, and restart after registration. The manual describes running once as administrator on Windows if registration requires it. **Help > About PatternMaker** identifies the active edition and build.

| Edition | What it adds |
| --- | --- |
| Basic Viewer | Run macros, create measurement tables, open and save PAT drawings, print, move, rotate, erase and offset outlines. |
| Deluxe Editor | Change and draft pieces with the core drawing and editing tools. |
| Professional Studio | The larger drafting toolset, DXF exchange, digitizer and background tracing, and use of grading rules already on a pattern. |
| Grading Studio | Create and edit size rules, save grading tables, and create symbols and libraries. |
| Marker Studio | Set cut quantities, arrange pieces on fabric, account for repeats and produce a marker and report. |

**Under Wine:** the installer and the program run in Wine 11. Wine 9 with a 32-bit prefix can leave the main window white. If the HTML Help window has a table of contents and a blank topic pane, use the matching PDF from the installed `Documentation` folder. The program can display this way when Wine has no HTML renderer.

## Find and open a drawing

Use **File > Open** (Ctrl+O), choose the **Shared Files** tab for installed examples or the tab with your Windows name for personal patterns, and double-click the file. A save prompt appears when switching away from an open drawing, including one you have just inspected. Choose **No** to open another without rewriting the first. Use **View > Zoom > Zoom All** or End if the drawing opens out of view.

- The installer includes `G0641.PAT` and `Tut12.pat` under Shared Files > Patterns, and `Symbols.pat` under Patterns > Library. Both example drawings were saved by an older version and open in 7.5.2.3 Basic.
- The launch browser, named **LaunchPad**, has two separate folder trees, a preview and notes panel, icon/list views, parent and previous-folder buttons, and folder controls. For a file somewhere else, tick **Show Explorer tree** and browse to its folder. With **Use Windows Browsers** in Settings > Configure Defaults you can use normal Windows dialogs.
- The program installs shared resources beneath `PatternMaker Software\Shared`, in subfolders such as `Designers`, `Patterns`, `Patterns\Library`, `MeasureTables` and `MeasurePictures`. User files live under `Documents\PatternMaker\Personal Files`. The personal `Config` and `Hotkeys` folders hold preferences and key maps. Use the personal `Patterns` folder for working drawings.
- **File > New** (Ctrl+N) clears the view, **Open** replaces its contents, and **Merge** in editions that offer it adds another drawing to the current one. Watch for overlapping pieces and duplicate named symbols when merging. **Save** (Ctrl+S) updates the current PAT. The manual says replacing an existing file creates a BAK backup. **Save As** makes a separate drawing or offers other types according to edition. **Exit** closes the program and offers to save.
- The `.txt` beside a saved `.pat` is the LaunchPad notes sidecar. It may contain a creation date and source macro name. Notes can be edited in the browser. A matching `.jpg` can serve as a preview. Keep the PAT itself to preserve the geometry.

| Extension | Use |
| --- | --- |
| PAT | Drawing with plotted-size pieces, groups and optional garment data. A PAT can also be a library. Use File > Open. |
| MAC | Run through File > Macro. Some collections supply an EXE installer that puts these files and their images in the right folders. |
| MMT, MTB | Designer's master measurement template and a personal table made from it. Access through Settings or a macro's measurement form. |
| DXF | Exchange through File > Open or Save As where the edition offers it. Basic's type lists offer PAT only. |
| GRD | Grading rules for named arrows, loaded, inserted or saved under Grade in the grading editions. |
| KEY | Menu and function-key assignments from Configure > Hot Keys. The installer includes `HotKeys_ORIGINAL.key`. |
| BMP | Background image for tracing on Professional or higher. Set it in Configure. |
| CHR | Stroke fonts named in older drawings. The font picker also lists fonts recognized by the installed version. |
| CFG, LAN | Program and digitizer preferences and translation resources. |

## Generate a pattern from measurements

1. Go to **Settings > Create Measurements** and open the correct designer's MMT. For the free Leena collection, choose `Leena_default_women.mmt`. The drawing and instructions on the right describe the selected measurement.
2. Enter a label and change each measurement in the Value column. Use decimal values such as `30.5`. Click OK and save under a new name. This creates an MTB in the personal MeasureTables tab. **Edit Measurements** reopens a saved table for corrections. **Copy Measurements** starts another table from an existing one.
3. Choose **File > Macro** (Ctrl+M or the yellow garment icon). Open the designer and collection. Choose a garment. The macro may ask for language, size or style options, fit/ease and seam allowance. Use the measurements it asks for or select a compatible personal table on its measurement form. Each MMT defines the names and body measurements for that designer's macros.
4. End fits the resulting pieces to the window. Look for cutting lines, labels, grain, folds and any seam allowance generated by the macro. Use **File > Save As** to keep the pattern before changing it.
5. For another size, use **File > New** and run the same macro with the new measurements. A saved PAT opens the geometry at the size already produced. Keep the macro and measurement table if you want to generate it again.

Basic can create a table from the Leena template, save it, open it again under Edit Measurements, and run text MAC files through File > Macro. The supplied Basic Pants macro takes such a table and makes front, back and waistband pieces. A table in inches also works in a drawing in centimetres: a 40-inch outside seam shows as 101.6 cm. A macro of your own can be put in a named subfolder under the installed `Shared\Designers` directory and chosen in the Collections browser. A few `newobject` and `addpoint` calls in a `main()` function are enough to draft a simple polyline. Use the language reference for measurements, style dialogs, arcs and groups. Open macros from sources you trust, since they are interpreted programs. [PatternMaker Macro Language](https://patternmaker.gitlab.io/pdfs/MacroLanguage.pdf)

## Mouse, coordinates and view

A command's current stage appears in the blue command pane, normally at the bottom. The name at top right goes green while the command is active. The tool icons change with the command and the availability of objects. Pick an edge to select a polygon, the insertion point for a symbol, a dimension endpoint, or the lower left of text. For a point, turn on **Show Vertex** (F5) and pick the vertex. Clicking a polygon's vertex in an *object* selection selects the whole polygon. Use Layers, zoom or the point selection list if you have overlapping objects. An off or locked layer keeps you from selecting its contents.

Left-click to choose, and right-click or Esc to bring up the context menu. Use **Done Selecting** to accept and advance, **Continue Selecting** to add more, or **Cancel Command** to leave the tool. The menu can appear offset from the pointer. Some commands accept several objects, but Offset accepts one outline at a time. When context menus are disabled, a right-click confirms a selection and Esc cancels. If New/Open are grey after drawing or moving, finish or cancel the current command first.

When a command asks for a point, click it or type a coordinate followed by Enter. X is right and Y is up. Use the active measurement unit.

| Input | Position |
| --- | --- |
| `6,4` | Absolute X/Y. |
| `r6,4` or `@6,4` | From the last point. |
| `5<30` | Five units at 30 degrees from the origin. Zero points right and positive angles go counterclockwise. |
| `r5<30` | The same distance and angle from the last point. |

**View** controls the display. **Alignment Grid** (F4) shows guide dots. Choose **Snap Grid** to constrain positions to them. **Page Grid** (F12) shows printer tiles. **Yardage Grid** (Ctrl+F12) shows fabric widths. **Points > Show Vertex** (F5) and **Show Name** display point handles and labels. **Refresh** redraws the window. **Command Line At Top** moves the blue pane. In higher editions, **Arrows On / Name / Value** control grading overlays, **ID Object Panel** shows the object, point and text properties, **Marker Area / Plaid** toggle marker guides, and **To Front / To Back** change stacking order for drawing and selection.

| View or snap | Default controls |
| --- | --- |
| Zoom and pan | F1 out, F2 in at centre, F3 in at the pointer. F9 centres on the pointer. Use Home for Zoom to Mouse, End for Zoom All, and arrow keys to pan. The Zoom submenu also offers a region or one-step changes. |
| Snaps | F6 opens mode selection. Ctrl+F1 Off, Ctrl+F2 Grid, Ctrl+F3 Endpoint, Ctrl+F4 Nearest, Ctrl+F5 Ortho, Ctrl+F6 Midpoint, Ctrl+F7 Intersection, Ctrl+F8 Offset, Ctrl+F9 Nearest Distance. Availability depends on command and edition. |
| Grid and layers | Settings > Layers (F11) sets current layer, visibility, locks, names and colours. The top bar sets the active colour, fill, line style, width and layer. The settings used by a new object and those of an existing object can differ. |

## Draft and edit pieces

The outline, stitch line, grain arrow, lettering and internal construction marks can be separate objects. Group them before moving or rotating the complete piece. Use layers for alternative sizes, markings or construction guides. Keep cutting lines clearly distinguishable from stitching lines when printed.

**Draw > Offset:** activate Offset and click a single polygon on its edge. Right-click and choose **Done Selecting**. Enter a positive distance for an outer allowance on a closed outline, or negative for an inner copy. For example, `0.5` around a 6 × 4 inch rectangle adds a 7 × 5 inch rectangle. Both remain editable drawing objects. Check the result around a tight turn or notch.

The other Draw commands below are from Help. Some appear only in registered editions.

| Draw command | Use |
| --- | --- |
| Poly | Pick the first point, then successive points. In its right-click menu choose Line, Tangent Line or Perpendicular Line. For Arc pick the off-curve tangent corner, then the end. Automatic Arc sets the corner to blend with the previous side. Arc Through Point uses a point on the curve. Finish with Done (Closed) or Open (Done). Undo Last Point removes one point. Cancel discards the unfinished polygon. |
| Poly point markings | The same menu sets No Notch, Notch, Double Notch, Tab, Wide Tab or Buttonhole for the next picked point. Select the option again before each additional marked point. |
| Rect / Line / Circle | Opposite rectangle corners, two line ends, or centre plus radius/point for a circle. |
| Compass / Dot | Mark the intersection of two known distances from two centres, or place a dot at one point. |
| Continue / Right Angle | Continue an open object from an end, or draw perpendicular to the chosen direction. |
| Text / Dim | Text takes a label and placement with font, size and angle. For a dimension pick both measured points and the position of the annotation, using the requested orientation option. |
| Seam Allowance | Choose a first and last vertex of a section, finish each selection, and confirm the highlighted route. Give its offset. Continue for the next section, use a zero width at a fold, and choose Done/Closed or Done/Open at the end. Each section can have a different width. Inspect sharp and concave corners before use. |
| Facing / Curved Facing | Create a facing strip from selected geometry. Use the curved tool for a contour between the selected edge points, with the width given at the prompt. |
| Pleat / Half Pleat | Choose the straight segment and enter the pleat depth. Half Pleat is for one side of a fold. |
| Button Line / Dart | Button Line places a specified count over a given length. Dart prompts for its position and dimensions, then inserts the dart into the piece. |

An **Xarc** is stored as a start vertex, a control corner and an end vertex. The straight rays from the corner to the ends give the tangents. To blend a curve into the next side, align its corner, end and the next side. In Show Vertex the off-curve corner has a different colour. Turning it into a line vertex creates a corner in the outline.

| Edit command | Use |
| --- | --- |
| Undo / Redo | Walk backward and forward through edits. Ctrl+Z undoes. Configure the undo depth under Settings. |
| Move / Copy | Select all the objects to transform, finish selecting, choose a base point then the new position. Copy leaves the original. |
| Rotate | Select the piece, choose a centre and the requested angle or reference directions. |
| Mirror / Reflect | Reverse across a chosen axis. Mirror makes the reflected copy, Reflect repositions the selected objects. |
| Flip Horiz / Flip Vert | Flip selected objects left/right or top/bottom. |
| Scale / Resize | Scale by a factor or dimension calibration. Resize makes a change to the chosen width/height using the given reference values. |
| Change Object / Font / Text / Group | Edit object style or layer, change fonts, replace lettering, or adjust the selected group's attributes. |
| Erase / Close Object | Delete the selection or close an open outline. |
| Cut / Quick Cut / Join | Split a shape using a cut path, use the simplified straight cut, or connect compatible open pieces at their ends. Check the resulting endpoints with F5. |

| Point command | Use |
| --- | --- |
| Add Vertex / Add Measured Vertex | Insert a vertex on a segment, either at a picked location or at a measured distance along the edge. |
| Delete Vertex / Move Vertex / Rotate Vertex | Pick the vertices and remove, move or rotate the selection. Moving an Xarc control corner changes the curve on both sides of that point. |
| Delete Segment / Divide Segment | Remove the selected edge or subdivide it at regular intervals. |
| Corner Vertex / Round Vertex | Turn a curve control point into a line corner or a line vertex into a curve control point. |
| Align-X / Align-Y | Set selected vertices to a common X or Y. |
| Set/Measure Distance | Read an exact distance between vertices or move a vertex to set a distance. |
| Notch / Notch Dir | Set the type on a selected point or switch the side it marks. Use identifiable marks on both pieces that will be sewn together. |

**Symbols** selects a library (a PAT, often in `Shared\Patterns\Library`) and inserts its named items using an insertion point. **Create Symbol** stores selected geometry with a name and anchor. **Purge Symbol** removes unused definitions. **Explode** breaks an insertion into editable component objects. **Group / Ungroup** bind or release drawing objects. **Name Group / Name Object / Name Point** give meaningful labels for selection, reuse and documentation. A grainline can be an open polygon or an insertion. In the supplied `Symbols.pat` it is an ordinary named symbol with linework and lettering.

## Measure, arrange and print

The yardage estimate in the top bar is based on the drawing's occupied length at the fabric width you set. Enter your usable width in **Settings > Configure** and use **View > Yardage Grid**. Move or rotate copies so they fit inside the width and the grain stays in the required direction. Allow for a fold, directional cloth, repeat, mirrored pairs and any need to cut extra copies. The numbered pages shown by **Page Grid** depend on the selected printer and its printable area.

1. In **File > Print Setup** choose the printer, paper and portrait/landscape. Set its Windows driver to actual size.
2. **Print** (Ctrl+P) covers the drawing. **Print Region** lets you pick the area. **Print Select** prints the selected pieces. In Marker Studio use **Print Marker** or **Print Marker Report** as appropriate.
3. In the print options choose pages, alignment marks, names and labels as needed. Preview the coverage and check for any important notch or corner split by inconvenient page boundaries. Adjust the layout before committing a large job.
4. Measure a known length on the first sheet. Match the page labels and alignment marks and assemble the paper before cutting. Under Wine, Basic shows an error unless a default printer is set up.

## Grade to other sizes

These steps come from the Grading/Marker manual. A grade is a set of displacements on particular vertices of the base size. Whole-piece scaling applies a different rule and cannot stand in for grading. The generated sizes can occupy different layers.

1. Set up and name the size layers in **Settings > Layers**. Identify the base layer. Use **View > Points** and show the grading arrows, names or values.
2. Use **Grade > Add Arrow** on a vertex and enter its X/Y increments. A **Tack** is a zero-displacement grade point. Give arrows meaningful, reusable names if you want to transfer their rules.
3. **Edit Arrow** sets the values, units and breakpoints, where increments change across the size range. Use Absolute X/Y for explicit values, Polar for direction and length, Relative for displacement from a chosen size, or Scale for increments from one size to the next. Check the selected base size before editing relative values.
4. **Copy Arrow** duplicates a rule at other points. **Move Arrow** reassigns it to another point. **Interpolate Arrow** works out an intermediate rule between adjacent arrows. **Delete Arrow** removes one. Inspect the settings on seam endpoints, curve starts and notches as well as obvious corners.
5. **Save Table** records named rules as GRD. **Load Table** recalls a table. **Insert Table** applies saved rules to matching arrow names. **Grade** selects the pieces and generates the size nest. Turn layers on and off to check each size and compare adjoining edges.

Basic opened a PAT that contained a named grading arrow and a breakpoint. The ordinary view showed the base outlines; interactive rule editing and production of a size nest require a registered edition with the corresponding commands.

## Make a production marker

These commands are described in the Marker Studio manual.

1. Choose **Define Marker Piece** for each closed cut outline. Group internal marks and labels with it. **Undo Marker Piece** removes the designation. **Marker Mode** controls working with the marker pieces.
2. Give the fabric width, origin and job data in **Marker Settings** and **Set Marker Area**. Toggle the marker boundary to see the usable area. Set **Cut Ratio** by size/layer for the quantities of each piece to cut.
3. **Arrange Marker** lays out the designated pieces. **Pack** brings pieces closer together using its selected direction and clearance. Inspect orientations and the spaces between pieces. Move or rotate items as necessary.
4. Under **Plaids**, set the repeat spacing and origin and assign a reference point to the relevant pieces. Use the plaid-aware arrangement for pieces that need to line up to a stripe or check.
5. Use **Marker Report** for fabric usage and quantities. Print the layout and report from File as needed.

Basic opens a PAT with marker bundle counts and fabric and style data, and shows the piece outlines. It has no marker packing, plaid or report controls.

## Settings, DXF, digitizer and help

**Configure** changes the current settings. **Configure Defaults** (F10) is where to set preferences for later sessions. Program Settings includes the start form, folder defaults, units, grid spacing, fabric width, snaps, active layer, line and colour defaults, dot size, Xarc smoothness, dimensions, notch scale, context menus, history, page/yards display and background colour. The status and icon bar tabs determine which controls are visible. In Basic, click Advanced in Configure Defaults to reach the Status Bar and Hot Keys tabs. In Hot Keys, pick a command, type a key combination, or press Space to clear it. Use Save for a KEY file and Load to apply one. Saving and reloading a Ctrl+K assignment for Calculator was checked. Marker Settings holds clearances, marker and fabric options where available.

For DXF in an edition that offers it, choose DXF explicitly in **Open** or **Save As**. Set the DXF units to those of the source or destination drawing. Look at a known-length line or rectangle after transfer. The manual documents DXF import and export and the units dialog; the Basic run could not establish the exchange dialect or preservation of garment-specific data.

For tracing a scan, select a BMP in **Configure > Background Image**. Trace the stitching edge with Poly, then use known horizontal and vertical reference distances to calibrate it. The manual puts BMP tracing in Professional and above. For a tablet, install and connect its driver, open **Settings > Digitizer > Configure Digitizer** and set the button map and scale. **Set Origin** sets the tablet reference, **Draw Align** matches the tissue or tablet to drawing coordinates, and **Toggle Digitizer** switches its input mode. Check a known distance before tracing the piece.

**Help Contents** opens the compiled manual. Right-click a toolbar icon for its help topic when available. **Tips and Hints** shows operating tips and controls whether they appear at startup. **Calculator** opens the Windows calculator. **Manuals** opens the local PDF folder. **About PatternMaker** identifies the build. PatternMaker's menus and modes are covered in chapter 6 of the Marker manual, with grading, markers and digitizing in chapter 7. The installed Version 6 tutorials still teach coordinate entry, snaps and drafting. MacroGen and Project Editor are companion applications for authoring generators. [Marker manual](https://patternmaker.gitlab.io/pdfs/Manual_PMaker7_5_Marker.pdf) · [Version 6 tutorials](https://patternmaker.gitlab.io/pdfs/Tutorials_Pmaker6.pdf)
