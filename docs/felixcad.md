# Using FelixCAD 5 LT Second Edition (Windows, 2011)

[![A trough cover in two halves](pictures/felixcad.png)](https://youtu.be/INhLnaFK4Zw)

FelixCAD 5 LT is Gräbert GmbH's Windows CAD editor, based on PowerCAD Pro 6. It draws in real-world units, with layers, blocks (called **parts**), dimensions, and model and paper space. This guide is for the English Second Edition dated April 7, 2011. It saves native FLX drawings, including during the 30-day trial, and reads AutoCAD DWG and DXF.

This guide follows the installed English menu, the bundled `Fcad5LT.hlp` user's guide and command reference, and the tutorial `TUTOR\EXERC2\Tutorex.hlp`. The help also covers PowerCAD features. Its full-version markers and the Second Edition release notes take precedence over general claims in older help topics.

There's a [film of drawing a trough cover in two halves](https://youtu.be/INhLnaFK4Zw) in it.

## Install and start

1. Run `FelixCAD5LTSE_110407e.exe`. The bundled Readme lists 32-bit Windows 95/98/Me, NT 4.0 SP6, 2000 and XP SP2. On NT, 2000 and XP, use an account with Power User or Administrator rights. In Wine, the normal InstallShield wizard runs in a fresh prefix with working 32-bit Windows support.
2. Fill the trial setup's two required fields. The default program folder is `C:\FCAD5LT` and configuration folder is `C:\FCAD5LT\CFG`. Setup also asks for a writable temporary directory. `C:\FCAD5LT\TEMP` worked. Let setup finish and restart Windows if it requests it. On Wine, restart the prefix with `wineboot -r`.
3. Start FelixCAD 5 LT from the Start menu, or run `C:\FCAD5LT\FCAD_BIN\FCAD5LT.exe` from its own directory. At the trial prompt choose **Start…**. Gräbert has retired the registration service. An expired trial requires an already activated installation to continue. [Gräbert retirement notice](https://help.graebert.com/en/articles/3103903-felixcad-5-lt-no-longer-available-alternatives)
4. The **Startup Assistant** offers a fresh drawing, a drawing with settings, a template, and an existing drawing. Use the first icon for a fresh drawing or cancel and use **File > New**. Use **Open a Drawing** to browse the installed examples. `ASSISTANT` brings the window back.

The application keeps its main INI in the Windows directory. If a relocated installation starts with toolbar icons and no menu, check `PdMenuFile` in `Fcad5LT.ini` and make sure its path points to `SUPPORT\Fcad5LT.mnu`. The `CAD`, `CADCFG`, `CADTMP`, `CADSUP`, `CADFONT`, `CADHELP`, and `CADKEY` entries locate the executable, settings, temporary files, patterns and templates, fonts, help and alias file. Quit before editing the INI. On current Windows installations without WinHelp, use the help file on a Windows version with a WinHelp viewer or extract it with a WinHelp reader. The dialog topic links and command reference are valuable even when the viewer is separate.

## Start a drawing, save and reopen it

1. Choose **File > New**, give a name with the `.flx` extension, and choose a directory with the folder controls. For a blank drawing leave **Load Template** clear. To start with units, layers, a title block or saved views, check it and select a template. The filename field is an older Windows control. Use Home, then Shift+End to replace the whole name if Ctrl+A leaves part of it in place.
2. Type a command at the prompt at the bottom. Press Enter after every command, coordinate and number. If typing lands in a dialog or floating history window, dismiss that window and click the bottom command area.
3. Enter the following commands and responses, one line at a time. Each **Enter alone** ends a multi-point command. If a tool keeps prompting for more objects, press Esc to return to the main `>` prompt.

   | Command | Responses in order |
   | --- | --- |
   | `RECTANGLE` | `10,10`, `70,40` |
   | `CIRCLE` | `23,25`, `6`, then Esc if the tool repeats |
   | `CIRCLE` | `57,25`, `6`, then Esc if the tool repeats |
   | `DTEXT` | `12,45`, `4`, `0`, `TWIN HOLE`, Enter alone |
   | `DIMHOR` | `10,10`, `70,10`, `40,3`, Enter alone to accept `60.00`, then Esc |
   | `ZOOMFIT` | Fits the drawing. For a margin you control, use `ZOOMWIN` with `-10,-10` and `90,60`. |
   | `SAVE` | Writes the named FLX. |

4. Use **File > Close** or Ctrl+F4, then **File > Open** and select the saved FLX. The Open dialog accepts a full Windows path in its filename field. The title shows the drawing and its viewport number after a vertical bar. **File > Exit** closes FelixCAD.

Use **Save As** to make another copy or save an imported drawing as FLX. **Save All** writes the open drawings. Use **Open as read-only** to inspect or check a drawing. A read-only drawing can be edited in memory and saved under a new name. Even changing the view with **Zoom Fit** can trigger a save prompt when you close a drawing. **Recover** (`FLXRECOVER`) is for damaged FLX files. Work on a copy and save the recovered drawing separately. **File Manager** shows native drawings and their previews, where present. **Delete Lock Files** is for stale locks. Close the drawing in other sessions before removing its lock.

### What it opens and saves

| Format | What happens |
| --- | --- |
| Native FLX | Saves files marked `00 09` / `FCAD 2000`. Also opens the bundled `00 08` / `FCAD 2000` template and an older `00 01` / `FCAD 24.05.95` tutorial file. Group, block, view, font and dimension resources can travel with the drawing or depend on referenced files. |
| AutoCAD DWG and DXF | Opens version codes `AC1002` (2.5), `AC1003` (2.6), `AC1004` (R9), `AC1006` (R10), `AC1009` (R11/R12), `AC1012` (R13), `AC1014` (R14) and `AC1015` (2000–2002). |
| AutoCAD output | **Save As** lists DWG and DXF for R12, R13, R14 and 2000/2002. Choosing one shows the PowerCAD Pro upgrade alert. Use **FLX Drawing (*.flx)**. |
| Part file | **Parts > Write Part File** (`PARTEXP`) wrote an FLX directly from a named part definition. That file reopened as a standalone drawing. |
| Web/raster output | `DWFOUT` and `QCFOUT` displayed the Unsupported Command dialog. The release notes also put bitmap, WMF and AutoCAD slide output in the full product. A Windows printer or plotter driver is required for `PRINT`. |

For imports switch the Open filter to DWG, DXF or all drawings, or type the full filename. The **Preserve unsupported AutoCAD entities** option is intended to retain some data in the database. Unsupported data can remain invisible. The help specifically warns about 3D ACIS solids, proxy entities and OLE. Use an application that understands those entities to verify an imported drawing that seems to have missing objects. An empty view can also be a zoom problem, so try **Zoom Fit** first. The help describes `DXFIN` as a command-line way to load DXF.

## Work area and precision

- The top bar has file, clipboard, undo, plotting and window buttons. The properties bar sets current layer, color and linetype. The left palettes group draw, modify and view tools. The command options bar changes with the active command. Some options appear there even when the command prompt shows only the next point.
- Mouse clicks in the canvas supply points or identify objects, depending on the prompt. Use the crosshair readout at the bottom to see location. To review recent prompts, press F2, choose **? > Text / History Window** or enter `TSCREEN`. Its own close button returns you to the canvas and command area. The English key file also assigns F3 to Redraw, F4 to Regenerate, F7 to Grid, F8 to Ortho and F9 to Snap.
- Absolute coordinates use `X,Y` or `X,Y,Z` with a decimal point, for example `12.5,8,2`. `@5,-2` is relative to the last point. `20<45` is a distance and angle from the origin. `@20<45` is relative. In the default plan view, 0° is right and positive angles go counterclockwise. In 3D the help documents `distance<angle,Z` and `distance<plan-angle<elevation-angle`.
- **Grid** displays reference marks, **Snap** constrains point picks to increments, **Ortho** constrains directions to the current axes. **Object snap** finds points on existing geometry. While a command is waiting for a point, choose Endpoint, Midpoint, Center, Intersection, Perpendicular or Tangent from the snap tools and pick near the desired geometry. The help also describes coordinate filters. For `X,10`, FelixCAD asks for an X value or a point from which it can take X.
- At geometry prompts use options from the bar or their command-line keywords. In the English edition `_C` closes a line or polyline and `_ALL` selects all in a selection prompt. Enter ends the selection set. For a window selection, start on clear background and choose the opposing corner. Use the selection-mode options for Crossing, Window Polygon, Crossing Polygon or Fence. Last and Previous recall selections, and Add and Remove adjust the active set. Check the selection count before changing or deleting objects.
- To zoom or pan while a command is waiting, use a transparent command such as `'ZOOMOUT`. An apostrophe tells FelixCAD to resume the original command afterwards. A modal dialog must be dismissed first.
- Use `SETUP` and **Options > Settings** for unit display, angular precision, limits, snap and grid. Draw 1:1 and use print scale at output. **Options > Drawing with Precision** (`PRECPAR`) controls snap, grid and related precision aids. Change coordinates with `UCS`, and switch back with **World Coordinate System**. `PLANVIEW` looks straight down at the current construction plane.

## Draw geometry

| Draw menu | Use |
| --- | --- |
| **Line** `LINE` | Start and successive endpoints, then Enter. **Close** connects to the first point. **Segments** takes disjoint pairs. **Append** attaches to the nearer end of a line or starts tangent to an arc. Line segments remain distinct entities. |
| **Circle** `CIRCLE` | Center and radius by default. Choose diameter, two or three circumference points, or use the tangent option to work from existing edges. |
| **Arc** `ARC` | Start, a point on the arc and end by default. Options choose start/end with angle or radius, center/start/end, center/radius/angles, tangent direction, or append. A top semicircle can be entered as `55,25`, `40,40`, `25,25`. |
| **N-gon** `NGON` | Enter side count and build from an edge or from a center and an inner or outer radius. |
| **Rectangle** `RECTANGLE` | Two opposing corners yield a closed polyline. |
| **Ellipse** `ELLIPSE` | For the center-based option, set the center, a point on the first axis and the second radius. The tested ellipse was stored as a finely segmented 2D polyline. |
| **Chain**, **Sketch** `CHAIN`, `SKETCH` | Draw a chain as one object with a constant width, or trace freehand from pointer input. In Chain, set width before the first point, then enter successive vertices. |
| **Polyline** `POLYLINE` | Enter successive points, switch to **Arc** for curved segments, choose **Width** or **Halfwidth** when needed, and use **Close** for a closed contour. Edits act on it as one object. |
| **Polyline Contour** `BPOLY` | Build a closed polyline from enclosing edges. Select the boundary objects and give an interior point. Check for gaps if it fails, and see `BPOLYPREC` for the tolerance. |
| **Filled Faces** `2DFACE` | Use three points and **Close** for a triangle. The continuous four-point mode links points 1 and 3 and points 2 and 4. Supply each side pair in the same direction to avoid crossing the quad. |
| **Rings** `RING` | Give inner and outer diameters and place centers. A ring is a closed wide polyline. |
| **Construction Points**, **Measure**, **Divide** `POINT`, `MEASURE`, `DIVIDE` | Place points directly, along an object at a specified spacing, or at equal divisions of an object. Adjust the point display style and size if markers are hard to see. |
| **3D Polyline** `POLY3D` | Enter XYZ vertices and finish with Enter. These segments are straight and zero width. Use `3DVIEW` to see the elevations. |
| **Drawing Modes**, **Palette Draw** | Adjust drawing aids or open the floating drawing palette. |

## Edit and inspect

Use **Edit > Undo** (`U`) and **Redo**. **Delete** takes a selection set. **Undelete** restores the last deletion. **Copy Selection to Clipboard**, **Cut Selection to Clipboard** and **Paste Selection from Clipboard** move a selection through the Windows clipboard. **Change Object Display Order** (`DRAWORDER`) controls which objects cover others. **Modify Object Properties**, **Copy Object Properties**, and **Modify Object Layer** change an existing object's color, linetype and layer. Set the properties bar to **By Layer** when you want new geometry to inherit its layer's settings.

**Explode Complex Objects** (`XPLODE`) breaks parts and other composite objects into geometry. Save a copy if you need the original structure. **Entity Info** (`EINFO`) reports an object's type and values. **Drawing Database Tables** offers **Tables Info**, **Tables Maintenance**, **Purge Tables** and **Rename Table Items**. Use those for named resources such as layers, text styles and parts. **Identify Coordinate** (`ID`), **Distance / Angle** (`DIST`) and **Area / Circumference** (`AREA`) inspect the drawing. **Palette Edit** opens the related tools.

| Modify menu | Use |
| --- | --- |
| **Move**, **Copy** | Select objects, finish selection, give a base point and destination. Use relative coordinates for precise displacement. |
| **Rotate**, **Scale** | Select objects, give a base point and enter the angle or scale factor. |
| **Flip**, **Mirror** | Reflect selected geometry about an axis. Flip moves the source objects. Mirror makes a reflected copy and asks whether to keep the sources. |
| **Stretch** | Use a crossing selection on the ends or vertices that should move, then enter displacement. |
| **Array** | Make rectangular or polar repeats. Choose the pattern, count and spacing or angle at the prompts. |
| **Offset Through Point**, **Offset Distance** | `OFFSET` places the copy through a given point. `DOFFSET` uses a distance and a picked side. |
| **Trim**, **Expand** | Pick cutting or limiting edges, then select the entities or ends to shorten or extend. |
| **Fillet**, **Chamfer** | Enter radius or bevel distances, choose the trimming mode, then pick the incident objects near the desired corner. |
| **Intersect**, **Lengthen** | Meet two objects at their intersection, or specify the length change on the end to edit. |
| **Delete partial**, **Break**, **Rejoin** | Remove the interval between two points, split an entity at a point, or reconnect compatible pieces. |
| **Edit Polyline** | Edit the whole polyline, fillet or chamfer its corners, or open **Vertex Editing** (`VTXEDIT`) for individual vertices. |
| **Change**, **Modify Parameters**, **Palette Modify** | Change geometry using type-specific prompts, set defaults for modify operations, or open the modify palette. |

## Text, hatch and dimensions

- **Detail > Text** (`TEXT`) opens a text dialog. Enter content, insertion point, font, height, angle and justification. Its interactive insertion mode asks for a point in the drawing. **Align** and **Fit** use two points along the intended baseline. **Single Line Text** (`DTEXT`) is convenient for reproducible labels. It asks for start, height, angle and text. Give an empty text response to finish.
- **Reference Text**, **Modify Text**, **Correct Text**, **Fonts**, **Multiline Text**, and **Edit Multiline Text** are grouped in **Detail**. Choose `FONT` to define a style and associate it with an installed `.FSH` or `.SHX` font. Keep any nonstandard font with the drawing. Missing fonts can change text width or appearance after opening.
- **Hatch** (`HATCH`) uses closed entities. Select a closed rectangle, press Enter, then choose **ANSI31** from `SUPPORT\FCAD.PAT`. Use factor 6 and angle 0 for a coarse diagonal pattern on a roughly 50-unit-wide rectangle. Leave **Associative** checked to retain the boundary relationship. **Boundary Hatch** (`BHATCH`) finds a contour from enclosing edges and an interior point. **Modify Hatching** (`HPEDIT`) edits pattern or contributing boundaries. **Palette Detail** opens the floating tools.
- **Detail > Dimensioning** and **Modify Dimensions** open groups of dimension tools. **Dim** gives direct commands for **Linear**, **Horizontal**, **Vertical**, **Aligned**, **Rotated**, **Continuing**, **Baseline**, **Serial**, **Diameter**, **Radius**, **Center**, **Angular 3 Points**, **Angular 4 Points** and **Ordinate**. For a horizontal dimension enter two endpoints, the line position and Enter to accept the computed text. For radius and diameter, pick a circle or arc and place the annotation. Continuing and baseline use a prior dimension as their reference.
- **Dimension Type** (`DIMTYPE`) sets style, rounding, text, arrows and dimension and extension line options. **Update Dimension** applies current settings to an existing dimension, and **Modify Orientation** changes the extension direction. **Modify Dimension Text** contains value, move, rotate and re-align commands. **Palette Dimension** opens the floating equivalents. The menu also contains **Leader** and **Tolerances**, which the Second Edition release notes list as full-product features.

## Parts, layers and reusable settings

A **part** is a named block definition. To make one, draw a triangle with `LINE`, then choose **Parts > Define Part** (`PARTDEF`). Name it `TRIANGLE`, choose **Delete Defining Objects**, **Maintain Objects** or **Replace by Instance**, and confirm. Give the insertion base point and select the three lines. Enter finishes selection. **Paste Internal Part 1:1** (`INSERTQ`) presents the part list and asks for an insertion point. **Insert Part** handles alternate scale and rotation. **Quick Insert** gives command-line insertion options. **Merge External Part 1:1** imports an external FLX as a part. **Write Part File** exports a definition to a reusable FLX. To inspect the definition geometry, open that FLX as a drawing.

- **Part / Symbol Library**, **Set Current Library**, and **Part Library Setup** browse and manage libraries. Use **File > Resource Manager** to change the default part library, template or initial unit display. The menu also opens palette, pull-down menu and icon menu files. A `.PLB` is a library resource and can refer to separate symbol drawings.
- **Define Attribute** (`ATTDEF`) sets tag, prompt, value, location and visibility for data attached to a part. The installed help documents **Modify Attribute Definition**, **Edit Part Attributes**, **Modify Part Attributes (one by one)**, and **Modify Attribute Text** with value, move and rotate operations. **Export Attribute Information** extracts data from instances. Use **Group** for jointly selected objects and **External References** (`XLINK`) for linked drawings. Keep external files available in their expected locations. **Palette Parts** opens the same family of tools.
- **Options > Layer Manager** (`LAYER`) creates and edits layers. Type a name and click **New**. Select the new row and click **Current** to draw on it. With the row selected, **Color** and **Linetype** set inherited properties, and **On/Off**, **Lock/Unlock**, and **Freeze/Thaw** control visibility and editing. Select another current layer before freezing the active one. **Set Layer** and the properties dropdown choose an existing current layer. **Tools > Layer by Reference** chooses it from an existing object.
- **Load Linetypes** reads named patterns, including definitions from `.LIN` files. **Set Linetype** and **Set Color** offer inherited or explicit properties. **Entity Extrusion** sets or clears a default thickness in Z. **Set Drawing Modes** toggles Ortho, Snap and Grid. **User Coordinate System** allows naming a UCS, setting its origin, rotating it about Z or deriving it from the view. **Set Plan View to Construction Plane** and **Let View follows UCS** control how the view tracks these changes. **Palette Snap** provides the snap choices.

## Views, layout and plotting

- **View Manager** saves and recalls named views. **Pan**, **Dynamic Pan** and **Dynamic Zoom** move or magnify the viewport. **Zoom Window** asks for two corners, **Zoom Back** restores the prior view, **Zoom Fit** shows the drawing and **Zoom Factor** uses a numerical factor. **Zoom In/Out / Pan Direct** includes shortcut factors, four directional pans and **Zoom Page Limits**. **Palette Zoom** and **Palette View** keep these controls visible.
- **3D View** changes the viewing direction. The initial view looks down on XY. Use a front or side view to inspect height, or use `SETVIEWDIR` with `2,3,5` for an oblique view. **Set Plan View to Construction Plane** restores a perpendicular view of the active plane. **Hidden Lines > Fast Hide** is a temporary OpenGL display mode that can be lost after pan or redraw. **Render Parameters** and **Animated Rendering** appear in the menu. The bundled help marks the ordinary `RENDER` output command as full-version. **Raster Images** has **Attach a Raster Image**, **Hide all Raster Images** and **Show all Raster Images**. **View Parameters** configures display behavior.
- **Window** has **Cascade**, **Tile Vertical**, **Tile Horizontal** and **Arrange Icons**. **Redraw** repaints, **Regenerate** rebuilds the current view's display, and **Regenerate All Drawing Windows** rebuilds every open view. **Open New Viewport** opens another view of the same model, **Copy Current Viewport 1:1** duplicates a view, and **Close Current Viewport** closes one view. The help gives a four-drawing, four-viewport-per-drawing limit. The end of the Window menu lists open drawing windows.
- **File > Layout Mode / Model Space** (`TLMODE`) switches between the model and the drawing sheet. Draw the model at full size. Put sheet borders and notes in layout space where appropriate. A template can already contain layout content. A fresh layout can appear empty and omit the drawing name until it redraws. Use `TLMODE` again to return to model space. The release notes reserve the advanced paper-space `VIEWPORT` command for the full product.
- Use **File > Printer Setup** to choose an installed Windows driver, paper and orientation. **Print** offers current view, extents/border and a two-corner print window. Regenerate before printing by border. The Print dialog controls margins, **Fit**, **Center**, **Fill Area**, drawing units per millimetre, scale, pages and color-to-pen-width settings. Disable **Fit** for an exact scale and check the preview. Printer output uses the driver, so file output depends on that driver's options. The test Wine prefix reported **No standard printer installed**.

## Configuration, tools and help

- **File > Configure** (`CONFIG`) controls general behavior, autosave/backup, directories, aliases, hotkeys and display colors. Use **Desktop Manager** (`DESKCONF`) for the property bar, command area, toolbars and option presentation. Use **Palette Manager** for floating tool groups. The English defaults use `CFG\Fcad5LT.key` and `SUPPORT\Fcad5LT.mnu`. An alternate installation can load different menus or aliases, so full command names travel more reliably than shortcuts.
- **Tools > Mouse Context on/off** enables or disables context controls. **Documentation Marks** offers voice notes, a SiteMaster photo viewer, callouts and freehand sketching. These tools depend on suitable source files, viewers or audio facilities.
- **File > Send** includes web-format and encrypted-web-format export, which this build rejects, and commands that hand the current or all open drawings to a configured mail client.
- **? > Help**, **Tutorial**, and **Tutor Exercises** are the built-in assistance. **Help** opened the FelixCAD WinHelp window in Wine 11.0. Start with **Topics** or **Index**. Full-version functions carry an asterisk in the help. The installed tutorial includes a vane exercise and short tasks for arcs, circles, drawing filters and object snaps. **Visit Website**, **Downloads and free Trial-Versions**, and **Register/Purchase Online** point at period vendor sites. **About** gives the edition and publisher.
- The executable's help is also the reference for system-variable names, command aliases, transparent commands, and command-line forms such as `QHATCH`, `QTEXT` and `SETVIEWDIR`. The help's sections on LISP, FDT, macro recording, the Dialog and Menu Editor, batch tools, and advanced 3D or interchange primarily describe the full product. Check the installed edition before building a workflow around those commands.
