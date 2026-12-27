# Using MetalMan 2.0 (Windows, 1996)

[![A chute for a seed cleaner](pictures/metalman.png)](https://youtu.be/S-IOJylAJNo)

MetalMan Corporation of Albuquerque made MetalMan for modeling a single sheet-metal part by simulating the order in which a shop would make it. Editable parts are MetalMan Operations files (`.MMO`). Shop inventory is stored in `.MMV` files. Portions are credited to Building Block Software in About. The September 1996 evaluation executable identifies itself there as **2, 0, 96, 261**. Its reports and the two newest bundled parts use **2, 0, 9** as the file or report version.

Start with a rectangular sheet or plate. Punch or drill out material, then bend it with a brake. The program rebuilds a wireframe display of a solid from the ordered operations. The same part can be viewed folded or flat. The flat Shop Pattern shows the strikes and bend marks. You can dimension an operation from a sheet edge or another operation so that it moves when its reference moves.

There's a [film of drawing a chute for a seed cleaner](https://youtu.be/S-IOJylAJNo) in it.

## Start and open

1. Install from `mm2_0.exe` in a Windows guest that supports 32-bit Windows applications. For a Wine setup, use a writable prefix and keep the installed program and support files together. The tested installation used `C:\MM`, including the stock libraries `SHEET.DLL` and `PLATE.DLL` and the shop inventory `FAB\METALMAN.MMV`.
2. Run `metalman.exe` from its installation directory. The installed program ran in 64-bit Wine 11 with WoW64, a 1024 × 768 desktop and Mesa software rendering.
3. Press **Ctrl+O**. Type a Windows path in **File Name**, or double-click a directory and then a file. The bundled parts are in `C:\MM\Files\sample` and `C:\MM\Files\sample\Template`. Put parts you want to check in the Wine prefix, for example at `C:\VERIFY\PART.MMO`. Find the file by its name in the Open dialog or recent list. A sample's window caption can show its drawing title or odd characters.
4. Use **Ctrl+I** for isometric, **Ctrl+T** for top, **F4** to fit and **F5** to unfold or fold. Use **Window > Shop Pattern** for a flat top view with tool marks. **Window > Design** returns to the normal drawing.

The Open dialog accepts MetalMan Operations files (`.MMO`). The installer ships parts with five header versions. Examples include `TUTOR1.MMO` (0.11), `SAMPLE1.MMO` (1.0), `FOOTSPRT.MMO` (1.0.5), `PANEL19A.MMO` (1.1.0) and `SAMPLE5.MMO` (2, 0, 9). An MMO stores the stock, tools, ordered operations and placement or reference data used to rebuild the part. The demo's supplied `.DXF` files are drawing interchange exports for other CAD programs. Open an `.MMO` when you want to rebuild the part in MetalMan.

Work on a copy of an existing part. Opening another part replaces the current design. The evaluation build did so with an untitled design still marked with an asterisk and without prompting.

### Evaluation and source

The evaluation has working stock, construction, editing, folding, Shop Pattern, QuikSpec and QuikQuote. **Save** was greyed out. **Save As** and every **Export** command returned to the design without opening a file dialog. No native drawing, DXF or solid export was created. The punched-flange example below was captured at 90° and 60°. QuikSpec and QuikQuote wrote `MECHRPT.TXT` and `COSTRPT.TXT`. QuikProto faulted after writing the header, stock and first machine heading of its operations report. The release notes describe backups in the full program.

The `mm2_0.exe` evaluation installer comes from the December 1997 ASME Mechanical Engineering Toolkit CD-ROM. A contemporary magazine confirms that the commercial 1.1 was sold. The historic product site is a lead for the retail release. No downloadable commercial installer or confirmed surviving retail media was found in the catalogues checked. [DiscMaster installer](https://discmaster.textfiles.com/browse/5610/ASME%27s%20Mechanical%20Engineering%20Toolkit%201997%20December.iso/cad_gen/mm2_0.exe) · [1995 announcement, p. 9](https://datacad.s3.amazonaws.com/www/time_machine/KeySolutions/KeySolutions_1995_04_06.pdf#page=7) · [Archived MetalMan product site](https://web.archive.org/web/19991004110237/http://www.kachinatech.com:80/Metalman/)

## Make and vary a punched flange

This example was built from blank stock in the evaluation, in inches. The active fabricator was the supplied MetalManufacturing Inc. file.

1. Click the first toolbar button on the empty screen, or choose **File > New**, then choose **Sheet**. Select Aluminum, 2024-T3, nominal 0.0500 in (16 ga). Leave actual thickness at 0.0500 in. Set **Length (X)** and **Width (Y)** to 2.0000 in and confirm. **Ctrl+T** gives a square with the origin at lower left.
2. Select **Punch Press** and the first round-punch button. Select **.062 in, 1/16** in the size list. Leave the single pattern active. Place one hit at X 0.5000, Y 1.0000. Check the status bar before clicking. The tool outline becomes a blue circle once the hit has been applied.
3. Select **Brake Press** and its first tool, **Angle brake**. Set the radius to **.0313 in, 1/32** and angle **90.00°**. In Top view, right-click once to rotate the tool from 0 to 90 degrees at the default major rotation increment. The long part of the tool outline should extend to the right when its start is at the left edge.
4. With the start at X 0, Y 0.5000, hold the left mouse button and drag horizontally through the far edge. Release past the edge, at about X 2.2500. The accepted bend is green. With the tool deselected, choose **Ctrl+I** to see the raised flange. If the brake says it cannot clear, extend the whole tool strip across the stock, including its width, or check the heading and the view.
5. Choose **Window > Shop Pattern** to see P1 on the hole and B1 at the 90° up bend. Choose **Window > Design** and make the bend active in Modify mode. Hover its outline and click, or press **Tab** to cycle from the start of the operation list. Press **Enter**, choose **Properties**, set **Angle (degrees)** to **60**, and confirm both dialogs. Click away from the operations to clear the selection.
6. Compare the folded result and **Window > QuikSpec** before and after. It shows 2.0000 × 1.5410 × 0.5410 in at 90°, and 2.0000 × 1.7697 × 0.4935 in at 60°. The hole, stock, radius, direction and operation references stay the same. Smart Referencing holds the outside bend dimension at about 0.5410 in, so the flat brake centerline shifts slightly when the angle changes.

## Stock, tools and operation placement

**Select Stock** follows File > New or the sheet or plate buttons. Choose the stock type, material, alloy or temper and nominal size from the current shop inventory. The Type choice changes which inventory is offered. Width is Y and length is X. They cannot exceed the selected inventory sheet size. Enter the measured **Actual Thickness** when needed. The beta dialog limits it to ±10% of the nominal size. It affects mass and bend compensation. **Save as Default** stores the entries separately for sheet and plate. After creation, the leftmost toolbar button and **Edit > Stock** open stock redefinition. Redefinition rebuilds prior operations against the revised blank, including their references.

Select a machine with its toolbar button or the Construct menu, then select a tool and size. The shop file controls what appears. The toolbar shows up to four tool shapes at once. **…** cycles through the rest. **Construct > Select Tool** shows the full list for the current machine and also offers a bend angle where applicable.

| Machine | Tools and use |
| --- | --- |
| Brake Press | **Angle/Air Brake** forms a bend at a chosen angle and inside radius. Help describes ordinary bends up to 150° and a 180° hem. **Offset Brake** forms two parallel bends, with an offset and radius. **Bottom Brake** uses a die with a fixed angle and very small radius. **Large Radius Brake** uses larger dies. Help describes simulating rolling by editing its angle up to 360°. Those extreme angles and specialized tools were documented in Help. |
| Drill Press | **Twist Drill** sizes use wire, letter or fractional designations. **Tap** specifies thread and matching bore, with UNC/UNF or metric pitch. Drill first, then position the tap over the corresponding hole. Use the same pattern for the tap if the original holes were patterned. |
| Punch Press | Round, square, oval and rectangular shapes plus the supplied special D, hexagonal, connector and corner-radius tools. Each has shop-specific sizes. Long narrow punches make slots or slit cuts, while a round punch makes a single circular hit unless patterned. |

The cursor shows the tool outline and the status bar gives the current X, Y and Z. The current view sets the approach direction. Isometric uses the top tool axis. For predictable placement on the starting blank, use Top. For work on a folded face, choose a view normal to the face. Use an orthographic view to check which face the tool will enter.

- **Click** for a single hit. On a draggable tool, press at the start, drag and release at the end. The pointer can jump to the far end of the outline when you press. A dragged punch that supports nibbling uses overlapping strikes to cover the outline. Square and rectangular punches support area cutouts. Oval and certain specialty punches only extend in one direction. Round and hexagonal tools do not nibble.
- **Right-click** with a tool attached to rotate by the major increment. **Ctrl+right-click** uses the minor increment. Help describes tapping Ctrl to reverse the rotation direction until an operation is placed. The status bar shows rotation.
- **Space** cycles tool datums while placing. Depending on the tool, there is a standard center and an alternate side or corner (A or B). The datum anchors the operation and changes the measuring points.
- **Shift** reverses the tool axis at placement. For a brake, hold it before releasing to bend down. Changing just the sign of an offset puts a reference on the opposite side. Reversing the bend direction is available separately in Properties.
- **Construct > Add Operation** (**Ctrl+Shift+A**) places the tool by coordinates or references. Set start and end independently where supported. To pick a particular **nearest edge** in the dialog, first set an absolute coordinate in the half of the part nearest that edge, then switch to the edge reference and enter the offset. This avoids ambiguity when the part is symmetrical.
- **Construct > Select Pattern** and the right-hand pattern buttons appear for tools that support patterns. **Single/Simple** makes a single hit or a nibbled opening. **Paired** uses both ends of the drag. **Square** uses the four corners of a dragged rectangle. **Array** opens a settings dialog after the drag. Set a count, pitch or both along U and V, the tool's rotated axes. When both are given, the array's size follows those inputs. Shop Pattern shows the individual hits.

A bend must reach the full free-moving part of the sheet or tab. Avoid overlapping bends and cutting where a punch is exactly tangent to a stock edge or another cut. Move a tangential punch fully inside or across the edge. An operation entirely outside the material or inside an existing opening does no work. When testing a problem, unfold, switch to Top and check the operation order, tool side and outline. Help lists a limit of 20 openings intersected by a brake. A tilted or curved face, wrong brake orientation or two separate faces under the same tool can also fail. **Construct > Watch Construction** or **Single Step** identifies the operation that first fails.

## Edit a part and control its references

Click a pressed tool button again, or use **Construct > Deselect Tool**, to enter Modify mode. Hover an operation until its outline changes. Click it to select. The selected operation is highlighted green. Start and end markers and the X-shaped reference marks show which points the dimensions connect. Click a displayed dimension, type a new value and press Enter. Some references wrap around bends in the flat model, so their dimension lines can appear to hang in space when the part is folded. Unfold or view the part from a side to see the reference.

**Enter**, **Ctrl+M**, a double-click on an operation or **Edit > Modify Operation** opens the Modify dialog. **Tab** and **Shift+Tab** cycle operations. **Edit > Find Operation** (**Alt+F3**) and the sequence dialog find operations by ID, for example `MM20001`.

- Give an operation a name up to 16 characters. The datum can be Standard, A or B where the tool supports a choice. **Set Part Origin to Start Point** moves the coordinate origin.
- For each axis choose **Absolute**, **From Nearest Vertical/Horizontal Edge**, **Centered**, **From Reference Operation** or **From Alternate Operation**. For dragged operations, **Endpoint** switches to end-point editing and **From Start Point** lets the end keep a fixed distance from the operation's start. Values can be signed.
- **Universal** coordinates are the part axes. **Local** coordinates turn with the referenced operation at the start, or with the operation's own frame for its end point. A Local start requires both dimensions to reference the same operation. Use a Universal end when the endpoints should determine the heading and a Local end when the heading should carry the end along. **Polar** uses angle and distance, including in a rotated local frame.
- **Properties** changes tool size and rotation, swaps endpoints, and for brakes sets angle, reverse, hem and bend compensation. A size change can affect other operations using that same tool record. Check the usage count before changing it. **Use Default Bend Compensation** uses the material default. Clear it and choose the field to control with a K-factor (labelled **Neutral Radius**), Bend Deduction or Bend Allowance.
- **Pattern** edits count and/or spacing for an operation that supports a pattern. **Offset** chooses how a bend's dimension starts from the centerline, inside edge or outside edge. **Reference** controls which point or bend offset of the reference operation is used.

### Marking, dragging and stock references

Use **Edit > Mark Reference** or right-click a hovered operation that is highlighted and unselected. Mark it Primary (red) or Alternate (blue). Then select the operation you want to move and choose the marked operation as a reference in Modify. **Clear References** clears the temporary marks. Those marks are separate from the actual dimensions and references already attached to operations.

For mouse assignment, select the operation and drag a dimension by the larger arrowhead. The pointer jumps to its current witness line. Drag along the measurement axis to a highlighted edge or operation and release. Polar dimensions can be dragged across the plane. Use an edge-on view along a bend axis when choosing a bend face. On a folded part the default bend reference is the outside theoretical sharp corner. When flat, the drop uses the centerline. To choose the inner corner, target the adjoining inside face or set the offset explicitly. **Shift** while dragging a bend dimension switches its axis to the other adjoining face. The beta release notes say drag-and-drop centering and references to an operation's center were incomplete.

A theoretical sharp corner is the intersection of the extended adjoining faces, independent of radius. MetalMan uses that point for inside/outside dimensions when the bend angle is not 90°. The distance from the bend line therefore changes when the angle or radius changes, even if the measured dimension stays fixed.

To reference the blank itself, click the stock away from an operation and drag one of its length or width dimensions to an operation, or select **Select Stock** from the basic context menu. Or retain an operation's current reference by holding **Ctrl** before dragging a second dimension reference, or by using **Hold Current Reference** in Modify. Accept the confirmation and check the dimension of the blank. This creates a stock reference so that the starting sheet resizes to satisfy both dimensions. To make a U-channel adaptable, reference each flange to its outside bend and the corresponding blank edge, then hold one reference while defining the distance between bends. Check that a change in thickness changes the blank size as expected. Enter a new starting dimension in Stock Redefinition to clear its stock reference. Avoid circular dependencies between the blank and bend locations.

### Selection, sequence and contextual commands

Ctrl-click to add or remove individual operations. Drag a marquee around entire operations to select a group. **Cut** and **Copy** work on the operations. **Paste** attaches their combined outline to the cursor for placement on the same or another part. Rotate it before placing if needed. **Delete** removes the selected operations. If other operations reference them, MetalMan warns those references are cleared and Undo cannot restore them. Keep a separate saved copy in an edition that saves.

**Edit > Sequence** lets you find an ID, select it in the part, reorder operations or disable them individually. Disabled operations retain their positions and can still be referenced, while their cuts or bends are skipped in a rebuild. **Construct > Operation Filters** works by machine category for the whole rebuild and report or Shop Pattern. For example, suppress brakes to work in the flat, then enable them again. For a lasting change in how the part is manufactured, edit the sequence.

| Right-click target in Modify mode | Commands |
| --- | --- |
| Blank area | Cut, Copy, Paste, Delete, Clear References, Edit Sequence and Select Stock. Selection and clipboard state control availability. |
| Hovered, unselected operation | Mark Primary Reference, Alternate Reference, or Clear References. |
| Selected operation's start marker | Polar Coordinates, Local Frame, Origin, Center Operation (length or width), Bend Offset (none, inside or outside), Operation Name, Pattern, Datum and Properties. Applicability depends on the operation. |
| Selected operation's end marker | Polar Coordinates, Local Frame or Swap With Startpoint. Swapping also rotates the tool 180°, which changes the side lifted for a bend. |
| Tool or paste outline attached | Rotate it by the major increment, or the minor increment with Ctrl. |

## Menus and shortcuts

| Menu | Commands |
| --- | --- |
| **File** | **New** (Ctrl+N), **Open** (Ctrl+O), **Close** the active window or design, **Save** (Ctrl+S), **Save As**, **Export** (2-D View, 3-D Wireframe, Solid Model), **Links** (grey in the evaluation), **Page Setup**, **Print** (Ctrl+P), **Print Setup**, **Exit**, and the recent files. Click a recent filename to open it. |
| **Edit** | **Undo** (Ctrl+Z), **Redo** (Ctrl+A), **Cut** (Ctrl+X), **Copy** (Ctrl+C), **Paste** (Ctrl+V), **Delete**, **Find Operation** (Alt+F3), **Modify Operation** (Ctrl+M), **Sequence**, **Mark Reference**, **Stock**, **Document Info**. Document Info holds title (up to 19 characters), description (up to 127), series, number, sheet size, revision, approvals and **Notes**. Use Previous/Next in Notes to move between entries. Notes saved as defaults appear on new parts. To clear the default set, Help says to start a new design, remove all notes, then mark a blank note as the default. |
| **View** | **Isometric-3D** (Ctrl+I), **Top** (Ctrl+T), **Front** (Ctrl+F), **Right** (Ctrl+R), **Bottom** (Ctrl+Shift+T), **Back** (Ctrl+Shift+F), **Left** (Ctrl+Shift+R), **Custom** (Ctrl+Shift+I), **Custom Viewpoint** and **Zoom**. Custom Viewpoint sets elevation −90° to +90° and rotation 0° to 360°. Use **Set to Current View**, **Apply** to preview, then **OK**. |
| **Construct** | **Select Machine** (Ctrl+Shift+B for brake, D for drill, P for punch), **Select Tool** (Ctrl+Shift+S), **Select Pattern**, **Add Operation** (Ctrl+Shift+A), **Deselect Tool**, **Unfold/Fold** (F5, labelled **Load Unfolded** with no design open), **Rebuild Now** (F6), **Watch Construction** (F7), **Single Step** (F8), **Auto Rebuild** and **Operation Filters**. With Auto Rebuild off, use Rebuild Now, Watch Construction or Single Step after a change. |
| **Options** | **Environment**, **Display**, **Directories**, **DXF Output** and **Fabricator**. See the settings below. |
| **Window** | **Cascade**, **Tile**, **QuikProto**, **QuikQuote**, **QuikSpec**, **Shop Pattern** and **Design**. A check identifies the active window. Shop Pattern and Design use the drawing window in different modes. Report windows can cover the drawing. Use Window > Design before editing geometry. |
| **Help** | **Contents**, **Search for Help On**, **Overview**, **Index** and **About MetalMan**. **F1** and dialog **Help** buttons request the WinHelp file. About identifies the executable version and license type. |

**F2** draws a zoom box, **F3** returns to the previous zoom and **F4** fits the part. **Page Up/Down** zoom in/out by the minor increment, **Ctrl+Page Up/Down** by the major one. **Arrow keys** pan, with **Ctrl** for a larger increment. The scroll bars also pan. Dragging a tool against the edge can pan automatically. Alt plus the underlined menu letter opens that menu. The status bar gives action hints on the left and tool orientation and coordinates on the right.

## Settings and shop data

| Dialog | What to set |
| --- | --- |
| **Environment** | English (inches) or metric (mm) for entries and reports, rectangular or polar coordinates, Smart Referencing, snap enabled with separate linear and angular spacing, major/minor tool rotation, nibble overlap, and whether to save window positions on exit. Smart Referencing chooses nearby references during placement. Choose session-only settings for temporary changes. |
| **Display** | Grid and grid spacing, tangent-surface lines, coordinate frame, centroid, full-screen crosshairs, line thickness, font size, initial view and initial fold state. Set **Watch Construction** timing, whether it runs on load, and whether to animate bends alone. **Grid** is visual and **Snap** controls the cursor. Turn on tangent lines to see where faces join. |
| **Display > Colors** | Set report text/background, design background/edges, brake/punch/drill, grid/frame, primary and alternate markers and dimension lines, edge dimensions, operation markers, centroid and selection. Ctrl-select several entries to set them together. Restore Defaults resets the standard palette. |
| **Display > Pan/Zoom** | Set scroll and page pan steps, minor and major zoom, maximum zoom-out and the fit border. **Change settings for current session** in Display and Environment keeps temporary choices. **Save Settings** promotes current choices where offered. |
| **Directories** | Set the MetalMan application path, parts, backup, shop data and fabricator locations with Windows drive paths. Usual directories are `C:\MM`, `FILES`, `FILES\BAK`, `DATA` and `FAB` below it. Check the installed settings if the program cannot find the fabricator or startup files. Keep backup and parts paths distinct. |
| **DXF Output** | Set output decimals, text height, whether to omit comments, and the name, color and inclusion of the wireframe, mesh, notes, document information and operation-target layers. It is useful to exclude comments if another reader rejects them. |
| **Fabricator** | In a full copy, choose a shop `.MMV` from the configured directory. Help describes **Configuration** opening the separate ShopEdit utility, which defines material and stock sizes, tools, machine rates and shop charges. The evaluation's Fabricator command was grey and no ShopEdit executable was installed. |

The active shop controls available tooling, stock and estimates. Help says a missing stock selection can be substituted or kept with **Use Anyway**. With a missing tool size, the choices are substitute, delete or use anyway. With a missing tool shape, the choices are delete or use anyway. A completely missing machine can make its operations disappear on reload with a different shop. Keep the original before testing substitution. The estimate does not include special-order material or tooling.

## Reports, drawing exports and print

- **QuikSpec** shows mass, volume, limits, outer dimensions, stock origin, centroid and material values for the current flat or folded state. Opening the window wrote `MECHRPT.TXT` in `C:\MM`.
- **QuikQuote** shows stock, machine and finishing costs and times from the active fabricator. The installed example used quantity columns 1, 10, 100 and 500. Opening it wrote `COSTRPT.TXT`. These figures come from the supplied example shop data.
- **QuikProto** is intended to list stock, operation order, tool IDs, positions, rotation, brake angles and individual hits. It opens `OPRPT.TXT` for output. On the new punched flange the evaluation wrote the report header and stock section, then Wine reported a page fault at the first machine. The partial output is identified in the drawing record.
- **Shop Pattern** is flat Top with tool references, strikes and bend angle/direction. Match its P, D and B labels to QuikProto. It follows active filters. Whether opened by Window or viewed via Design, the active window determines what prints.
- **File > Export > 2-D View** is the current projection as DXF. Choose the required top, front, side or other view first. **3-D Wireframe** exports wireframe coordinates independently of viewing direction. Fold state and filters affect what is built for export. **Solid Model** writes `.MMS` for third-party translators, as described by Help. This beta has a dedicated Export submenu. The older Help places all three choices in the Save As type list.
- **Page Setup** sets margins, headers/footers, scale, centering or Fit to Page. Use `&l`, `&c` and `&r` to align text. The codes `&d`, `&t`, `&p` and `&f` insert date, time, page and report name. Help says a zoom-window print is fitted to the page. **Print Setup** selects a printer, orientation, paper size and source. **Print** can send the active window to Print to File if the driver supports it. A monochrome or all-black driver setting helps when thin coloured lines vanish. After installing a private Wine PostScript printer on the FILE: port, Print Setup and Page Setup opened with the printer available. Print and Ctrl+P still returned without a print dialog or output on the original flange.

`README.WRI` describes backups of edited parts under the same name in the configured backup folder and a separate crash-recovery copy under Windows TEMP, updated on successful edits and deleted on normal close. No fresh native backup or recovery file was found for the untitled evaluation parts. Full-copy users should still verify a saved part by closing it, restarting and opening the `.MMO`.

## Documentation and test coverage

The installation's `METALMAN.HLP` supplied the command descriptions, tool catalogue, shop configuration and output options. `README.WRI`, **MetalMan Version 2 Operation Notes**, supplied the beta changes for on-screen dimensioning, mouse contexts, stock references, sequences and backups. Its text can be read from a Microsoft Write-capable editor. If WinHelp does not open in your Wine setup, an offline WinHelp viewer or a local HelpDeco extraction can be used. This guide summarizes those documents independently of the WinHelp viewer.

Hands-on checks used original blank stock, single round punch, angled brake, angle edit, Undo, folded/isometric and flattened Shop Pattern, report windows and the file commands. Advanced referencing, printing settings, other tool families and export parameters above draw on the bundled documentation where no direct result is given. File-layout claims come from the installed `.MMO`, `.MMV` and `.DXF` files and comparison of all 65 bends in 15 supplied parts with the values shown in Properties.
