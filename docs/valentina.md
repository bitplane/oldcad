# Using Valentina 0.3.3 (Linux, Windows and OS X, 2015)

[![A cover for a sleeve board](pictures/valentina.png)](https://youtu.be/dCDoN4l6dYI)

Valentina drafts flat garment patterns from measurements and geometric constructions. A pattern can be recalculated for another person or standard size if its dimensions use variables. The May 20, 2015 release was led by Roman Telezhynskyi, with Susan Spencer managing the community. These pages describe the English interface of 0.3.3. [Valentina 0.3.3 source and release files](https://github.com/dismine/valentina/tree/v0.3.3) · [April 2015 coverage of the 0.3 release](https://librearts.org/2015/04/free-garment-design-software-valentina-0-3-released/)

There's a [film of drawing a cover for a sleeve board](https://youtu.be/dCDoN4l6dYI) in it.

## Start the program and choose your units

Launch Valentina from its icon or run `valentina`. The original Linux command line also accepts a pattern filename, `--help` and `--version`. The release README lists Ubuntu 14.04 and later, OpenSUSE 13.02, Fedora 20, Windows XP SP2 and later, and Mac OS X 10.7 and later as binary package targets. For a source build use Qt 5 with Widgets, XML, XML Patterns, SVG and Print Support, followed by `qmake -r Valentina.pro` and `make`. Make `pdftops` available for PS/EPS output. This release includes measurements in Valentina itself. Its old **Help → Online help** now redirects to sign-in. Later manuals that describe the separate Tape application cover a later interface. [Original command-line man page](https://github.com/dismine/valentina/blob/v0.3.3/dist/debian/valentina.1) · [Later manual preview](https://media.smart-pattern.com.ua/images/products/2021/03/Valentina._User_manual._Preview_version.pdf)

In an empty Valentina window, choose **Pattern piece → New pattern piece** (Ctrl+Shift+N) or click the matching toolbar button. **File → New** opens another empty window if a pattern is already loaded or the current window has unsaved work. In **Measurements**, select the standard table or individual measurements option.

- **Standard table** opens a chooser for the first pattern piece name and a stock sizing table. The supplied GOST table is for a men's figure with a base height of 176 cm and a size of 50 cm, half of the nominal 100 cm chest. The height and size selectors in Draw choose a table row by calculation. The selectors show values in the pattern units. The stock table starts at 1760 mm and 500 mm.
- **Individual measurements** opens a dialog for the first piece name, an existing `.vit` or a new one. Accept the notice that the pattern and measurements must stay together. For a new file, select the units and choose where to save the measurements before accepting the dialog. Start with centimetres for the worked example. Keep the new `.vit` in the same folder as the pattern you will save later. Both files travel together.
- A first base point, usually **A**, appears in Draw. Every additional construction starts from an existing entity. **New pattern piece** adds another draft with its own base point. Keep point labels unique across the whole file.

## Draw, Details and Layout

**Draw** (Ctrl+W) is the construction view. The left toolbox opens Point, Line, Curve, Arc and Detail pages. Click a tool, follow the selection prompts, then enter values in the dialog. Select a point by its dot or label. Tools with an adjustable length or angle normally show a preview. The pointer and red **Stop** toolbar button return you to selection. **L** selects the last tool. Hold Ctrl and drag with the left mouse button to pan. Use the scroll wheel or toolbar zoom controls to bring an off-screen point into view. **Zoom fit best** (Ctrl+=) frames the draft, and **Original zoom** (Ctrl+0) restores its working scale.

Click a constructed item to see its parameters in the **Tool options** dock. Right-click for a tool's options or deletion where available. Drag point labels for legibility and drag the base point to move the draft origin. Drag a curve's exposed control handles to change its shape. A dependent entity can prevent deletion of the object on which it relies. If a change breaks a formula, the recovery dialog can undo the operation or let you repair the expression. The Undo and Redo toolbar buttons operate on the construction history. **History** lists construction steps. Click a description to highlight the tool, or click the first column of a row to put the insertion cursor after it. When inserting early in the history, use variables and geometry created by that point. Put the cursor back at the last row to resume work at the end.

**Details** (Ctrl+E) shows the garment pieces collected from construction geometry. Drag a detail to arrange the workspace. Its position in this mode is independent of the automatic placement on layout paper. A draft can contain construction points and lines and still have no exportable details.

**Export pattern (layout)** (Ctrl+L) opens a separate layout window for packing details onto paper. **File → Save** (Ctrl+S) writes the editable `.val`. The **Save** button in the layout window writes numbered pages of the chosen output format.

## Draft a small pocket

1. In a new individual pattern in centimetres, keep the first point **A**. Choose **Point → Point at distance and angle** and select A. Click the canvas to supply an initial direction, then use length `12`, angle `0` and label **A1**. Enter the angle even if a mouse preview supplies one. Accept the dialog.
2. Use the same tool from A1, with length `8`, angle `270` and label **A2**. Repeat from A2 with length `12`, angle `180` and label **A3**. Angles increase counterclockwise on screen. Zero goes right and 270 goes down.
3. To show the last construction edge, use **Line → Line between points** and select A3 and A. Choose a visible line style. This line is optional for the detail because the contour is determined by its selected nodes.
4. Open the **Detail** toolbox in Draw and choose **Seam allowance tool**. Select A, A1, A2 and A3 in that clockwise order. The dialog opens after the first selection and adds nodes as you continue clicking the drawing. Move it out of the way if it covers the next node, and use the point label when a curve overlaps the dot. Name the detail **Pocket**, enable **Seam allowance** and **Closed**, then set the width to `1`. Check the two outlines in Details. The original perimeter is the sewing line and the outer offset is the cutting edge.
5. Save the `.val` next to its `.vit`. Close and reopen the pattern. Use Details to check the seam, then make a layout and check that it exports with the allowance.

To make the width follow measurements, use **Measurements → Table of variables**, turn off **Hide empty measurements** and give **waist girth** a value of `48` cm. In the width construction, enter `waist_girth/4`, or insert the displayed waist-girth variable from the formula editor. For a parametric rectangle, set the returning edge from A2 to use the first edge's length variable, `Line_A_A1`. Change waist girth to `56` and confirm that both sides become 14 cm. Changing just the first edge while leaving the opposite edge fixed changes the quadrilateral.

## Draw toolbox reference

Tool names below follow the tooltips. Select inputs in the order shown by the status prompt, and use the corresponding fields in the dialog to change a selection.

| Point tool | Construction |
| --- | --- |
| Point at distance and angle | Select the base, and click to give an initial direction. Enter a length, an absolute angle and a new label. |
| Point at distance along line | Select the first and second points. Enter a distance from the first along their direction. |
| Point along perpendicular | Select the two points defining the direction. The new point is measured from the first along its perpendicular, with an optional additional angle. |
| Special point on shoulder | Select two points on the shoulder direction and the reference point for the shoulder length. Enter the length measured from that reference point. |
| Point along bisector | Select the first arm, vertex and second arm. Enter the distance from the vertex. |
| Perpendicular point along line | Select the base point and the two points defining the receiving line. It drops a perpendicular from the base to the receiving line. |
| Triangle tool | Select two points for the axis, then two for the hypotenuse. It finds a right-angle vertex on the axis. |
| Point at intersection of arc and line | Select the start and end of the line, then the centre. Enter the radius for the intersection calculation. |
| Point from X and Y of two other points | Select the point that supplies X, then the one that supplies Y. |
| Point intersect line and axis | Select the two line points and the axis origin. Enter the angle of the axis. |

| Line, Curve or Arc tool | Construction |
| --- | --- |
| Line between points | Select two existing points and a pen style and colour. |
| Point at line intersection | Select two points for the first line and two for the second. Parallel inputs have no unique intersection. |
| Simple curve | Select the start and end point to create the curve. Drag its handles or open its options to adjust the angles, length ratios and overall curvature coefficient. |
| Curved path | Select three or more points in order and press Enter. Open Options to configure the incoming and outgoing controls at each point and the overall curvature coefficient. |
| Segmenting a simple curve | Select the curve, then give a length from its start and a new point label. Produces a cut point and two separately selectable segments. |
| Segment a curved path | Select the path, then give a length from its start and a new point label. |
| Point intersect curve and axis | Select a curve, then the origin of an axis. Enter the axis angle. |
| Arc | Select the centre, then enter radius, start angle and end angle in the arc dialog. From 0° to 90° the arc goes from right to up. |
| Segment an arc | Select the arc, then give length measured along the arc from its start and a new point label. |
| Point intersect arc and axis | Select the arc, then the axis origin and angle. |

Use sensible geometry for intersections and segment lengths. An empty or ambiguous construction can give an error or an unexpected result after the size changes. Choose a solid or patterned pen line if the construction should be visible. Where the tool offers a no-line style, its point remains useful even when the connecting construction line is hidden.

### Make a curved pocket edge

Use **Curve → Simple curve** and select A1 then A2. The new curve starts out on the straight right edge. Click the curve to show its handles and drag both handles to the right. Check the direction arrow. Return to Details and remove the original rectangular detail if you want just the curved one. This leaves the drafting objects available. Start the Seam allowance tool again and select A, A1, the curve, A2 and A3 in that order. To pick A1 or A2 where the spline touches it, click the label. The separate construction line from A1 to A2 can still serve as a reference in Draw. The detail's own edge follows the chosen Bézier.

Use **Arc** from A3 with radius 2, start angle 0 and end angle 90 to check the angle convention. The curve goes from the bottom edge toward the left edge inside the pocket. A construction appears in the cut detail only if you include it in the detail's node sequence.

## Measurements and formulas

**Measurements → Table of variables** (Ctrl+T) has **Measurements**, **Increments**, **Lines**, **Curves** and **Arcs** tabs. The latter three show generated lengths, and lines also supply angle variables in formula dialogs. For individual measurements, turn off **Hide empty measurements** to see the fixed catalog. Double-click a value cell to edit it. Committing the cell writes the linked `.vit` immediately. The **Personal information** section likewise writes the name, birth date, sex and email into that file. Use separate copies before editing measurements shared by several patterns.

An increment is a named value local to the pattern, useful for ease, hem depth or other allowances. Use the add and remove controls on **Increments**, set its name, base value and description. A standard pattern also has per-size and per-height increment fields. **Load another measurements table** lets you replace measurements from a file of the same type with the units expected by the pattern. Check the whole draft after changing tables. The stock standard table shows its base dimensions and description and its values are read-only in this dialog.

Length and angle fields accept numbers and expressions, for example `12`, `waist_girth/4+2` and `Line_A_A1`. Formula editors offer groups for measurements, increments, current size and height, distances, and line angles. Double-click a listed variable to insert its spelling in the active formula. Check the calculated value displayed in the dialog before accepting. The language can affect displayed variable names and the OS decimal separator option can affect entry. In files, formulas use internal names and a decimal point. Measurements and increments carry length units. Spline control ratios are dimensionless. If a point moves after a formula change, every later construction and detail referencing it can move as well.

Use **Pattern piece → Pattern properties → Heights and Sizes** for the standard gradation choices. All heights (92–194 cm in steps of 6) and all sizes (22–56 cm in steps of 2) can be enabled, or individual entries can be selected. Change the selectors in Draw and inspect the resulting detail at each size you want to export. For example, with the millimetre table, select size 500 and height 1760, inspect a line driven by a measurement, then select 520 and 1820 to step once along each axis. Entries in Pattern properties permit choices. Export packs the geometry at the current size and height.

## Make, edit and join details

Activate the **Seam allowance tool** in Draw and select the perimeter clockwise, including any arcs or curves that belong on it. Straight runs follow consecutive point nodes. On a curved edge use the exact curve or segment that belongs between its neighbours. The list in the dialog is ordered. Select a curve entry and use **Reverse** if its direction opposes the perimeter. **Bias X/Y** offsets a node. **Delete** removes the selected list entry. **Closed** governs how the allowance treats the last-to-first edge. Turn it off to leave a fold edge without an allowance when that edge is the closing edge. Enter the seam width in pattern units. For a contour without an offset, clear **Seam allowance**. Verify the edge direction and corners in Details before cutting. An inverted or self-crossing contour can cause a poor offset.

In Details, open a piece's options from its context menu to adjust the seam settings or label. **Union tool** joins two details along selected compatible edges. Choose the first detail and its joining edge by the indicated nodes, then the second detail and its joining edge. Check the combined contour and its allowance before saving. The union is a construction with its own source detail definitions. A detail name is an identifier in this release. There are no independent grain-line, notch, printed material label or internal construction path tools in the 0.3.3 Detail palette.

## Pack, export and print a layout

1. Create a detail, then choose **File → Export pattern (layout)**. In the new layout window select **Layout** to open **Creation a layout**.
2. Select an A0–A4 paper **Template**, or enter width and height in the adjacent units. The two paper icons select portrait or landscape. Set **Layout width**, the extra clearance around each workpiece, and **Shift length**, the packing search step. The adjacent units control applies to both fields. Under **Rotate workpiece**, enable rotations and set their angular step, or clear it to keep the draft orientation. Choose three groups (big, middle, small), two groups (big, small), or descending area to control what gets placed next. Use a larger sheet or adjust packing settings if the pieces will not fit.
3. Accept to generate the pages. The page list on the left selects the preview. **Stop** aborts packing, and the zoom buttons change the view.
4. Click **Save**, choose an existing destination folder, file name prefix and format. The preview shows the first filename. One file is written per page, numbered from 1, with an overwrite prompt if names conflict. The program remembers the output folder. Save the main pattern in its own window as a separate step.

The export formats are SVG, PNG, PDF, Wavefront OBJ, and PS and EPS when the external conversion tool is available. SVG carries linework, PNG is a raster, PDF is a paper page, and OBJ is a planar polygon mesh. PS and EPS are made through a temporary PDF. There is no DXF option in this release. The layout window packs again when you need a new output. To print, open the PDF in a viewer, use actual size or 100%, and measure a known straight edge before sending the full job. Check page scaling and margins independently of paper size. This release's changelog specifically calls out fixes to print scaling and to pieces appearing differently in layout.

## Menu and settings reference

| Menu | Commands |
| --- | --- |
| File | **New**, **Open**, **Save**, **Save As…** (Ctrl+Shift+S), **Export pattern (layout)**, recent files, **Preferences**, **Exit** (Ctrl+Q). |
| Pattern piece | **New pattern piece** (Ctrl+Shift+N), **Change the label of pattern piece**, **History** (Ctrl+H), **Zoom in**, **Zoom out**, **Zoom fit best**, **Original zoom**, **Undo**, **Redo**, **Last Tool**, **Tool options**, **Pattern properties**, **Edit pattern XML code**. |
| Measurements | **Table of variables** (Ctrl+T). |
| Window | **Close window**. |
| Help | **Online help**, **Repot Bug…** (as spelled in this build), **About Qt** and **About Valentina**. The help and bug commands open the historical project URLs. |

**Pattern properties** has author, description and technical notes, and the standard-table gradation options. **Edit pattern XML code** is an in-program tree editor. After selecting a node or attribute it can add, remove or set values, apply changes, undo the last editor change or apply immediately. Save a separate copy before this operation. A valid XML tree can still have missing object IDs or a failed formula.

**Preferences** is divided into pages.

- **Configuration** controls automatic saving and its interval, GUI language on next restart, decimal separator, the default unit for new patterns, label language and the deletion-confirmation prompt. The Windows build has a crash-report option.
- **Pattern** controls the default author name, antialiasing and undo history length (0 means unlimited).
- **Paths** sets the starting folders for individual measurements, standard measurements, patterns and layouts. Use **Edit** or **Default** for the selected row.
- **Community** contains server and secure-connection settings, a proxy with optional credentials, and a user name and password setting.

Valentina 0.3.3 reads the legacy XML pattern versions 0.1.0 through 0.1.3 and writes 0.1.3. It converts an older file in place, so keep an untouched copy before opening it in this version. The measurement files use the older fixed-catalog `.vit` and `.vst` structures. A file with the same extension made by later Valentina can require a different program version. If a measurement file is missing on open, select a compatible replacement and save the pattern again to keep the new link. The file picker records an absolute path, so another machine may need to locate it again. The six layout formats are for viewers, printing or downstream CAD. Open an editable draft through **File → Open** with its `.val` and matching measurements.
