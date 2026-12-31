# Using DeltaCad 2.4 (Windows, 1997)

[![A boat shuttle for a hand loom](pictures/deltacad.png)](https://youtu.be/XYRnHeteWmY)

DeltaCad from Midnight Software, Inc. is a 2D drafting program for Windows 3.1 with Win32s, Windows 95 and Windows NT. This guide covers the August 1997 release. Its editable drawings are `.DC` files, its symbol libraries are `.SYM`, and it exchanges drawings using `.DXF`.

The command sequences below use the menus in 2.4 and the bundled `DELTACAD.HLP`, which its README describes as the text of the printed manual except for the tutorial. The descriptions of legacy printer drivers and Windows 3.1 recovery come from the bundled documentation.

There's a [film of drawing a boat shuttle for a hand loom](https://youtu.be/XYRnHeteWmY) in it.

## Install and start

Extract the distribution archive and run `SETUP.EXE`. Under Windows 3.1 use **File → Run** in Program Manager. The installer can add Win32s and may ask to restart Windows. Windows 95 and NT run the editor directly. The usual installation directory is `C:\DELTACAD`. Start `DELTACAD.EXE` from that directory so the program can find its templates, libraries and help.

Under Wine 11, use a separate WoW64 prefix. Set its Windows version to Windows 3.1 for the 16-bit installer. After continuing through the installation and accepting its restart, set the version to Windows 95 for the 32-bit editor. The installer gave a directory-creation error with Wine's default Windows version.

The August package has a 90-day shareware reminder. Press Enter to dismiss the startup message. Drawing, saving, import and export worked during the evaluation. **Help → Register** opens the old registration form, **Shareware** explains the evaluation, and **About DeltaCad** identifies the build. An authorization-code prompt is for registration. The tests used the editor without entering a code.

## Read the screen and enter coordinates

The toolbar under the menus has **Select**, **Edit**, **View**, **Point**, **Line**, **Circle**, **Shapes**, **Text** and **Dimension** tabs. Each tab has its own buttons and settings. Hover over a button for its name. The instruction at the bottom tells you what to pick or type next. The lower-left data entry line receives typing while you draw. The remaining status controls show coordinate readout, view scale, five bookmarks and snapping. **View → Toolbar** and **Statusbar** toggle those bars.

- Click in the drawing or type a pair such as `1.25,-0.5` and press Enter. You can draw at exact coordinates without clicking the canvas.
- **Offset** in the data entry line means that the pair is measured from the preceding point. **F2** toggles between absolute and relative input when the tool is asking for a coordinate pair. Check the indicator at every step. The first point of a new line usually starts in absolute mode and the second defaults to Offset. The status coordinates under the cursor also become relative at that step.
- A value shown at the end of a prompt is usually available by pressing Enter with the entry line empty. Right-clicking inside the drawing also acts like Enter for these prompts. For tools such as Polygon that ask for successive points, Enter at the final empty prompt finishes the object. Escape cancels an unfinished step.
- Angles are measured in degrees, counterclockwise from the positive X axis. Enter a minus sign for a clockwise angle. The help specifies a working range of −100,000 to +100,000 per axis and resolution of 0.0001 drawing units.
- The entry line evaluates arithmetic such as `3/8` or `2+1/4`. Feet and inches use apostrophe and quotation marks, so `2'5"` enters 29 inches and `1'3 1/2"` enters 15.5. Ordinary fields in dialog boxes accept values directly. The extended character keyboard is **F12** or **View → Extended Keyboard**.
- **Delete** edits the entry when there is text in the entry line. With the entry empty, its drawing action depends on the active toolbar. **Ctrl+Z** toggles the last operation, so pressing it again reapplies that operation.

The entry line supports parentheses and the power operators `^` and `**`. The help lists `sqrt`, `sqr`, `ln`, `invln`, `log` and `invlog`. Use `sin`, `cos`, `tan`, `arcsin`, `arccos` and `arctan` for degree-based trigonometry. For example, `sin(30)` gives 0.5. The `dtr` and `rtd` functions convert degrees and radians.

### Snapping and picking

**View → Snap to Nearest Point**, **Snap to Grid** and **Snap Off** are also available from the status indicator. **Ctrl+M** cycles them. In the first two modes, a small crosshair identifies the point a click will use. With object snap on, the center and midpoint switches on the status bar give you one pick at a circle or arc center, or at a line midpoint, respectively. Turn the switch on again for another such pick. **View → Grid** sets the spacing and base of the current grid. **Options → Options → Grid** sets the startup grid and snap mode.

When a command asks for an existing object, move the pointer until the object highlights and then click. For a line end, the half of the line you click can determine the result. These picks are distinct from entering a new coordinate. You can usually visit the **View** tab mid-command to zoom or scroll and then resume drawing.

## Files and templates

| File menu | Use |
| --- | --- |
| **New** | Choose a template and drawing scale. Use Default for a blank drawing. Temporary sheets are named Sheet1, Sheet2, and so on until saved. |
| **Open** | Choose a drawing or DXF, or type its full path. Coordinates above about 21,474 units come out wrong when a DXF is imported. A DXF extension invokes the importer. Other extensions are treated as native drawing files. |
| **Symbols** (Ctrl+Y) | Browse and paste symbols or maintain a library. See [Symbol libraries](#symbol-libraries). |
| **Close** (Ctrl+F4) | Close the active drawing window. Confirm whether to save a modified drawing. |
| **Save** (Ctrl+S) | Save the active drawing. A new drawing opens the Save As dialog. |
| **Save As** | Pick the Drawing File or DXF File type and enter a filename. Confirm the additional prompt on DXF export. |
| **Delete File** | Choose a file to remove from disk. To erase drawing objects, use Edit instead. |
| **Print**, **Printer Setup**, **Set Print Region**, **Print Preview** | Set up and inspect hardcopy. See [Printing](#printing). |
| **Recent files**, **Exit** | The four recently used files are listed near the bottom. Exit closes DeltaCad. |

Put a saved drawing in the program's `NEW` directory to use it as a template. The installation has `DEFAULT.DC` and portrait/landscape size A templates plus sizes B through E. The program opens `NEW\DEFAULT.DC` at launch. Installed examples such as `BRACKET.DC`, `HOUSE.DC`, `OFFICE.DC` and `VALVE.DC` are in the editor directory. Work from a copy if you want to alter an example.

The native files saved by this release and the ASCII DXFs it exported were opened again in 2.4. For a DXF import the title becomes a new Sheet, so save it as DC to continue native editing. Imported geometry can differ in object structure. For example, a native rectangle becomes separate lines, an ellipse becomes a polyline, and a horizontal dimension becomes lines, arrowhead solids and text. The tested splines exported as straight chords. An Arrow-tool leader exported its label and two lines and lost its arrowhead. Groups can travel as named DXF blocks and inserts. Save a DC master before exchanging DXF. The tested native file version was 2.4.

## Draw commands

The Draw menu submenus match the tool tabs. **F6** through **F11** open Point, Line, Circle, Shape, Text and Dimension in order. Each submenu also has an **Options** entry for that tool. Set the new object's color, style and weight before placing it. Standard line patterns include solid, hidden, center, phantom, cutting, break, stitch, arrow and double arrow. A change of pattern can also select that pattern's default weight.

### Point (F6)

| Tool | Input |
| --- | --- |
| **Point** | Enter or pick the location. Pick an existing snap point and enter an offset to put a new point beside it. The help also describes picking two snap points for a midpoint, or two intersecting objects to mark their intersection. |
| **Equally Spaced** | Enter two points. Each following Enter repeats the displacement. |
| **Object Points** | Pick an object to mark its defining points, such as the two ends of a line or the ends and center of an arc. |
| **Mid Points** | Enter two endpoints and the number of equally spaced interior points. |
| **Point Options**, **Erase Temp Points** | Choose color and Permanent or Temporary before placing points. Erase Temp Points clears the temporary ones together. |

### Line (F7)

| Tool | Input |
| --- | --- |
| **Line** | First endpoint, second endpoint. The second pick can be a circle or arc to create a tangent. Continues ready for another separate line. |
| **Continued** | First point, then successive points. Enter at an empty prompt finishes the chain. |
| **Horizontal**, **Vertical** | First endpoint, then a second location or an intersecting object. To use a length, point the cursor in the desired direction and type the number. |
| **Angled** | Start, angle, then endpoint or length. Enter the angle in degrees, point the cursor along the direction or pick an existing line. A circle or arc can supply a tangent direction. |
| **Perpendicular** | Start, reference direction, and then the end. Pick a line perpendicular to the one you want to draw, or supply the reference angle. |
| **Parallel** | Pick a reference line. Indicate the side with the pointer and give the offset, or pick the new location. Enter repeats the spacing. Picking a circle or arc places a parallel tangent. |
| **Spline** | Enter the points the open curve passes through and press Enter at the empty point prompt to finish. |
| **Line Options** | Set color, pattern and Thin, Normal or Thick weight. |

### Circle (F8)

| Tool | Input |
| --- | --- |
| **Center-Radius** | Center, then a point on the circumference or a radius value. |
| **Box** | Two opposite corners of the enclosing box. |
| **Three Points** | Three points on the circumference. |
| **Tangent** | Pick three existing lines for a tangent circle. The help also lists typed center coordinates as an alternative at the later prompts. |
| **Center-Radius Arc** | Center, first radial point, then other endpoint or a sweep in degrees. Move the cursor to the side of the start that gives the intended sweep before accepting. |
| **Three Point Arc** | Start, intermediate point, end. |
| **Ellipse** | Center, angle of the first axis, then first and second radii. Enter accepts the offered angle, initially zero. An existing line can supply the axis direction. |
| **Parallelogram** | Pick three successive corners of an imagined parallelogram. The ellipse touches the four side midpoints, which is useful for an isometric view. |
| **Elliptical Arc** | Start, intermediate construction point, end. For example, give `0,0`, offset `0.75,1.25`, then offset `1.75,-0.75` for an arc ending at `(2.5,0.5)`. |
| **Circle Options** | Set color, line style and weight. **Filled** in the style list fills applicable closed shapes. |

### Shape (F9)

| Tool | Input |
| --- | --- |
| **Rectangle - Corners** | Opposite corners. With Offset active, the second pair is width and height with signs. |
| **Rectangle - Center** | Center, then a corner. In Offset mode, give half-width and half-height with signs. |
| **Parallelogram** | Three successive corners. The fourth is calculated. |
| **Triangle** | Three corners. |
| **Multi-Sided** | Center, number of sides, then one corner. The last pick sets both the radius and orientation of the regular polygon. |
| **Polygon** | Successive corners, then Enter at the empty point prompt to close the outline. |
| **Continuous Spline** | Successive points, then Enter at the empty point prompt to close the curve. |
| **Shape Options** | Set color, line style and weight. Choose **Filled** from the style list for solid fill. Use the Edit stacking commands if fills overlap. |

### Text (F10)

**Text** takes an insertion point and the text. **Multi Line** also asks for a width to the right margin before text entry. Text wraps at that margin. During entry, **Ctrl+Enter** adds a line break, and Enter accepts the text. An existing text object can supply the text when the tool is waiting for it.

In **Text Options** or the toolbar, choose an installed TrueType face, style, height and color. The alignment button sets the insertion anchor horizontally and vertically, including the baseline, and sets left, center, right or full justification. The rotation and spacing button controls angle, character spacing and line spacing. Its icon turns red if settings differ from the defaults. **Reset** on the tab restores the defaults. A special fraction in text is entered as `\(3/8)` for stacked figures with a bar, or `\(3\8)` for stacked figures without a bar.

### Dimension (F11)

| Tool | Input |
| --- | --- |
| **Horizontal**, **Vertical** | Pick the two extension origins and the text position. The second pair is normally relative to the first, and the text pair is normally relative to the second. The measurement follows the chosen axis. |
| **Angled** | Two extension origins, the dimension-line angle, then text position. Type the angle or pick a line to supply it. |
| **Angled Angled** | Two extension origins, dimension-line angle, extension-line angle, and text position. |
| **Arrow** | Arrowhead position, other end, label position, then the label text. |
| **Diameter**, **Radius** | Click the circle or arc when it highlights, then specify the text position. |
| **Angle** | Click two lines, then place the label. Pick near the end of each line that points in the direction to measure. DeltaCad measures counterclockwise from the first line. At the label prompt, pressing Enter swaps the direction if needed. |
| **Dimension Options** | Change color, precision, arrow direction and dimension font. The font icon turns red for a non-default font or size. |

## Try a mounting plate

1. Use **File → New**, choose **Default**, and leave Drawing Scale at `1.000`.
2. Choose **Shape → Rectangle - Corners**. Type `0,0` and Enter. At the Offset prompt, type `4,2` and Enter. This gives opposite corners at `(0,0)` and `(4,2)`.
3. Choose **Circle → Center-Radius**. Enter `0.625,0.5`, then `0.25` for the radius. Repeat with `3.125,1.25` and `0.375`.
4. Choose **Dimension → Horizontal**. Enter `0,0` and then the offset `4,0`. For a label below the center, enter `-2,-0.75` at the last Offset prompt. **View → All** fits the drawing.
5. Save the DC. To check the exchange version, use **Save As**, select **DXF File**, give it a new filename, and confirm. Open both files to see how the native and exchange versions look.

## Select and edit

### Change a selection (F3)

Use **Edit → Select → Select Objects** or the selection button on the Select tab. Click an object when it highlights, or click two corners to select objects inside the box. Hold **Ctrl** while picking to toggle additional items. **Edit → Select All** is useful for a drawing containing only the objects you want. **Unselect All** or Escape clears the selection. Switching to most other toolbar tabs clears it as well.

| Select command | Use |
| --- | --- |
| **Set Base Point** | Enter or pick the pivot/reference point. By default DeltaCad uses the center of the selected objects. |
| **Move Objects** | Pick the new location of the base point or enter an offset. Enter can repeat the move. Use the toolbar **Copy** switch to preserve the originals. |
| **Rotate Objects**, **Scale Objects** | Enter an angle or scale factor about the base point. Positive angles turn counterclockwise. Enter can repeat the operation. The **Copy** switch also works here. |
| **Mirror Objects** | Pick an existing line as the mirror axis. Use **Copy** for a reflected duplicate. |
| **Group Objects** | Give the selection a name. A group can be selected, transformed or copied as one object. |
| **Erase Objects** | Confirm to erase the selected objects. |
| **Edit Text**, **Change Layer** | Change settings for selected text or move the selection to another layer. |
| **Color**, **Line Type**, **Line Weight** controls | Apply the chosen property to applicable selected objects using the Select toolbar. |

The Edit menu also has **Undo** (Ctrl+Z), **Cut** (Ctrl+X), **Copy** (Ctrl+C), **Paste** (Ctrl+V) and **Delete**. For the clipboard, select then copy or cut. Paste asks where to place the clipboard's base point. You can paste again at another location or press Escape. The help documents native DeltaCad data, Windows metafile and bitmap formats on Copy, and plain text when the selection is a single text or dimension object. When pasting plain text into DeltaCad, the current Text toolbar settings apply.

### Change an individual object (F4)

Choose **Edit → Edit Object** or use the Edit tab. In the object-data tool (Ctrl+E), click a highlighted object to see its editable properties, such as coordinates, text or style.

| Edit Object command | Use |
| --- | --- |
| **Move Endpoint** | Click near the point to move, then pick the new location or type the displacement. |
| **Erase Object** (Delete) | Click the highlighted object to erase. |
| **Slide Endpoint** (Ctrl+D) | Pick near the end of the line or arc, then give a new location or pick an intersecting object. |
| **Create Corner** (Ctrl+L) | Pick the two lines or arcs to trim or extend to a meeting point. Pick the first on the side of the intersection you want to retain. |
| **Create Chamfer** (Ctrl+H) | Pick the two objects and give the chamfer length. |
| **Create Radius** (Ctrl+R) | Pick the two objects and give the fillet radius. |
| **Split a Line** (Ctrl+T) | Click at the split point. The command also works on circles, arcs, ellipses and elliptical arcs. |
| **Z-order Top**, **Z-order Bottom** | Pick an object to bring it to the front or send it to the back. Useful with opaque fills and text. |

### Edit a group and count parts

To group the mounting plate, use **Edit → Select All**, then **Edit → Select → Group Objects**, and enter a name such as `MOUNTING PLATE A1`. Choose a base point before making the group if it needs a particular origin for insertion and rotation.

To inspect a placed group, open the Edit tab's object-data tool and click it. The **Edit Group** dialog shows its insertion point, layer, scale, angle and mirror setting. **Edit Picture** opens the shared definition in a drawing window. Changes there appear in every instance. Close that window to return to the main drawing. **Ungroup** and its confirmation turn the selected instance into separate objects. The editor requires at least one object in the definition while it is open.

**Options → Extract Group Data** can report either quantities by name (**Bill of Materials**) or the insertion positions and names (**Group Data**). Choose printer, file or clipboard, and space or tab separation. Use the nested-groups switch to include groups placed inside other groups. In the tested bill of materials, turning it on gave the inner plate a separate row. Names starting with `*` are omitted by design. File output is plain text.

## Symbol libraries

A library has named **Sections** and **Symbol Names**. Installed libraries under `SYMBOLS` include bolts, doors, electrical parts, furniture, nuts, screws, washers and windows. **File → Symbols** is the library browser. You can type the complete library path in the **File Name** field and press Tab to load it, then choose a section and a symbol.

- Select the symbol, click **Copy Symbol**, and close the browser with **OK**. Choose **Edit → Paste**, then give the placement point. The placement can be repeated.
- To build a library, draw the geometry, select it, set its base point if useful, and **Edit → Copy**. In **File → Symbols**, click **New Symbol File** and enter a filename, symbol name and section. In the tested dialog, the second field became the symbol name and the third became the section. The file is written as `.SYM`.
- Use **Add Symbol** with the new geometry on the clipboard to extend the current library. Select the right section and symbol before using **Delete Symbol**. Use **Copy Symbol** before switching files if you want to add the same symbol to a different library.

## View, layers and scales

| View command | Use |
| --- | --- |
| **Zoom In**, **Zoom Out** | Step the view scale by a factor of about 1.414. Use Ctrl+Page Down to zoom in or Ctrl+Page Up to zoom out. Shift with either Page key takes a smaller step. The down arrow beside the status-bar scale zooms in and the up arrow zooms out. A smaller view scale shows geometry larger. |
| **All** (Ctrl+A) | Fit the visible drawing. A lone point can cause an extreme automatic zoom. Set View Scale to 1 if this occurs. |
| **Scale** | Type a view scale or use a preset. The scale readout in the status bar opens the same control. |
| **Box** | Enter or pick two corners of the area to fit. |
| **Point** | Enter or pick the point that should be at the center of the window. |
| **Previous** (Ctrl+B) | Cycle through the five recent views. |
| **Set Layer** | Create, rename or delete layers, turn them on or off, and make a layer current. New objects go on the current layer. |
| **View Layer** | Temporarily isolate a layer. Escape returns to the ordinary view. |
| **Snap to Nearest Point**, **Snap to Grid**, **Snap Off**, **Grid** | Change how a mouse position is picked and adjust the grid. |
| **Offset** (F2), **Extended Keyboard** (F12) | Switch coordinate entry mode or open the extended character picker. |
| **Calculator** (Ctrl+=), **Toolbar**, **Statusbar** | Open the Windows calculator or show and hide controls. |

The help specifies 256 layers. Edit the layer of an individual object through its property dialog or use **Select → Change Layer** for multiple objects. Print regions have their own layer switches for controlling what goes on paper.

Use **F5** to switch to the View tab. Pan with the scrollbars or Ctrl+arrow keys. A click on a scrollbar track moves almost a window at a time. For smaller moves, use Ctrl+click on a scroll arrow or Shift+arrow on the keyboard. To store the current location and zoom, click **S** in the status bar and then one of **1–5**, or use Ctrl+Shift and the number. Click the number by itself or press Ctrl and the number to return. **Options → Options → Bookmarks** edits startup positions and scales.

**Options → Drawing Scale** sets drawing units per inch at view or print scale 1. For a floor plan drawn in inches at 1/4 inch on paper per foot, use drawing scale 48. The displayed or printed geometry is scaled by the drawing scale multiplied by the view or print scale. Text height, arrowheads and dash lengths use the view or print scale without the drawing scale, so you can choose text heights suitable for paper.

**Options → Drawing Init Size and Pos.** sets the center and scale used at open. Enter values or use the current size and position. Scale 0 is the automatic fit setting. **Drawing Data** changes per-drawing dimensions of dashes and gaps, arrowheads, and line thickness.

### Startup options

Inside **Options → Options**, the **Point**, **Line**, **Circle**, **Shape**, **Text** and **Dimension** dialogs set the starting attributes for their tabs. **Default Line Weight** sets the weight selected with each line style. **Screen Size** calibrates displayed size against a measured screen and takes effect after restarting. **Tool/Status Bar Size** scales the bars by a percentage. **Mouse Disp. Mode** sets decimal or feet/inch readout and the number of decimal places. **Grid**, **Bookmarks** and **Default Symbol** choose the startup grid, saved views and initial symbol browser selection. **Reset Options** restores the defaults on the next launch.

### Multiple windows

**Window → New Window** opens another view of the active drawing. Changes belong to the drawing and appear in both windows. The help lists a maximum of nine drawing windows. **Tile**, **Tile Horiz**, **Tile Vert** and **Cascade** arrange them. **Arrange Icons** lines up minimized drawings. **Close All** closes drawings and prompts about unsaved changes. The names at the bottom of this menu switch between open drawings.

## Printing

Use **File → Printer Setup** to select the printer and portrait or landscape orientation. With **File → Set Print Region**, choose an existing region or create, rename or delete one. One region must remain. Set each region's layer switches, coordinates and scale independently.

- For a subarea, enter its left, right, top and bottom coordinates. If you already selected a rectangle, **Set to Last Select** copies its limits. **Print All Objects** sets all four values to zero and prints the full drawing extent.
- For a dimensionally scaled print, give an explicit print scale. **Scale to Fit Printer** sets scale zero to fit the paper. The default region fits all objects and includes all layers. **Def. Paper Size** reports the default printer's paper dimensions.
- Use **Print Preview** (Ctrl+W) to choose and inspect the region. An explicitly scaled drawing that is too large will use multiple sheets. The help describes centered output and shows how preview helps check the number of pages. With no default printer installed, the Wine test displayed “Can't initialize the default printer” even for preview.
- **File → Print** offers the copy count, printer setup and region choice. The help notes that fonts and color depend on the Windows printer driver. For a pen plotter with thick lines, it suggests adjusting **Drawing Data → Line Thickness** and selecting actual thickness.

## Help and common problems

**Help → Contents** opens the topic list. **Search for Help On** looks up keywords. **How to Use Help** explains the viewer, and **Current Toolbar Button** (F1) opens the current command's topic. The file is `DELTACAD.HLP` in Windows Help format. Use a WinHelp-capable environment to read it.

- If the next point lands in an unexpected place, read the Offset indicator and confirm whether the tool asks for a coordinate, a length or an object pick.
- If a layer's objects disappear, check **Set Layer** and whether **View Layer** is isolating another layer. **View → All** gets you back to the drawing's visible extents after zooming or scrolling away.
- If typing works in Wine and the mouse does not, check for a full-display Explorer input window on the same display. Unmapping that window restores input.
- Windows 3.1 needs a working Win32s installation. The original help directs users to the installer’s **Customize → Install Win32s** path if their existing Win32s needs reinstalling. If setup's Windows restart failed and `DELTW32S.EXE` is still in the installation directory, the documented recovery runs that file from DOS and then starts Windows again.
