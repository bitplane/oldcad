# Using IBM CAD/3SX 3.0.1 (DOS, 1993)

[![A boot jack](pictures/ibm-cad.png)](https://youtu.be/QldLBY7S82o)

IBM CAD/3SX is a drafting program from JMI. Its April 1993 online help credits ALTIUM Corp. The DOS release identifies itself as 3.0.1 in `README.1ST` and **VER. 3 R1** in the editor. Its native drawing files have an **IBM CAD VER. 3.0** header and normally use the extension `.DWG`. The DOS shareware edition opens, edits, saves and plots small drawings. Its shape limit applies to drawings opened from disk as well as to new work. The unregistered 3.0.1 stops at 126 shapes with **ATTENTION -- MAXIMUM NUMBER OF SHAPES REACHED**.

This guide describes the DOS editor. The menu names come from the running program. Drawing and reopening native files, saving both kinds of DWG, plotting HP-GL, measuring out a plate, adding a linear dimension and a leader, making and inserting symbols, transferring ASCII text, and saving and placing a TIFF were checked in the editor. The descriptions of other options come from the supplied `MANUAL.DOC`, the F1 help and the demonstration macros.

There's a [film of drawing a boot jack](https://youtu.be/QldLBY7S82o) in it.

## Installation and startup

Run `INSTALL.BAT` from the directory containing `IBM_CAD.ZIP`, with `PKUNZIP` available in DOS. The original installer creates the directories, extracts the files and initializes the working database. For a manual installation, unpack the inner archive with its directory structure intact. The examples below assume it is installed as `C:\IBMCAD`.

1. In `IBMCAD\WORKING\IBMCAD.CFG` and `CGI.CFG`, point the drive and directory names at the installation. The archive's configuration files contain `f:` paths. `IBMCAD.CFG` lists the working user's subdirectories, including drawings, symbols, macros, fonts and images. Create the configured image and plot output directories if they are absent.
2. For a fresh manual installation, copy `C:\IBMCAD\SYSTEM\DATA.BAK` to `C:\IBMCAD\WORKING\DATA`. Back up an existing `DATA` before resetting it.
3. Run `IBMCAD` from `IBMCAD\WORKING` if the installer made the batch file. For a manual installation, run these DOS commands:

   ```dos
   C:
   CD \IBMCAD\WORKING
   SET IBMCADSYS=C:\IBMCAD\SYSTEM
   SET IBMCADWORK=C:\IBMCAD\WORKING
   SET CGIPATH=C:\IBMCAD\WORKING
   C:\IBMCAD\SYSTEM\IBM_CAD
   ```

   To open a file at startup, add its full DOS filename to the last line, for example `C:\IBMCAD\DRAWINGS\KEYCHART.DWG`.

4. Press a key at the shareware notice. If the editor offers to recover the working drawing after an interruption, recover it and save to a named file before clearing it.

The supplied VGA and mouse drivers worked in DOSBox-X with an S3 VGA machine, a 386 CPU, normal core, 8 MB of guest memory and a fixed 10,000 cycles. On a real system the supplied readme calls for 512 KB of free conventional memory, VGA, a hard disk and a math coprocessor or compatible emulator. An invalid value beside **Magn:** is a coprocessor symptom mentioned in the readme. In DOSBox-X, capture the mouse if the host pointer moves and the CAD tracker stays put.

### Find help and learn by example

- **F1** is the documented help key. You can also click the blue **IBM CAD** title to return to the list of menus. In context help, select a menu item to look it up, or use the alphabetical index and **MORE**. The help files cover several releases. Some topics refer to options absent from the DOS menu.
- **Files → Play Macro → List Macros** can run the four supplied tutorial macros `CADDEMO1.DEM` through `CADDEMO4.DEM`. Save your own work beforehand. The macros use the drawing area to demonstrate operations, and some steps wait for a key.
- `CADDEMO2.DWG` shows example geometry. `KEYCHART.DWG` is a drawing of the keyboard assignments. The text manual is a menu summary. `FKEYS.MAC` and `FKEYSXMP.MAC` explain the startup shortcuts and custom bindings.

## The screen and the tracker

The drawing area is on the left. The right-hand column lists the current menu. Click the blue **IBM CAD** title above it to return to **Menus**, then choose **Draw**, **Dimension**, **Files**, **Plot**, **Text Menu**, **Customize**, **Globals**, **Color** or **Readout**. **V:** and **L:** on the top line show the current view and layer. **Macro:** shows recording or playback status. **Magn:** is the display magnification. The bottom line is the current instruction. You can click choices such as **Int**, **Attach**, **Last** and **Restore** directly on that line. The input line just above it shows characters typed from the keyboard.

Move the CAD tracker with the mouse. The locator button selects the highlighted menu item, accepts a point in open space, or accepts the highlighted geometry. A diamond marks a candidate endpoint or corner. An asterisk marks a candidate segment. Verify which marker is active before selecting. For a point on hidden or overlapping geometry, zoom in first. When an operation repeats, select another tool or select the current tool again to restart its sequence. Use **Restore** on commands that offer it to reverse the last applicable edit. Save a separate copy before a series of edits.

The manual gives these menu shortcuts. The right-hand menu is the reliable route when key assignments differ or an emulator intercepts a key. The supplied manual and key chart disagree about F3, and several menu function keys did not switch menus in the test session.

| Menu | Documented key |
| --- | --- |
| Draw | F2 |
| Files | F3 |
| Plot | F4 |
| Customize | F5 |
| Dimension | F6 |
| Color | Shift+F3 |
| Readout | Shift+F4 |
| Text Menu | Shift+F5 |
| Globals | Shift+F7 |

The default startup macro assigns Alt+I to **Int**, Alt+A to **Attach**, Alt+M to **Attach → Midpt**, Alt+L to **Last**, Alt+minus to **-Last**, Alt+H to toggle highlighting, Alt+Z to redraw, Alt+C to **Arcs**, and Alt+D to **Linear**. Use the on-screen choices if these bindings are unavailable.

## Draw a small plate and save it

1. Go to **Files → New Drawing → YES**, then return to **Draw** and set **Shape**. On a fresh drawing the initial defaults are inches and **VIEW 1 / LAYER 1**.
2. Choose **Box**. At *Locate first corner of box*, type `0.75,0.5` and press Enter. At the opposite-corner prompt, type `4,2.5` and press Enter. The second pair is a displacement, giving the corner at `4.75,3`.
3. Choose **Arcs**. At *Locate center point of full circle*, type `1.375,1.125`. At *Locate radius*, type `0.25,0`. Give a second center of `3.875,2.375` and radius point of `0.375,0`. Press Enter after each pair. For hand placement, click the center and then a point on the circle.
4. Choose **Line**. Place the first point at `2.375,2.875` and give a displacement of `1.75,0`. The tool waits for another vertex. Choose **Zoomall** to fit the drawing.
5. Return to **Files → Compress+Save**. Type `PLATE.DWG`, including the extension, and press Enter. For a check, open it again with **Files → Get Drawing**. Approve clearing the working drawing if prompted. Use **Zoomall** if the saved viewport needs refitting.

!

### Exact input and point aids

At a *locate* prompt, click in the drawing or type an X,Y pair and press Enter. In decimal units a comma or space separates X and Y. Use a comma with feet-inch-fraction units, where spaces can be part of a single distance. A first point typically uses coordinates relative to the current view origin. Prompts for the next point, a radius or an offset often use DX,DY from the preceding point. For example, a line from `1.25,0.75` to `3.25,2.25` takes `1.25,0.75` and then `2,1.5`. On a displacement prompt, `A3.25,2.25` instead specifies the endpoint in current-view coordinates. At a first-point coordinate prompt, the help defines the `A` prefix relative to the drawing origin. The help also describes polar displacements such as `1.25@45`.

| Choice | Use |
| --- | --- |
| **Int** | Choose two segments, arcs or circles and use their intersection. Select near the intended solution when there are two. |
| **Attach** | Use a marked point on an existing shape. **Midpt** takes a segment midpoint. The help also describes **Mult** for subdivisions. |
| **Last**, **-Last** | Reuse a previous position, distance or parameter as defined by the prompt. **-Last** can reverse a previous displacement. |
| **Snap** (F7 in help) | Restrict tracker movement for a placement to an X or Y direction. Snap takes precedence over Grid when both are active. |
| **Bump** (F8 in help) | Nudge the tracker with the arrow keys after moving near the target. Page Up and Page Down change the bump increment. |
| **Grid** | Configure under **Globals → Grid**. **Active** controls snapping and **Visible** controls display. |

The arrow keys normally pan the drawing. The help gives Ctrl+Page Up and Ctrl+Page Down to magnify or reduce around the tracker, and Space to cycle tracker sizes. **Mag**, **Demag**, **Zoom** and **Zoomall** offer the corresponding menu operations. Numeric fields take the current units. Rotation prompts can have their own angle format, so follow the prompt or its F1 examples.

## Draw menu

The menu combines display controls, construction, editing and inspection. The rows below follow the screen from top to bottom. The command reference includes the suboptions described by the DOS manual and help. A few specialist paths, especially 3D projection, are documented from help.

| Button | Procedure |
| --- | --- |
| **Global** | Select the entire drawing as the editing scope for supported commands, including Copy, Fill, Modify and Rotate. |
| **View** | Select a whole view by picking any of its member shapes. |
| **Pattrn** | Select a whole pattern by picking one of its member shapes. |
| **Shape** | Pick one drawn entity. A connected line chain or box is a single shape. Use this level for ordinary edits. |
| **Layer** | Select an entire layer by picking a member shape. Shapes on that layer can belong to different views and patterns. |
| **Mag**, **Demag** | Increase or decrease the on-screen magnification. |
| **Zoom** | Choose a center and magnification. **Redraw** repaints the display, **Regen** rebuilds it from the database, **Reference** puts the drawing origin at lower left, and **Window** stores or retrieves a display window. **Overview → Build** saves the current drawing area as `ZOOMTIFF.IC` in the working directory and displays it as a pop-up. Use it to choose an area to magnify. |
| **Zoomall** | Fit the geometry to the drawing area. |
| **Level** | Change the active view, pattern or layer. See the instructions below. |
| **Line** | Place a start, then repeat next points to make a connected path. **Line Options** and **Special** expose the construction methods below. |
| **Point** | Place individual point marks. To put an even series on an existing arc, circle or segment, use **Multiple Point**, enter 3 to 50, then pick the geometry. For an arc or segment, the count includes both endpoints. Points have a separate plot toggle. |
| **Box** | Pick opposite corners. Choose **Double** for nested rectangles with a specified spacing and optional fill. |
| **Polygn** | Give the number of sides, center and a radius point that sets both size and orientation. Choose **Radius to Flats** before placing the center to measure to a side. **Double** makes a nested polygon with an optional fill. |
| **Arcs** | The initial prompt makes a full circle from center and radius point. Click **Arc Options** for the other constructions below. |
| **Ellips** | Enter an inclination from zero up to, but below, 90 degrees and place the center and axis point. Or choose **Two Axis Ellipse**, enter the length of the first semi-axis, place the center, then give the second axis point. To draw part of an ellipse, select **Partial Ellipse** at the center prompt and type the beginning and ending angles before placing the center and axis point. |
| **Text** | Place a text insertion point and type a line. Continue entering lines at the configured line spacing. See the text section for editing and fitting. |
| **Spline** | Place the first point and at least one more point. Click **End Spline** to construct the curve. For end tangents choose **Define Initial Angle** or **Define Final Angle** at the appropriate prompt. |
| **Image** | Give an uncompressed TIFF filename, then place it by two corners. **Reverse Image Polarity** is offered for a bilevel image. **Ignore Aspect** allows an unconstrained opposite corner. **Use Image** offers **Pel for Pel** at the current zoom or **Actual Size** from its stored resolution. |
| **Symbol** | Save geometry into a library or get, rename, delete, replace, edit and convert symbols. Set the active file in **Files → Symbol File** first. |
| **Fillet** | Pick two lines or arcs, decide which to trim and give the radius and approximate solution location when prompted. **Corner** rounds a vertex of a single shape. **Chamfer** picks the two sides at a corner of the same shape, then takes a setback and angle. |
| **Offset** | Pick an existing shape, indicate inside or outside, then enter spacing. **Double Offset** offsets both sides. **Segment Offset** works on a segment and lets you indicate the side graphically. |
| **Erase** | Remove the selected entity at the current level. **Erase Single Point** removes a vertex, **Erase Segment** works on a segment or series of segments, and **Keep** erases geometry outside the part you select to retain. Check for **Restore** before proceeding to another tool. |
| **Copy** | Pick an entity and place a copy. **Multiple Copy** repeats placement, **Insert** copies into a chosen view or pattern, and **Repeat** makes a rectangular array from counts and spacing. **Repeat Circularly** uses a center, count and angle. **No Rotation** keeps individual copies facing the original direction. |
| **Move** | Choose the entity and give a new location or displacement. **Move Single Point** repositions a vertex. **Move Segment** works on part of a path. **Region** lets you work on a selection made with a window. |
| **Flip** | Choose **Vertical**, **Horizontal** or **Angular**, then specify the axis and select the entity. **Duplicate** leaves a copy in the original orientation and location. |
| **Rotate** | Place the pivot, enter the angle or use a parallel reference, then select geometry. The help describes **Do Not Rotate Text** and **3D** branches. |
| **Scale** | Place the reference point, enter X and Y factors, then choose the entity. Factors such as `2,1` stretch one axis. The help describes **Do Not Scale Text** and **3D** branches. |
| **Xhatch** | Select **Cross Hatch**, enter spacing and angle, then choose a closed outline. **Custom Cross Hatch** also takes on/off counts. **Pattern Fill** uses another shape as the repeat motif and asks for X,Y spacing and offset. |
| **Fill** | Pick a closed shape for solid fill. Use **Un-fill** to remove it or **Change Color** to recolor it. Set the fill color in **Color → Fills**. |
| **Modify** | Change existing line color, type, width or a view's reference point. A prototype takes the relevant attribute from existing geometry. Use **Customize** and **Color** to set defaults for future geometry. |
| **Convrt** | Convert an entity to a polyline, discrete points or a spline. The help also describes converting projected 3D geometry to 2D. |
| **Trim** | Pick the target first, then the segment or arc to trim or extend. **Point Trim** uses a point to define a perpendicular target. **Boundary Trim** cuts against a closed boundary. Watch which end is marked before selecting. |
| **Merge** | Boolean operation on closed outlines. **Union** combines the areas. **Intersection** keeps the overlap. **Difference** takes the primary shape first and subtracts the following shape. |
| **Group** | Add patterns to a target view, shapes to a target pattern, or link geometry into a shape. **Sequenced Link** orders a contour for operations such as hatch or area calculations. **Ungroup** separates the grouped geometry where offered. |
| **Cut** | Select a cutter segment or arc, define a cutter, or choose **Cut at Point**. Choose what to cut. The pieces become separate shapes. |
| **Name** | Assign, change, remove, list or count names of views, patterns or shapes. Choose the desired level before picking. |
| **Measur** | Select a point, then another to measure the displacement. Use **Measure Absolute** for drawing-origin coordinates. See **Readout** for distances and angles. |
| **Analyz** | Select a closed contour for area, perimeter, centroid and inertia properties. The help recommends a correctly ordered boundary. |
| **Show**, **Hide** | Show or conceal geometry by shape type, color, view or entity. **Hide** is a display operation. Use **Show → Show All** to restore all hidden geometry. |

### Lines, arcs and contours

**Line Options** lists **Perpendicular Intersect**, **Perpendicular Segment**, **Parallel Segment**, **Angular Intersect**, **Angular Segment**, **Tangent**, **Double Tangent** and **Arrowhead**. The *Intersect* constructions run to a selected reference, while *Segment* constructions use the reference direction. Use **Tangent** for a line touching one arc or circle and **Double Tangent** for a line touching two. **Arrowhead** adds a terminator at a chosen apex.

**Special** lists **Double**, **Bisector**, **Sketch**, **Infinite** and **Return**. **Double** draws two parallel lines at a specified separation. **Bisector** uses two segments defining an angle. **Infinite** makes an extended construction line. For **Sketch**, locate the first point, trace the path with the tracker and click again to stop. The help describes vector length and smoothing controls.

For a closed polyline, return to the first point with **Attach**, or use **Box** for a rectangle. Shapes made as separate lines may need **Group → Sequenced Link** before applying Xhatch or Analyz. **Analyz** accumulates selected shapes, with **Subtract** for a hole, **Individual** for separate results, **Results** to display the calculations and **Origin** to change the reference for the calculation.

To hatch around a hole, draw the outline and the hole as two closed paths (two boxes, for example), join them with **Group → Sequenced Link**, then apply **Xhatch → Cross Hatch** to the result: the inside of the hole stays empty. A circle as the hole was refused with **WRONG SHAPE TYPE**. In a macro, hatching immediately after linking gave **STACK-ERROR**; saving and reopening the drawing first worked.

**Arc Options** lists **Three Point Arc**, **Radius Arc**, **Diameter Arc**, **Two Point Arc**, **End Point Arc**, **Diameter Circle**, **Two Point Circle**, **Three Point Circle**, **Tangent to Lines/Arcs**, **Double Arc** and **Center-Axis** in the DOS editor. For **Radius Arc**, enter the beginning and ending angles in degrees separated by a comma, then place the center and locate the radius point. For a quarter arc, enter `0,90`, `2.5,2.5` and `0.75,0` at the three prompts. The three-point construction takes points along the intended arc in order. Where the radius and ends admit two solutions, follow the side or greater/less than 180-degree prompt. A double arc connects two curved ends with common tangents. With typed input, the second and third points of **Three Point Arc** are read as DX,DY from the point before, but those of **Three Point Circle** are read as X,Y positions. **Diameter Circle** takes the center and then the diameter as a number. **Center-Axis** marks an existing arc, circle or ellipse. **Customize → Cross Length**, **Cross Spacing** and **Cross Percent** set its appearance.

### Views, patterns and layers

A view has its own point of reference for drawing coordinates. A pattern collects shapes inside a view. A layer cuts across that hierarchy. Each shape has one layer, and a layer can contain shapes in several views and patterns. The active view, pattern and layer control where new geometry goes. The editing level controls how much geometry a later pick affects.

- **Level → New View** starts a view. Select **Name** and type a name, then use **Point of Reference** if you need a local origin. Use **Level → Specify View** to choose an existing view by name. Selecting **Level** and then clicking existing geometry activates its view, pattern and layer.
- **Level → New Pattern** starts a new pattern in the active view. Draw a few shapes, switch to **Pattrn** and select one member with **Move** or **Copy** to operate on the pattern. Start a new pattern before making geometry that should move separately.
- **Level → Layer** opens **New Layer** and **Set Active Layer**. A new layer starts with a numbered name, such as **LAYER 2**. Use **Name Layer** at the next prompt to give it a name. The active layer appears after **L:**. Use **Group** at layer scope to put existing geometry on a different layer. **Inquire** on the Level prompt reports the hierarchy of a picked shape.
- For projected views, the shared help describes 3D view creation and 3D variants of Rotate, Scale and Arcs. The **Arc Options** list in the tested DOS edition lacks the 3D branch described by help.

### Text and reusable symbols

For text, set **Text Menu** first. Use **Draw → Text** and locate the justification point. Type a line and press Enter. For a new position, select Text again. **Fit Text** places a string between two points. Each entered line becomes a separate shape, and **Files → Text File → Export Text** writes only the picked one unless you use **Region**. **Edit Text** changes the characters. **Modify Text** changes text attributes, including width, height, slant, rotation, font, line spacing and justification. It also offers relative spacing and a prototype choice. Dimension strings have their own editor.

For a reusable symbol, use **Files → Symbol File**, type a library name such as `PARTS.SYM`, confirm creation and enter a description of up to 30 characters. Draw the source geometry and choose **Shape**, **Pattrn** or **View** according to what belongs in the symbol. In **Draw → Symbol → Save Symbol**, select the entity, place the insertion reference and give it a name of up to 16 characters. To insert it, choose **Draw → Symbol → Get Symbol**, pick or type the name, locate the position for its reference point, then enter rotation and X,Y scale. Type `0` and `1,1` for the original angle and size. **Rename Symbol** and **Delete Symbol** operate on the library. **Replace Symbol**, **Edit Symbol** and **Convert Symbol** operate on placed symbols. The help specifies that typed symbol names are case-sensitive.

## Dimension menu

Set the style before placing dimensions. To add a horizontal size to a box, choose **Dimension → Linear → Horiz**, select the left and right corner along the same edge, then place the dimension line away from the outline. Check for the diamond at each point as you pick. A selected endpoint or corner is associated with the object. If the underlying geometry changes, use **Dimen Regen**. Use **Dimen Edit** when adjusting a dimension's text.

| Button | Procedure |
| --- | --- |
| **Dimen Lines** | Set dimension and extension line width, extension offset from the object, overshoot and related spacing. |
| **Dimen Text** | Set width, height, font, position, centering and rotation, prefixes and suffixes, rounding, limits and tolerances. These control dimension text independently of **Text Menu**. Switches such as Tolerance, Limits and Boxed Text then ask **ON** or **OFF** on the message line. |
| **Dimen Scale** | Scale the geometry of the dimension set. Set the scale before creating dimensions. |
| **Terminator**, **Term Size** | Pick arrow, filled arrow, dot, slash or another terminator and set its size. Term Size also affects the zigzag of Break-Line. |
| **Alt Units**, **Alt Ang Units** | Add a secondary linear or angular measurement in brackets. **None** disables it. |
| **Linear** | Choose **Horiz**, **Vert**, **Parallel** or **Aligned**, then select two geometry points. **Parallel** follows the line between the points. **Aligned** uses a specified angle. The bottom line offers **Centered** or **Not Centered** while placing the resulting dimension. |
| **Diameter**, **Radius** | Select an arc or circle and choose a layout from the message line. For a radius with an external leader, choose **Outside**, locate the angle and bend position of the dimension line, then place the text. The radius prompt also offers **Inside-Head**, **Inside-Tail** and **1 Line**. |
| **Angular** | Pick two line segments and place the angular dimension in the intended sector. |
| **Ordinate** | Choose horizontal or vertical, pick an origin point, then choose geometry points to mark and place their labels. |
| **Leader** | Locate the arrow start or select **Associate** and pick a marked point, then place the bend and end as requested. **More Points** extends the leader. **Balloon**, **Boxed** and **Datum** add annotation styles. |
| **Dimen Edit** | Move or change dimension text, hide or break extension lines, or convert a dimension to ordinary geometry. |
| **Dimen Regen** | Regenerate a dimension after a geometry change. **Rebuild Dimension** also reapplies current Dimension menu settings. |

## Files menu

| Button | Procedure |
| --- | --- |
| **Current User** | Select a configured set of application directories. The stock user is **IBMCAD**. The green name beneath the item shows the current choice. |
| **New Drawing** | Confirm **YES** to clear the working drawing. Save first. Check the defaults for color, line type and similar settings, which can carry forward. |
| **Save Drawing** | Write the working file to a permanent drawing. At the filename prompt, choose **Save Raster Image** to export the current drawing area to TIFF. |
| **Compress+Save** | Write a more compact native DWG by removing unused database space. Use a name ending in `.DWG`; entering a bare name may produce an extensionless file. |
| **Get Drawing** | Replace the working drawing with a saved file. Type a path or select **List Drawings**. **Zoomall** on the open prompt fits the file after loading. |
| **Merge Drawing** | Add a native drawing or one named view to the current work. Give a filename, choose the whole file or **Merge View**, and supply the view and reference position if requested. The help also documents IBM IFF import here. |
| **Drawing Notes** | Pick a line or type its number, then enter note text. The notes travel with the drawing when saved. |
| **Play Macro** | Enter the macro filename or use **List Macros**. **Demo Mode** runs a demonstration. The help also documents **Automate** and macro-data files. |
| **Record Macro** | Choose a macro filename and perform the drawing actions to record. Use **End Macro** to finish and write it. The help gives Shift+F9 for a user prompt and Shift+F10 to suspend for input. |
| **End Macro** | Finish recording or end a macro that is suspended or stopped on an error. |
| **Symbol File** | Open or create the library used by **Draw → Symbol**. |
| **Text File** | Choose **Import Text** or **Export Text**. For import, give an ASCII filename and place the first line. **Partial File** takes a starting line number and count. For export, enter a filename, then pick text on the drawing or choose **Region**. The export uses DOS line endings. The help gives 80 characters per line as the import limit. |
| **Erase Files** | Delete drawing, calculator-program or macro files after selecting the file and confirming. This acts on disk. Use **Draw → Erase** for geometry. |
| **Command** | Temporarily run a DOS command, open a DOS shell, or select a saved command. Exit the shell to return to the drawing. The command list is in `WORKING\COMMANDS`. |
| **QUIT** | Leave the editor after confirmation. Use Save Drawing or Compress+Save first. |

Use DOS 8.3 names and include the extension. The help says an empty filename at **Save Drawing** reuses the path from **Get Drawing**. It describes a `.$Z$` backup when you confirm overwriting a native drawing. You can open that backup with **Get Drawing** by typing its full name. Use a separate filename before major edits, merge or conversion. Ordinary and compressed saves both reopened in the DOS editor. The ordinary save of the test plate occupied 21 database blocks and the compressed save occupied 15.

### Which files open

The DOS editor opened the three bundled IBM CAD version 3.0 drawings and drawings it saved itself. Four larger version 3.0 drawings from the IBM CAD/3X OS/2 disks were refused with the shareware shape-limit message. Earlier native revisions remain unverified. The OS/2 installation media and DOS download are separate products.

A DWG extension alone cannot identify this file type. Look for **IBM CAD** and **VER. 3.0** in the file header. **Merge Drawing** documents IBM IFF as another input format. The DOS Files menu has no IFF writer. The ASCII route is **Files → Text File**. Plot files are for output devices and viewers.

For a raster export, fit or arrange the drawing area, then choose **Files → Save Drawing → Save Raster Image**. Give a filename such as `PROFILE.TIF` and wait for TIFF generation to complete. The editor writes the image to the configured images directory. The VGA test wrote a 527 × 426 pixel uncompressed palette TIFF, which the same editor could place with **Draw → Image**. Place the first corner, then use the tracker or a displacement to give the opposite corner. The default second pick preserves the image's aspect ratio. A drawing saved with a placed image reopened with that image available in the configured images directory.

### Macros without guessing the syntax

Record a short example and read the resulting file in a DOS text editor. Mouse picks on geometry appear as shape or marker references. Typed points, numeric parameters and filenames use different input words, such as `XY-INPUT`, `NUMBER-INPUT` and `TEXT-INPUT`. Keyboard point entries follow the same relative and absolute rules as interactive placement. `AUTOEXEC.MAC` in the working directory runs at startup. The stock version plays `FKEYS.MAC`. Use a backed-up copy of the startup macro if experimenting with it. If a typed value goes to the wrong prompt during playback, select **End Macro**, inspect the expected input on the message line and record that part again.

## Plot menu

The DOS configuration includes the HPGLPLTR driver. It writes HP-GL to the filename set by the `HPGLPLTR=` line in `WORKING\CGI.CFG`. In the stock configuration corrected to drive C, this is `C:\IBMCAD\HPGL\HPGL.000`. Create the output directory before plotting. The filename may be reused by the next plot. Copy or rename the file after each plot if you need to keep it.

For a first plot, open **Plot**, leave **Plot View** at **All Views**, use **Area → Reference** for 1:1 drawing units near the sheet origin and select **Start Plot**. Wait for the prompt to clear before moving the file. **Preview Plot** uses the configured device extent to show where the drawing falls on the paper. For a physical plotter, consult **Output Size**, **# of Pens** and **CorrelatePens** before sending.

| Button | Procedure |
| --- | --- |
| **Preview Plot** | Draw a sheet outline and preview using current plot settings. Read the device's output size first for a meaningful preview. |
| **Start Plot** | Plot to the HP-GL driver or configured hardware. |
| **Start Print** | Output to a configured printer. Set its output size and pen or color count. The supplied DOS configuration reports that no printer is configured. |
| **Start CGM** | Export a Computer Graphics Metafile when a CGM output device is configured. The supplied DOS setup reports a missing CGM driver. |
| **Area** | **Drawing** fits extents to the sheet. **Screen** uses the visible drawing area. **Reference** uses the drawing origin and 1:1. **Region** uses two corners. **Manual** uses plot scale and offsets. |
| **Plot View** | Choose **All Views**, a picked view, or a named view. This combines with the Area setting. |
| **Output Size** | Read the maximum size from the plotter, printer or CGM device. |
| **Rotation** | Choose the device's normal orientation or a 90-degree rotation. |
| **Plot Scale** | Set plotted size relative to drawing size when using manual layout. |
| **X Offset**, **Y Offset** | Move the plotted image on the sheet in manual layout. |
| **CorrelatePens** | Map each of the 16 drawing colors to a device pen. Select a color and enter its number, or type a comma- or space-separated list in palette order. |
| **# of Pens** | Read the number from the chosen output device. The help gives 255 for CGM. |
| **PenSpeed** | Set the percentage of maximum plotter pen speed. |
| **Plot Fill** | Choose whether filled areas are sent to the plotter. |
| **Prt Image** | Include imported images on a compatible printer. The help describes this as printer output. |
| **Points** | Include standalone point markers in output. The stock setting is **NO**, so a drawing with only a point can produce an otherwise empty HP-GL file. |

## Text Menu, Customize, Globals, Color and Readout

### Text Menu

| Button | Procedure |
| --- | --- |
| **Text Width**, **Text Height** | Set the character size in drawing units. Width is a nominal width with proportional fonts. |
| **Text Rotation** | Set the angle of the whole line from its baseline, such as 90 degrees for vertical text. |
| **Text Slant** | Lean the characters within their line. |
| **Text Font** | Choose a font from the configured fonts directory. The archive has **DRAFTING**, **DRAFTFIX**, **DIMEN** and **DIMENFIX**. |
| **Line Spacing** | Set the baseline-to-baseline placement of successive lines. |
| **Justification** | Set the insertion point and anchor used for subsequent text, such as bottom left or center. |
| **Text Tabs** | Set tab stops measured from the start of the text. |

### Customize

| Button | Procedure |
| --- | --- |
| **Line Type** | Pick a solid, dashed, center, break or other line style from the list. |
| **Line Width** | Set the width for new geometry in the current units. |
| **Display Text**, **Display Image** | Control display of text and placed images. Image outlines can stand in for images to speed redraw. |
| **Fast Display** | Skip details that would occupy a single pixel at the current magnification. Disable it if checking for tiny geometry. |
| **Cross Length**, **Cross Spacing**, **Cross Percent** | Set the length of center crosses, their gap to the extension and the extension length relative to the arc or circle. These affect center marks made from **Arcs**. |

### Globals

| Button | Procedure |
| --- | --- |
| **Linear Units** | Select units for input and reporting. The factory setting is inches. The menu also offers metric and feet-inch-fraction units. |
| **Digits** | Set the displayed precision for measurements and coordinates. |
| **Angular Units** | Choose degrees, degrees/minutes/seconds, bearings, radians or gradians. The help specifies degrees for some rotation and arc-angle prompts. |
| **Axis Rotation** | Rotate the working X,Y axes for input and measurement. |
| **Scroll** | Set the pan step used by the arrow keys. |
| **Magnification** | Set the factor for keyboard magnification and demagnification. |
| **Bump** | Turn precise tracker nudging on or off. |
| **Grid** | Set active/inactive, visible/invisible, geometry-only or tracker snapping, and rectangular, polar or isometric grid. Set reference origin, spacing and extents under the same command. |

### Color

Click a color category and select a swatch from the palette. **Lines**, **Text Color**, **Dimensions**, **Dimen Txt** and **Fills** set defaults for the corresponding new geometry. **Background** sets the canvas, **Grid Color** the grid, **Highlight** the hover color, **Identify** the identification color, **Listings** the lists and **Tracker** the tracker. Use **Draw → Modify** to recolor existing geometry. **Custom Colors** controls interface colors and the palette, including custom RGB percentages and gray shades on suitable displays. **Plot → CorrelatePens** controls paper output colors separately.

### Readout

**Readout X,Y → Turn On** updates coordinates as the tracker moves. When off, locating or selecting a point still updates the readout. **X** and **Y** give the current position, **DX** and **DY** the difference from the last point, **DD** the straight-line distance, **TD** the accumulated distance, **VA** the vector angle, and **DA** the included angle from successive vectors. Unit and precision choices come from **Globals**.
