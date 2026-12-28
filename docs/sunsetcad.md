# Using SunsetCAD 1.00 (Windows 3.1, 1992)

[![A drain board for a cider press](pictures/sunsetcad.png)](https://youtu.be/Tn3WsdcVh68)

SunsetCAD is a 2D drafting program by Bruce Pearson of Geraldton, Western Australia. It draws in layers, shows several views of the same drawing and saves native `.SSD` files. This guide covers the 1.00 shareware build. It draws on the supplied `README.TXT`, the manual built into `SUNHELP.EXE`, and tests with the editor. The save, reopen and geometry checks included all eight drawing tools and every geometry edit. The steps for individual drawing modes and printing also use the built-in manual.

There's a [film of drawing a drain board for a cider press](https://youtu.be/Tn3WsdcVh68) in it.

## Install and start

- If you have the unpacked distribution, keep `SUNSET.EXE`, `CADSUB.DLL` and `SUNHELP.EXE` together. Run `SUNSET.EXE` from that directory. In Windows 3.1, you can add it to a Program Manager group or use **File → Run** and browse to it.
- If you have the original installer with `SUN100A.EXE` and `SUN100B.EXE`, the supplied README calls for about 1.6 MB of free space. At the DOS prompt on the source drive, run, for example, `INSTALL A: C:` to install in `C:\SUNSET`. The unpacked archive can be used directly.
- The executables are 16-bit Windows programs. The tested modern setup used Wine 11.0 WoW64 in a dedicated prefix with Windows 95 compatibility and only the Liberation fonts exposed to Fontconfig. A full host font collection caused trouble at startup. A Windows 3.1 guest is another way to supply a 16-bit Windows environment.
- With Wine, the splash or a grey pane may stay visible after **New** or **Open**. Choose **Window → Cascade**, click the drawing window, then use **View → Zoom Page**. If a modal dialog seems to be missing, check the windows in the Wine session. Occasional floating-point debugger interruptions were observed under Wine. Save a populated drawing early and verify it with a fresh editor process.

The main window holds the menu bar, drawing windows and status bar. The floating Toolbox offers drawing, editing and view commands as well as four mode buttons along its bottom. Watch the three status fields for coordinates, the next requested action and the active layer. The crosshair is the placement cursor. If the Toolbox fails to appear under Wine, use the menus to draw, edit and change views.

The Toolbox has four columns. Read each row from left to right.

| Row | View | Edit edges | Edit objects | Draw |
|---|---|---|---|---|
| Top | Zoom Window | Extend | Copy | Line |
| 2 | Zoom Page | Trim | Move | Box |
| 3 | Zoom All | Break | Erase | Circle |
| 4 | Redraw | Fillet | Scale | Arc |
| 5 | | Chamfer | Rotate | Polyline |
| 6 | | Explode | Mirror | Bezier |
| 7 | | | Array | Point |
| 8 | | | | Text |
| Bottom | Object Pick | Window Pick | Snap | Orthogonal |

## Start a sheet and draw a mounting plate

1. Choose **File → New**. In **Drawing Setup**, choose **A (8.5 × 11 in.)**, **Landscape**, **Inches**, and **Show page border**. Set scale to `1` and both origin values to `0`. Click **OK**, then **View → Zoom Page**.
2. Open **Draw → Box → Box Entry Dialog**. Set **Start Corner** to X `3.75`, Y `2`, and **End Corner** to X `9`, Y `6.5`. Tab out of the last field and click **OK**.
3. Choose **Draw → Circle → Circle Entry Dialog**, select **Centre - Radius**, and enter centre X `4.75`, Y `3`, radius `0.25`. Tab out and click **OK**. Repeat at X `7.75`, Y `5.25`, with radius `0.75`.
4. Choose **File → Save As**, enter `PLATE.SSD`, and click **Save**. Reopen it with **File → Open** and use **Zoom Page** to check the outline and two holes.

### Drawing Setup

**File → New** and **Settings → Drawing** (**Alt+D**) open the same setup dialog. The latter changes the current sheet. Set both **Drawing Size** and **Units**. An A-size sheet with millimeters selected still uses millimeters for entry. For a new drawing, using inches with A–E or millimeters with A4–A0 avoids a page-fit problem on reopening in 1.00.

| Series | Sizes offered |
|---|---|
| A–E (inches) | A 8.5 × 11, B 11 × 17, C 17 × 22, D 22 × 34, E 34 × 44 |
| A4–A0 (millimeters) | A4 210 × 297, A3 297 × 420, A2 420 × 594, A1 594 × 841, A0 841 × 1189 |

- **Show page border** displays the paper edge as a reference. You can draw past it.
- **Landscape** and **Portrait** orient the drawing page. Print/Plot has its own rotation option.
- **Units** chooses millimeters or inches. X increases to the right and Y increases upward.
- **Scale** is drawing units per physical page unit. At `10`, a newly entered length of ten drawing inches occupies one physical inch on the page. Set `1` for full-scale entry.
- **Origin X/Y** places drawing coordinate (0, 0) on the physical page in the selected units. Set it to the centre of the sheet if you want to work outward from the centre. The print origin is a separate setting for placing the output on the printer or plotter.

Set the drawing scale and origin before entering coordinates. Changing them in **Settings → Drawing** leaves existing strokes in their physical positions and changes the coordinates seen at those positions. Use **Edit → Scale** if you need to resize existing objects.

## Placement, snap and layers

The eight **Draw** menu items open the same choices available by holding the left mouse button on the corresponding Toolbox icon. A normal Toolbox click goes straight into placement. **Position** uses the mouse. **Select Layer** opens the layer dialog. For circles and arcs, the checked mode in the popup is the mouse construction currently in use. Read the centre status box after each click.

**Settings → Snap** (**Alt+S**) sets a positive grid step in drawing units. **Toggles → Snap** (**Ctrl+S**) turns stepping on or off. The Toolbox **SNAP** button shows the same state. At `0.25` inches, the crosshair moves in quarter-inch steps. The drop-down offers previously used steps. If the crosshair jumps too far, reduce the step or switch Snap off. **Toggles → Orthogonal** (**Ctrl+O**) constrains placement to horizontal or vertical directions. Switch it off for free sloping placement. The Toolbox button beside Snap toggles Orthogonal. For example, with the first point at (4, 7), moving toward (6, 7.75) placed the end at (6, 7) in the test.

**Settings → Layers** (**Alt+L**), a tool's **Select Layer**, and the current-layer field in the status bar lead to the layer list. There are 64 layers numbered 0 through 63.

1. Select a row. The built-in help allows a layer name up to 16 characters. Edit **Name**, **Display**, **Protect**, **Color** and **LineStyle** in the dialog. **Active** makes that row the current layer for new geometry. Double-clicking a row switches to that layer when no other changes are needed.
2. Turn **Display** off to hide that layer. Turn **Protect** on to prevent its objects being picked for editing. Keep the layer visible and unprotected when you intend to edit it.
3. Set a layer color from the 16 choices and a line style from **Solid**, **Dash**, **Dot**, **Dash Dot** or **Dash Dot Dot**. These settings affect existing objects on the layer as well as new ones.
4. Click **OK**. Use the Toolbox **Redraw** button if the old appearance is still on screen. Check the last status field before adding geometry.

For a centre line, activate a named layer with a dash-dot style, draw the line, then reactivate your outline layer. Hiding the centre-line layer gives a working view of just the outline and holes.

## Draw menu and Toolbox

Most numeric dialogs use related fields for the same geometry. Enter the set you intend to use, then Tab out of the last field so the other values can update before you click **OK**. Use **Cancel** or **Esc** to leave a dialog. While placing with the mouse, right-click to finish a chain or abandon a partly placed object. Another tool switches the active operation.

| Tool | Mouse placement |
|---|---|
| **Line → Position** | Click the start and end. Each further click starts the next segment from the last endpoint. Right-click to end the chain so you can start another one elsewhere. The segments are individual objects. |
| **Box → Position** | Click opposite corners of an axis-aligned rectangle. Each new pair places another box. The four sides are one group for picking and editing. |
| **Circle → Centre - Radius** | Click the centre and a point on the circumference. |
| **Circle → Diameter - 2 Point** | Click two opposite points on the circumference. Their distance is the diameter. |
| **Circle → 3 - Point** | Click three points through which the circumference should pass. Choose three distinct, noncollinear points. |
| **Arc → Centre - Start - End** | Click the centre, a start point to set the radius, then the end direction. Use the moving arc preview to check the sweep. |
| **Arc → Start - End - Midpoint** | Click both ends, then any intervening point that the arc should pass through. |
| **Arc → Start - Midpoint - End** | Click the same three kinds of points in their order along the arc. In both modes, the midpoint is a point on the curve and can be off-centre along the sweep. |
| **Polyline → Position** | Click successive vertices, then right-click to finish. Click the first position again before finishing if you want a closed path. The segments stay together as one pickable group. |
| **Bezier → Position** | Click the start and end first. Then click the control point for the start and the control point for the end. These steer the departure and arrival of the curve. Follow the preview. The resulting curve is a group of line segments. |
| **Point → Position** | Click each centre. Set the marker size first using **Point Entry Dialog**. |
| **Text → Position** | Click an insertion point. Enter the text and its attributes in the dialog that opens. |

Choose **Circle → Position** or **Arc → Position** to place with the currently selected construction. Switching a construction from the popup also selects that method for placement. Polyline and Bezier offer mouse placement and layer selection.

| Entry dialog | Fields |
|---|---|
| **Line Entry Dialog** | Enter **Start Point** X/Y. Specify the other end with **End Point** X/Y, **Relative Point** X/Y offsets, or the **Polar** length and angle. Zero points right and positive angles go counterclockwise. |
| **Box Entry Dialog** | Enter **Start Corner** and either absolute **End Corner** X/Y or **Relative (Size)** X/Y measured from the start corner. |
| **Circle Entry Dialog** | Select **Centre - Radius**, **Diameter - 2 Point** or **3 Point**. Centre mode takes centre X/Y and either radius or diameter. The other modes enable the appropriate point rows. |
| **Arc Entry Dialog** | Centre mode takes centre X/Y, radius or diameter, and start and end angles. Choose degrees or radians. The three-point modes take X/Y for start, midpoint and end. |
| **Point Entry Dialog** | Set radius or diameter. Turn **Set Position** on and enter X/Y to place one point now, or leave it off to set the size for later clicks. |
| **Text Entry Dialog** | Type text and enter its insertion X/Y, or keep the location just picked. Set alignment, font, size and angle as described below. |

To draw a 2-inch line rising at 30° from (3, 2), use **Line Entry Dialog**, enter the start coordinates, then fill in the polar length and angle. Leave the angle field before accepting and check the calculated endpoint. To draw a rectangle of width 6 and height 4 from (3, 2), enter the start corner and set **Relative (Size)** to X `6`, Y `4`.

### Lettering

- Use **Ctrl+Enter** in the text field for a new line. **Left**, **Centre** and **Right** anchor the bottom of the first line and set its horizontal alignment. **Middle** centres the text vertically and horizontally on the insertion point.
- The manual recommends the Windows vector fonts **Modern**, **Roman** and **Script**. Install them through Windows Control Panel if they are missing. The available list depends on the Windows environment. A Liberation font was usable in the Wine tests.
- **Bold**, **Italic**, **Underline** and **Strike-Out** set font attributes. **Width** and **Height** are drawing sizes, with recent values in the drop-downs. Height includes the character cell below the baseline. **Angle** rotates the baseline. Zero gives horizontal text and 90° reads up the page. Use the degrees/radians selector before entering the angle.

## Select and edit

Choose the edit command first, then pick the objects while it is waiting for selection. The first two buttons on the Toolbox bottom row set the pick method.

- **Object Pick** gives a small square cursor. Click on the drawn stroke. The picked object is shown dotted. Where strokes are crowded, the help says the earliest drawn object inside the cursor wins. Zoom in or isolate layers for a cleaner pick.
- **Window Pick** gives an arrow. Click two opposite corners around the objects. The rectangle must enclose each entire object, including all the sides of a box or segments of a polyline.
- You can make several picks and change pick modes before committing. Right-click to accept the set. Changing tools abandons the current pick set. Commands that need a particular part of a stroke switch to Object Pick for that stage.

### Copy, move, erase and transform

| Edit command | After choosing the command |
|---|---|
| **Copy** (**Ctrl+C**) | Pick and right-click, then click a base point and a destination. Each subsequent destination places another copy using the same base. Right-click to finish. |
| **Move** (**Ctrl+M**) | Pick and right-click, then click a base point and a destination for the displacement. |
| **Erase** (**Ctrl+E**) | Pick and right-click, then confirm. Cancel if the picked objects are wrong. |
| **Scale** | Pick and right-click, select the fixed base point, then enter a factor. `2` doubles the size and `0.5` halves it about that point. The original is replaced. |
| **Rotate** | Pick and right-click. Click the pivot, then the direction point while watching the preview. A point to the right of the pivot gives zero rotation. At the erase-original prompt choose **Yes** to replace it or **No** to keep it and add a rotated copy. |
| **Mirror** | Pick and right-click. Click two points on the reflection axis. Choose whether to erase the original in the same way as Rotate. |
| **Array** | Pick and right-click, then select **Rectangular** or **Polar** in the dialog. Rectangular takes column and row counts and their spacing. Each count includes the original position. Positive spacings go right and up. Polar takes a count including the original position and the angle **between** positions, in degrees or radians. Positive angles go counterclockwise. Accept the dialog, then click the centre for a polar array. |
| **Explode** | Pick one or more grouped boxes, polylines or Béziers and right-click. Their line segments can then be selected separately. |
| **Copy Image** (**Ctrl+Ins**) | Click two corners of the drawing region to copy a bitmap to the Windows clipboard. Paste into an application that accepts bitmaps. This is separate from geometric Copy. The editor reported success under Wine, though the image was unavailable through the host clipboard in the test. |

For a line of equally spaced drill holes, draw one circle and pick it with **Array**. Choose **Rectangular**, set one row, and set the columns and column spacing for the line. For a bolt circle, choose **Polar**, set the angular step to `360` divided by the intended number of equally spaced positions, then click the bolt-circle centre.

### Shorten, lengthen or join strokes

- **Extend.** Pick the boundary geometry first and right-click. Then click the line or arc near the end you want lengthened. It stops at the nearest eligible intersection. The help says another pick can extend it to the next boundary. Right-click to finish.
- **Trim.** Pick the boundaries and right-click. Then click the portion of the line or arc you want shortened, beyond the intended intersection. Right-click to finish. Both Trim and Extend take lines or arcs as targets. Explode grouped sides before editing them one at a time. Boundary objects can be geometry such as lines, circles or arcs. Text cannot serve as a boundary.
- **Break.** Click a line, circle or arc and then the two break positions. The portion between the positions is taken out. A line or arc can become two objects. A circle becomes an arc. Watch which part the editor keeps when choosing the order of the circle points. Pick another object to continue.
- **Fillet.** Pick two independent lines near the portions you want to keep. Enter the radius in the dialog. The corner is replaced by an arc and the lines are adjusted to its ends. Pick the intended arms if the lines cross. If the amount is rejected, use a smaller radius.
- **Chamfer.** Pick the two arms in the same way and enter the chamfer amount. The editor adjusts the lines and joins them with a straight bevel. Use a distance that leaves some of each arm.

Save before structural edits if you need to go back. There is no Undo command in this build's menus. For a rectangular outline with rounded corners, **Explode** the box before applying **Fillet** to its sides.

## Views and windows

- **View → Zoom Window** starts a two-corner selection. Click opposite corners around the detail you need. This opens a separate magnified view of the same drawing. Use it for tight picks without losing your reference view.
- **View → Zoom Page** fits the paper within the active view. Maximize the drawing window before fitting if you want to use the whole work area. Use the view’s scrollbars to pan when they are present.
- **View → Zoom All** fits the page and extends the view to include drawn objects beyond the page, as documented in Help. Use it when geometry seems to be off the sheet.
- **Redraw** is the Toolbox button with the pencil in the first column. It refreshes the active view and is handy after layer changes or edits leave temporary marks.
- **Window → New Window** opens another view of the current drawing. Use **Cascade** for overlapping windows with visible title bars or **Tile** to see them side by side. Click a view or choose it from the numbered window list to activate it. Zoom each view independently. Edits to the drawing are shared between its views.

## File menu, compatibility and output

| Command | Use |
|---|---|
| **New** | Open Drawing Setup for a new drawing. |
| **Open** (**Ctrl+F12**) | Select an existing drawing or type its full DOS-style path. The initial filter is `*.SSD`. |
| **Save** (**Shift+F12**) | Update the current drawing file. |
| **Save As** (**F12**) | Enter a new filename such as `C:\DRAW\PLATE.SSD`. Confirm an overwrite only if you want to replace that copy. |
| **Print** | Open the printer or plotter workflow described below. |
| **Exit** (**Alt+F4**) | Leave the editor. The tested shareware build shows a 30-day evaluation reminder on exit. Drawing, saving and reopening all work during the evaluation. |

SunsetCAD also writes `SUNSET.INI` in the Windows directory for preferences such as Snap, Orthogonal, drawing setup and recent text sizes. Keep a copy of that file if you need the same defaults in another Windows installation.

SunsetCAD 1.00 reopened its own populated SSD saves after an editor restart and opened all three bundled SSDs, `JACK.SSD`, `SUPPORT.SSD` and `ORDER.SSD`. Compatibility with other SSD versions is unknown. Saving a completely empty drawing reported a write error and left an incomplete file. Open a saved drawing again before relying on it.

If a reopened drawing looks tiny in a corner of the paper, check for a metric paper size with inch units. Version 1.00 fitted the tested A4-inch files as if the paper dimensions were 297 × 210 inches. Choose **Settings → Drawing**, click **OK** with the existing choices, then select **View → Zoom Page**. This restored the expected page fit.

The File menu offers SSD and printer output. There is no DXF, DWG or other drawing interchange command in this build. The drawing tools are 2D. For a dimension or hatching like those in the examples, assemble the required linework and lettering with the drawing tools. The menus have no dedicated dimension, hatch or symbol command.

### Print or plot

Install and select a driver in Windows first. Choose paper size in Windows Control Panel before opening **File → Print**. The **Print/Plot Drawing** dialog described in Help has three size readouts and a set of output options.

| Setting | Use |
|---|---|
| **Physical Paper Size** | Paper size the driver reports. |
| **Usable Area** | Printable width and height after device margins. Check this before output at scale. |
| **Drawing Size** | The paper dimensions selected in Drawing Setup. |
| **Page Origin X/Y** | Position the drawing on the output page. Positive X goes right and positive Y goes up. The manual suggests zero for ordinary printer output. |
| **Rotate Drawing 90 Degrees** | Turn the output when the printer and drawing orientations differ. |
| **Size Drawing to Fit Paper** | Scale to the usable area. Leave off for full-page output at the drawing scale if it fits. |
| **Print/Plot Full Page** | Output the page as set up for the drawing. |
| **Print/Plot Active Window** | Output the current view, with fit-to-paper selected automatically. Activate the desired view before opening Print. |
| **Print/Plot Drawing Extents** | Fit all drawing objects to the usable area, with fit-to-paper selected automatically. |

Use **OK** to send the output or **Cancel** to return to the sheet. The tested Wine setup reported “Could not open printer” with no printer configured.

## Help

**Help - F1** opens topics in the separate `SUNHELP.EXE` viewer. Keep it with the editor. If SunsetCAD asks where the help file is installed, give the directory containing `SUNHELP.EXE`.

- **Introduction** gives the program overview. **Basics** opens Drawing Environment, Getting Started, New Drawing, Open Drawing, Save Drawing and Drawing Setup.
- **View Functions** has Drawing Views, Zoom Window, Zoom Page, Zoom All, Redraw and Window Menu. **Drawing Aids** covers Snap and Orthogonal. **Layers** explains the layer dialog.
- **Drawing Tools** links to each of the eight entity tools. **Edit Tools** links to picking, Copy Image and each edit operation. **Print/Plot** covers driver output and fitting.
- **About** identifies the editor version and Bruce Pearson.
