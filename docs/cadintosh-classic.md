# Using CADintosh 6.1.1 (Classic Mac OS, 2009)

[![A scorekeeper for a horseshoe game](pictures/cadintosh-classic.png)](https://youtu.be/b0GRqqUITPk)

CADintosh is Lemke Software GmbH’s two-dimensional drafting program for mechanical drawings, plans and schematics. This guide covers the English PowerPC Classic release dated 5 August 2009. The system requirement in the supplied manual is Mac OS 8.6 or later on a PowerPC Macintosh with at least 32 MB free. It also runs in Mac OS 9.0.4. The workflow and menu reference use the supplied *CADintosh Users Guide*, *CADintosh Introduction*, and the menu resources of the Classic application. [Lemke Software’s older downloads](https://www.lemkesoft.de/produkte/cadintosh/download/alte-versionen)

There's a [film of drawing a scorekeeper for a horseshoe game](https://youtu.be/b0GRqqUITPk) in it.

## Start and find your way around

Expand the Classic StuffIt archive on the Mac, or use an archive tool and file transfer that preserve the application’s resource fork and Finder type. Open **CADintosh Classic** in Finder. In the trial, wait for **Try it** to become available. Keep the two PDFs, **Example**, **Library**, and **Scheets** folders beside the application if you want to use the supplied help and examples. **Help > Open Users Guide**, **Open Introduction** and **Open Samples Folder** use those companions. The rest of Help opens support email, the CADintosh website, or an online version check.

Choose **File > New**. If asked for drawing data, leave the fields empty and accept. The cross on the sheet is the reference origin. The current command and its next prompt appear at the bottom. The entry line accepts coordinates or numbers when the prompt calls for them. The working unit and the units used in settings dialogs can be different. **Options > Drawing** sets both.

The floating **Toolbox** contains families of operations. Press and hold a tool to choose another member of the family. Control-click in the drawing for the CADintosh context menu and the same command families. The Apple menu’s **About CADintosh** identifies the build. A tool can keep running after it has drawn an object. Watch the prompt before clicking again. Use Escape to cancel a point sequence or leave a command, then choose the next tool.

The bottom controls set the attributes used for new geometry.

| Control | What it changes |
| --- | --- |
| Pen | Selects one of eight configured pens. Set their widths and colors in **Options > Pens**. |
| Width, style, color, pattern | In Individual mode (**Options > Pens**, Drawing Mode), set the width directly and use the Color and Pattern tables. Line styles are solid, dashed, dash-dot, dash-dot-dot, break, and short dashed. |
| Layer, group | Enter the number or pick an existing element to adopt its number. Group 0 means ungrouped. |
| Scale, set | Select a metric, architectural, engineering or user-defined scale. A set recalls a collection of current drawing attributes. |
| Element filter | Limits which elements a pick can find. Use the standard element type filters or define one with specific attributes. |
| Line extent and ends | Choose finite or construction geometry, and set end symbols, such as arrows, squares or circles. |
| Point selection and reference | Choose freehand, intersection, or midpoint/endpoint. The reference control supplies the local coordinate origin. |

Use **Window > Toolbox** to recover a closed Toolbox. **Coordinates** displays the pointer position and allows changing coordinate mode, units and display scale. **Info** shows progress and operation messages. **Symbol Table** can insert or edit symbols. **Set Table** recalls stored attributes, **Layer Filter** recalls visible layer selections, and **Color Table** and **Pattern Table** work in Individual mode. **View Table** manages saved views.

## Points, precision and view controls

- Enter absolute X and Y, for example `0,0` and `80,0`, in the entry line. Return accepts the pair. A space can separate X and Y as well. The reference point defines what counts as `0,0`. Use the unit set for the drawing when entering model coordinates.
- The entry line evaluates arithmetic and named variables. It accepts `+ - * /`, powers, square roots, logs, trigonometric functions in degrees, and nested parentheses. The manual lists `abs`, `frac`, `exp`, hyperbolic functions and inverse functions. The input line has a history. Page Up and Page Down move by ten entries according to the manual.
- For a free point, click the sheet. **Options > Snap to Grid** makes that pick land on the grid. The intersection mode uses two elements. Middle/End picks the nearer midpoint or endpoint. Tab cycles the point modes.
- During a point request, use a snap or enter coordinates. During an element request, click the relevant element itself. Where a tangent or trim has multiple solutions, the side or segment you click can resolve the choice.
- Shift-drag pans. Option-drag defines a zoom rectangle. The zoom buttons fit all geometry, redraw, enlarge or shrink. **Window > Previous Zoom** returns to the last zoom. A view is a named recallable framing. Save one with **Add View**, retrieve it with **Choose View**, and manage it with **Rename View** and **Delete View**.
- **Window > New Subwindow** opens another view of the same drawing so you can keep an overview and work on a detail. Arrange Overlayed, Left to Right, Top to Bottom and Tiled arrange open windows. The bottom of the menu switches the active drawing. **Statistics** reports counts and other information about the active drawing.

## Make a drawing to scale

1. Start with **File > New** and select millimeters and 1:1. Use a solid pen and the finite line mode.
2. In the Line toolbox family choose **Point-to-Point**. Enter the start and end. For a rectangle, draw from `0,0` to `80,0`, from `80,0` to `80,40`, from `80,40` to `0,40`, and from `0,40` back to `0,0`. Complete each coordinate entry with Return. The tool returns to its first-point prompt after each segment.
3. Use **Circle > Center and Radius**. Enter `40,20` and then `8`. The first pair locates the center and the single number is the radius.
4. To annotate the width, use **Dimension > Horizontal**. Snap the two reference points to the ends of the baseline and place the dimension away from the geometry. Use **Horizontal Text** for a separate label.
5. Fit the contents and save in Normal format. For printing, set the paper and define a print area. The drawing scale, zoom on screen and print area serve different purposes.

The introduction also demonstrates making wall outlines with offset parallels, splitting walls to leave openings, drawing doors and windows with lines and arcs, dimensioning the plan, and moving repeated objects with a guide line.

## Geometry commands

### Line

| Tool | What to supply |
| --- | --- |
| Point-to-Point | Start and end. Use the extent control for a finite segment or construction line. |
| Parallel Line | Select a base line, then supply a point on the new line, or enter the offset distance and pick its side. |
| Parallel Lines, Tangent to a Curve | Select a base line and the side of the curve. You can also select a second parallel line and enter the number of intermediate parallels. |
| Line at an Angle | Start point, angle measured from horizontal, and length. |
| Line at an Angle to Another Line | Reference line, point on it, angle relative to that line, and length. |
| Perpendicular Line | Select the reference line and supply a point. |
| Tangents | Pick the required side of an arc, then the point the tangent passes through. |
| Tangents to Two Curves | Pick each arc on the side of the desired tangent. |
| Tangents at an Angle | Pick the arc, then supply the angle from horizontal and length. |
| Tangents Perpendicular to a Line | Select the line and then the arc. |
| Tangents at an Angle to a Line | Select the line, select the arc, then enter the angle relative to the line. |
| Change Attributes | Pick a line to change its end symbols and which ends extend infinitely. **Options > Line** sets sizes and defaults. |

### Circle and arc

The Circle and Arc families have parallel constructions, by **center and radius**, **two points and radius**, **two points**, **three points**, **one object plus a point and radius**, **two objects and radius**, and **three objects**. Objects can be lines or arcs where the construction allows a tangent. For a whole circle, the two-point construction uses the endpoints of a diameter. For an arc, follow the additional prompts for the part to retain. The center-and-radius arc asks for the center, radius, start angle and end angle. The two-diameter-point construction also asks for start and end angles. Enter angles where requested or use points in the drawing. A circle is the full 0–360° case, so its seam lies on the positive horizontal axis. Where there are competing tangent solutions, pick near the intended contact.

### X-Line and Special

- **Polyline** collects vertices into one element. Type or click them and press Return to end, then `1` and Return if it should close. **Bézier Curve** and **Spline** draw curved X-lines, and end the same way. **Marker** places points useful as construction references.
- **Move X-Line Point**, **Delete X-Line Point** and **Insert X-Line Point** change vertices. **Explode Polyline** separates the linework. **Change X-Line Attributes** edits its settings. **Convert Surrounding into X-Line** traces a connected boundary. **Options > X-Line** controls the defaults.
- **Special > Ellipse**, **Rounded Rectangle** and **N-agons** construct those shapes. Enter the requested center, corner or size points, then the axis, corner radius or side count specified by the prompt. **Slice Line** draws a section indicator. **Move Object** and **Send an Object to the Back** change draw order.
- **Selectable / Not Selectable** makes a background element easier to leave in place. **Edit > Utilities > Make all Elements selectable** restores the drawing’s elements to normal selection. **Erase in Bitmap** acts on a placed bitmap. Set the size under **Options > Eraser**.

## Text, dimensions and fills

**Text** has Horizontal Text, Text at an Angle, Notes, Item Number, Edit Text, Move Text, Edit Text Attributes, and Text Box. Horizontal text needs an insertion point and text. Angled text also needs an orientation. Notes are leaders with a text end and item numbers can use a frame. Set the defaults for text, notes and item numbers under **Options > Text/Note/Item Number**, including character size, alignment, leader ends and frame style. Use Edit Text to change the content, Move Text to place existing lettering, and Edit Text Attributes to change its settings. A Text Box gives multiline text its own bounds.

**Dimensions** provides Horizontal, Vertical, Parallel, Chain, Multiple Parallel, Reference, Diameter, Circular, Angle, Edit Dimension, Move Dimension and Change Attributes. For the first three, give two object points and locate the dimension line. Parallel then asks for a line to orient it, which Enter skips. For Chain, click the points, press Enter on the numeric keypad, give the position of the first dimension, then answer H, V or P. Multiple Parallel and Reference ask for a reference line first, then clicked points ended by Return, then a position. Chain dimensions continue from the last measurement. Multiple Parallel measures several spans in one orientation. Reference and coordinate dimensions measure from a common reference. Pick the circle or arc for diameter and circular measurements and locate the label. Pick the arms of an angle and place its angular annotation. **Options > Dimension** controls text and arrow sizes, precision, extensions, end type and tolerance or numbering conventions. Edit an individual dimension for a prefix, suffix, tolerance or text override. Check the measured value after moving geometry.

**Hatching** offers Hatching, Material, Grayscale, Pattern and Change Attributes. Select a closed boundary and any inner outlines according to the prompt. Set the angle, distance and origin for line hatching, use Material for a named hatch convention, or choose a gray value or pattern for an area. Set defaults in **Options > Hatching**. Close gaps before trying to hatch a contour. The manual distinguishes selecting a connected boundary and assembling the boundary from individual elements.

## Change existing objects

The **Trim** group has Trim, Fillet, Chamfer, Split and Join. With Trim choose the boundary, then pick the part of the target to keep according to the prompt. Fillet rounds the meeting of two edges with a specified radius. Chamfer bridges the corner at the angle you enter. Both fillet and chamfer offer 0 to keep the originals, 1 to trim the first object and 2 to trim both. For Split, pick the reference, then pick the objects to split at the intersections. Join combines compatible parts on the same line or circle. The manual also describes picking an arc twice to make it a complete circle. For a trimmed arc with the wrong part retained, use **Edit > Utilities > Invert Arc**.

**Transform > Move** takes a source point, a destination and then the objects to move. **Move by Amount dx, dy** asks for offsets before the object picks. **Rotate** takes an origin and angle before choosing the objects. **Move Clockwise/Counterclockwise** also takes a radius point or radius, then an angle. **Mirror** uses an existing line as its axis. For **Stretch**, draw the selection frame, pick any additional elements and enter the offsets. **Scale Object** uses a reference point, object picks and a factor. Where a copy prompt appears, enter 0 to modify the original or the number of copies to create. An object in a group may cause the program to ask whether to act on it or on the group. When changing the length of an annotated part, dimension objects are independent of the original lines. Stretch offers a way to move endpoints and their dimensions together.

**Graphic** can apply the current Pen, Style, Group, Layer, Color, Width, Pattern or All Attributes to existing elements. **Measure** reports the selected geometry in the Information window. Use it to check a line’s endpoints, length and angle or a circle’s center and radius. The manual also describes editing element values from the element information interface.

**Delete Object** removes a picked object. **Delete using Window** removes the contents of a selection frame. **Delete using Window and (de)Selection** lets you adjust what the frame selected before confirming. Use the element filter if several objects lie close together. **Edit > Undo** and **Redo** step through operations while **Options > Undo and Redo** is enabled.

## Layers, groups and reusable symbols

Layers control visibility and organization. Groups collect elements for selection and operations. Pens control appearance. An element can carry a number for each. Ordinary layer numbers run from 0 to 1023. The drawing paper frame uses layer 1023. The group range is 0 to 32000, with 0 left ungrouped.

| Layer menu | Use |
| --- | --- |
| Quick Layer | Show or hide a range of 100 layers. The offset shifts which 100 you see, a row or column arrow toggles the whole row or column, and the current layer is framed. |
| Define | Edit layer definitions and attributes. This was disabled in the unregistered build. |
| Filter | Pick visibility and selection filters. Recall saved filters from the Layer Filter palette. The Filter dialog was disabled in the unregistered build. |
| Transfer | Pick an object on the source layer, then give the destination layer. It transfers all objects on that layer. |
| Transfer More, Duplicate More | Give the first and last source layer and the numeric offset. Duplicate keeps the originals. |
| Delete | Removes the specified layer’s contents. |

**Group > Create** gathers individually selected objects. **Create with Window** starts with a rectangular selection that can be adjusted. Give a group number, and confirm appending if that number is already in use. **Select** selects a numbered group, **List** enumerates groups, and **Ungroup** changes the members of a picked group to group 0. **Apply Scale** applies the current group’s scale. **Change Scale** takes a reference point, a group member and the new scale.

A symbol is a named reusable definition with a grab point. **Symbol from Group** takes the group number or a member, a grab point and a name. **Symbol from Window** takes a dragged rectangle. Click to add or remove objects, press Return to end the selection, then give the grab point and name. The selected linework is replaced by a placed instance. The manual says a definition cannot contain other symbols. **Insert** takes a name or Space for the chooser, an insertion point, and rotation and scale when those prompts are enabled. **Insert and Explode** places its geometry as separate elements, and **Explode** does that to an already placed instance. **Change Attributes** changes a placed symbol’s angle and scale. **Align** lines up a symbol with an existing line using a reference point and orientation, with an option to reverse it.

**Symbol > List** shows the number of instances of each definition and can select instances, delete unused definitions or export a names-and-quantities report. **Export Used** lists symbols with placed instances. **Export All** is also available. **Edit** opens a temporary drawing of the definition. Closing that window asks whether to apply changes to the definition. Its temporary group 1 lets you transform the contents together. **Management** handles external libraries. Create or open a library and transfer, rename or delete entries in the drawing and in the library. To make a library from your drawing, click **New**, save the `.bib` file, select the drawing’s entry and click **Move →**. Its placed instance stays in the drawing. Close the current library before opening another. This workflow worked in the trial despite the Users Guide marking Management as registration-only. A supplied example is **Demo Library**.

## Settings and document information

| Item | Purpose |
| --- | --- |
| Options > Drawing | Choose standard or custom paper, its scale on layer 1023, the drawing’s coordinate unit and mm or inch for dialog fields. |
| Options > Display | Set which kinds of elements to show and how to draw them. Also controls precision of coordinate display, cursor, pen or layer colors, zoom-window origin and omission of very small marks while zoomed out. |
| Options > Line | Set drawing-wide line end sizes and other global line attributes. |
| Options > Text/Note/Item Number | Set font, height, angle, inclination, line spacing, background, frame and catch-point alignment. Width adjustment applies to the Standard font, which the manual recommends for plotting. |
| Options > Dimension | Individual settings cover size, precision, display, extension lines and units. Global sets common sizes, alternate units and font. Generate adds text and units, tolerances, centered labels, automatic pen or layer changes, and decimal or fractional readings. |
| Options > Hatching | Controls arc approximation and hatch overhang at curved boundaries. |
| Options > X-Line, Symbol | Set marker and explode resolution, or insertion angle/scale prompts and symbol accessibility while editing. |
| Options > PICT’s/Special Elements | Set high resolution for rotated text on QuickDraw output. |
| Options > Mouse, Color, Pens | Set the picking tolerance, interface colors, and screen and print pen weights. Pen display width is in pixels and print width in mm. |
| Options > Grid, Snap to Grid | Set independent X/Y spacings, angle and line or dot appearance. Enable snapping separately. Very close grid marks disappear at small zoom levels. |
| Options > Function Key, Input Line | Assign a function key with modifiers and choose input-line font and size. Delete clears an assignment. |
| Options > Undo and Redo, Eraser | Enable the history or pick a bitmap eraser size from 3×3 to 15×15 pixels. |

**Edit > Drawing Data** stores the drawing number, description, usage, sheet numbers, scale, names, dates, revisions, material and notes. A title block can use an ordinary text object containing a caret code by itself. CADintosh substitutes the drawing’s data. Put a descriptive label in its own text object. For example, `scale ^07` was displayed literally. For example, `^07` draws the scale, `^08` the creation date, `^09` the creator, and `^50`, `^51` and `^52` the system date, system time and filename. Use **Comments** for longer notes. Importers can leave information there.

**Edit > Variables** manages named numeric values. Type a definition such as `WIDTH=100`, then **Insert**. **Change** and **Clear** act on the selected row. **Open** replaces the variable list, **Add** appends from another list, and **Save** writes a separate variable file. The manual describes definitions in terms of other variables, but the bare expression `HEIGHT=WIDTH/2` was rejected in this build.

**Edit > Preferences** handles startup behavior, asking for drawing data, previews, and saving or applying preferred settings. The Classic release uses QuickDraw. The manual’s Quartz controls describe the OS X build. **Backup Preferences** controls editing-count and timed autosaves and the option to retain an old `.BAK`. **Live Zoom** controls continuous redraw when zooming. **Edit > Utilities > Verify** can delete invalid objects, **Remove double elements** deletes duplicates, **Mark unscaled** selects unscaled elements, and **Remove textbox styles** improves compatibility between PPC and Intel releases.

Cut, Copy, Insert/Paste, Clear and Select All act on text when the entry field has focus. Paste can insert PICT data, and **Paste and Interpret PICT** interprets suitable graphics as drawing elements. **File > Import TIFF** places a bilevel bitmap as a reference. The manual says the first placement is at the origin. **Edit > Remove TIFF** chooses an imported bitmap to remove. **Dim TIFFs** and **Hide TIFFs** change how these references appear. **Special > Erase in Bitmap** removes pixels from a reference.

## Work with files

**File > Open** has an Automatic mode and explicit choices. If an old Macintosh file lost its Finder type, select its actual format explicitly, or restore the type and forks from its archive. **Open Recent File** lists earlier files. **Open 2nd** inserts a drawing or PICT at a chosen point in the current drawing and is registration-only.

**File > Save** writes the current drawing. **Save All** writes open drawings, **Close** and **Close All** prompt for unsaved changes, and **Quit** exits. On a Mac, Command–Shift–S is **Save as**. The Save dialog remembers the last format, so check the menu before making a new copy.

| Format choice | Use |
| --- | --- |
| Normal | The editable native drawing. The usual extension is `.CAD`. |
| Stationary Pad | A native Macintosh stationery drawing for starting new drawings. The Finder stationery flag matters and the file can have no extension. |
| DXF | Drawing exchange. Options select AutoCAD 10 or 12 compatibility, Z-zero output and a text code page. Accept **Verify** when prompted. |
| HPGL | Plotter file from a selected HPGL region. **File > Export > Define HPGL Area with Window** takes two corners. Set plot options before saving. |
| PICT | Macintosh graphics from a selected PICT region. **File > Export > Define PICT Area with Window** takes two corners. Set the output resolution with **PICT Options**. |
| IGES | Drawing exchange. The manual excludes X-lines from this export. The format’s options and reimport settings differ from DXF. |

**Save Selection as** includes **Copy**, **Group** and **Window**. Use Group for a numbered group and Window for a rectangular subset. **Save Info as** writes the information log to a text file. **Create Thumbnail** uses a rectangle to create a file-dialog preview. With a native drawing, retain its resource fork and Finder metadata if you want Classic Finder and previews to work as before. Reopening this build’s stationery creates an untitled document. CADintosh opens its own native, DXF, HPGL, PICT and IGES files again. **File > Open** offers an **Interpret PICT files** checkbox for conversion. The standard PICT import reopens as a picture. **Zoom all** brings imported content into view when it opens away from the center.

The open menu also lists **STL**, **Selig**, **Eppler**, **Coordinates**, and **CNO**, in addition to the drawing and exchange formats. Selig and Eppler are airfoil coordinate files. **Coordinates** imports numeric survey or drawing points. **CNO** is specifically noted as an import addition in the version history. The supplied native examples `Example.CAD`, `Draw.Documentation.CAD` and `Flansch.CAD` opened in this release. A drawing with missing fonts can prompt for a replacement, as Flansch did. The DXF import options include a scale and code page. IGES lets you enable arc transformations and dimension interpretation, and choose a default color for elements without one.

## Print and export an area

Print regions are distinct from PICT and HPGL regions. **File > Page Setup** configures the printer and page. **Area > Select Area with Window** takes the top-left corner and then the bottom-right corner. Name the area after both points. The name dialog can also create a view with the same settings. **Select Area with Page** defines a page-sized area. Use **Move Area**, **Rename**, **Delete Area** and **Options** to manage them. **Header & Footer** sets print annotations. In **Print**, select the area and check the reported number of pages. Black-and-white output, resolution, density, PostScript/bitmap options and cutting marks are available where supported. **Print All** is present in the Classic menu.

Use the separate **File > Export** controls to move and delete each format’s area. **Define HPGL Area with Page** uses the drawing’s paper size. The HPGL **Fit** command asks for an existing line and its intended length and scales the drawing accordingly. HPGL options include plotter label commands, line styles and plot settings. **PICT to Clipboard** copies the selected PICT area. **Area to Clipboard** takes an ad hoc pair of corners.

## Useful shortcuts

| Keys | Action |
| --- | --- |
| Command–N, Command–O, Command–W | New, Open, Close. In a file dialog, Command–D goes to Desktop. |
| Command–S, Command–Shift–S | Save, Save as. Add Option to Command–S for Save All. |
| Command–Option–Shift–S | Save Info as. Open Information and run a measurement first if you want a report of that measurement. |
| Command–Z, Command–Y | Undo and Redo. |
| Command–K, Command–I | Toggle Toolbox and Information. |
| Command–G, Command–E, Command–F | Symbol Management, Insert, Explode. |
| Command–L | Quick Layer. |
| Command–P, Command–Q | Print, Quit. |
