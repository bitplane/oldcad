# Using Drafix Windows CAD 1.00 (Windows 2.x, 1989)

[![A mud scraper that lifts out of a doorstep](pictures/drafix.png)](https://youtu.be/3AD9FIg71Kc)

Drafix Windows CAD is a 2D drafting program from Foresight Resources Corporation. Version 1.00 identifies itself as October 1989 and credits portions to Micrografx and Microsoft. It uses real-world coordinates, named layers, dimension entities, reusable symbols, and drawing attributes that can be exported as a table.

Two packages turn up under nearly identical names. The **1990 self-running demo** contains DEMO.BAT and FXSHOW.EXE and presents a show from DOS. The **1.00 Windows editor** comes on Setup, Utilities and Symbols disks. CAD.EXE creates, edits and saves drawings from inside Windows. This guide covers the editor and gives the slideshow controls at the end. [Drafix 1.x distribution](https://winworldpc.com/product/drafix/10-win) · [1990 demonstration disk](https://forum.winworldpc.com/discussion/14243/offer-drafix-windows-cad-demo-year-1990)

There's a [film of drawing a mud scraper that lifts out of a doorstep](https://youtu.be/3AD9FIg71Kc) in it.

## Install and start

1. Set up DOS and 16-bit Windows with VGA and a two-button mouse. The installer asks for Windows/286 or Windows/386 2.1 or later. It also runs in Windows 3.0. In DOSBox-X, Windows/286 2.11 needs MS-DOS booted from a system disk.
2. At the DOS prompt on the Setup disk, run **SETUP**. Answer **Y** when asked whether Windows is installed. Check the path to WIN.INI, usually **C:\WINDOWS**, the source drive, usually **A:**, and the destination, usually **C:\CAD**. The installer offers A, B and C to correct those three settings.
3. Press Enter to start and confirm with **Y**. Insert **Utilities**, then **Symbols**, and advance with a key after each swap. With a mounted host directory, you can extract the files from all three disks to that directory, mount it as A, and press Enter at both disk prompts. The installer checks for a file from each disk.
4. Start Windows and run **C:\CAD\CAD.EXE** through **File → Run** in Program Manager. From DOS, change to C:\CAD and run **C:\WINDOWS\WIN /S CAD.EXE** to start under Windows 3.0 Standard mode. Click in the drawing area to dismiss the startup About panel.

CADSETUP.INI in the Windows directory records the installation location. The Drafix Windows CAD section of WIN.INI sets **DwgDir**, **MacroDir** and **SymbolDir**. Keep the installed files from all three disks. DRAFIX.FON supplies the CAD fonts, and the tutorial drawings, macros and symbol libraries are in DWG, MACRO and SYM.

Under DOSBox-X, capture the mouse with Ctrl+F10 if Windows has the standard PS/2 driver and the pointer stays still. Another option is the Windows 3.0 DOSBox-X Mouse Pointer Integration driver, with **integration device=true** under **[cpu]**. Use an installed Windows printer driver for hard copy. The supplied Drafix README.TXT identifies a serial hardware-handshaking problem with the September 7, 1988 Windows 2.10 COMM.DRV, relevant to serial plotters. [DOSBox-X Windows 3.0 installation and mouse setup](https://github.com/joncampbell123/dosbox-x/wiki/Guide%3AInstalling-Windows-3.0/69c79b591151683aab28db5e0e807e4e4f2a1feb)

## Screen and controls

- **File**, **Edit→**, **Draw→**, **View**, **Inquire** and **Help** are the main menus. The name immediately after **Edit→** is the current edit submenu, initially **Move**. The name after **Draw→** is the current drawing submenu, initially **Line**. Choosing a group changes that submenu and usually opens it immediately. Pick a method from the submenu to start. You can reopen the current submenu directly.
- **Left click** selects a command, accepts a point or picks an entity. **Right click** cancels or finishes a running command. When idle it recalls the last command shown in the right-hand prompt. Check the two mouse prompts on the bottom row before clicking again. After you have enough vertices for a path, right click to finish it.
- The **Action Line** is the top row of controls below the drawing area. It contains **P/D**, pen color, style and width, the current drawing tool's characteristics, layer, snap mode, movement lock, distance method and angle method. **P** opens pick lists and **D** opens dialogs. Use **D** for layer administration. In **P** mode with just one layer the layer button reports that the list has fewer than two entries.
- The small boxes beside color, style and width take those properties from the current layer independently. Set the layer defaults and check the displayed swatches. The characteristics control changes with the drawing tool. It displays the font for Text or the symbol name for Object.
- The **Message Line** reports progress, warnings and errors. It also has **Redraw**, **In**, **Out** and **OOPS!**. Red messages can require Space to dismiss. OOPS removes the last newly drawn entity and can reverse Edge or Corner trimming immediately afterward. **Edit→ → Undo** restores entities removed using **Erase → Last**, **Entity** or **Selection**.
- The **Data Line** shows both mouse-button prompts and the coordinate readout, or Dial. During keyboard entry it becomes an input field. Under Windows 3.0 the inline field can drop the last character when you press Enter. Append a space after text or a macro filename. If an exact coordinate behaves unexpectedly, check the Dial and try a trailing space. Ordinary file dialogs take the filename as typed.

### Draw and save a first line

1. Choose **File → New**. The initial view has a dotted grid, an X/Y origin marker and **Grid-Point** snap.
2. Choose **Draw→ → Line → Single**, or **Line → Single** if Line is already on the bar. Move the pointer over the drawing and look for **Pick Pt**. Pick the first point, move to see the preview, and pick the second. Right click to end the command when asked for the next point.
3. Pick **View → Extents Active** to fit the drawing. A small drawing can fill the viewport after opening. **View → Limits** fits the configured drawing limits.
4. Choose **File → Save As**, select **CAD**, and type a DOS filename such as **FIRST.CAD**. Reopen through **File → Open**. A full DOS path works too. When saving outside DwgDir, use **Save As** with the full path and check the directory in the dialog. Later file operations can return to the default directory even after opening a full path.

### Snap, coordinates, locks and views

In a point prompt, use the shortcut or the Action Line snap menu. **Inquire → Coordinate** reports the accepted snapped coordinate. The Dial can reflect the current pointer position.

| Key | Point mode |
|---|---|
| G | Grid-Point, nearest grid lock position |
| E, O, M | Endpoint, nearest point on an entity, midpoint |
| I | Intersection of two lines, arcs or circles |
| L | Perpendicular to a picked line from the last point |
| C, T, Q | Circle or arc center, tangent from the current point, quadrant |
| S | Snap Off, use pointer position |
| A | Absolute X,Y, for example 2,1.5 |
| R | Relative dX,dY from the last point |
| P | Polar distance,angle from the last point |

The movement lock is separate. **U** unlocks, **V** locks vertical, **H** locks horizontal, **B** offers either vertical or horizontal, and **N** uses the normal to the preceding line. Distance offers **Keyboard**, **Entity**, and **2 Point**. Angle adds **3 Point**. These controls let a method reuse an existing length or get an angle from picked geometry. When idle, **=** prompts for an expression. The setup dialogs distinguish drawing measurements, display units, annotation scale and print scale. Draw at full model size.

Scroll bars pan. Their divider handles let you split the display into views of one drawing. The green scroll arrow identifies the active viewport. Use **Redraw All** or **Extents All** to affect every viewport. After resizing the window, use Redraw if part of the previous view remains.

## File menu

| Command | What it does |
|---|---|
| New | Starts a fresh drawing with defaults. Open a prepared blank template when you want its layers, units and limits, then use Save As. |
| Open | Opens CAD, POR or DXF. Select the type first. Type a DOS path or double-click a file. Double-click directory entries or **[..]** to navigate. |
| Merge | Reads another drawing into the current one with position, scale and rotation. Existing layers, fields and symbols win name collisions. Current general settings are retained. |
| Save | Writes the drawing in native CAD form. For a new drawing or a named copy, use Save As. |
| Save As | Writes CAD, POR or DXF. Choose the format before typing the name because the selection changes the extension. |
| Page Setup | Prints Extent, Limits, Current View, or a saved view. Set margins. Output by Scale uses paper units to real size, by Size fits to a sheet, and by Pages tiles across sheets. |
| Print | Sends the view or area chosen in Page Setup to the Windows printer or plotter. Windows handles spooling. |
| Printer Setup | Selects a Windows device and opens its driver settings. Install missing devices from Windows Control Panel. |
| Exit | Closes Drafix. The window control box and Alt+F4 also offer Close. |

**CAD** preserves the program's drawing structure. **POR** is text interchange for Drafix CAD systems. **DXF** exchanges drawing geometry with other CAD programs. Keep a CAD copy for continued work because exchange formats can lose tool-specific data. Version 1.00 writes native CAD format number 100. It opened the revision-80 drawing DEMOHOUS.CAD and the revision-100 drawing TUT5.CAD from its own disks. It rejected an AutoSketch-era revision-300 CAD file. **SLB** opens through **Draw→ → Object → Library Selection** with its own file dialog.

## Draw menu

Choose the group, then the method. Read the bottom prompt for the next input.

| Group | Methods and setup |
|---|---|
| PointMarker | **Pt** inserts the current marker at a point. **Align - Entity** aligns to an entity, and **Align - End Point** aligns at an endpoint. **Setup** chooses marker, size and angle. |
| Line | **Single** takes two endpoints and repeats. **Double** sets spacing and offset for parallel lines. **Tangent To**, **Parallel To**, **Perpendicular To**, **Offset From** and **Angle From** use an existing reference. |
| Polyline | **Single** joins successive points into one open entity. **Parallel To** and **Offset From** follow existing geometry. **Sketch** samples a dragged path. Delete removes the last input point before you finish. |
| Arc | **3 Pts (start, mid, end)** and **3 Pts (start, end, mid)** take points in the listed order. **Center & 2 Pts**, **2 Pts & Center**, and **2 Pts & Angle** use the indicated construction data. **Parallel To** and **Offset From** derive another arc from a reference. |
| Circle | **Center Pt, Side Pt** picks center and circumference, **Side Pt, Center Pt** reverses the order, and **Center & Radius** takes a radius. **3 Pts** fits three circumference points, **2 Pts** uses diameter ends, and **Parallel To** and **Offset From** use an existing circle. |
| Text | **Start Pt** takes text in the Data Line, then asks for the insertion point. **2 Pt Align** uses two picks for alignment. **Setup** controls font, height, angle, aspect and justification. Double-click the inline field for multiline text. |
| Polygon | **Rectangle** takes opposite corners. Regular shapes offer **Center, Edge**, **Edge, Center**, **Edge, Opposite**, **Edge, Adjacent**, and **Center, Radius**. **Irregular Polygon** takes successive vertices. **Ellipse - Normal** and **Ellipse - Slant** generate polygonal ellipses. **Setup** controls side count, inscribed/circumscribed construction and ellipse segments. **Pattern Fill** sets the fill for new polygons. |
| Curve | **Fitted - Open/Closed** and **Spline - Open/Closed** collect control points. Fitted curves pass through the points. Spline points influence the shape. End entry with right click. **Setup** controls segmentation. **View → Setup → Control Pts** shows the inputs. |
| Object | **List Selection** chooses a definition in the drawing, **Drawing Selection** picks an existing occurrence, and **Library Selection** reads an SLB. Then explicitly choose **Pt** or **2 Pt - Align** to insert. **Setup** controls angle and horizontal and vertical scales. |
| Dimension | **Horizontal**, **Vertical**, **Rotated**, and **Aligned** use the indicated directions. **Angular**, **Radius**, **Diameter**, **Ordinate**, and **Centerline** ask for appropriate points or geometry. **Setup** controls single, continuous or baseline annotation, tolerances, font, prefixes, suffixes and other annotation settings. |
| Setup | Sets the plus/minus rotation increment for point markers, objects and regular polygons drawn by center and radius. Offers additional ways to enter the angle. |

### Layers, fills, text and dimensions

- **Layers.** Put the Action Line in **D** mode, click the layer button, then **Create Layer**. Type a name, select a state, enter an optional description, and use **Set Defaults** for color, style and width. **Current** receives new entities. **Active** is visible and editable, **Background** is visible and protected from editing, and **Masked** hides the layer. **Edit→ → Attribute → Layer** moves selected entities between layers.
- **Fill an existing rectangle.** Choose **Edit→ → Attribute → Pattern Fill**, identify the polygon in Selection and press **Change Fill**. If it is the only entity, **All** selects it. Choose **No FillPattern**, **Solid Color Fill**, or **Pattern Fill** and select a color or pattern. **Hatch Values** controls spacing and angle. The fill belongs to the polygon.
- **Label a part.** Choose **Draw→ → Text → Setup** to set the font and height. Choose **Start Pt**, enter the label, then pick its base point. Text uses built-in CAD lettering and a thin solid stroke. If it appears as a box, zoom in or check the fast-view options.
- **Dimension a rectangle.** Choose **Draw→ → Dimension → Horizontal**, pick two reference corners, then place the dimension line away from the part. Use endpoint snap for exact reference points. The dimension is stored as an entity. Editing or stretching it or changing display units can update the measured text. Adjust text height or zoom if the measurement is too small to read.
- **Create a symbol and reuse it.** Choose **Edit→ → Symbol → Create**. Select the entities, click **Create**, supply a name and choose **Save in Library** if you want an SLB. Type a new library filename and confirm creation if needed. Pick the base point when prompted. In another drawing, choose **Draw→ → Object → Library Selection**, select the SLB, select the symbol and confirm its preview. Choose **Pt** and click the insertion point. The new object references the symbol definition. **Edit→ → Object → Replace** swaps one or all occurrences. **Edit→ → Symbol → Save In Lib** copies an existing definition to a library.

## Edit menu

The **Selection** dialog offers **Entity**, **Region**, **Layer**, **Entity-Type**, **Color** and **Database**, plus **All** and **Same**. Under Region, choose totally or partially inside or outside. **And**, **Or**, **And Not** and **Or Not** combine criteria. **Preview** highlights the set. The button named for the operation, such as **Create**, **Change Fill**, or **Export DB**, applies it. **Setup** controls which entity types the picker can hit.

| Group | Methods and setup |
|---|---|
| Undo | Restores entities erased by Last, Entity or Selection. Use OOPS for the last newly drawn entity. |
| Erase | **Last**, **Entity**, **Selection**, **All**. **All** empties geometry while retaining definitions and drawing settings, and cannot be undone. |
| Move and Copy | Both offer **Translate**, **Scale**, **Rotate**, **Stretch**, **Align**, **Mirror** and **Setup**. Translate takes from and to points. Scale takes a base point and factor or ratio of lengths. Rotate takes a center and angle. Stretch moves points in a region. Align takes an original and a new axis, each from two points. Mirror uses a two-point axis. Setup presets scale and rotation or prompts each time. The asterisk repeats a completed move/copy once and **#** asks for a repeat count. |
| PointMarker | **Change Type** changes the marker displayed by selected point-marker entities. |
| Text | **Edit Text** opens the editor on existing text. **Text Font**, **Text Height**, **Text Justification** and **Change Attributes** apply properties to selected text. |
| Dimension | **Change Attributes** revises individual settings. **Setup** controls global defaults including terminators, center marks, text position, tolerance style, leader and extension distances, and display units. |
| Object | **Replace** picks the replacement from the drawing, a list or a library, then replaces one or all occurrences. |
| Symbol | **Create** makes a definition from selected entities and a base point. **Save In Lib** writes an existing definition to SLB. |
| Trim | **Break** removes a specified gap around a picked point. **Channel** cuts sections that pass through a band defined by two picks. **Edge** trims or extends one entity against another. **Divide** splits without a gap. **Corner** joins by trimming or extending to the intersection. **Chamfer** uses a bevel, and **Fillet** a radius. **Setup** sets relevant distances and options. When picking an entity for an intersection trim, choose the side you intend to keep. |
| Convert | **Poly(gon/line)→Line**, **Poly(gon/line)→Curve**, **Arc→Curve**, **Arc→Polyline**, **Circle→Curve**, **Circle→Polygon**, **Curve→Poly(gon/line)**, **Curve→Line**, **Dimension→Entities**, **Object→Entities**. Save a CAD copy before converting an object or dimension so the original definition or annotation is still available. |
| Vertices | **Open** removes the closing connection, **Close** connects first and last points, **Bend** inserts a point in a segment, **Extend** adds at an open end, **Delete** removes a vertex, and **Move** repositions one. The left and right arrows step through segments in vertex Move/Bend. |
| Attribute | **Layer**, **Pen Color**, **Pen Style**, **Pen Width**, **Pattern Fill** change selected existing entities. Action Line settings control what is drawn next. |
| Database | **Assign Field**, **Delete Field**, **Make Visible**, **Make Invisible**, **Edit Dictionary**, **Export**, **Setup**. See below. |
| Macro | **Edit** opens the macro editor. **Run** opens the macro file chooser. |
| Setup | **Grid** sets intervals, lock, highlights and origin. **Project Info** records drawing and revision metadata. **Background Color** chooses black or white. **Limit** sets lower and upper bounds for the Limits view. **Selection Method** sets the appearance of selected entities. |

### Attributes and tables

Each drawing has a dictionary. **Edit→ → Database → Edit Dictionary → Create** defines a field name, width, precision and one of Character, Number, Length, Angle or Area. For example, create a Character field **CODE** with width 8. **Assign Field** opens Selection, then the field list, then the value box. Select the entity, choose CODE and enter **A12**. **Delete Field** removes the value from selected entities. Deleting the field from the dictionary removes it throughout the drawing. The built-in help describes assignment for all entity types except text and dimensions.

**Make Visible** and **Make Invisible** control display of the values. **Setup** controls field names, display units, and output width and precision calculation. **Inquire → DataBase** allows you to pick an entity and read its values. **Edit→ → Database → Export** uses Selection again, then offers **XLS**, **CSV** and **SDF**. The XLS file from 1.00 is an early Excel BIFF2 sheet. The text formats can contain a field/type/width preamble before the data. A simple one-column, one-value export can look identical in both.

### DGL macros and the editors

Drafix Graphics Language uses C-like statements, braces and functions for geometry, prompts and menus. Find working examples in MACRO after installing the Symbols disk. STAIR.DGL asks for tread and riser sizes and two endpoints, CIR2CIR.DGL constructs a circle against selected circles, and ROOTMENU.DGL builds a Design menu that calls other macros. Charles L. Atwood is credited in the example files.

From the drawing, run an existing DGL file through **Edit→ → Macro → Run**, or type **@** while idle, enter the name from the configured macro folder, and press Enter. In Windows 3.0, add a trailing space after the name to preserve the last letter. A minimal file contains **AddLine(1.25, 2.5, 9.75, 6.0);** on a line by itself.

The Macro Editor has **File → New, Open, Save, Save As**, plus **Close** and **Execute**. Save As can write an empty file, in Windows/286 2.11 and in Windows 3.0. Use plain DOS text with CRLF line endings and the .DGL extension to author macros in another editor.

The multiline drawing Text Editor has **File → New, Open, Merge, Save, Save As**, **Edit → Cut, Copy, Paste**, and **OK/Cancel**. Its file operations work on text. In Windows 3.0 its Save As can write an empty TXT. **OK** returns the edited text to the drawing tool or selected text entity. Use the drawing window's **File → Save As → CAD** to keep the placed text, font settings and other geometry together.

## View, Inquire and Help

- **View → Redraw Active / Redraw All** refreshes the active view or every view. **Limits** fits the configured boundary, and **Extents Active / Extents All** fits actual geometry. **Last** returns to previous views. **Zoom In / Zoom Out** also appear as **In / Out** below the drawing. **Zoom Setup** chooses Box-Corner, Box-Center or Factor. Box-Corner takes two corners, Box-Center takes a center and corner, and Factor uses a fixed factor around a point.
- **View → Save / Recall** names and restores a view for later use or Page Setup. **Setup** toggles entities, grid, Dial, curve control points, text points and object base points. Fast View can replace text or symbols with boxes, replace curves with lines and suppress hatch or fill. Setup also controls selection highlighting.
- **Inquire → Entity** inspects a picked entity. **DataBase** shows its fields. **Symbol Count** reports occurrences of definitions. **Highlight** previews a set using the usual selection criteria.
- **Inquire → Coordinate, Distance, Angle, Area/Perimeter** measures a snapped point, a distance, an angle or an outlined region. Use the Action Line's distance and angle methods for entity-based or point-based input. For Area/Perimeter, pick the corners as for a polygon and finish the outline. **Disk Space** reports drive capacity, **Extents** real-world bounds, and **Totals** entity counts and memory use. **Setup** controls which entities can be picked.
- **Help → Topics** offers Commands, Keyboard and Glossary. **About** displays the version. The Windows control box offers Restore, Move, Size, Minimize, Maximize and Close. For Data Line shortcuts, keep the drawing window focused and watch the message and prompts as each command advances.

The menu lists come from the 1.00 editor. Descriptions draw on its built-in help and the disks' README and example macros. The line, arc, circle, rectangle, hatch, fitted curve, text, horizontal dimension, layer, symbol and database workflows were exercised. The built-in help refers to a separate printed Technical Reference Manual.

## The 1990 DOS slideshow

The demo disk is a 1.2 MB FAT floppy. At its DOS drive prompt type **DEMO**. The menu offers **A** or **B** to run from floppy, **C** through **G** to copy the player and show to CAD_DEMO on the corresponding drive, and **H** to exit. You can also extract the five files into a folder, mount the folder as A, and choose A. **FXSHOW DEMO** runs the player directly from the demo directory.

At the Show Partner F/X startup screen, press any key to start. **Page Down / Page Up** move through the script, **Scroll Lock** starts or stops playback, and **Esc** returns to DOS or the batch menu. The Drafix title bar, menus and drawings shown during playback are recorded frames. SHOWPART.SLB belongs to the player. This floppy has no CAD.EXE, drawing-file dialog or drawing export commands.
