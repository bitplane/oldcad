# Using AutoSketch 5.01 (Windows 95, 1998)

[![A hanging sign for a harness shop](pictures/autosketch.png)](https://youtu.be/faldx2CGGdo)

AutoSketch Release 5.01 is Autodesk's 2D drafting program for Windows 95 and NT 4.0. It uses the Drafix drawing engine. Its native drawing is an **SKF** file. Even in the AutoSketch Classic screen layout, Release 5 uses the Release 5 drawing engine and provides the same commands as the Office 97 layout.

The menu and procedure reference follows the bundled **AutoSketch Help**, including its command list and context help. Compatibility notes for older drawings also use Autodesk's **README.WRI**.

There's a [film of drawing a hanging sign for a harness shop](https://youtu.be/faldx2CGGdo) in it.

## Install and start

The March 2000 UK PC Plus SuperCD, issue 161, includes the 5.01 installer under `FULL\AUTOSKETCH` on disc B. Run `SETUP.EXE` from that folder and use the serial shown under Product Details in the disc's AutoSketch page. Keep the installer together with its `.Z`, `.EX_`, `.DLL`, `.INS`, and `.PKG` files. The product notes specify Windows 95 or NT 4.0, a 486 DX or Pentium, 41 MB free space, and 8 MB of memory, with 16 MB recommended. The PC Plus page lists Windows 98 as well. [PC Plus SuperCD AutoSketch installation page](https://discmaster.textfiles.com/view/35127/pcp161b.iso/full/auto.htm)

Start **AutoSketch** from the installed program group, or run its `SKETCH.EXE`. The disc's setup launcher is a 16-bit Windows executable, and the drawing program is 32-bit. Use an environment with support for both when installing from the original media. The regular reference and context help are WinHelp files (`SKETCH_2.HLP` and `SKETCH_1.HLP`). Start with **Help → AutoSketch Help** for instruction and **Help → Read Me** for the release notes. Autodesk suggests 1024×768 in 16-bit colour to avoid black boxes in graphic tables in Help.

The installer from a magazine cover disc also runs under Wine 11 with Win16 support, but it leaves out the Microsoft runtime `MFC42.DLL`. To add it, extract the disc's `REDIST95.Z` with an InstallShield 3 extractor and place its `MFC42.DLL` beside `SKETCH.EXE`. At startup AutoSketch checks for a Windows printer because it uses the driver to initialize the paper. Dismiss the printer warning to draft or configure a local printer driver. If Wine cannot load `DRAFIX.FON`, AutoSketch offers to disable those CAD fonts and use substitutes. [InstallShield 3 extractor](https://github.com/wfr/unshieldv3)

## Draw a first part

1. In **Start Up**, select **Start Drawing Immediately**, then **OK**. You can reach the same option from **File → New**. Use the default blank drawing while learning the tools.
2. Choose **Draw → Line → Single**. Pick two points with the left mouse button. To enter exact endpoints, press **A** when the tool asks for a point. Enter X, press **Tab**, enter Y, and press **Enter**. Enter a second pair the same way. To make a 2-inch line, use `1in`, `1in` and then `3in`, `1in`. The status bar tells you which point the tool is asking for.
3. Close the coordinate box with **Cancel** or **Esc**. Finish the line tool and use **Draw → Circle → Center, Side**. Pick the centre, then pick a point on the circumference. Use **Center, Radius** if you know the radius. Use an endpoint or grid snap when the point has to match something already drawn.
4. Back in selection mode, click the line. The **Edit Bar** shows the selected entity's relevant geometry. You can use it to set an endpoint, length or angle. The **Property Bar** shows or sets properties such as layer, colour, style and width. Selecting a group exposes shared properties.
5. Use **View → Extent** if the part is out of sight. Use **File → Save As** and choose the AutoSketch drawing format. Use **File → Close**, then **Open** to check the saved drawing.

### The page, tools and prompts

The white page represents the output sheet. You can draw beyond it. Use **Extent** to locate the model and **Page** to see the output sheet. The rulers can show actual drawing units or scaled paper units. The small control at their intersection switches between the two. You can split a drawing window into panes to work on a close-up while retaining an overview. A newly created drawing is `Drawing` followed by a number until saved.

The Standard toolbar handles file operations and views. The **All-In-One** toolbar combines groups of related drawing, editing, and snap controls. A small arrow on a button signals a toolset. Hold the button down to reveal the other tools. **View → Toolbars** can show hidden bars, select small or large buttons, create custom toolbars, or restore the **AutoSketch Classic** or **Microsoft Office 97 Compatible** arrangement. Individual bars include Arc, Arrange, Circle, Curve, Customization, Database, Dimension, Ellipse, Grid, Hyperlink, Inquire, Line, Lock, Marker, MultiView, Polygon, Polyline, Select, Symbol, Transform, Trim, View and Wizards. The **Classic** tab in the startup dialog also switches the arrangement. Switching presets replaces the current toolbar arrangement.

The **Edit Bar** changes with the active drawing tool or selection. The **Status Bar** reports prompts and the coordinate readout, called the dial. Right-click over the drawing, a selection handle, a toolbar, or an Edit Bar field for commands particular to that area. When working inside a command, check the right-click menu for **Done**, **Cancel**, or point options before committing the next pick. With no entities selected, Property Bar changes apply to new entities. To get the properties of an existing entity for further work, use the **Property Painter** or selection and the bar controls.

### Exact positions, expressions and snaps

The drawing origin measures world positions. The grid origin positions the grid and its snap lattice. The paper origin belongs to the output sheet. Moving one of these references can change displayed or entered coordinates. Choose the coordinate system in the **Enter 2D Coordinates** box rather than assuming all three origins coincide.

- **A** opens Absolute input. **R** opens Relative input measured from the last point. XY uses two offsets. Polar uses distance and angle. The advanced dialog also supports grid, paper and isometric coordinate systems. **Tools → Drawing Options → Drawing → Advanced Input Dialog** changes which coordinate controls appear. The coordinate palette stays open for repeated entry until it is dismissed or you change snap mode.
- You can mix explicit units such as `20mm` and `2.5in`. The current linear and angular units apply to bare numbers. Enter a mixed fraction with a hyphen, as in `2-1/2in`. A numeric expression starts with `=` and uses the configured units. Use the **Calculate** toolbar command or the calculator command in a numeric field for calculations. In a value field, **Ctrl+Enter** lets you supply a value by picking in the drawing where that field supports it. Older edit fields may need **Home**, then **Shift+End** to select all the existing text.
- The mouse snap modes are **Off**, **Gridpoint**, **Nearest** (on entity), **Endpoint**, **Midpoint**, **Basepoint**, **Intersection**, **Perpendicular**, **Centerpoint**, **Tangent**, and **Quadrant**. **Working Point** supplies a construction reference. A snap to the grid can be active with grid lines hidden. Press **G** for Gridpoint, **E** for Endpoint, or select the named button while entering a point. To enter an arc centre or a point on its edge, use the snap appropriate to the point the drawing tool requests.
- The **Horizontal** and **Vertical** lock modifiers constrain a single point from the previous point. **Orthogonal** and **Normal** locks persist until **U** unlocks. Normal aligns the next segment at right angles to the previous one. Snap and lock are separate controls.
- During a multi-point tool, use its right-click point options or the Edit Bar to correct the last input. The coordinate box shows the last accepted point. The visible spacing of a coarse grid can differ from the snap interval.

## File menu and setting up a drawing

| Command | Use |
| --- | --- |
| **New** | Start immediately, run a setup wizard, or choose a template. |
| **Open** | Choose the input type and file. The dialog offers preview for some formats and **Open as Read Only**. |
| **Merge** | Insert an SKF into the current drawing with an insertion origin, scale and rotation. For an exchange file, open it first and save SKF. Duplicate layer names, field names and symbol definitions use the current drawing's definitions. |
| **Close** | Close the active drawing. The program asks about unsaved edits. |
| **Save** | Write the current drawing to its assigned path. The first save opens the file dialog. |
| **Save As** | Select another file, format or folder. Keep an SKF master when exchanging a drawing. |
| **Page Setup** | Define paper size, orientation, hard margins and additional margins. Hard margins are taken from the printer driver. |
| **Print Preview**, **Print** | Inspect or print the page using the selected Windows printer or plotter. |
| **Send** | Pass the drawing to a configured Windows mail application. |
| Recent drawings, **Exit** | Reopen a named drawing or quit. |

### Templates and wizards

**Start Up** has choices for a new drawing, recent drawings, templates and screen layout. **File → New** offers the drawing choices during a session. **Create Precision Drawing** walks through basic setup. The other wizards prepare settings, symbol libraries and workspaces for particular drawings.

| Wizard family | Starting point |
| --- | --- |
| Building | Plans, construction, and related site work. Pick the scale, units and building tools before laying out walls. |
| Office Layout | Office floor plan, furniture, equipment and partition symbols. |
| Work Bench | Workshop layout and standard mechanical parts, including hardware and stock profiles. |
| Diagram | Flow chart, organizational chart, electronics, logic, network, PCB and piping presets. |
| Mechanical Part | A model or part drawing with mechanical conventions and a matching toolbar arrangement. |

The installed `Templates` folder contains ANSI, ISO, DIN, JIS, architectural and other `.SKT` sheets. Use **New → Template** to preview a template. **Use Selection as New Default** applies it to later drawings. From **Organize Templates → Add**, select an existing drawing. The option to delete existing entities creates a settings-only template. Leave it clear to keep a frame or title block. Use the Template tab to instantiate a drawing from an SKT file.

### Scale, units, grid and output

- **Tools → Drawing Options → Scale** relates full-size model measurements to the page. For example, draw a 100 mm object as 100 mm and choose 1:2 to print it at 50 mm. Use **Drawing Origin** controls to situate the coordinate origin. **File → Page Setup** changes the sheet without moving the drawing's geometry.
- **Drawing Options → Units** sets the measurement system and default length, angle, area and scalar display precision. The decimal format and displayed precision govern input defaults and labels. Calculations retain full precision. Angle formats include degrees, minutes, radians, bearing and grads. Standard angle increases counterclockwise from east in Cartesian coordinates, while compass angles start at north and increase clockwise.
- Use the **Grid** controls in **Drawing Options**, the Grid toolbar or **Edit Grid** to set origin, spacing, snap interval, display and grid type. The circular grid uses an angular spacing setting. Use the isometric orientations and axes for pictorial 2D work. Grid doubling and halving are available from the grid controls.
- Use **Print Preview** and check the printer's sheet size and margins. For scaled work, preserve the chosen scale and tile across sheets if needed. Fit-to-page is useful for a check print. **Print All Black** can override entity colours. If a drawing spans several sheets, check text crossing page boundaries.
- **Drawing Options → File** contains summary metadata, backup and autosave settings, recent-file settings, and switches for the startup and New dialogs. Use named copies before changing formats or applying bulk edits.

## Draw menu

| Toolset | Commands and how to use them |
| --- | --- |
| **Line** | **Single** picks start and end. **Multiple** makes connected individual lines. **Double** makes parallel sides at a separation. **Tangent**, **Perpendicular**, and **Angle** use an existing entity as a reference. Read the current direction and distance prompts before placing the next point. |
| **Arc** | **3 Points** uses start, a point along the arc, and end. **2 Points & Center** and **2 Points & Angle** use two endpoints and the chosen centre or angular input. Check direction in the preview. |
| **Circle** | **Center, Side** uses centre and rim. **Side, Side** uses diameter endpoints. **3 Points** uses three rim points. **Center, Radius** uses a scalar radius. **Tangent 2 Entities** uses two objects and a radius. **Tangent 3 Entities** uses three references. Pick near the intended contacts when there are several solutions. |
| **Polyline** | **Single**, **Perpendicular**, **Corner Rectangle**, and **Sketch** create connected paths, including right-angled paths and freehand traces. A polyline may contain straight or bulged segments. Set widths before or after drawing. |
| **Polygon** | **Rectangle**, **Rotated Rectangle**, **Regular: Center, Edge**, **Regular: Edge, Opposite**, **Regular: Edge, Adjacent**, **Regular: Center, Radius**, and **Irregular** create closed shapes. Regular tools use the number of sides on the Edit Bar. Pick the corners or reference points asked for by the chosen tool. |
| **Ellipse** | **Ellipse Rectangle** uses a bounding box. **Ellipse Axes** uses axes. AutoSketch Help groups these under Polygon. The native geometry for an ellipse is a poly or curve representation. |
| **Curve** | **Fitted** passes through the points you pick. **Spline** uses control points to shape the curve. The entity can be opened, closed or converted to a polyline. |
| **Marker** | **Point**, **Align On-Entity**, and **Align to Endpoint** place a point marker, optionally with an orientation from an existing entity. |
| **Text** | Place a base point, enter text, then set font, height, angle and justification. Select an existing text item and use its Edit Bar or Text Editor to modify it. Formula text can read values and fields, including in a symbol definition. |
| **Dimension** | **Horizontal**, **Vertical**, **Rotated**, **Aligned**, **Angular**, **Radius**, **Diameter**, **Centerline**, **Ordinate**, and **Leader**. Type the leader's text before you press Return, as an empty **Leader Dimension Text** box can stop Release 5.01 with "A fatal internal error". Snap to the measured geometry, then position the dimension line or label. For linear dimensions the options include single, chained and baseline dimensioning. Set font, label format, tolerance, lines and extension lines in the dimension settings. |
| **Duplicate** | **Parallel** and **Offset** create a spaced copy, using distance and side. For repeated equal placement, use the arrays under Edit → Transform. |
| **Hatch** | Apply a fill or a line pattern to a closed area. Use the Hatch tool for a boundary built from several entities. Set pattern, angle and spacing. A polygon can have its own fill through its pattern properties. Check for gaps if the hatch cannot find a boundary. |
| **Symbol** | **Explore** opens the library browser. **Change Library** opens or switches libraries. **Create** turns selected geometry into a named symbol. **Point** places the current symbol by base point. **Insert** places one in a line, polyline or polygon. |
| **Picture** | Place an image in the drawing, including a reference picture for tracing. |
| **Repeat** | **F4** repeats the last Draw command. |

### Symbols and styles

Choose a library and symbol in the **Symbol Library Bar**. If the bar is hidden, turn it on using the toolbar context menu. In **Symbol Explorer**, create or open a library, import symbol definitions, and set the active library and symbol. Libraries on the disc include architectural, office, diagram and mechanical sets. A placed symbol can be scaled and rotated. Its base point is the point used by snap, placement and many transformations.

To make a symbol, draw its components, select them, then choose **Draw → Symbol → Create**. Enter a name, pick a base point, and choose where to keep the definition. Library definitions are reusable independently of the drawing. To change existing component geometry, help describes converting a symbol instance to base entities, editing, and creating the revised definition. **Auto Explode** inserts base entities for symbols meant to be edited directly. **Symbol Explorer → Import** also takes AutoSketch 2.0/2.1 part files, using the part name and the drawing origin as the symbol's initial name and base point.

The pen property bar changes **Layer**, **Color**, **Style**, and **Width**. **Tools → Graphic Options** handles pens, palettes, patterns and dimension presentation. The installed `Properties` folder includes `Sketch.lin` line styles, `Sketch.pat` hatch patterns, `.PAL` palettes and `.SHX` resources. Closed shapes can have no fill, solid fill or a hatch. A wide polyline has a width property of its own. Use visible layers and contrast against the current paper colour to check drawing styles.

## Edit menu

| Toolset | Commands and how to use them |
| --- | --- |
| **Undo**, **Redo**, **Repeat Edit** | Undo or restore actions. The arrows beside Undo and Redo on the Standard toolbar allow multiple undo or redo operations. **F3** repeats the last editing tool. |
| **Cut**, **Copy**, **Paste**, **Paste Special** | Move or copy the current selection through the Windows clipboard. Normal paste asks for placement. Paste Special chooses among available clipboard representations. |
| **Links**, **Insert Object**, **Convert Object** | Windows OLE commands. Link to an external source or embed its object in the drawing. Edit, update, change or break links using the Links dialog. Display and editing depend on the registered Windows application for that object. |
| **Delete** | Remove the current selection. |
| **Select** | **All**, **Modify Selection**, **Clear Selection**, **Inside Polygon**, **Fence**, **Marquee**, **Irregular Marquee**, and **Clear Marquee**. Click an entity for direct selection. A rectangular sweep from left to right selects enclosed entities. A right-to-left sweep also picks crossing entities, and can select a surrounding polygon. Marquees also define a region useful for copying an image of the display. |
| **Transform** | **Rubber Stamp**, **Translate**, **Scale**, **Rotate**, **Align**, **Mirror**, **Stretch**, **Rectangular Array**, **Circular Array**. Select the source geometry first. Use the Edit Bar's copy control if you want to leave the original, and check the about point before rotating, mirroring or scaling. |
| **Trim** | **Corner**, **Round**, **Bevel**, **Edge**, **Break**, **Channel**, **Divide**, **Subdivide**, **Join**, **Alcove**, **Union**, **Intersection**, **Difference**. Pick references in the order in the status bar. Pick the side or part to keep when requested. |
| **Arrange** | **Move to Front** or **Move to Back** for overlapping entities. |
| **Explode**, **Entities** | Break compound entities into simpler ones or change entity geometry. The available Edit and Convert choices depend on the selected type. |

To move precisely, select the object, choose **Edit → Transform → Translate**, and give a from point and a to point. Drag inside its selection handles to move visually. Hold **Ctrl** while dragging to keep the source. Dragging with the right button can offer **Move Here**, **Copy Here**, and **Extrude Here**. The **about point**, shown as a dot on the selection, is the reference used by many transformations. Its context menu can move it, centre it, or restore the entity-specific point.

For trim work, **Corner** extends or cuts two entities to meet. **Round** adds a fillet, **Bevel** makes a chamfer, and **Edge** trims against a reference. **Divide** splits at a point and **Subdivide** makes equal parts. **Join** connects compatible geometry. **Union**, **Intersection**, and **Difference** combine two closed polygons as an outline, overlap, or subtraction. Check the resulting entity before further editing.

For reshaping, select the path or curve, then enter vertex editing with **Edit → Entities** or the selection context menu. Vertices can move, be aligned, inserted, or deleted. You can move a segment, set a bulge, hide an edge, open or close a poly entity, or divide a polyline at a vertex. Segment properties can differ inside a poly entity. The context **Convert** commands also expose conversions between curves, polylines, polygons, arcs and circles, plus TrueType text outlines. Extrusion constructs a pictorial view from transformed copies and connecting polygons. Convert circles, arcs, symbols, curves and text to suitable poly entities first.

## View, Inquire, Tools, Database, Window and Help

| Menu | Commands and purpose |
| --- | --- |
| **View** | **Redraw** (**Ctrl+R**) refreshes the screen. **Zoom In** (**Ctrl+I**), **Zoom Out**, and **Pan** move the view. **Last** (**Ctrl+L**) and **Next** step between views. **Selection** (**Ctrl+D**), **Page** (**Ctrl+G**), and **Extent** (**Ctrl+E**) frame selected entities, the output sheet, or the drawing extents. **Save** and **Recall** store and recall views. **Toolbars** selects the toolbar arrangement. **Options** controls screen appearance, display details, rulers, scroll bars, ToolTips and similar aids. |
| **Inquire** | **Entity Properties**, **Symbol Count**, **Selection Properties**, and **Drawing Properties** report what is in the file. **Coordinate**, **Distance**, **Angle**, and **Area/Perimeter** measure a point, separation, angle, or outline. Use snaps when making inquiry picks. |
| **Tools** | **Graphic Options**, **Drawing Options**, **Customize Commands**, **Network**, and **Tablet → Register / Tracing Mode**. Use Customize Commands to assign keyboard shortcuts. Network controls are for shared multi-user installations. Tablet registration calibrates a tracing tablet for input. |
| **Database** | **Options**, **Assign Field**, **Edit Entity Fields**, **Delete Field**, **Make Visible**, **Make Invisible**, **Export**, and **Report**. See the workflow below. |
| **Window** | **New Window** opens another view of the active drawing. **Tile Horizontally**, **Tile Vertically**, **Cascade**, and **Arrange Icons** manage windows. **Close All** closes the drawings, prompting for unsaved changes. The bottom of the menu switches to a named open drawing. |
| **Help** | **AutoSketch Help**, **Tip of the Day**, **Read Me**, **Office Compatible**, **About AutoSketch**, and context-sensitive help. Help's **Command Names** topic maps toolbar commands to menus and lists commands accessible through toolbar or keyboard customization. |

### Layers, fields, hyperlinks and tracing

Create named layers in the layer controls and choose a current layer before drawing. Select existing entities and choose their new layer on the Property Bar to move them. Use layer visibility to simplify a crowded drawing and protect layers before making broad edits. View and inquiry tools are also useful when checking a drawing opened read-only.

For schedules and inventories, define fields under **Database → Options** and use **Assign Field** on the entities to store values. **Edit Entity Fields** updates values. Fields can be shown on the drawing or included in a report. The **Report** command selects what to include and how to organize it. **Export** writes data for another application. Symbol definitions can supply default field values when placed, and a formula text item can display values from its symbol. A drawing can also carry hyperlinks. Use the hyperlink edit and browse controls to assign or test them. Local paths depend on where the drawing will be opened.

For tracing, use **Draw → Picture** to place a scanned reference, set a known scale from measured points and draw on a separate layer. For a supported physical tablet use **Tools → Tablet → Register** and check the scale from known points. **Tracing Mode** reserves the tablet for point input and cancellation. Work menus and tools from the keyboard or mouse as described in Help.

## Drawing files and conversion

Use **File → Open → Files of Type** or **File → Save As → Files of Type** to pick the converter. Select the DXF release from the list explicitly. The native **SKF** holds AutoSketch properties, entities, definitions, and drawing settings. Use **Inches** in the **Linear Scale Factor** dialog when reading an exchange file whose drawing coordinates are in inches.

| Format | Use and limits |
| --- | --- |
| AutoSketch **SKF** | Release 5 native drawing. Keep this for continuing work and retaining drawing settings. |
| AutoSketch **SKT** | Drawing template. Use the Template page and Organize Templates. |
| AutoCAD **DXF** | Open lists **Drawing Interchange**. Save As lists **AutoCAD R12/LT2 DXF** and **AutoCAD R14/LT97 DXF**. Help describes reading through R14/LT97. Opening an R12 file that AutoSketch wrote itself can fail with `XMFLIB : 7 Invalid message number 305:22`, so use R14 for files that have to come back. Other programs read the R12 file. |
| AutoCAD **DWG** | Save As writes **AutoCAD R14/LT97 DWG**. Help refers to DWG imports, but the 5.01 Open dialog has no DWG filter. |
| Drafix CAD **CAD** | The 5.01 dialogs list Drafix CAD as both input and output. |
| Drafix Port **POR** | Imports and exports. Export reduces dimensions to component geometry. |
| HP plot files **PLT**, **PRN** | Imports selections of HP-GL and HP-GL/2 onto one layer at an assumed 1:1. To create one, install and select a compatible Windows plotter driver and print to a file. |
| AutoCAD Drawing Web Format **DWF** | Export only. The writer produces WHIP DWF V00.30. Some width and curve information is reduced. Autodesk supplied the WHIP! viewer for period browsers. |
| Windows **WMF** | Placeable Windows Metafile. Both dialogs list it. Under Wine, Open doesn't give a new drawing window for one. WMF uses integer coordinates and simplifies symbols, dimensions and markers to graphics on export. |
| AutoSketch Classic **SKD** | Reads Windows 2.0 and 2.1 drawings with version 12 or 13 databases. Earlier DOS drawings must be opened and resaved in AutoSketch 2.1 before importing into 5.01. |
| Symbol **SLB**, settings **STN**, drawing styles **PAL/LIN/PAT** | Open with the corresponding library, application setup or graphic controls. The supplied `.STN` files supply wizard environments. |

The AutoCAD converters discard unsupported 3D geometry, external references, extra application data, elevations and extrusion properties. Autodesk recommends simple alphanumeric layer, field and symbol names for drawings headed to AutoCAD. Dimensions and hatch fills may come back as groups of simpler geometry. Check units and geometry after every import. Older SKD drawings use metres internally, while Release 5 stores linear geometry in inches. The SKD filter maps older font and hatch styles and may turn complex ellipses, curves or wide entities into simpler geometry. The imported drawing may be auto-fitted to the page. Check its actual dimensions using **Inquire → Distance** and adjust the output scale if needed.

### If a drawing looks wrong

- Use **View → Extent** to recover geometry displaced from the visible sheet, and **View → Page** to check its intended output position.
- If nothing draws where clicked, check the status-bar prompt, selected snap mode and locks. Try a grid snap or explicit XY input. A precision snap can reject a pick where it finds no matching entity.
- If a symbol is placed far from the pointer, check the definition's base point. To repair an imported part, place it, explode to components, and create a new symbol with a new base point.
- If the plot differs from the drawing, check the page scale, printable margins, printer properties and whether the output uses **Print All Black**. Review it in Print Preview.
- If an older drawing gives an error or has no preview, verify the exact format and originating version. The absence of a preview alone is inconclusive. Keep the original when resaving through an intermediate version.
