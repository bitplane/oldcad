# Using MagnifiCAD 1.2 (Amiga, 1996)

[![A board for two washhouse thermometers](pictures/magnificad.png)](https://youtu.be/823IKB-b2Ns)

MagnifiCAD is Anders Granli’s 2D drafting program for Amiga Workbench. Version 1.2 was released on 1 December 1996. It edits one project at a time and has tools for drafting by points, editing at three levels, and keeping reusable parts in a symbol library. The public 1.2 build can save native drawings, symbols, settings and PostScript plots. Its documented limits are five layers and 100 elements per drawing. The ARexx menu and changing the project’s file type for DXF export require the registered build. DXF import works in the public build.

The command descriptions follow the supplied **MagnifiCAD Help v1.2**, **MagnifiCAD ARexx Guide v1.2**, **ReadMe.guide** and the WordWorth 5 **MagnifiCAD_Manual.txt**. The latter is a WordWorth document with a .txt extension. Its section on menus reflects an earlier layout in several places. Use the names displayed by 1.2 and the current help when they differ.

There's a [film of drawing a board for two washhouse thermometers](https://youtu.be/823IKB-b2Ns) in it.

## Install and start

1. Start Workbench 3.0 or later. The author recommends a 68020 or later and about 1 MB of free memory. Both supplied executables were run on an emulated A1200 with Workbench 3.1. A floating-point coprocessor is optional according to the release notes.
2. Extract the release archive and double-click **Install** from Workbench. The installer chooses the executable for your processor. In the inner archive, `MagnifiCAD` is the 68020 build and `MagnifiCAD.000` is the 68000 build. For a manual installation, put the chosen executable under the name `MagnifiCAD` beside the supplied `Docs`, `Prefs`, `Symbols`, `Drawings`, `Icons` and `ARexx` drawers. Copy `Fonts/newtopaz.font` and the `Fonts/newtopaz` drawer into `FONTS:` and `EasyRexx.library` into `LIBS:`. The installer assigns `MagnifiCAD:` to the application drawer. For a manual install, add that assign to your startup if needed.
3. Double-click the application icon or run the executable from an Amiga Shell. An untitled project opens. For a full-height tool palette, choose **Settings → Screen…**, select the **MagnifiCAD** public screen, then **Select Screen Mode → PAL:640 × 512 Interlaced** and **OK** in both requesters. Choose **Settings → Save Settings** to keep it. Use ordinary 16-colour HIRES if speed or interlace flicker is an issue. A short Workbench screen may cut off the bottom of the palette.
4. Hold the **right mouse button** to open the Amiga menu bar. Move across to a menu, then down to the command and release on it. The **left mouse button** operates the palette and drawing. In a row with a pop-up, hold the left button on its current icon, slide to the desired icon and release. The latest choice becomes the row’s visible icon. Pause between tool changes and watch the bottom prompt.

## Your first drawing

1. In the line-family row, hold on the icon and slide to **Line**, the straight segment with two marked ends. Leave the first row in **Line** mode. Click two points inside the white work area. Take the first click only once the bottom prompt says **Select first point**. The next click fixes the end of the rubber-band line.
2. Choose **Rectangle** in the polygon row and click opposite corners. Choose **Circle** in the arc row, click the centre, then the radius point. The prompt describes each click. Choose **Pick** to leave drawing mode.
3. Use **Project → Save As…** and give the drawing a name such as `bracket.cd2`. A folder such as the supplied `Drawings` drawer works. Saving to the root of a volume works, but opening the same file there can report that it doesn't exist. Copy or move the file into the application’s **Drawings** drawer if this happens.
4. Choose **Project → Open…**, select that file and click **OK**. If asked whether to save changes, choose **Close** if you want to discard changes made since the save. The program fits the work area on open, so the drawing may look larger. The title should name the opened project.
5. Choose **View → Zoom In** and mark two opposite corners to enlarge a region. **Zoom All** returns to the work area. To fit the objects themselves, first use **Arrange → Size… → Calculate → OK**. The help says this sets a work rectangle about five percent larger than the art.

The white field is the current work area and the grey around it is outside that area. The title names the drawing and the bottom border shows the active layer. The horizontal and vertical sliders move the view. The text information bar gives the current action, pending step and, for Pick, the selected count. When a rubber-band line leaves marks during motion, finish or change tools and run **View → Redraw**.

## Coordinates, snaps and work area

The **Coordinates and Snap Bar** shows X, Y and angle. X increases rightward and Y upward. Before a tool has received its first point, X and Y are absolute. During a drawing step they can show offsets from the first point. The help describes typing in the X/Y gadgets and prefixing a number with `a` for an absolute value during a relative step, for example `a100.00`. Commit text entry with Return. Use **Arrange → Element Information…** to verify exact positions and sizes after entry. The release notes warn that a line entered by coordinates may miss the intended line slightly.

- **Grid** snaps to the nearest grid intersection. **Settings → Show Grid** affects visibility and **Settings → Grid…** sets spacing and dots or lines. Drawing the grid is suppressed when it would be very dense. Grid display and snapping are separate switches.
- **Ortho** constrains directions to axes or 45-degree increments, as described in the help. Check the angle field to see the constraint in effect.
- **PT**, **MP** and **END** are point, midpoint and endpoint snaps. The help says midpoint can also pick centres of circles, ellipses and arcs. Object snaps use the range in **Settings → Pick…** and can take priority over grid and directional snapping. Several snap buttons can be active at once. Centre and crossing have help entries, while the bar shows only the three object buttons above. Turn off the object snaps if drawing an ordinary line stalls.
- **Settings → Units…** sets the base measurement unit. Read the suffix beside X and Y. The bundled plan and section drawings open in centimetres and a new default project was in millimetres.
- **Arrange → Size…** edits X min, X max, Y min and Y max. **Calculate** fills them from the objects. The work rectangle controls **Zoom All** and is saved with the project.

## Tools palette

| Row | Choices and use |
| --- | --- |
| Generation mode | **Line** draws a single outline. **Enclosure** is described as generating two parallel outlines for wall-like work. |
| Line family | **Polycurve**, **Polyline**, **Line**, **Point**. Point places a construction point with each click. |
| Polygon family | **Rectangle**, **3-point Rectangle**, **Polyform**. |
| Arc family | **Circle**, **Ellipse**, **Arc**, **Counter-Arc**. Use the current prompt to tell which arc tool is active. |
| Text | **Text**, then choose a start point and enter the words in the requester. |
| Topology | **Element**, **Segment**, **Point** editing levels. |
| Selection | **Pick**. |
| Removal | **Delete**, **Explode**. |
| Transformation target | **Self** changes the originals. **Copy** leaves them and transforms copies. |
| Transformation | **Move**, **Rotate**, **Scale**, **Mirror**. |
| Attributes | **Set Color**, **Set Hatch**, **Set Line Style**, **Set Line Weight**, **Set Layer**, **Set All**. |
| Symbols | **Create Symbol**, **Place Symbol**. |

### Draw shapes and text

- **Polyline** takes vertices in order. Leave a clear pause between ordinary clicks. Double-click the last vertex to finish an open path. Hold Shift during the final double-click to close the last vertex back to the first. Verify the result after switching to Pick and redrawing. **Polycurve** gives a smooth curve through its input points and uses a double-click to finish. The help says it cannot be closed like a polyline. Stray straight rubber bands can remain until Redraw.
- **Rectangle** uses two diagonal corners and makes axis-parallel sides. **3-point Rectangle** takes a corner, a point fixing the direction of the first edge, then the far corner. **Polyform** takes a centre and outer vertex. It defaults to six sides. Shift while selecting the tool opens its options, with at least three sides.
- **Circle** takes centre and radius point. **Ellipse** takes centre followed by a point that sets its horizontal and vertical radii from the two offsets. Give the second point an offset on both axes. The two arc tools take centre, start and end direction and sweep in opposite senses. Wait for the third-point prompt and click to commit. The help describes an options requester for the display segmentation of the arc family. Its default is 48, with a minimum of seven. The file retains curved objects and their parameters.
- **Text** is horizontal bitmap-font lettering. Choose the Text tool, click the insertion point, then type in **Enter Text** and confirm. Return can accept the requester by itself. Pick the resulting text and use **Element Information…** to edit its string, height or font. A rotation can change the insertion point, while the lettering stays horizontal. A drawing with a text in the default font can hang both supplied executables when it is opened again, so try a small one before relying on text.

### Pick, edit and transform

Choose **Element** level for whole entities, **Segment** for an edge of an entity, and **Point** for a vertex. Changing levels clears the selection. With **Pick**, click an edge or marker, Shift-click to add another item, drag a rectangle to pick items within it, or click blank space to clear. The range and appearance of the selection are set in **Settings → Pick…**. The release notes describe highlighted or inverted corner marks. **Edit → Select All** works on shown layers.

Use **Delete** after picking, or choose Delete first and click the objects to remove. Delete on the keyboard removes the selection. Choose **Explode** to turn curved outlines, rectangles and regular polygons into polylines, then polylines into straight lines. Exploding a placed symbol makes its component elements ordinary drawing items. Keep an earlier save if you need the original object types.

Prepick objects before a geometric transformation. Choose **Self** or **Copy**, then the operation.

| Operation | Input |
| --- | --- |
| Move | Reference point, then destination. With Copy, the help describes making additional copies by further clicks. |
| Rotate | Rotation centre, then use the pointer and angle readout to set the turn and click. |
| Scale | Fixed point, point that represents the original distance (100 percent), then a new distance and click. |
| Mirror | The tool is listed in the help but marked unsupported for this version. |

Use **Arrange → Group** to make a selection act as one object. **Ungroup** returns its elements to individual selection. **Move to front** and **Move to back** reorder an object within its own layer. A diagonal stipple sometimes spreads across the drawing field after opening or leaving a hatched project. Start the program again to get the white background back.

The unregistered program stops at 100 elements. A copy that would pass the limit shows a message for each element it can't make, so you may have to click **OK** many times.

### Attributes and layers

Open **View → Color Palette** for the current drawing colour. Open **View → Hatch Palette** for the current fill. The latter shows a blank swatch, a solid swatch and patterned swatches. Set line style and width in the **Lines** menu. Newly drawn outlines pick up colour, line style, weight and active layer. To apply a hatch, choose its swatch, select **Set Hatch** from the attributes row, then click the boundary of a supported outline such as a rectangle or closed polyline. **Set Color**, **Set Line Style**, **Set Line Weight** and **Set Layer** similarly apply the current value. **Set All** applies them together with the current fill. Text and symbols have fewer applicable attributes than outlines.

**Arrange → Layers…** shows a numbered list. **Add** opens empty entry fields. Enter an unused layer number and a name, press Return in the name field to add the row, then click the row and **OK** to activate it. The new layer’s number and name should appear at the bottom of the project window. Choose **Show** or **Hide** for the selected layer, or **Delete** to remove it. Use **Set Layer** or the Layer field in **Element Information…** to move existing geometry to a different layer. Save before deleting layers.

**Save before using Element Information on a line.** Changing a line's X position there can crash the Amiga (Software Failure 8100 0005). Move lines with the **Move** tool instead.

**Arrange → Element Information…** shows the type, layer, X/Y and applicable line type, line weight, colour and fill fields. Change X/Y to position the entity. Depending on type the requester also shows line length and angle, polygon side count, circle radius, ellipse X/Y radii, arc radius and angles, text/font controls, group member count, or symbol file and placement factors. Stippled fields are unavailable. Select a single object for straightforward editing. **Previous** and **Next** step through several selected objects.

### Symbols

1. Draw the parts with the intended reference corner, pick them, then choose **Create Symbol** (the C icon under the last row). Save in **Symbols/Standard**. Supply a stem such as `triangle`. MagnifiCAD appends `.symbol`, even if the suffix was already typed. The saved triangle’s coordinates started at its lower-left corner.
2. Choose **Place Symbol** (the P icon), click the project at the displacement-point prompt, and choose the symbol in the **Standard Library** list. Switch to Pick, redraw if necessary, and verify the location. Version 1.2 places the new symbol at X=0, Y=0 even after a click elsewhere. Pick it there, or use **Edit → Select All** in a symbol-only drawing, then enter the desired **X position** and **Y position** in **Element Information…**. Symbol scale and rotation were grey in that requester.
3. Keep the `.symbol` file with the project. A drawing stores a reference to it. For the standard library, install the file in `Symbols/Standard` under the program drawer before opening the project. A saved and reopened symbol placement with this layout displayed correctly. Explode a placed symbol if you need the components to be self-contained and separately editable.

## Menus and requesters

| Menu | Commands |
| --- | --- |
| **Project** | **New** starts a project with the current preferences. **New Window** is grey in this build. **Open…** loads a project. **Close** closes it. **Save** uses the current name and **Save As…** requests another. **Print Setup…** opens the print controls and **Print…** uses those settings. **About…** shows version, author, memory and screen information. **Quit** closes the program. New, Open, Close and Quit may prompt to save changes. |
| **Edit** | **Cut** removes the selection into the internal clipboard. **Copy** puts the selection there. Both replace earlier clipboard contents. **Paste** follows the pointer until placed. You can paste the contents repeatedly, including into another project within the same session. **Select All** selects the shown layers’ elements. |
| **View** | **Zoom In** marks a rectangle. **Zoom In By Factor** and **Zoom Out By Factor** use the preference multiplier. **Zoom All** fits the work area. **Pan** uses the direction and distance between two points. **Redraw** repaints the current view. **Save View…** names the current view. **Views…** recalls saved views. **Coordinates and Snap Bar**, **Text Information Bar**, **Tools Palette**, **Color Palette** and **Hatch Palette** show or hide their respective controls. |
| **Arrange** | **Project…** edits the project name, shows its file type and creation date, and has a Preferences selector and **Calculate Statistics** for layers, elements and points. **Size…**, **Layers…**, **Element Information…**, **Group**, **Ungroup**, **Move to front** and **Move to back** are described above. |
| **ARexx** | See the registered-build commands below. The menu heading is visible but inactive in the public build. |
| **Settings** | **Show Grid**, **Create Icons** for Workbench `.info` sidecars, and **Workbench** to open or attempt to close the Workbench screen. **Screen…** controls public screen, mode, depth, title font and Y Ratio for display aspect. **Colors…** opens the colour wheel, brightness slider and palette. **Grid…** controls spacing and dot/line type. **Pick…** controls the pick/snap range and highlight style. **Units…** chooses base units. **Zoom…** sets the factor and **Always Zoom By Factor**. **Load Settings…**, **Save Settings**, and **Save Settings as…** read or write `.mcadprefs`. Save after choosing screen mode or use Save Settings as for a separate configuration. |
| **Lines** | Choose a line pattern in the upper portion of the menu and line weight below it. The top part shows solid and several dash combinations. The thickness samples in the lower part run from thin to thick. Checkmarks show the current choices. |
| **Help** | **Help** opens the AmigaGuide contents. **Using MagnifiCAD Help** explains the help system. **Index** opens the topic index. **What’s New in 1.2?** lists version changes. Some old internal links refer to superseded command names. If Help asks for a HELP volume on a minimal Workbench, assign `HELP:` to the installed local help drawer, for example with `Assign HELP: LOCALE:Help/english` after the LOCALE assign. |

The menu displays Amiga-key shortcuts. In the current 1.2 help they are **N** New, **O** Open, **S** Save, **A** Save As, **P** Print, **Q** Quit, **X** Cut, **C** Copy, **V** Paste, **I** zoom in by factor (as labeled in the running menu), **Z** zoom out by factor, **R** Redraw, **W** Views, **L** Layers, **E** Element Information, **G** Group, **U** Ungroup, **F** Move to front, **B** Move to back and **H** Help. The printed WordWorth manual lists some older assignments. In an emulator use the host key mapped to the guest Amiga menu key.

## Drawings, DXF, settings and printing

| File | How to use it |
| --- | --- |
| **Native `.cd2`** | Open from **Project → Open…**. Save with **Save As…** or **Save**. `MCAD12` / `2D` is the native 1.2 text format. The bundled sample drawings use this version. |
| **AutoCAD ASCII `.dxf`** | Open from the same requester. It needs LF line endings: the same R12 (`AC1009`) file with CRLF gives an empty untitled project. Convert line endings to LF before opening. The help lists LINE, classic POLYLINE, CIRCLE, ARC and TEXT, and the HEADER, LAYER table and ENTITIES sections. |
| **DXF export** | The 1.2 help describes changing **Arrange → Project… → File Type** to **AutoCAD DXF 2D** and saving. The switch was grey in the public build. The author warns that the export omits unsupported elements. |
| **`.symbol`** | Created and read by the palette’s symbol commands. Install the definition in the standard library before opening a drawing that uses it. |
| **`.mcadprefs`** | Settings for the program. Load and save from Settings. The default file is `Prefs/Default.mcadprefs`. Keep a copy before experimenting with screen modes. |
| **`.ps`** | A page-description output made by Print. Open the result in a PostScript viewer or send it to a PostScript printer. |
| **`.info`** | Workbench launch and project icons. The file icon can appear with a drawing, symbol, print or settings file when **Create Icons** is on. |

### Normal printing and PostScript

**Project → Print Setup…** sets the denominator in **Print Scale**, chooses **Normal** (Workbench graphics printing) or **PostScript**, **Portrait** or **Landscape**, and **Extents** or **Current View**. The three plot options add grid, axes or border. **Preview…** requests a preview. **OK** keeps the settings and **Print** runs the job. The release notes report gaps and hangs with some physical printer setups. Check the Workbench printer configuration before using Normal printing.

For a file, choose **PostScript → PostScript Setup… → File** and enter a simple output name such as `line.ps`. On this installation a relative name wrote to the program drawer. A volume-prefixed name entered here was treated as part of a local filename. **Printer** instead selects **PAR:** or **SER:**. The requester also provides horizontal and vertical offsets, horizontal and vertical percentages and rotation. Click **OK**, then **Print** in the main requester.

Check the results in a PostScript viewer. The default settings can put the drawing outside the page. In the default millimetre project, a line about 211 units long, starting at about (99, 108), needs **Extents**, scale **1:200**, horizontal offset **−3050**, vertical offset **−3965**, 100 percent in both directions and the border off. Those offsets compensate for the generated file’s page translation. Adjust them for a different drawing or scale. The release notes flag missing text and limitations with polycurves in PostScript. A complex drawing’s output is worth checking separately from the native drawing.

### ARexx in the registered build

The bundled ARexx Guide and examples describe an application port named `MAGNIFICAD`. Start the system ARexx interpreter (normally `RexxMast`) and MagnifiCAD. From an Amiga Shell, run a script with `RX`; the program’s supplied examples use `ADDRESS 'MAGNIFICAD'` and `OPTIONS RESULTS`. An example queries `GETATTR COLORVALUE`, `GETATTR PRINTAXIS` and `GETATTR VIEW`, reading `RESULT` after each query. The public build has ARexx turned off.

**Assign Macros…** binds files to slots **0–9**, and the corresponding menu items and Amiga-number shortcuts run them. **Run other macro…** opens an arbitrary script. **ARexx Command Shell** toggles a window for immediate commands. **Start recording** begins capturing operations and **Stop recording** asks where to save the script. **Load Macros…**, **Save Macros** and **Save Macros As…** manage the slot assignments, separate from the script files.

| Commands from the supplied ARexx Guide | Purpose |
| --- | --- |
| `ADDLAYER`, `DELETE LAYER` | Create a layer by number and name or delete the active one. |
| `NEW`, `OPEN`, `CLOSE`, `QUIT` | Project and program lifecycle. `FORCE` skips the unsaved-changes request when supported. |
| `SAVE`, `PRINT` | Save project or preferences, optionally with `AS` and a filename, or print with optional `PROMPT`. |
| `DRAW` | Draw a type using coordinates and the applicable radius or other parameters. Examples in the guide cover `LINE`, `POINT`, `POLYLINE`, `POLYCURVE`, `RECTANGLE`, `POLYFORM`, `CIRCLE`, `ELLIPSE`, arcs and text. |
| `PICK` / `SELECT`, `DELETE`, `COPY`, `CUT`, `PASTE`, `EXPLODE`, `GROUP`, `UNGROUP` | Selection and editing. Pick accepts a point, a rectangle or `ALL`. Delete can act on selected elements or coordinate targets. |
| `MOVE`, `ROTATE`, `SCALE`, `MIRROR` | Transform selection. Move has `TO`, `BACK`, `FRONT` switches. Rotate and Scale take centre X/Y and angle or factor. |
| `CREATESYMBOL`, `PLACESYMBOL` | Create a symbol file or place a named definition. |
| `ZOOM`, `PAN`, `REDRAW`, `SAVEVIEW` | Change, refresh or save views. Zoom can fit all, use the factor, or take rectangle coordinates. |
| `GET` / `GETATTR`, `SET` / `SETATTR` | Query or change named settings and drawing state. Refer to the guide’s **GET/SET Variables** node for names and argument types. |
| `BAR`, `PALETTE`, `DISPLAY`, `MAGNIFICADTOBACK`, `MAGNIFICADTOFRONT` | Show or hide interface bars and palettes, show a named requester, or change screen depth order. |
| `HELP`, `FAULT`, `REQUEST`, `REQUESTFILE`, `RX` | Open help, describe a command error, request input or a filename, or launch another ARexx command with optional console/asynchronous mode. |

## Recovering from problems

- **The tool is missing.** Re-enable **View → Tools Palette** and use a taller screen. Pause while holding the left button to reveal a row’s alternatives.
- **Clicks start or finish the wrong operation.** Read the status prompt, slow down, clear snaps you do not need, and choose Pick between different actions. The author reports hangs if a pop-up tool is selected rapidly several times.
- **The screen or hatching looks distorted.** Try Redraw before more zooming. If the background stays stippled or rendering keeps deteriorating, save what you can and reopen from a fresh session. The author reports clipping problems at high zoom and with hatches, unreliable scrollbars and panning during a draw operation. The release notes also warn about Picasso screens, some MagicMenu versions and the colour requester’s unreliable editing and Cancel.
- **A saved file seems blank.** Confirm the title. Turn on the applicable layers, fit the work area, and check if symbol definitions are installed. For DXF, first check line endings and the entity types. For a native file that hangs while loading, recover from an earlier save and test text separately.
