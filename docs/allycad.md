# Using AllyCAD 3.6 Freeware (Windows, 2008)

AllyCAD is a 2D drafting program from South Africa, used for civil, survey, architectural and mechanical drawings. This guide covers **AllyCAD 2D Production Draughting, Version 3.60 (Build 3), 04/01/2008, Copyright 1999-2007 Knowledge Base Software**, in its free edition (installer `ACF36_Setup.exe`).

## Read this first: the axes are a surveyor's axes

Out of the box AllyCAD uses the South African **surveyor** coordinate system (southern hemisphere):

* the **first coordinate grows to the LEFT**,
* the **second coordinate grows DOWNWARD**.

So a line typed from `[0,0]` to `[100,50]` goes left and down, not right and up. Angles and bearings follow the same system: moving straight to the right measures as 270°, and Measure calls a horizontal distance "y Distance".

**To switch to ordinary axes** (first to the right, second up): **Settings > Drawing Settings**, set **Coordinate System** to **Cartesian** instead of **Surveyor**, and OK. The setting belongs to the drawing, so set it in each new one. In a macro the command is `CHGCOORD` (see the command table).

A typed coordinate pair is always written **[horizontal,vertical]** in square brackets, whichever system is in use.

## The free edition's limit: 150 KB

A drawing may not be larger than 150 KB. Past that you get "Drawing Overflow: This drawing is larger than the maximum allowed (150 kb) in this version of AllyCAD", and saving gives "Micro system does not allow storing drawings > 150 kbytes. Reduce drawing size." A plain line takes about 60 bytes, so this is a few thousand lines at most (6,000 lines is too many). Text, hatching and symbols count too. **File > Purge Duplicates/Redundant** removes duplicated entities and unused layers and blocks.

## Running it today

The 32-bit Windows program installs and runs under Wine (Wine 11 works) without a network. Start `AllyFreeware.exe` from its folder, `C:\Program Files (x86)\Knowledge Base Software\AllyFreeware36`. At the **Login** box choose **Guest** and press Enter. Under Wine there is no printer unless you set one up, and Print says "you need to install a printer".

## The screen

* **Menu bar:** File, Edit, View, Draw, Modify, Geometry, Annotate, Tools, Objects, Plot, Turn, Settings, ToolKit, Windows, Help.
* **Prompt bar** (under the menus): the current question in yellow, with an answer box, a green tick (accept) and a red cross (cancel) when something must be typed or chosen.
* **Command line** ("Command :"), with the current **pen**, **line type** and **layer** boxes beside it.
* **File and Turn toolbars** along the top, the **Main** drawing toolbar down the left, the **pens** (colours 1-31) and **Snaps** toolbar on the right, the **Geometry** toolbar along the bottom.
* **Status bar:** scale, paper size, grid, and the cursor's coordinates at the right.
* The dashed rectangle is the sheet of paper. The default drawing is in metres, scale 1:1000, on A0 paper (841 x 1189 mm) with no grid.

Many toolbar buttons do one thing on a **left** click and another on a **right** click. The status bar shows both ("Left: ... Right: ...").

**Right-clicking the drawing** opens a small floating **Screen** toolbar. While it is open, typed commands and dialogs do not start: close it with its green tick.

### Three ways to give any command

1. From the menu.
2. From a toolbar button.
3. By **typing it on the command line**. Every menu item has a typed name (see the tables), and a command can carry its coordinates and answers: `LINE [0,0] [50,0] [50,30] [#]`.

While the command line has the cursor, single-key and Ctrl shortcuts are ignored. Click in the drawing first.

### Answering prompts

* Points: click, or type them in the command as `[h,v]`.
* **Space bar** ends point entry (the prompt says "[Space bar to exit]"). In a typed command `[#]` does the same: without it the command stays waiting for the next point.
* Questions with an answer box: type over the suggestion and press Enter, or click the green tick. The red cross cancels.
* A bar saying "Move mouse and click, or type in..." accepts either.

## Your first drawing

1. Start AllyCAD and log in as Guest.
2. Optionally set **Settings > Drawing Settings > Coordinate System: Cartesian** (the steps below work either way; on surveyor axes the picture is rotated half a turn).
3. Click the command line and type `RECT [0,0] [100,60] [#]`, then Enter. A rectangle 100 m by 60 m appears as four lines.
4. Type `CIR [50,30] [70,30] [#]` and Enter: a circle of radius 20 centred in the rectangle.
5. Type `#zoom "A"` and Enter to fill the window with the drawing.
6. Click the **Grab All** snap (second button of the Snaps toolbar). Click the **Line** button, click near one corner of the rectangle and then near the opposite corner, and press the Space bar. The line joins the corners exactly.
7. **Dimension it:** type `hdim`, Enter. Answer "Do you want running, chained or free dimensions [R/C/F]" with `F` or accept Running with the green tick (type over the suggestion first). **First** click where the dimension text should sit ("Enter text position"), **then** click the two end points ("Enter next point"). At "Enter text of dimension" accept the measured value with the tick. A free dimension then asks for the next text position, a running or chained one for the next point; press the Space bar to finish.
8. **File > Save As** (F12), type a name, keep the type **AllyCAD DRG**, Save. The first save shows a **Drawing Description** box (Description, Draftsperson, Department, Date Started, Entity and Block Statistics): fill it in or just click OK.
9. **File > Exit**, answer Yes to "Are you sure you want to exit this program?".
10. Start again and use **File > Open** (Ctrl+O). Then **View > Zoom All**.

## Snap modes

A snap mode stays on until you choose another, and decides where a click really lands. Choose it on the Snaps toolbar (right edge), top to bottom:

| Snap | Key | A click lands on | Typed code |
|---|---|---|---|
| Freehand | Shift+F | exactly where the cursor is | F |
| Grab All | Shift+A | the nearest end, corner or other catchable point | A |
| Point (Jump) | Shift+J | the nearest point | J |
| Perpendicular | Shift+P | the foot of the perpendicular from the previous point to the line clicked | P |
| Grid | Shift+G | the nearest grid point (does nothing useful while the status bar says "No Grid") | G |
| Geometry Intersection | Shift+I | a crossing of geometry (construction) lines and circles | I |
| Any Intersection | Shift+Z | a crossing of drawn lines | O |
| Circle Centre | Shift+E | the centre of the circle clicked | * |
| Nearest Element | Shift+N | the nearest point on a line or arc | N |
| Tangent | Ctrl+T | the tangent point from the previous point to the circle clicked | T |

For Perpendicular and Tangent, give the first point in another mode, then switch and click the second. The keys come from the program's menu file. The "typed code" is used inside coordinates, `LINE [&T10,20] [&P40,5] [#]`. When nothing can be caught the prompt says "No snap found, Try again."

## Jumps and cursor locks

A **jump** moves the cursor once, without changing the snap mode: press the key with the mouse in the drawing, then Enter or click.

| Tools > Jumps | Key | Moves the cursor |
|---|---|---|
| Jump to Grab All Cursor | A | to the nearest catchable point |
| Geom Intersection | I | to a crossing of geometry |
| Jump Grid | G | to the grid |
| Jump Any Intersection | 0 (zero) | to a crossing |
| Jump Point | J | to a point |
| Jump Circle Center | * | to a circle's centre |
| Jump Near Element | N | onto the nearest line or arc |
| Jump Mid Point Line | C | to the middle of a line |
| Last Fixed | X | back to the last point given, marked with a small cross |
| Ratio Jump | O | a fixed ratio of the way between two points or along a line |
| Move to Coordinates | U | to typed coordinates, the two numbers separated by a space |
| Polar Move | P | a typed distance on a typed bearing |

**Trap:** keys such as End, Home or Delete pressed in the drawing also start a keyboard move ("Move Left and Down: How far ?"). Close it with the red cross.

**Tools > Lock Cursor** holds the cursor to a direction: **Lock to Line** and **Lock Geom Line** take the angle of a line you pick; **Lock Arc** and **Lock GeomCir** work from an arc or geometry circle; **Lock Keyboard** asks for an angle, measured anticlockwise from 3 o'clock; **Jump and Lock Line** does both at once; **Perpendicular** (Y) turns the lock by 90°; **120 deg** (.) is for isometric work; **Hold** (+) locks to the set angle and at right angles to it, or to 0/90° if none is set; **Unlock** (Ctrl+K) frees the cursor. A lock shows at the bottom right as "LOCK" and an angle; if the cursor will only move in one direction, unlock it.

## Selecting and editing with the mouse

Click the **arrow** button (left click: Select).

* Click an object to select it; click blank paper to clear the selection.
* Drag a box to select everything inside it. The selection gets eight black handles and a rotate icon at the top right.
* **Move:** drag the selection by one of its lines.
* **Scale:** click a corner handle. The bar says "Move mouse and click, or type in new X and Y scale factors", with boxes "Scale: X= Y=". Escape cancels.
* **Copy:** the Copy button, then Paste: at "Enter paste position" click where the copy goes.
* **Cut** removes the selection; Paste puts it back.
* **Delete selected** removes it; **Undo** brings it back, still selected.
* **Trap:** after **Cut**, Undo does not bring the objects back. Use Paste.

**Selection Filters** (Edit menu) has **Select All**, **Clear**, **Filter Reset**, "Select by" **Polygon, Object, Name, Hatch, Layer**, a Text tab, and switches for which kinds are selectable: Allow All, Lines, Arcs, PolyLines, Data Items, BlockInserts, Arrows, Bitmaps, Text, Points, Dims.

**Select Nodes** (right click on the arrow button, or Edit > Select Nodes) moves end points: click a line and small white squares appear at its ends; drag one and that end follows, the other stays. **This mode stays on**, and while it is on other commands (a dimension, for instance) may not start; choose **Edit > Select Normal** to leave it.

**Select by Polygon** asks you to draw a polygon round what you want. **Move to Front** and **Move to Back** change which objects cover which, useful with solid fills and bitmaps.

## Drawing

The Main toolbar (left edge) has, from the top, line, polyline, polygon, rectangle, parallel lines, circle, arc, symbol, text, dimensions, hatch and arrow.

* **Line (Chained):** point after point; Space ends. **Lines (Pt to Pt):** pairs of points, each pair a separate line.
* **Rectangle:** two opposite corners; it becomes four separate lines.
* **Circle:** centre, then a point on the rim. **Circle Diameter** draws up to five concentric circles from typed diameters.
* **Arc 3 Point:** start, a point on the arc, end. **Arc Radius:** start, end, radius (negative for anticlockwise).
* **Point:** stored as a line of zero length.
* **Parallel Line** draws several parallel lines, set up in Settings > Parallel Defaults, either drawn fresh or around an existing outline.
* **Ellipse:** centre, aspect ratio and angle. **Modify > Ellipse2Arcs** turns one into 12 arcs.

### Text

Click the **A** button (left: draw text, right: text defaults). At "Enter text position" click, then type in the **Text Entry Dialog**: Text height (10 points by default), "Text Defaults >>"; Enter starts a new line and Ctrl+Enter or OK accepts. On an A0 sheet 10-point text looks tiny on screen; zoom in.

**Set Text Defaults:** font (Times New Roman at first), size in points, character width, angle, line spacing, pen, alignment Left/Center/Right, Frame, Background Fill, and the text's origin point. **Take From** copies the settings of existing text.

### Hatch and solid fill

1. Click the hatch button. In **Hatch/Fill** choose **Hatch** (patterns such as angle, ansi31-ansi38) or **Solid fill**; set **Rotate pattern**, **Scale**, and optionally **Override default pen / With Pen**. Click OK.
2. A **Perim.** bar appears. Give the boundary with one of its six methods (rectangle, circle and others), with an eraser, Dotted and Tol controls.
3. For a rectangle click two corners, then **Accept** (twice). **Cancel** abandons it.

**Annotate > Alter Existing Hatch** changes a pattern, **Draw All Hatch** redraws with all patterns shown (hatching may be left undrawn until then), and **Hatch -> Lines** breaks a hatch into plain lines.

### Symbols

1. **File > Load Symbol file** and pick a file. The Symbols folder has subfolders Bathroom, Doors, Elec_Sym, General, Kitchens, Line Types, Piping, Roofs, Windows, and drawings such as CRANES, GENERAL1, MECHWELDS, ROAD_SIGNS and VEHICLESYMBOLS. Answer "Convert attributes to text during load?".
2. Click the symbol button. At "Enter position for symbol" the bar offers the name list, **View** (a picture grid of the symbols), Snip, AutoR, Rotate, ScaleXY (two boxes: double-click and type), two mirror buttons and return.
3. Click to place; Escape ends.

The symbol file is chosen per drawing: a new drawing asks again.

**Making a symbol:** draw it, select it, **Objects > Make Symbol**. It asks "Enter prompt for symbol attribute 1 (Blank for no attributes)" and then "Enter name for new symbol (blank to stop making symbols)".

## Dimensions

Click the dimension button for a popup: **Horizontal, Vertical, Slope, Angular, Radial, Ordinate**. (Survey dimensions, which label a line with distance and bearing, have their own button.) The typed names are `hdim`, `vdim`, `sdim`, `adim`, `rdim`, `odim`, `surveydm`.

A horizontal dimension goes: "Do you want running, chained or free dimensions [R/C/F]" > "Enter text position" > "Enter next point" (the ends to measure) > "Enter text of dimension" (the measured value, such as "400 m"; accept it or type your own) > "Enter next point" again (with **free** dimensions, "Enter text position" again), until you press Space.

**Right-click the dimension button** (or Settings > Set Dim Defaults) for **Dimension Settings**: units for witness, text and arrow sizes on paper (mm), Witness Gap 2.5, Witness Overshoot 2.5, Witness Pen, Arrowhead Length 3 and Width 1, Arrow / Blob / Slash, Decimal Separator, Mechanical or Architectural style, Number Decimals 1, "Always use decimal place setting", Text Height 3.52778, Linefeed 2.5, Text Pen and font (Arial).

**Arrow**, **Balloon** (text in a bubble with a leader) and **Add/Rem Text Bubble** are on the Annotate menu, with their defaults on the Settings menu.

## Layers

A new drawing has one layer, "0". **Settings > Layer Settings** (or type `editlay`) lists layers with Layer, Vis., Lock, Mag., Pen, Linetype and Width.

* **Right-click a layer's name** for **Add new layer**, **Make current layer** and **Delete layer**. Names are turned into capitals; up to 31 characters.
* **Right-click in the Vis. or Lock column** to switch it between Yes and No.
* The current layer is shown in the box to the right of the line type box. New objects go on it, and it cannot be hidden.
* A **hidden** layer disappears from the screen. A **locked** layer stays visible but its objects cannot be selected.
* **Mag.** is a scale factor for what you draw on that layer from then on, which lets one sheet carry several scales. Pen, Linetype and Width are used when you draw "by layer".
* **Delete layer** removes the layer **and everything on it** when you press OK, and cannot be undone.
* Buttons: **All Layers**, **Current Only**, Highlight None / Pen 8 / Rainbow, Operate on All Unlocked / Current only, **Sort, Load, Save**.

**Settings > Set Current Layer** and **Set Visible Layers** are quicker lists. **Modify > Move Selected->New layer** and **Copy Selected->New layer** send the selection to another layer, making it if need be. The toolbar button "From element" (right click on Layer editing) makes the layer of a clicked object current.

## Geometry (construction lines)

Geometry lines and circles are drawn dotted right across the screen. They guide drawing: snap to their crossings with Geometry Intersection, or trace over them with **Draw > Geometry Trace-Over**.

* **Cross** (through a point), **Slope Line** (point and angle), **Point-Point Line**, **Parallel Line** (from a line, at a distance), **Circle** and **Circle Diameter**.
* Tangent and three-point circles and tangent lines ask you to pick the elements.
* **Make Geometry** copies a drawn line or circle into geometry. **Switch Geometry On/Off** hides it. **Delete Geometry El** removes one, **Delete All Geometry** all.

**Geometry is not stored in the drawing.** It is saved in a separate file of the same name ending **.GEO**, and opening the drawing does not load it: use **File > Load > Load Geom**. The .GEO file is written with each save only if "Save Geometry with Each Drawing" is ticked (File > Save Options > Save Settings); otherwise use File > Save Options > Save Geometry. A drawing that holds only geometry looks empty when opened. When you copy or send a drawing, take the .GEO file too.

## Files

### What it reads and writes

| File | What it is |
|---|---|
| .DRG | AllyCAD's own drawing, a binary file |
| .GEO | the drawing's construction geometry, beside the .DRG |
| .BAK | the previous version of the drawing |
| .LOK | exists while a drawing is open; stays behind if the program is killed |
| .DWG, .DXF | AutoCAD, import and export |
| .CEX | Caddie exchange, a text file of numbered records |
| .MAC | a macro, plain text; also how a whole drawing is listed (Export Macro) |
| .MEN | menu, toolbar and shortcut key definitions, plain text |

* **File > Save As** offers **AllyCAD DRG, AutoCAD DWG, AutoCAD DXF** and **Caddie CEX**. Saving in another format **renames the open drawing** to that file, so save back to DRG afterwards. The typed command `STORE` always writes DRG whatever extension you give.
* **File > Open** and **Load Drawing** read drawings; each opened drawing gets its own window. Load Drawing adds one on top of the current drawing. **Load Layers** takes only the layers you name.
* Opening a file that is already open in the same session can show a blank view.
* **Save AllyCAD Dos** writes the format of the older DOS AllyCAD, and **Settings > AllyCAD DOS Conversion Settings** controls conversion.
* **Import / Export:** HPGL, ASCII text and ArcView Shape files in; a macro listing, the text, and Shape files out. There is **no HPGL export** on the menu (see Printing).

**Export Macro** is the way to read a drawing's exact contents: it writes every setting and object, with coordinates, as readable commands. It asks for the file name in a "Save Drawing as Macro" box, even when the typed command names one, and offers `Untitled.MAC`. Open the listing and check that it holds the objects as well as the settings.

### DWG and DXF export

1. **File > Save As** (F12). In the box **Filename to Write** set **Files of type** to **AutoCAD DXF** or **AutoCAD DWG**, type the name and press **Save**.
2. The bar at the top asks "Write everything ? (else just selected)". Press **Yes**.
3. The window **DWG Export: Target Version & Pen Mappings** opens (the title says DWG for DXF too). Pick the **Target DXF/DWG version**: **12, 13, 14, 2000-2002, 2004-2006** or **2007**. The table beside it maps each AllyCAD pen to an AutoCAD colour number (pen 1 to 1, 2 to 2, and so on).
4. **Survey Coordinates (Southern Hemisphere):** Do nothing (the default), Negate coordinates, or Apply 180° twist. These are greyed out for a Cartesian drawing. **A surveyor-coordinate drawing exported with "Do nothing" appears turned 180° in ordinary programs**: choose one of the other two.
5. **Next >**, then in **DWG Export: Font Mappings** (Modern to TXT, Roman to ROMANS, Arial to ROMAND and so on) press **Finish**.

The open drawing now carries the exported file's name, so **Save As** DRG again afterwards. A Cartesian drawing of a line, circle, arc and text on two layers, written as version 12 DXF and as 2000-2002 DWG, opened again in AllyCAD unchanged and with its layers.

### DWG and DXF import

1. **File > Open**. Set **Files of type** to **AutoCAD DXF** or **AutoCAD DWG**, pick the file and press **Open**.
2. A window headed **DWG Import: Coordina…ling and Pen Mappings** (cut short on screen) asks for **Paper** (A0 841x1189mm at first), **Scale Ratio** (1.000), **AutoCAD** units (**mm**: change it if the file is in metres), **Centre Drawing on Paper** (ticked) and **Coordinate System** (**Cartesian**, or Surveyor, Northern or Southern Hemisphere), and maps AutoCAD colour numbers to AllyCAD pens. Press **Next >**.
3. **DWG Import: Font Mappings** pairs DXF fonts with AllyCAD ones (STANDARD and TXT to Modern, ROMANS to Roman and so on). Press **Finish**.

The drawing opens in its own window, with the DXF's layers in the layer box. It can look tiny on the A0 sheet: type `#zoom "W"` and click two corners round it. **Centre Drawing on Paper** moves the whole drawing to the middle of the sheet, so coordinates differ from the file's. Colours go by number, and AllyCAD's pens are not AutoCAD's colours: green (3) text arrives in pen 3, which is yellow. Line types may not survive the round trip: a dashed line can come back continuous.

CEX export turns an ellipse into a circle.

## Printing and plotting

This section is from the manual and the menu's help text, except that **File > Print** and **File > Zoom Print** were both seen to open the Windows Print box first.

* **File > Print** (Ctrl+P) shows the Windows print dialog, then **Printer Defaults**: **X Offset** and **Y Offset** in mm (positive moves right and down), **Minimum** and **Maximum Pen** (pen plotters; use 1 and 15 or objects in the other colours are left out), **Use Plotter Arcs** or **Print Arcs as Lines** (use the second if arcs vanish or come out as chords), **All Colours to Black**, and **Pen Mappings**.
* **Pen Mappings** give each screen colour a printed width in mm and a printed colour. They affect only lines whose own width is 0; a width set on the line wins.
* **Zoom Print** prints a chosen part at a chosen scale. **Print Setup** chooses the printer and paper. Check that the printer's paper size and orientation suit the drawing's.
* For a **pen plotter** use the fonts Modern, Roman or Script; other fonts are converted and their text plotted horizontally. Bitmaps print only on raster printers.
* **An HPGL plot file:** install an HP plotter driver, connect it to the FILE: port and print to it; you are asked for a file name.
* The **Plot** menu (Generate, Sheet File Editor) makes and edits plot sheets.

## Menu reference

The tables are taken from the program's menu file (`CAD.men`, in `Users\Public\Documents\Knowledge Base Software\Users\<user>`); the right-hand column is its own wording. A key in capitals in the File and Edit tables is the usual Ctrl or function key shown.

### File

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Clear All | `delall` | | Clear drawing memory |
| Open... | `fileopen` | Ctrl+O | Load a drawing from disk |
| New... | `filenew` | Ctrl+N | Start a new drawing |
| Load > Load Drawing... | `readanyfile` | | Load a drawing on top of current drawing |
| Load > Load Layers... | `loadlay` | | Load only specified layers |
| Load > Load Geom... | `loadgeom` | | Load geometry from a geometry file |
| Load > Load Bitmap... | `loadbitmap` | | Load a .BMP file |
| Load > Batch Load Bitmaps... | `bitmapbatch` | | Load all bitmaps from a folder |
| Load > Load Menu... | `loadmenu` | | Load a new Menu file |
| Load > Load Title Block | `exec ".\macro\loadtitl"` | | Load a predrawn title block |
| Save... | `filesave` | Ctrl+S | Save this drawing |
| Save As... | `filesaveas` | F12 | Save drawing under a new name |
| Save AllyCAD Dos... | `writedosally` | | Save drawing as a DOS Allycad drawing |
| Save Options > Save Settings... | `autosavedlg` | | Set parameters for Saving Drawings |
| Save Options > Edit Description... | `descrip` | | Edit drawing description |
| Save Options > Save Selected... | `storews` | | Save only selected portion of a drawing |
| Save Options > Save Layer... | `storelay` | | Save just specified layers |
| Save Options > Save Visible... | `storevis` | | Save just visible layers |
| Save Options > Save Geometry... | `storegeom` | | Save geometry to a file |
| Save Options > Save Bitmap... | `storebitmap` | | Save current view in raster format |
| Load Symbol file | `newsymfl` | | Load any drawing as a symbol file |
| Import / Export > Import HPGL | `importexp "H"` | | Import an HPGL file. |
| Import / Export > Import ASCII Text | `importexp "A"` | | Import an ASCII text file. |
| Import / Export > Import ArcView Shape File | `ReadShapeFile` | | Import an ArcView SHP file |
| Import / Export > Export Macro | `importexp "M"` | | Export entire drawing as a set of macros |
| Import / Export > Export Text | `importexp "T"` | | Export text in drawing to an ASCII file |
| Import / Export > Export ArcView Shape File | `WriteShapeFile` | | Export ArcView SHP files |
| Print... | `hardcopy` | Ctrl+P | Print or plot the drawing |
| Zoom Print... | `zoomplot` | | Print or plot a section of the drawing |
| Print Setup... | `printsetup` | | Setup printer |
| Exec Macro | `exec` | B | Execute a macro file |
| Compile Macro | `compilemac` | | Compile a macro |
| Encode Macro | `encode` | | Encode a macro so it will only run with a given serial number |
| Edit Macro | `edmacro` | | Edit a macro with the system default editor |
| Repair Drg File | `repair` | | Attempt to repair a damaged drawing file |
| Purge Duplicates/Redundant | `purge` | | Remove duplicate entities, unref. layers & blocks |
| Security > Authorize | `cyauthorize` | | Authorize the program |
| Security > Check Network Dongles... | `CheckNetworkSecurity` | | Toggle network security on/off |
| Security > Direct Transfer | `cyDirectTrans` | | Transfer disk security directly to another system |
| Security > Floppy Reg Transfer | `cyFloppyReg` | | Prepare a diskette for disk security transfer |
| Security > Floppy Transfer Out | `cyFloppyOut` | | Transfer disk security onto diskette from system |
| Security > Floppy Transfer In | `cyFloppyIn` | | Transfer disk security onto system from diskette |
| Exit | `quit` | Ctrl+F4 | Quit CAD |

The **Security** commands belong to the licensed product's copy protection and are not needed by the free edition. **Purge Duplicates/Redundant** and **Repair Drg File** are the two to try on a troublesome drawing.

### Edit

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Undo | `Undo` | Ctrl+Z | Undo last operation |
| Redo | `Redo` | | Redo last undo |
| Cut | `Cut` | Ctrl+X | Cut selected to clipboard |
| Copy | `Copy` | Ctrl+C | Copy selected to clipboard |
| Paste | `paste` | Ctrl+V | Paste from clipboard |
| Delete | `delselect` | Del | Delete selected |
| Select | `select` | | Select single objects |
| Select by Polygon | `selectpoly` | | Select by polygon |
| Selection Filters... | `selectdef` | | Set filters for selection |
| Clear Selection | `clearsel` | | Clear selection set |
| Select Normal | `selectnodes 0` | | Normal selection mode |
| Select Nodes | `selectnodes 1` | | Select and drag nodes (end points) |
| Move to Front | `movetofront` | | Move an object to front of drawing |
| Move to Back | `movetoback` | | Move an object to back of drawing |

### View

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Zoom Window | `#zoom "W"` | | Zoom window |
| Zoom Last | `#zoom "L"` | | Return to last zoom |
| Zoom Next | `#zoom "N"` | | Forward in sequence of remembered Zooms |
| Zoom All | `#zoom "A"` | | Zoom everything drawn |
| Zoom Paper | `#redraw` | R | Zoom to extents of currently selected paper |
| Zoom Scaled | `#zoom "S"` | | Zoom to a specific scale |
| Zoom Selected | `#zoom "E"` | | Zoom to a selection set |
| Zoom Real size | `#zoom "R"` | | Zoom so items screen shows final plotted size |
| Zoom View > 1 | `#zoom "V" "1"` | | Zoom to View 1 |
| Zoom View > 2 | `#zoom "V" "2"` | | Zoom to View 2 |
| Zoom View > 3 | `#zoom "V" "3"` | | Zoom to View 3 |
| Zoom View > 4 | `#zoom "V" "4"` | | Zoom to View 4 |
| Zoom View > 5 | `#zoom "V" "5"` | | Zoom to View 5 |
| Zoom View > 6 | `#zoom "V" "6"` | | Zoom to View 6 |
| Zoom View > 7 | `#zoom "V" "7"` | | Zoom to View 7 |
| Zoom View > 8 | `#zoom "V" "8"` | | Zoom to View 8 |
| Zoom View > 9 | `#zoom "V" "9"` | | Zoom to View 9 |
| Define Zoom View > 1 | `#zoom "D" "1"` | | Define Zoom View 1 |
| Define Zoom View > 2 | `#zoom "D" "2"` | | Define Zoom View 2 |
| Define Zoom View > 3 | `#zoom "D" "3"` | | Define Zoom View 3 |
| Define Zoom View > 4 | `#zoom "D" "4"` | | Define Zoom View 4 |
| Define Zoom View > 5 | `#zoom "D" "5"` | | Define Zoom View 5 |
| Define Zoom View > 6 | `#zoom "D" "6"` | | Define Zoom View 6 |
| Define Zoom View > 7 | `#zoom "D" "7"` | | Define Zoom View 7 |
| Define Zoom View > 8 | `#zoom "D" "8"` | | Define Zoom View 8 |
| Define Zoom View > 9 | `#zoom "D" "9"` | | Define Zoom View 9 |
| Toolbars... | `#toolbarpopup` | | Show toolbars popup memu |
| Magnify | `#magnify` | M | Zoom in at cursor location |
| Demagnify | `#demag` | D | Zoom out at cursor location |
| Pan | `#pan` | W | Pan cursor to center of screen |
| Long Pan | `#longpan` |; | Pan with pan box |
| Refresh | `#refresh` | S | Refresh screen at current scale |

Typing `#zoom "A"` (all), `#zoom "W"` (window: click two corners), `#redraw` (the paper) is often quickest. These `#` commands work on the command line but not inside a macro file ("Unrecognized macro command :#ZOOM"). **Define Zoom View 1-9** remembers a view; keys 1-9 return to it. **Toolbars** switches toolbars on and off.

### Draw

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Line (Chained) | `line` | | Draw joined lines |
| Lines (Pt to Pt) | `ptline` | | Draw a line, lift the pen, draw another line |
| Point | `point` | | Draw a point |
| Rectangle | `rect` | | Draw a rectangle |
| Arc 3 Point | `arc` | | Draw an arc by three points |
| Arc Radius | `arcr` | | Draw an arc by beginning and end points and radius |
| Circle | `cir` | | Draw a circle by center point and point on diameter |
| Circle Diameter | `cirdia` | | Draw up to 5 concentric circles by diameter |
| Circle 2 Point | `cir2p` | | Draw a circle by two points and diameter |
| Line Arc Line | `bentline` | | Draw line-arc-line with variable arc radii |
| Parallel Line | `parlline` | | Draw multiple parallel lines from the selected line |
| 1 Parallel Element | `parll1` | | Draw a single line or arc parallel to an existing element |
| Geometry Trace-Over > Fill Geom | `fillgeom` | | Draw entities by tracing over geometry lines and circles |
| Geometry Trace-Over > Fill Geom Cir | `fillgcir` | | Draw a circle by tracing over a geometry circle |
| Geometry Trace-Over > Fill Geom Arc | `fillgarc` | | Draw an arc by tracing over a portion of a geometry circle. |
| Ellipses > Ellipse | `ell` | | Draw an ellipse by centre point, aspect ratio and angle |
| Ellipses > Part Ellipse | `ellbit` | | Draw a full ellipse, then cut out part of it |
| Splines > Circular Spline | `spline` | | Draw a circular spline composed of arcs (and lines) |
| Splines > Cubic Spline | `curve` | | Draw a cubic curve between points composed of many line segments |
| Polyline | `pline` | | Draw a polyline |
| Bulged Polyline | `polybulge` | | Draw a polyline with bulges |
| Polygon | `exec ".\macro\polygon"` | | Draw a polygon |
| Symbol... | `symbol` | | Insert previously loaded symbols into a drawing |
| Sketch | `freehand` | | Freehand drawing (sketch) mode |

### Modify

Select first, then choose the command and answer its prompts. Typed with their answers (coordinates [h,v]), these work as follows:

| Typed | Result |
|---|---|
| `MOVE [0,0] [0,10]` | moves the selection by the offset between the two points |
| `ROTATE [0,0] "Y" 90 [#]` | rotates 90° about the point |
| `MIRROR [0,20] "N" "Y"` | adds a mirrored copy across the line through the point; the original stays |
| `SCALE [0,0] "N" 2 3` | scales by 2 horizontally and 3 vertically about the point |
| `REPEAT 3 "Y" [0,0] [0,10]` | three more copies, spaced by that offset |
| `REPEAT 3 "N" [0,0] 30` | three copies round the point at 30, 60 and 90° |
| `DROP [0,0] [0,10] [0,30] [#]` | a copy at each further point |
| `TRIM 2 "Y" [10,0] [30,10] [#]` | cuts two crossing lines back to their corner, keeping the sides you clicked |
| `FILLET 2 "Y" 5 [10,2] [2,10] [#]` | radius 5 fillet between two lines, trimming them |
| `CHAMFER "D" [10,0] [0,10] 5 10 [#]` | cuts 5 off the first line and 10 off the second and joins the cuts |
| `CHAMFER "A" [10,0] [0,10] 5 30 [#]` | cuts 5 off the first line, with the chamfer at 30° |
| `DIVIDE [20,0] [10,0] [#]` | splits a line in two at the point |
| `JOINLINE [5,0] [30,0] [#]` | joins two lines into one. Check the ends: joining a line from 0 to 10 with one from 20 to 40 gives a line from 10 to 40 |
| `SNIP "Y" "Y" "Y" [10,-5] [20,5] [#]` | removes what is inside a box and draws the box (first "N": a circle) |
| `STRETCH "Y" [30,-5] [#50,25] [40,0] [60,0]` | points inside the box move by the offset from the third point to the fourth |
| `EL2ARC [-50,-50] [#50,50] [#]` | turns the ellipse in the box into 12 arcs |
| `COPYTOLAYER "NAME"`, `WSNEWLAY "NAME"` | copies or moves the selection to a layer |

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Stretch | `stretch` | | Stretch all or part of the selected entities |
| Move | `move` | | Move the selected entities |
| Move Point | `exec ".\macro\movept"` | | Move a point |
| Mirror Image | `mirror` | | Create a mirror image of the selected entities |
| Scale | `scale` | | Scale the entire selected entities along both axes |
| Repeat | `repeat` | | Create a repeated pattern of the selected entities |
| Drop | `drop` | | Drop one or more copies of the selcted entities |
| Rotate | `rotate` | | Rotate the selected entities |
| Trim | `trim` | | Trim a single line |
| Trim Length | `trimlinelen` | | Trim a single line to a specified length |
| Multi Line Trim | `trimmultiline` | | Trim multiple lines to a specified line |
| Fillet | `fillet` | | Fillet lines or arcs |
| Chamfer | `chamfer` | | Chamfer lines or arcs |
| Divide/Extend | `divide` | | Divide or extend a line or arc |
| Divide/Edit | `exec ".\macro\divedln"` | | Divide and edit part of a line |
| Join Lines | `joinline` | | Join two lines into one |
| Cut and Rub | `exec ".\macro\cut&rub"` | | Cut a line and delete the segment |
| Snip | `snip` | | Snip out a box or circle |
| PolySnip | `polysnip` | | Snip out a polygon |
| Move Selected->New layer... | `wsnewlay` | | Move the selected entities to a different layer |
| Copy Selected->New layer... | `copytolayer` | | Copy the selected entities to a different layer |
| Ellipse2Arcs | `el2arc` | | Convert ellipse into 12 arcs |
| Transform | `Transform` | | Apply Helmert transform to drawing |
| Clarke->WGS84 (SA Only) | `KNBTransform` | | Convert Clarke drawing to WGS84 |
| Edit IDs | `GISNewID` | | Edit ID's assigned to entities |

### Geometry

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Cross | `gcross` | | Draw a geometry cross |
| Slope Line | `glineslp` | | Draw a slope geometry line through a point at a given angle |
| Point-Point Line | `glinepp` | | Draw a point to point geometry line |
| Parallel Line | `glineprl` | | Draw a geometry line parallel to another line |
| Circle | `gcir` | | Draw a geometry circle by center and point on circumference |
| Circle Diameter | `gcirdia` | | Draw a geometry circle by center and diameter |
| Circle Tan LL | `gctanll` | | Draw a geometry circle tangent to two lines |
| Circle Tan LC | `gctanlc` | | Draw a geometry circle tangent to a line and a circle |
| Circle Tan CC | `gctancc` | | Draw a geometry circle tangent to 2 circles |
| Circle Tan 3L | `gctan3l` | | Draw a geometry circle tangent to 3 lines |
| Circle Tan LPtRad | `gctanlp` | | Draw a geometry circle tangent to a line, with a point on the radius |
| Circle Tan CPtRad | `gctancpt` | | Draw a geometry circle tangent to a circle, with a point on the radius |
| Circle 3 Point | `gc3point` | | Draw a geometry circle through 3 points |
| Line Tan C | `glntanc` | | Draw a geometry line tangent to a circle |
| Line Tan CC | `glntancc` | | Draw a geometry line tangent to 2 circles |
| Perp Bisector | `glnperpb` | | Draw a perpendicular bisector |
| Divide Line Equally | `exec ".\macro\divideline"` | | Divide a line equally with geometry lines |
| Divide Arc/Circle Equally | `exec ".\macro\dividearc"` | | Divide an arc or circle equally with geometry circles |
| Make Geometry | `makegeom` | | Copy an existing entity to geometry |
| Switch Geometry On/Off | `toggeom` | | toggle display of geometry lines on and off |
| Delete Geometry El | `delgeoel` | | Delete a Single Geometry Element |
| Delete All Geometry | `delgeom` | | Delete All Geometry |

### Annotate

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Add Text... | `text` | | Add text to the drawing |
| Edit Text > Edit Text | `edtext "E"` | | Edit a text object |
| Edit Text > Move Text | `edtext "M"` | | Move a text object |
| Edit Text > Scale Text | `edtext "S"` | | Scale a text object |
| Edit Text > Change Text Parameters | `edtext "C"` | | Change the current text parameters |
| Set Alignment... | `setalign` | | Set up alignment defaults |
| Align | `align` | | Align selected objects |
| Horizontal Dimension | `hdim` | | Annotate the horizontal dimension of a line |
| Vertical Dimension | `vdim` | | Annotate the vertical dimension of a line |
| Slope Dimension | `sdim` | | Annotate a line along its slope |
| Angular Dimension | `adim` | | Annotate an angle between two lines |
| Radial Dimension | `rdim` | | Annotate a circle or arc with radius |
| Ordinate Dimension | `odim` | | Enter an ordinate dimension |
| Survey Dimension | `surveydm` | | Annotate a line with distance and bearing |
| Edit Dimension > Edit Dimension Properties | `eddim` | | Edit existing dimension text or properties |
| Edit Dimension > Cut Dimension Line | `cutdimln` | | Cut existing dimension witness line |
| Edit Dimension > Alter Dimension | `dimalter` | | Alter entity by changing dimension text |
| Add Arrow | `arrow` | | Draw an arrow |
| Add Balloon | `balloon` | | Enter text in a balloon with an arrow |
| Add/Rem Text Bubble | `addrbaln` | | Add or remove a bubble around existing text |
| Enter Hatch/Solid Fill | `hatch` | | Choose a hatch pattern and draw it after choosing a hatch perimeter |
| Alter Existing Hatch | `addhatch` | | Change the hatch pattern for an existing entity |
| Draw All Hatch | `plothat` | | Redraw, showing all hatch patterns |
| Draw Selected Hatch | `plotwhat` | | Redraw, showing hatching for selected entities |
| Pick Index from Hatch | `pickhatx` | | Pick index from existing hatch |
| Hatch -> Lines | `hatchtol` | | Convert a hatch pattern into individual lines |
| Label Coord | `labcoord` | | Create coordinate labels point by point or in a table |
| Coordinate Table | `coordtable` | | Create a coordinate table and/or label coordinates |

**Edit Text** changes, moves or rescales existing text. **Set Alignment** then **Align** lines up selected objects. **Label Coord** and **Coordinate Table** write out point coordinates.

### Tools

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Lock Cursor > Lock to Line | `#lockang "L"` | | Choose a line to define the cursor lock angle |
| Lock Cursor > Jump and Lock Line | `#lockang "J"` | | Jump to a line, and use it to define the cursor lock angle |
| Lock Cursor > Lock Geom Line | `#lockang "G"` | | Choose a geometry line to define the cursor lock angle |
| Lock Cursor > Lock Keyboard | `#lockang "K"` | | Lock the cursor to an angle entered from the keyboard |
| Lock Cursor > Lock Arc | `#lockang "A"` | | Lock the cursor to an arc or circle |
| Lock Cursor > Lock GeomCir | `#lockang "C"` | | Lock the cursor to a geometry circle |
| Lock Cursor > Perpendicular | `#yperp` | Y | Toggle the lock angle by 90 degrees from the current setting |
| Lock Cursor > 120 deg | `#iso120` |. | Set the lock angle to 120 degrees for isometric drawing |
| Lock Cursor > Hold | `#cursorhold` | + | Toggle the cursor angle lock state |
| Lock Cursor > Unlock | `#lockang "U"` | ^K | Unlock the cursor from the current angle lock |
| Jumps > Jump to Grab All Cursor | `#jumpall` | A | Jump to the nearest point inside the graball cursor, if any |
| Jumps > Geom Intersection | `#jumpgeom` | I | Jump to the nearest geometry intersection |
| Jumps > Jump Grid | `#jumpgd` | G | Jump to the nearest grid point |
| Jumps > Jump Any Intersection | `#jumpint` | 0 | Jump to the nearest interesction of any type |
| Jumps > Jump Point | `#jumppt` | J | Jump to the nearest point of any type |
| Jumps > Jump Circle Center | `#jumpcen` | * | Jump to the nearest circle or arc center |
| Jumps > Jump Near Element | `#jumpnear` | N | Jump to the nearest element of any type |
| Jumps > Jump Mid Point Line | `#jumpratio .5 "Y"` | C | Jump to mid point of line |
| Jumps > Last Fixed | `#jumpfixed` | X | Jump to the last fixed point, as indicated by the hedgehog |
| Jumps > Ratio Jump | `#jumpratio` | O | Jump a fixed ratio between two points or along a line |
| Jumps > Move to Coordinates | `#curtocoordenter` | U | Move to a given coordinate value |
| Jumps > Polar Move | `#polarenter` | P | Move a given angle and distance |
| Show Nodes | `shownode` | | Temporarily display all nodes in the drawing |
| Dump Data... | `dumpdata` | | Dump out the drawing into an ASCII debug file |
| Grid... | `#griddef` | | Change grid parameters |
| Measure | `#querydist` | | Compute the distance between two points |
| Polygon Area | `qryarea` | | Compute the area and perimeter of a polygon |
| Add Data Item | `data` | | Add a data item to the drawing |
| Edit Data Item | `editdata` | | Edit existing data item |
| Query Entity | `queryel` | | Query an entity for all of its properties |
| Bill of Materials... | `bom` | | Create a Bill of Materials |
| Tidy Polygons | `tidypoly` | | Tidy polygons, remove duplicate lines |
| Line to Polyline | `linetopoly` | | Convert connected line segments to a polyline |
| Arc to Points | `arctopnts` | | Convert selected arc to points |
| Expand | `expand` | | Create an expanded detail of a portion of the drawing |
| Toggle ID mode | `TogIDMode` | | Toggle creation of ID's for new entities |
| Bitmap List | `EDITIMAGELIST` | | Display a list of bitmaps in this drawing |
| Locate Text | `FINDTXT` | | Locate a specified text string |

* **Measure** (Q): at "Distance .. enter first point" click two points; a box gives Slope Distance, y Distance, x Distance and Angle. Remember that on surveyor axes "y" is the horizontal one.
* **Query Entity** (also a right click on the green Done button) reports on the object you pick. **Polygon Area** measures an area. **Bill of Materials** counts named objects and their data.

**Seen in 3.60** (each run by its typed command; this is what came first):

* **Show Nodes** draws them with no prompt. **Dump Data** asks which layers to dump. **Grid** opens Grid Settings (X and Y grid spacing, display density, Grid On).
* **Measure** asks for the first point (space bar ends). **Polygon Area** shows no prompt text.
* **Add Data Item** asks for its location; **Edit Data Item** and **Query Entity** ask you to select one. **Locate Text** asks for the text, with `*` and `?` wildcards.
* **Bill of Materials** opens "Select BOM Template file" (`*.BTM`). **Line to Polyline** asks whether to delete the line segments afterwards. **Arc to Points** asks for an arc. **Expand** asks whether to expand inside a box (else a circle).
* **Bitmap List** says "No bitmaps are loaded in this drawing" when there are none.

### Objects

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Begin New Object | `startpat` | | Place all following entities into a new object |
| Group into Object | `linksel` | | Group all selected entities into an object |
| Explode Object | `explode` | | Explode grouped objects |
| Show Objects | `showobjs` | | Show all objects, one at a time |
| List Objects | `listpat` | | List, count and measure all objects |
| Make Symbol | `makesym` | | Group entities together to make a symbol |
| Edit Object > Change Name | `renampat` | | Change the name of an object |
| Edit Object > Change Parent | `parent` | | Change the parent (owner) of an object |
| Edit Object > Change Hook Point | `chpthook` | | Change the insertion point of an object |
| Update Objects | `renew` | | Update all objects with the same name as the current object |
| Count Named Objects | `exec ".\macro\countobjects"` | | Count how many object exist with a given name |
| Select Current Object | `setcurobj "!"` | | Select an object and make it the current one |
| Blink Current Object | `blnkcurobj` | | Highlight the current object to help locate it |
| Create Block | `block` | | Convert Selected items into a block |
| Insert Block | `insertint` | | Insert a previously created block into the drawing |

An **object** is a named group of entities, such as a symbol you have placed; **blocks** (Create Block, Insert Block) are the AutoCAD-like kind.

**Seen in 3.60** (first response to each typed command):

* **Begin New Object** asks for the object name, **Group into Object** for a name for the new object, **Make Symbol** for a symbol name (blank stops), **Create Block** for a block name, **Insert Block** opens "Select Block".
* **Explode** with nothing selected asks you to select entities first.
* **Show Objects** asks for a layer (`*` all); **List Objects** asks whether to take all layers or only the displayed ones.
* **Change Name** asks for an object name or a pick; **Change Parent** for the new parent name; **Change Hook Point**, **Select Current Object** and **Count Named Objects** ask you to pick an object (space bar ends counting).

### Plot

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Generate | `Plot` | | Generate a plot |
| Sheet File Editor | `SheetEdit` | | Create/Edit plot sheets |

### Turn (vehicle turning paths)

| Menu item | Typed command | First prompt or box | What it is for |
|---|---|---|---|
| Setup | `TurnSetup` | not recorded | Track options for a turning-path run. |
| Vehicle Dimensions | `TurnVehicleDims` | not recorded | Sizes of the vehicle. |
| Line Arc Line | `TBENTLINE` | not recorded | Line-arc-line construction with arc radii you choose, used to lay out a path. |
| Define Path > Manual Tracking | `TurnDefinePathManual` | not recorded | Define the path the vehicle follows, segment by segment. |
| Define Path > Auto Tracking | `TurnDefinePathAuto` | not recorded | Define the path the vehicle follows, automatically. |
| Run Simulation | `TurnRunSimulation` | not recorded | Run the vehicle along the path. |
| Minimum Envelope > Minimum Envelope Setup | `TurnMinCircleSetup` | not recorded | Settings for the turning circle (envelope). |
| Minimum Envelope > Create Minimum Envelope | `TurnMinCircleRun` | not recorded | Draw the smallest envelope the vehicle turns in. |
| Add Profile | `TurnAddProfile` | not recorded | Draw the vehicle's outline on the drawing. |
| Delete Run | `TurnDeleteRun` | not recorded | Remove the last simulation. |
| Display Results | `TurnShowResults` | not recorded | Show the results. |

The Turn tools check whether a vehicle can get round a layout. At the start only **Define Path** and **Minimum Envelope** are available; the rest are greyed. The order of work is: define the vehicle's path (manually with line-arc-line segments, or automatically), set up the track options and vehicle dimensions, **Run Simulation**, then **Add Profile** and **Display Results**.

The last two columns: the prompt or box is what appeared when the typed command was run in 3.60; what it is for is retold from the program's help file, and marks rows where nothing of the tool itself appeared. Where it says "not recorded", typing the command name gives only the box "Unable to find function". Choose the item from the menu instead: **ToolKit > Architectural > Setup** opens the "Architectural Setup" dialog, with the paths of its initialization file and symbol file.

### Settings

| Menu item | Typed command | Key | The program's own help text |
|---|---|---|---|
| Drawing Settings... | `drawdef` | | Set drawing defaults such as scale, coordinate system, and paper size |
| View Settings... | `#viewdef` | | Set viewing defaults such as background color and annotation settings |
| Re-Center Paper | `centerpaper` | | Recenter the sheet of paper on the drawing |
| Sheet size and scale | `#exec ".\macro\newscale"` | | Set sheet size and scale, for ISO 'A' sizes precede with a 1 (eg 13 = A3) |
| Change Magnify Factor | `#chmag` | | Change the default Magnify Factor |
| Line Defaults... | `#linetype` | | Change the line defaults |
| Polyline Defaults... | `plinedef` | | Set polyline defaults |
| Parallel Defaults... | `parlldef` | | Set defaults for multiple parallel lines |
| New Geometry Color... | `geomlinepen` | | Change the geometry linetype and color |
| Set Text Defaults... | `#textdef` | | Set the default text parameters, such as size, font, and color |
| Set Dim Defaults... > Dim Defaults... | `dimdef` | | Set the default dimension parameters, such as color, font, and arrow style |
| Set Dim Defaults... > Survey Dim Defaults... | `surveydimsetup` | | Set the defaults for survey dimensions |
| Set Arrow Defaults... | `arrowdef` | | Set the arrow default parameters |
| Set Balloon Defaults... | `fitballn` | | Set the balloon default parameters |
| DXF/DWG Conversion Settings... | `dxfsettings` | | Set font and pen mappings for DXF/DWG conversions |
| AllyCAD DOS Conversion Settings... | `doscadsettings` | | Set linetype and pen mappings for DOS Cad conversions |
| Virtual Memory Settings... | `setvmem` | | Set virtual memory stuff |
| Digitizer Settings... | `setdigitizer` | | Set digitizer comport, scaling etc. |
| System Settings... | `systemdef` | | Set system defaults (macrocompile, ask logon etc.) |
| Set Current Layer... | `newlayer` | | Choose which exisitng layer will be the current layer |
| Set Visible Layers... | `showlayer` | | Choose which layers are visible |
| Layer Settings... | `editlay` | | Create, scale, and set layers as current and visible |

* **Drawing Settings:** Paper Size, Portrait/Landscape; Scale Type Metric/Custom; Paper Units (1 mm = 1 drawing unit of metres at first); Scale Ratio 1:1000; **Coordinate System** Cartesian/Surveyor; Number of Decimals 3; Isometric Grids; Surveyor Setup; Angular Format.
* **Line Defaults** (also `LINETYPEDLG`): line type, pen, Width in mm, Take From, Apply.
* **Sheet size and scale**, **Re-Center Paper**, **View Settings**, **System Settings**, **Virtual Memory** and **Digitizer** cover the display and the machine.

### ToolKit

The ToolKit entries are ready-made macros (in the `Toolkit` folder) for particular trades: General, Architectural, Civil, Mechanical, Structural, Survey and the South African survey plan tools (SG diagram, general plan, sectional plan). Each prompts for what it needs, and **ToolKit > Help** describes them.

| Menu item | Typed command | First prompt or box | What it is for |
|---|---|---|---|
| General... > Calculator | `exec ".\toolkit\general\ap_calc"` | box "Could not open calculator" | Starts the Windows calculator. |
| General... > Batch Print | `exec ".\toolkit\general\batch_print"` | box "Please uncheck (Open Creates a new window) in system settings" | Print many .DRG files in one go. |
| General... > File Converter | `exec ".\toolkit\general\ap_filecon"` | box "Please uncheck (Open Creates a new window) in system settings" | Convert many files between DRG, DWG, DXF and CEX. |
| General... > Read Excel Table | `exec ".\toolkit\general\ap_readexcel"` | file box "Select AllyCad drawing from folder and click Open" | Read a table from Microsoft Excel and write it on the drawing. |
| General... > Layer Info on Plot | `exec ".\toolkit\general\ap_plotinfo"` | "Set text defaults ?" | Write the plot date and the visible layers on the drawing. |
| General... > Divide an Angle | `exec ".\toolkit\general\ap_equalang"` | "Select first line (Space to exit)" | Split the angle between two lines into equal parts. |
| General... > Divide a Line | `exec ".\toolkit\general\ap_equaldiv"` | none recorded | Mark a line off into equal parts, with ticks or circles. |
| General... > Total Line Length | `exec ".\toolkit\general\ap_linesumlist"` | none recorded | Add up the lengths of the lines on one layer. |
| General... > Hide Layer | `exec ".\toolkit\general\ap_hide_layer"` | "Show the name of the layer being hidden (else just hide) ?" | Switch off a layer by clicking an object on it. |
| General... > Line/Pen by Layer | `exec ".\toolkit\general\ap_lp_layer"` | "Convert all lines(255) and pens(256) by layer to normal line and pen number ?" | Turn "by layer" line types and pens into ordinary ones. |
| General... > Arc Text | `exec ".\toolkit\general\arctext"` | "Use current settings (else change settings)?" | Write text along an arc. |
| General... > Revision Cloud | `exec ".\toolkit\general\ap_cloud"` | "Use current settings (else change settings)?" | Draw a cloud outline with a revision note in it. |
| General... > Auto Number | `exec ".\macro\autonum"` | "Enter text height in mm" | Place numbers or text that count up with each click. |
| General... > Draw Centrelines | `exec ".\toolkit\general\centrelines"` | "Enter lengths of horizontal and vertical lines" | Draw a pair of crossing centre lines. |
| General... > Draw Chamfered Rect | `exec ".\toolkit\general\chamferect"` | "Enter chamfer value" | Rectangle with all four corners chamfered. |
| General... > Draw Filleted Rect | `exec ".\toolkit\general\filletrect"` | "Enter fillet radius" | Rectangle with all four corners rounded. |
| General... > Set Layer from Element | `exec ".\macro\chlay"` | "Select element in layer you want to change to." | Make an element's layer the current one (also Shift+L). |
| Architectural... > Setup | `ARCHSETUP` | not recorded | Name the settings and symbol files the architectural tools need. |
| Walls > Draw | `ARCHDRAWWALLS` | not recorded | Draw plans of walls: internal (single) or external (two leaves and a cavity). |
| Walls > Settings | `ARCHSETWALLS` | not recorded | Set the wall thickness, pens and drawing method. |
| Roof Line > Add to Plan | `ARCHROOFLINE` | not recorded | Add the roof line (eaves) to a plan, for drawing elevations. |
| Roof Line > Settings | `ARCHSETROOFLINE` | not recorded | Set pen, line type and eaves overhang. |
| Roof Line > Place Symbols | `ARCHPLACESYM` | not recorded | Place door and window symbols on the plan. |
| Elevations > Draw | `ARCHDRAWELEV` | not recorded | Draw north, east, south and west elevations from the plan. |
| Elevations > Settings | `ARCHSETELEV` | not recorded | Set eaves height, pen and line type. |
| Roof > Add to Elevation | `ARCHDRAWROOF` | not recorded | Draw a roof on an elevation. |
| Roof > Settings | `ARCHSETROOF` | not recorded | Set roof pitch, pen and line type. |
| Cross Sections > Draw | `ARCHDRAWXSECT` | not recorded | Cut horizontal and vertical sections from the plan. |
| Cross Sections > Settings | `ARCHSETXSECT` | not recorded | Set pens and line types of sections. |
| Stairs > Draw | `ARCHDRAWSTAIRS` | not recorded | Draw staircases in plan and elevation. |
| Stairs > Settings | `ARCHSETSTAIRS` | not recorded | Set treads, railings and landing. |
| Civil... > Cut and Fill Lines | `exec ".\toolkit\civil\ap_cut&fill2"` | none recorded | Draw bank cut and fill line symbols between shoulder and toe lines. |
| Civil... > Sewer Capture | `exec ".\toolkit\civil\ap_sewer"` | "Use previous settings (else enter new settings)?" | Draw sewer manholes and pipes with manhole labels. |
| Mechanical... > Setup | `MECHSETUP` | not recorded | Line types and pens used by the mechanical tools. |
| Fasteners > Bolts | `MECHDRAWBOLTS` | not recorded | Bolts in side or end view from stored or new sizes, singly or repeated. |
| Fasteners > Nuts | `MECHDRAWNUTS` | not recorded | Nuts in side or end view. |
| Fasteners > Socket Screws | `MECHDRAWSCREWS` | not recorded | Socket and cap screws in side or plan view. |
| Fasteners > Rivets | `MECHDRAWRIVETS` | not recorded | Rivets in side or plan view. |
| Fasteners > Pins/Dowels | `MECHDRAWPINS` | not recorded | Pins and dowels in side or plan view. |
| Fasteners > Drill Holes | `MECHDRAWHOLES` | not recorded | Drilled and tapped holes in side or plan view. |
| Fasteners > Draw Slots | `MECHDRAWSLOTS` | not recorded | Plan view of slots, with optional centre lines. |
| Fasteners > Draw Circles + CL | `MECHDRAWCIRCLECL` | not recorded | Several concentric circles with a centre-line cross. |
| Fasteners > Add CL to Circle | `MECHADDCLTOCIRCLES` | not recorded | Add centre lines to circles or arcs already drawn. |
| Annotate > Annotation Setup | `MECHANNOTATIONSETUP` | not recorded | Defaults for the mechanical annotations. |
| Annotate > Welds | `MECHDRAWWELDS` | not recorded | Weld symbols. |
| Annotate > Tolerances | `MECHDTOLERANCES` | not recorded | Geometric tolerance (feature control) frames. |
| Annotate > Datum | `MECHDTOLDATUM` | not recorded | Datum symbol. |
| Annotate > Surface Finish | `MECHDSURFACEFINISH` | not recorded | Surface finish symbols. |
| Components > Draw Springs | `MECHDRAWSPRINGS` | not recorded | Side and plan view of a helical spring. |
| Components > Draw Shaft | `MECHDRAWSHAFTS` | not recorded | Side elevation of a shaft you define. |
| Components > Draw Gear | `MECHDRAWGEARS` | not recorded | Spur gears. |
| Components > Draw Links | `MECHDRAWLINKS` | not recorded | Three kinds of mechanical link. |
| Components > Draw Flanges | `MECHDRAWFLANGES` | not recorded | Flanges with 2, 3 or more holes. |
| Components > Rect to Round Duct | `MECHRECTRND` | not recorded | Views and flat development of a rectangle-to-round duct piece. |
| Draw Tables > Coordinate Table | `MECHCOORDTABLE` | not recorded | Table of point coordinates picked on the drawing. |
| Draw Tables > Parts List | `MECHPARTLIST` | not recorded | Parts table; can be exported as CSV. |
| Draw Tables > User Table | `MECHTABBOX` | not recorded | General-purpose table; imports and exports CSV. |
| Structural... > Building Grid | `exec ".\toolkit\structural\ap_buildgrid"` | list of choices, among them "Column Bases", "Settings", "Exit" | Draw a building grid. |
| Structural... > Steel Sections | `exec ".\toolkit\structural\ap_section.mbf"` | none recorded | Draw hot-rolled or cold-rolled steel sections. |
| Survey... > Street Numbers | `exec ".\toolkit\survey\ap_streetnum"` | none recorded | Write street numbers, level or square to the street. |
| Survey... > Coordinate Constant | `exec ".\toolkit\survey\ap_constant"` | none recorded | Add or take off a constant from a file of coordinates. |
| Survey... > Draw North Sign | `exec ".\toolkit\survey\ap_northsign"` | "Use current defaults (else change defaults) ?" | Draw a true north sign. |
| Survey... > Draw Grid Crosses | `exec ".\toolkit\survey\ap_gridcross"` | "Use current defaults (else change defaults) ?" | Draw coordinate grid crosses. |
| Survey... > Import Points | `exec ".\toolkit\survey\loadcrd"` | file box "Coordinate File" (*.DAT) | Read points (number, Y, X, height) from a .DAT file. |
| Survey... > Add Point | `exec ".\toolkit\survey\addpt"` | "Enter point number (else blank to exit)" | Add numbered coordinate points. |
| Survey... > Export Points | `exec ".\toolkit\survey\exportpt"` | file box "Export Points to File" (*.DAT) | Write imported points out to a file. |
| Survey... > Jump to Points | `exec ".\toolkit\survey\jump2pt"` | "Enter zoom scale factor (1000 = 1:1000)" | Go to a point by its number. |
| Survey... > Auto Join Points | `exec ".\toolkit\survey\autojoin"` | file box for a *.DAT file | Join points listed as pairs in a file. |
| Survey... > Connect Points | `exec ".\toolkit\survey\connect"` | "Add distance and bearing (else none) ?" | Join points by typing their numbers. |
| Survey... > Traverse | `exec ".\toolkit\survey\traverse"` | "Indicate setup station" | Flat traverse: lines by distance and angle. |
| Survey... > Tachy Shots | `exec ".\toolkit\survey\tachyshot"` | "Indicate the setup station" | Calculate and draw points from tacheometric field readings. |
| Survey... > Splays | `SURVEYSPLAYS` | not recorded | Splay corners and block-corner offset lines. |
| SG Diagram... > Setup | `SGDIAGRAMEDITOR` | not recorded | Settings for Surveyor General (SG) diagrams, from an .ini file. |
| SG Diagram... > Trace Figure | `SGTRACEPOLYAREA` | not recorded | Make an SG diagram by tracing a figure on a layout drawn with lines, not polylines. |
| SG Diagram... > Adjust Drawing | `SGADJUSTDRAWING` | not recorded | Change picked lines to the default line type. |
| General Plan... > Setup | `SGGENPLANEDITOR` | not recorded | Settings for South African general plans, from an .ini file. |
| General Plan... > Insert Titleblock | `SGINSERTBORDER` | not recorded | Draw the title block on the plan. |
| General Plan... > Insert Heading | `SGINSERTHEADING` | not recorded | Write the general plan heading from a set of questions. |
| General Plan... > Erf numbering and Area Table | `SGAREATABLE` | not recorded | Number the erven (plots) and/or add their area table. |
| Add Dimensions... > Dimension Erf | `SGADDSURVEYDIMS` | not recorded | Survey dimensions round a whole erf. |
| Add Dimensions... > Point-Point Dimension | `SGADDSINGLESURVEYDIMS` | not recorded | A single survey dimension between two points. |
| Add Dimensions... > Multiple Dimension | `SGADDMULTISURVEYDIMS` | not recorded | Survey dimensions for many erven, picked by a layer of erf numbers. |
| Add Dimensions... > Outside Figure Table | `SGTRACEAREA` | not recorded | Table of the outside figure. |
| Add Dimensions... > Block Corners Table | `SGBLOCKTABLE` | not recorded | Table of block corners. |
| Add Dimensions... > Reference Mark Table | `SGREFERENCEMARKS` | not recorded | Table of reference marks. |
| Add Dimensions... > Control Coords Table | `SGTRIGBEACONS` | not recorded | Table of trigonometrical beacons and town survey marks. |
| Sectional Plan... > Setup | `SGSECTIONEDITOR` | not recorded | Settings for sectional-title plans. |
| Sectional Plan... > Section Manager | `SGSECTIONMGR` | not recorded | List of sections with floor areas and PQ (participation quota). |
| Sectional Plan... > Trace section | `SGSECTIONTRACES` | not recorded | Define a section by tracing it on the base drawing. |
| Generate... > Sheet 1 | `SGSECTIONGENS1` | not recorded | New drawing: sheet 1 of the sectional plan from its template. |
| Generate... > Block Plan | `SGSECTIONGENBP` | not recorded | New drawing: block plan made by tracing the outside figure. |
| Generate... > Floor plan | `SGSECTIONGENFP` | not recorded | New drawing: floor plan of chosen sections. |
| Generate... > PQ sheet | `SGSECTIONGENPQ` | not recorded | New drawing: the participation quota (PQ) schedule. |
| Help | `exec ".\toolkit\general\ap_appsHelp"` | | Help for the ToolKit applications |

For example, **Draw Filleted Rect** asks "Enter fillet radius", then "Indicate position of rectangle 1st corner (spacebar to exit)": two clicks give a rounded rectangle.
The survey tools that read or jump to numbered points need the drawing to be in surveyor mode.

The last two columns: the prompt or box is what appeared when the typed command was run in 3.60; what it is for is retold from the program's help file, and marks rows where nothing of the tool itself appeared. Where it says "not recorded", typing the command name gives only the box "Unable to find function". Choose the item from the menu instead: **ToolKit > Architectural > Setup** opens the "Architectural Setup" dialog, with the paths of its initialization file and symbol file.

### Windows and Help

| Menu item | Typed command | First prompt or box | What it is for |
|---|---|---|---|
| Cascade | `windowcascade` | none recorded | Overlap the open drawing windows. |
| Tile Horizontally | `windowtilehorz` | none recorded | Arrange all open windows so that none overlaps, in the horizontal arrangement. |
| Tile Vertically | `windowtilevert` | none recorded | The same in the vertical arrangement. |
| Close All | `windowcloseall` | none recorded | Close all drawings. |
| Toggle Legend Window | `LegendShow` | not recorded | Show or hide the Legend window. |
| How to Use Help | `helphelp` | on a Windows without the old help viewer: box `Cannot find "WINHELP.HLP". Do you want to find this file yourself?` | Help on using Windows help. |
| Version Checking | `configvercheck` | not recorded | How often the program checks for a new version. |

## Toolbar buttons with two actions

Buttons whose right click does something different from the left:

| Button | Left click | Right click |
|---|---|---|
| Print | Print | Zoom Print |
| Arrow (select) | Select | Select nodes |
| Delete selected | Delete selected | Clear selection |
| Visible layers | choose visible layers | current layer only |
| Layer editing | Layer Settings | set current layer from an element |
| Dimensions | dimension popup | Dimension Settings |
| Survey dimensions | survey dimension | survey dimension settings |
| Define Turn path | manual path | automatic path |
| Minimum envelope | setup | create |
| Geometry on/off | show/hide geometry | geometry line and pen |
| Text | draw text | text defaults |
| Freehand snap | Freehand | big cursor |

The right-hand pen colours set the current pen; the line type and layer boxes are at the top. Drag or close toolbars as you like; **View > Toolbars** brings them back.

## Keyboard shortcuts

From the program's menu file. Press them with the cursor in the drawing, not in the command line. "Shift" means the capital letter.

| Key | Does | Key | Does |
|---|---|---|---|
| Ctrl+N / Ctrl+O / Ctrl+S / F12 | new, open, save, save as | Ctrl+P | print |
| Ctrl+Z | undo | Ctrl+X / C / V | cut, copy, paste |
| Del | delete selected | Ctrl+A | select by name, all |
| Ctrl+F4 | quit | B | run a macro |
| R | zoom to paper | S | refresh |
| M / D | magnify / demagnify at the cursor | W /; | pan / pan with a box |
| Z | zoom | 1-9 | stored zoom views |
| A, I, G, 0, J, N | jumps (see Jumps) | C / Shift+C | jump to mid point (with / without prompts) |
| O | ratio jump | X | jump to last fixed point |
| U | move to coordinates | P | polar move |
| H | home | Q | measure a distance |
| K / Ctrl+K | lock angle / unlock | Ctrl+U | lock (keyboard angle) |
| Y | perpendicular lock | L / Shift+L | visible layers / layer from element |
| T / Shift+T | take line style / text style from an element | Ctrl+L | line |
| Shift+A, E, F, G, I, J, N, P, Z; Ctrl+T | snap modes | F, V, Shift+V, Ctrl+I, Ctrl+D | small helper macros (line position, quad snap and jump, line intersection, DOS drawing) |

## Macros

A macro is a plain text file (.MAC) of commands, one per line. Run it with **File > Exec Macro** (key B) or by typing `EXEC "C:\folder\name.mac"`. **Edit Macro** opens it in the system editor, **Compile Macro** compiles it, and **Encode Macro** ties it to a serial number. The program's `Macro` folder holds many examples.

### The language

It is like BASIC with some C.

* Statements: commands (`CIR [X,Y] [X+R,Y] [#]`), assignment (`L=R+5`, `N$="text"`), control (`IF` / `ELSE`, `WHILE`, `SWITCH` / `CASE`, `BREAK`, `PROC` / `ENDPROC`, `CALL`, `EXIT`, `END`), coordinate input (`CUR "Enter circle centre" X Y K`) and data input (`ENTER "Type circle radius" R`).
* The braces `{ }` of `WHILE` and `IF` go on their own lines.
* Numeric variables are 64-bit floating point, names up to 31 characters, case ignored. String variables end in `$`.
* `REM` starts a comment, and so does `!` as the first character of a line. `!` elsewhere presses Enter and usually dismisses a command's dialog (`HARDCOPY !` prints at once); in a condition it means NOT. `&` is AND, `|` is OR, `#` is "not equal".
* Maths: `+ - * /`, `SQRT INT ABS LN SIN COS TAN ASIN ACOS ATAN ATAN2`. Strings: `VAL$ JOIN SUBSTR$ LEN STRCMP VAL NUM CHR$ STRSTR STRUPR STRLWR TRIM$`. Files: `READ`, `READLN`, `CLOSE`, `REWIND`, `TELL`, `SEEK`. `ENQUIRE` reads settings (scale, paper size, units and so on). DDE commands talk to other programs.

### Coordinates in commands

The first number is always horizontal, the second vertical.

| Form | Meaning |
|---|---|
| `[10,20]` | a point |
| `[%100,100]` | a point that also becomes the base for `@` |
| `[@5,0]` | relative to the base set by the last `%`, **not** to the previous point; with no `%`, the same as `[5,0]` |
| `[&Tx,y]` | snap in that mode near x,y (F, A, G, J, I, O, *, N, P, T as in Snap modes); check the result, as `&*` does not always snap |
| `[#x,y]` or `[#]` | last point of a list; `[#]` acts as the Space bar |

### An example

```
REM five circles in a row
N=0
WHILE (N<5)
{
CIR [N*30,0] [N*30+10,0] [#]
N=N+1
}
END
```

## Typed commands: the full list

Type a command on the command line, or put one per line in a macro file. A command given without its arguments asks for them. The list and the argument order come from the macro chapter of the Reference Manual; the descriptions are short summaries. **Run:** marks what was seen when the command was tried in 3.60.

A point is `[x,y]`, `[#]` ends a list of points, `!` accepts what the program proposes, and `"Y/N"` answers a question in quotes. Words in brackets after an argument explain it and are not typed.

### File commands

| Command | What it does |
|---|---|
| `SETPATH "c:\path\"` | Default folder for drawings. Keep the final backslash. |
| `SETSYMPTH "c:\path\"` | Default folder for symbol files. |
| `SETMACPTH "c:\path\"` | Default folder for macros. |
| `DELALL "YES"` | Clear everything and load STARTUP.DRG. |
| `FILEMENU "title" "path" "extension" LoadOrSave F$` | Show a Windows file box (1 = load, 0 = save); the chosen path goes into F$. |
| `READANYFILE` | Open box for DRG, DWG or DXF. |
| `OPENDR "filename"` | Open an AllyCAD drawing. |
| `READACAD "filename"` | Open an AutoCAD drawing. |
| `LOAD "filename" [x,y] scale rot` | Add a drawing to the current one. Point, scale and rotation are for Cartesian drawings. |
| `LOADLAY "walls,electrical" "filename"` | Load only the named layers of a drawing. |
| `LOADGEOM "filename"` | Load a geometry file. |
| `LOADBITMAP "filename.bmp" xpixsize ypixsize visible thinmode [xleft,ytop]` | Place a BMP picture; give the extension. |
| `LOADMENU "filename.men"` | Load another menu, toolbar and key definition. |
| `SAVE` | Save the current drawing. |
| `WRITEANYFILE` | Save As box for DRG, DWG or DXF. |
| `STORE "filename"` | Save under this name. **Run:** asks for a drawing reference point (click); writes FILENAME.DRG, and FILENAME.GEO for geometry. |
| `STOREWS "filename" [x,y]` | Save the selection; [x,y] is its reference point for later loading. |
| `STORELAY "layer" "filename" [x,y]` | Save one layer. |
| `STOREVIS "filename" [x,y]` | Save the visible layers. **Run:** still asked for the reference point with [x,y] given. |
| `STOREGEOM "filename"` | Save the geometry only. |
| `AUTOSAVEDLG DoAutoBackup Minutes AskUser GetRef SaveGeom UseDOM` | Set the check boxes of the Save Settings box. |
| `AUTOSTTG 1/0 0 1/0` | Of the save settings, set only "store geometry" (first) and "use drawing office manager" (third). |
| `BACKUPTM t` | Autobackup interval in minutes. |
| `DESCRIP "description" "draughtsperson" "department"` | Set the drawing's Drawing Office Manager description. |
| `NEWSYMFL "symbolfile" "Y/N" "Y/N"` | Load a symbol file; the answers are absolute (else to scale) and convert attributes to text. |
| `IMPORTEXP "H" "filename"` | Import an HPGL file into a blank drawing. |
| `IMPORTEXP "A" "filename" [x,y]` | Import a text file as a text block. |
| `IMPORTEXP "T" "filename" [x1,y1] [#x2,y2] [#]` | Export the text inside a box or polygon to a text file. |
| `HARDCOPY` | Open the Print box. |
| `HARDCOPY xoffset yoffset minpen maxpen` | Print with offsets; the pen range matters only for pen plotters. |
| `ZOOMPLOT` | Start a zoom print, then the Print box. |
| `ZOOMPLOT "Y" border "Y" [#] xoffset yoffset minpen maxpen` | Zoom print fitted to the paper with a border in mm. Example: `ZOOMPLOT "Y" 10 "Y" [#] 0 0 1 15` |
| `ZOOMPLOT "N" scale [xc,yc] "N" "Y" [#] xoffset yoffset minpen maxpen` | Zoom print to scale around a point; the first "N" after the point means no rotation. `ZOOMPLOT "N" 500 [0,0] "N" "Y" [#] 0 0 1 15` is 1:500. |
| `PRINTSETUP` | Windows Print Setup box. |
| `EXEC "filename"` | Run a macro file. |
| `EXECSTEP n "filename"` | Run a macro line by line from line n. |
| `COMPILEMAC "filename"` | Compile a macro to an .MBF file. |
| `ENCODE "filename"` | Encode a macro; asks for the file if none is given. |
| `PURGE "Y/N" "Y/N" "Y/N" ! ! !` | Remove duplicates, unused blocks, unused layers (one answer each). |
| `REPAIR "filename"` | Try to repair a damaged drawing. |
| `QUIT` | Exit. Use `DELALL "NO"` first to avoid the save question. |

### Edit commands

| Command | What it does |
|---|---|
| `UNDO` | Undo. Actions of a macro can be undone only if it starts with `SETMACUNDO 1`. |
| `REDO` | Redo. |
| `CUT` | Cut the selection to the Clipboard. |
| `COPY` | Copy the selection. |
| `PASTE [x,y]` | Paste with its top left corner at [x,y]. |
| `DELSELECT` | Delete the selection. |
| `DELEL [x,y] "Y" [#]` | Delete the element nearest the point. |
| `DELPREV "Y" "Y" " "` | Delete the last elements drawn, one per "Y"; " " ends. **Run:** works. |
| `DELHATCH [x1,y1] [#x2,y2] "Y"` | Delete hatches whose hook points are inside the box. |
| `DELLAYER "layer" "YES"` | Delete everything on a layer. |
| `DELPAT [x,y] "YES" [#]` | Delete the object at the point. |
| `SELECTNORMAL` | Back to the ordinary Select function. |
| `USEHANDLES 1/0` | Selection handles on or off. |
| `SELECT [x1,y1] [x2,y2] ... [#]` | Select the entity nearest each point. **Run:** works. |
| `SELECTNODES` | Select Nodes mode. |
| `SELECTPOLY [x1,y1] [x2,y2] [x3,y3] ... [#]` | Select inside a polygon, subject to the filters. |
| `SETCROSSINGSEL 0/1` | Polygon selection: 1 also takes what crosses the edge. |
| `SELECTNEW 0/1` | Select everything drawn from now on (1) or not. |
| `SELECTDEF` | Selection Filters box. |
| `SELECTDEF line arc text dims arrow data bitmaps polylines points inserts` | Set the filters without the box, 1 or 0 for each. |
| `SELECTTEXTDEF font height width angle lorg linespacing textmatch "string"` | Filter text by the current text settings (1/0 each) and by content. |
| `SELECTPROPDEF colour linetype width symbol fillcolour layer hatchdontcare hatchonly hatchcurrent` | Filter by the current properties, 1 or 0 each. |
| `ENQUIRE SELDEF` | Macro function that reads the current filters. |
| `CLEARFILTER` | Tick all filters except current colour, line type and layer. |
| `SELECTNAME "parent name"` | Select objects by name; * and ? work, so `"* *"` is everything. Case matters. |
| `SELECTHATCH [x1,y1] [#]` | Select the nearest hatch perimeter. |
| `SELECTLAYER "layer"` | Select all of a layer. Case matters. **Run:** works. |
| `CLEARSEL` | Deselect everything. **Run:** works. |
| `MOVETOBACK` | Draw the selection first (behind). |
| `MOVETOBACK [x1,y1] [x2,y2] ... [#]` | The same for the elements at these points. |
| `MOVETOFRONT` | Draw the selection last (in front). |
| `MOVETOFRONT [x1,y1] [x2,y2] ... [#]` | The same for the elements at these points. |

### View commands

| Command | What it does |
|---|---|
| `ZOOM "W" [x1,y1] [x2,y2]` | Zoom window. |
| `ZOOM "L"` | Previous view. |
| `ZOOM "N"` | Next view, after "L". |
| `ZOOM "A"` | Zoom to everything drawn. **Run:** works. |
| `ZOOM "E"` | Zoom to the selection. |
| `ZOOM "S" factor [x,y]` | Zoom by a factor around a point. |
| `ZOOM "V" n` | Go to stored view n (0 to 9). **Run:** works. |
| `ZOOM "D" n [x1,y1] [x2,y2] " "` | Store view n; " " stops defining. **Run:** stored views show as numbered boxes meanwhile. |
| `REDRAW` | Show the whole sheet. |
| `REFRESH` | Repaint at the same scale. |
| `MAGNIFY` | Zoom in at the cursor (`SETCUR x y` places it first). |
| `DEMAG` | Zoom out at the cursor. |
| `SETCUR x y` | Put the cursor at a position, for MAGNIFY, DEMAG and PAN. |
| `PAN` | Centre the view on the cursor. |
| `LONGPAN [x,y]` | Centre the view on a point. |
| `TOOLBARPOPUP` | Menu of toolbars, to show or hide them. |

### Draw commands

| Command | What it does |
|---|---|
| `LINE [x,y] [x2,y2] [x3,y3] ... [#]` | Connected lines. **Run:** works. |
| `PTLINE [x1,y1] [x2,y2] [x3,y3] [x4,y4] ... [#]` | Separate lines, two points each. **Run:** works. |
| `POINT [x,y] [#]` | A point. **Run:** works. |
| `RECT [x1,y1] [x2,y2] [#]` | Rectangle from two corners, grouped as one object. **Run:** works. |
| `ARC [start] [point on arc] [end] [#]` | Arc through three points. |
| `ARCR [start] [end] radius [#]` | Arc from two ends and a radius. **Run:** with Cartesian axes it went anticlockwise from start to end. |
| `CIR [centre] [point on circle] [#]` | Circle by centre and point. |
| `CIRDIA [centre] "d1 d2 d3 d4 d5" [#]` | Up to five concentric circles by diameter. **Run:** works. |
| `CIR2P [x1,y1] [x2,y2] [#]` | Circle with these points at opposite ends of a diameter. **Run:** works. |
| `ELL [centre] majoraxis aspectratio angle [#]` | Ellipse. **Run:** `ELL [300,40] 30 0.5 0 [#]` gave half-axes 15 and 30. |
| `ELLBIT [centre] majoraxis aspectratio angle [cut1] [cut2] [#]` | Part of an ellipse between two cut points. |
| `BENTLINE [x1,y1] [x2,y2] r1 [x3,y3] r2 [x4,y4] ... [#]` | Lines with rounded corners; a radius follows the corner it rounds. To end on an arc give radius 0 and stop. **Run:** `BENTLINE [0,130] [50,130] 10 [50,170] 0 [#]` gave a line and an arc only. |
| `PARLLINE [x1,y1] [x2,y2] [x3,y3] ... [#]` | New parallel lines, as set in Parallel Defaults. |
| `PARLLINE [x1,y1] [x2,y2] r1 [x3,y3] r2 [x4,y4] ... [#]` | The same with rounded corners. |
| `PARLLINE "A" [x,y] "Y"` | Parallel lines round a perimeter. |
| `PARLL1 "Y" spacing count [x,y] [#]` | Copies of the line or arc at [x,y] at a fixed spacing, on the side of the point. **Run:** `PARLL1 "Y" 5 2 [50,-1] [#]` added two lines below the line y = 0. |
| `PARLL1 "Y" spacing 1 "Y/N" [x,y] [#]` | One copy, with or without autotrim. |
| `PARLL1 "N" count [element] [through point] [#]` | Parallels spaced to pass through a point. |
| `PARLL1 "N" 1 "Y/N" [element] [through point] [#]` | One parallel through a point, with or without autotrim. |
| `FILLGEOM [x,y] [x1,y1] [x2,y2] ... [#]` | Draw solid elements along geometry, between the intersections picked. |
| `FILLGCIR [x,y] [#]` | Solid circle over a geometry circle. |
| `FILLGARC [p1] [p2] [p3] [#]` | Solid arc over part of a geometry circle. |
| `SPLINE [x1,y1] [x2,y2] [x3,y3] ... [#]` | Curve of circular arcs through the points. **Run:** works, stored as arcs. |
| `CURVE n [x1,y1] [x2,y2] [x3,y3] ... [#]` | Cubic spline through the points. **Run:** `CURVE 3` made three straight lines per span; with four points it stopped at the third. |
| `PLINE [x,y] [x2,y2] [x3,y3] ... [#]` | Polyline or Bezier curve. |
| `PVERTEX [x,y] [x2,y2] ... [#]` | Add vertices to a polyline. |
| `ADDSYM "name" [x,y] scale rot` | Place a symbol from the loaded symbol file. |
| `SYMBOL` | Symbol function on the Control Bar. |
| `FREEHAND d [x,y] [#]` | Freehand line; d is the least distance between points. |
| `BLOCK "name" [xhook,yhook]` | Turn the selection into a block. **Run:** works. |
| `INSERT "name" [x,y] xscale yscale angle [#]` | Insert a block. **Run:** a given angle of 0 was recorded as 270. |
| `INSERTINT "name" [x,y]` | Insert a block, dragging with the mouse. |

### Modify commands

| Command | What it does |
|---|---|
| `STRETCH "Y/N" [x1,y1] [#x2,y2] [from] [to]` | Stretch what is in the box ("Y" everything, "N" selection only). The # on the second corner is needed. |
| `MOVE [from] [to]` | Move the selection. **Run:** works. |
| `MIRROR [x,y] "Y/N" "Y/N"` | Mirror the selection about an axis through the point: vertical ("Y") or horizontal, then keep the original ("Y") or not. **Run:** works. |
| `MIRROR [p1] "A" [p2] "Y/N"` | Mirror about the line p1 to p2; the answer keeps the original or not. |
| `SCALE [base] "N" xscale yscale` | Scale the selection by factors. **Run:** works. |
| `SCALE [base] "Y" [x1,y1] [x2,y2]` | Scale so that the first point lands on the second. |
| `ROTATE [centre] "Y" angle [#]` | Rotate the selection by a typed angle. **Run:** 90 turned anticlockwise (Cartesian). |
| `ROTATE [centre] "N" [from] [to] [#]` | Rotate so that one point goes toward another. |
| `REPEAT n "Y" [reference] [next position]` | n copies in a row. **Run:** works. |
| `REPEAT n "N" [centre] anglestep` | n copies round a centre. |
| `DROP [base] [p1] [p2] ... [#]` | A copy of the selection at each point. |
| `TRIM 2/1/0 "Y/N" [line1] [line2] [#]` | Trim; the number is how many of the two elements change, the answer "two picks or one". |
| `FILLET 2/1/0 "Y/N" radius [line1] [line2] [#]` | Fillet, same first two arguments; radius 0 just trims. **Run:** on two typed fillets the arc came out past the corner, on the wrong side of the second line. Check, and Undo if so. |
| `CHAMFER "A" [line1] [line2] distance angle [#]` | Chamfer by distance and angle. |
| `CHAMFER "D" [line1] [line2] dist1 dist2 [#]` | Chamfer by two distances, first along the first line. **Run:** works. |
| `DIVIDE [element] [cut point] [#]` | Break or extend an element. |
| `JOINLINE [line1] [line2] [#]` | Join two lines. |
| `SNIP "Y/N" "Y/N" "Y/N" [p1] [p2] [#]` | Cut away inside or outside: box (else circle), inside (else outside), draw the box or circle (or not). |
| `WSNEWLAY "layer"` | Move the selection to a layer. |
| `PATNWLAY "layer" [x,y] "Y" [#]` | Move the object at the point to a layer. |
| `COPYTOLAYER "layer"` | Copy the selection to a layer. **Run:** works. |
| `EL2ARC [x1,y1] [#x2,y2] [#]` | Turn ellipses in the box into 12 arcs each. |

### Geometry commands

| Command | What it does |
|---|---|
| `GCROSS [x1,y1] [x2,y2] ... [#]` | Geometry crosses. |
| `GLINESLP [x,y] angle [#]` | Geometry line through a point at an angle. |
| `GLINEPP [x1,y1] [x2,y2] [#]` | Geometry line through two points. **Run:** works. |
| `GLINEPRL "Y" [line] distance [#]` | Parallel to a geometry line at a distance. |
| `GLINEPRL "N" [line] [point] [#]` | Parallel through a point. |
| `GLNPERPB "Y" [p1] [p2] [#]` | Perpendicular bisector of two points. |
| `GLNPERPB "N" [line] [point] [#]` | Perpendicular to a line through a point. |
| `GLNTANC [circle] "Y" angle [#]` | Tangent to a geometry circle at a given angle. |
| `GLNTANC [circle] "N" [point] [#]` | Tangent through a point. |
| `GLNTANCC [circle1] [circle2] "Y/N" [#]` | Tangent to two circles; the answer says whether it crosses between the centres. |
| `GCIR [centre] [point on circle] [#]` | Geometry circle. |
| `GCIRDIA [centre] "d1 d2 d3 d4 d5" [#]` | Concentric geometry circles by diameter. **Run:** works. |
| `GC3POINT [p1] [p2] [p3] [#]` | Circle through three points. **Run:** works. |
| `GCTANLL dia [line1] [line2] [#]` | Circle of a diameter, tangent to two lines. |
| `GCTANLC dia [line] [circle] [#]` | Tangent to a line and a circle. |
| `GCTANCC dia [circle1] [circle2] [#]` | Tangent to two circles. |
| `GCTAN3L [line1] [line2] [line3] [#]` | Circle touching three lines. |
| `GCTANCPT [circle] radius [point] [#]` | Circle of a radius through a point, tangent to a circle. |
| `GCTANLP [line] radius [point] [#]` | Circle of a radius through a point, tangent to a line. |
| `MAKEGEOM [el1] [el2] ... [#]` | Copy solid elements to geometry. |
| `TOGGEOM` | Show or hide geometry. |
| `DELGEOEL [x,y] "Y" [#]` | Delete one geometry element. |
| `DELGEOM "YES"` | Delete all geometry. |

### Annotate commands

| Command | What it does |
|---|---|
| `TEXT [x,y] "text" [#]` | Write text. **Run:** works. |
| `EDTEXT "E" "newtext"` | Replace the selected text; several strings give several lines. |
| `EDTEXT "M" [from] [to]` | Move selected text. |
| `EDTEXT "S" factor` | Scale selected text. |
| `EDTEXT "C"` | Set Text Defaults box. |
| `SETALIGN 0/1 0/1 0/1 0/1/2 0/1 0/1 0/1/2` | Alignment settings: to each other or grid; vertical align, distribute, top/centre/bottom; horizontal align, distribute, left/centre/right. |
| `ALIGN` | Align the selection by those settings. |
| `HDIM "F" [textpos] [p1] [p2] ! [#]` | Free horizontal dimension; more groups of textpos, two points and ! may follow. |
| `HDIM [textpos] [leader] [p1] [p2] ! [p3] ! ... [#]` | Horizontal dimensions in Architectural Style. |
| `VDIM` | Vertical; arguments as HDIM. |
| `SDIM "N" [p1] [p2] ! [textpos] [#]` | Sloped dimension at the slope of the points; repeatable. |
| `SDIM "Y" angle "R/C" [textpos] [p1] [p2] ! [p3] ! ... [#]` | Running or chained at a fixed angle. |
| `SDIM "Y" angle "F" [textpos] [p1] [p2] ! [#]` | Free, fixed angle; repeatable. |
| `SDIM "Y" angle [textpos] [leaderx] [leadery] [p1] [p2] ! [p3] ! ... [#]` | Fixed angle in Architectural Style. |
| `SDIM "Y" angle "Y/N" "R/C" [textpos] [p1] [p2] ! [p3] ! ... [#]` | Isometric, running or chained; "Y/N" slants witness lines +60 or +120 degrees. |
| `SDIM "Y" angle "Y/N" "F" [textpos] [p1] [p2] ! [#]` | Isometric, free; repeatable. |
| `ADIM "Y" "Y" [point on line1] [point on line2] [arc start] [arc end] ! ! ! [#]` | Angle between two lines. |
| `ADIM "Y" "N" [centre] [start] [end] ! ! ! [#]` | Angle from three points. |
| `ADIM "N" "Y" [point on arc] ! ! ! [#]` | Arc length of an arc. |
| `ADIM "N" "Y" [point on arc] ! "N" [new radius point] ! [#]` | The same, moving the dimension's radius. |
| `ADIM "N" "Y" [centre] [start] [end] ! ! ! [#]` | Arc length from three points. |
| `RDIM [arc or circle] ! "Y" [#]` | Radial dimension, text on the arrow. |
| `RDIM [arc or circle] ! "N" [textpos] [#]` | Radial dimension, text placed apart. |
| `ODIM "Y/N" [base] [textpos] [p1] ! [p2] ! ... [#]` | Ordinate dimensions; "Y" horizontal, "N" vertical. |
| `SURVEYDM [p1] [p2] [p3] ... [#]` | Survey dimensions. |
| `EDDIM [textpos] "T" "newtext" [#]` | Change a dimension's text. |
| `EDDIM [textpos] "A" [arrow] [#]` | Edit one of its arrows. |
| `EDDIM [textpos] "P" pen [#]` | Change its witness line colour. |
| `CUTDIMLN [textpos] [p1] [p2] [#]` | Cut a gap in the dimension line inside a box. |
| `DIMALTER "N" "text" "newtext" "A/L/P" "Y/N" "Y" [#]` | Find a dimension by its text and change it, moving Area, Line or Point; "Y/N" picks the fixed side (lower left if "Y"). |
| `DIMALTER "Y" [x,y] "newtext" "A/L/P" "Y/N" "Y" [#]` | The same, picking the dimension by point. |
| `ARROW [tail] [head] [#] [#]` | Arrow. **Run:** needs `[#]` twice; with one it waits for another arrow. |
| `ARROW [p1] [p2] ... [pn] [#pn] [#]` | Arrow with several segments. |
| `BALLOON [centre] "text1" "text2" [#x,y] [#]` | Balloon with a leader. **Run:** still waited for leader points; ended with the space bar. |
| `FITBALLN 0/1 0/1/2/3 Y` | Balloon defaults: arrows, size, one row of text. |
| `ADDRBALN [x,y] [#]` | Add or remove a balloon round a text. |
| `HATCH` | Hatch/Solid Fill box. |
| `STARTHAT pattern index` | Begin a hatch perimeter; what is drawn next belongs to it until another object starts. |
| `STARTSOLID pattern red green blue` | The same for a solid fill (colours 0 to 255). |
| `STARTOBJ newobject` | Start a new object, ending the perimeter. |
| `STARTHATCHEX "name" index override pen scale` | Begin a hatch perimeter with its own pen and scale. |
| `ADDHATCH [x,y]` | Change the hatch picked. |
| `PLOTHAT` | Show all hatching. |
| `PLOTHAT "Y" "name"` | Show the named hatching. |
| `PLOTWHAT` | Show the selected hatching. |
| `HATCHTOL [x1,y1] [x2,y2] [x3,y3] [#x4,y4]` | Turn hatches inside a polygon into lines. |
| `PICKHATX [x,y]` | Take the pattern of an existing hatch. |
| `LABCOORD "Y/N" [tablepos] ! 0 [p1] ! [p2] ! ... [#]` | Coordinates in a table ("Y") or as labels at the points ("N", without table position). |

### Tools commands

| Command | What it does |
|---|---|
| `LOCKANG "L"` | Lock the cursor's angle: "L" line, "J" jump and lock, "G" geometry line, "K" typed. |
| `LOCKANG "U"` | Release the lock. |
| `YPERP` | Turn the locked angle by 90 degrees. |
| `ISO120` | Cycle the lock through the isometric angles. |
| `CURSORHOLD` | Hold or release the cursor on the lock angle. |
| `JUMPALL` | Jump to the nearest point in the Grab All cursor. |
| `JUMPGEOM` | To a geometry intersection. |
| `JUMPGD` | To a grid point. |
| `JUMPINT` | To an intersection. |
| `JUMPPT` | To a point. |
| `JUMPCEN` | To a circle or arc centre. |
| `JUMPNEAR` | To the nearest element. |
| `JUMPFIXED` | To the last fixed point. |
| `JUMPRATIO ratio "Y/N" [x1,y1] [x2,y2]` | To a ratio along a line: the nearest one ("Y", no points). |
| `CURTOCOORD [x,y]` | Move the cursor to coordinates, in the order set in Drawing Settings. |
| `CURTOCOORDENTER [x,y]` | The same, and take the point. |
| `POLAR distance angle` | Move the cursor by distance and angle. |
| `POLARENTER distance angle` | The same, and take the point. |
| `HOME` | Cursor to the screen centre. |
| `SHOWNODE` | Show all nodes. |
| `DUMPDATA "layers" "object names" "Y/N" "filename"` | Write the drawing's data to a text file (`"*" "* *"` for all). **Run:** `DUMPDATA "*" "* *" "Y" "C:\drawings\d.txt"` lists every object with its elements. |
| `GRIDDEF` | Grid Settings box. |
| `GRID xspacing yspacing density pen 0/1` | Set the grid and show it (1). |
| `QUERYDIST [x1,y1] [x2,y2]` | Distance and angle between two points. |
| `QRYAREA "A" [inside point] "Y" AVAR PVAR ! [#]` | Area and perimeter round a point, into two variables. |
| `DATA [x,y] "text" "Y/N" [#]` | Data item, visible or not. **Run:** works. |
| `EDITDATA [x,y] "newtext" "Y/N" [#]` | Change the nearest data item. |
| `QUERYEL [x,y] A$ B$ C$ [#]` | Three lines about the nearest element into variables. |
| `BOM "template.BTM" "out.BOM" 0/1/2 0/1 !` | Bill of materials: delimiter, field names. |
| `TIDYPOLY "A" radius [node] [#] " "` | Add a node. |
| `TIDYPOLY "D" snaptolerance minlength "Y/N" [p1] [#p2] [#] " "` | Snap together and tidy in an area; "Y/N" removes overlaps. |
| `TIDYPOLY "C" cliptolerance [p1] [#p2] [#] " "` | Clip-tidy an area. |
| `EXPAND "N" "Y/N" [centre] [radius point] factor [copy position] "Y/N" "layer" !` | Enlarged detail of a circle on a new layer; answers: draw the circle, join with an arrow. |
| `EXPAND "Y" "Y/N" [p1] [p2] factor [copy position] "layer" !` | Enlarged detail of a box. |

### Objects commands

| Command | What it does |
|---|---|
| `BEGINGROUP "name"` | New grouped object: one click selects all of it. |
| `STARTPAT "name"` | New object that is not grouped. |
| `LINKSEL "name"` | Group the selection into an object. |
| `LINK "N" [x,y] [#]` | Move one element into the current object. |
| `MAKESYM "name" [hook] [snip1] [snip2] [corner1] [#corner2] " " " "` | Make a symbol from what is in a box; the two " " mean no attributes, stop. |
| `MAKESYM "name" [hook] [snip1] [snip2] [c1] [#c2] "attribute" "value" [textpos] ... " " " "` | The same with attributes. |
| `EXPLODE` | Explode the selected objects. |
| `ALLPATS "layer" "parent object"` | Show matching objects one by one. |
| `LISTPAT "Y/N" "Y/N" "filename" !` | List objects to a text file: all layers, areas and perimeters. **Run:** columns parent, object, quantity, area, perimeter. |
| `RENAMPAT ! [x,y] "parent object" [#]` | Rename the nearest object. |
| `RENAMPAT "oldparent oldobject" "newparent newobject" [#]` | Rename by name. |
| `PARENT "name"` | Default parent name from now on. |
| `CHPTHOOK [x,y] [new hook] [#]` | Move an object's hook point. |
| `RENEW "Y/N" [x,y]` | Update all objects with the current object's name. |
| `NEWCURP "parent object"` | Make an object current. |
| `BLNKCURP` | Blink the current object. |
| `TOGPBOX` | Show other objects as plain boxes; again to restore. |

### Settings commands

| Command | What it does |
|---|---|
| `SETASKLOGON 0/1` | Ask for a user name at startup. |
| `SETWRITELOG 0/1` | Keep a log of everything done. |
| `SETPROMPT "text"` | Own text in the prompt bar. |
| `SETHELP "text"` | Own text in the status line. |
| `SETWAITCURSOR 0/1` | Hourglass cursor off or on. |
| `DRAWDEF` | Drawing Settings box. |
| `SETPORTRAIT 0/1` | Landscape or portrait paper. |
| `SETPAPEREXTENTS width height` | Paper size in mm. |
| `NEWSCALE paper scale [x,y]` | Paper size number and drawing scale. **Run:** `NEWSCALE 0 100 [0,0]` gave E 34x44" at 1:100, paper 4 gave A 8.5x11". |
| `CENTREPAPER [x,y]` | Move the sheet to centre on a point. |
| `SETPAPERUNITS u` | Paper units, by number. |
| `SETAREAUNITS A A$ C` | Area unit number, label and factor. |
| `SETUNITS` | Units box. |
| `UNITS n "symbol"` | Drawing units by number, with label. **Run:** `UNITS 1 " mm"` relabelled the ruler. |
| `CHGCOORD "C"` | Cartesian coordinates. **Run:** works. |
| `CHGCOORD "S" "Y" x y` | Surveyor coordinates, giving those of the screen centre. |
| `CHGCOORD "S" "N" [point] x y` | Surveyor coordinates, giving those of a point. |
| `HEMISPHR "Y/N"` | Southern ("Y") or northern hemisphere, for survey coordinates. |
| `SETNORTHEAST 1/0` | Coordinate order Northing, Easting. |
| `ISODRAW "Y/N"` | Isometric drawing on or off. |
| `SETANGFORMAT u d m c` | Angle format: unit (0 radians, 1 degrees, 2 d.mm.ss, 3 d°mm'ss", 4 bearings), decimals, zero direction, sense. |
| `VIEWDEF` | View Settings box. |
| `SHOWPEN linetype pen` | Briefly show only one line type and pen. |
| `USESWDOTTEDLINES 1/0` | More exact, slower dotted lines on screen. |
| `BACKCOL pen` | Background colour. |
| `SETCOLOR pen red green blue` | Redefine a pen colour. |
| `TOGCOORDS` | Coordinate display on or off. |
| `TOGPOLAR` | Absolute or polar display. |
| `TOGARCDOT` | Arc centre marks on or off. |
| `TOGFIN A/T/D/B/N` | Draw annotations: all, text only, dimensions only, text as boxes, none. |
| `TOGHATCH "A/S/N"` | Draw all, selected or no hatching. |
| `TOGGLEBIGCURSOR` | Big cursor on or off. |
| `BIGCURSOR 1/0` | Big cursor on, off. |
| `SETRULER 0/1` | Ruler line. |
| `SCROLLBARON` | Show scroll bars. |
| `SCROLLBAROFF` | Hide scroll bars. |
| `TINYPSIZ s` | Objects smaller than s are not drawn in full. |
| `SETPOWERBARFONT` | Control Bar font box. |
| `SETPOINTDEF style size` | Point style (0 point, 1 none, 2 cross, ...) and size. |
| `SNAPDLG` | Snap Modes box. |
| `CURMODE "F"` | Snap mode: "F" freehand, "A" grab all, "G" grid, "I" geometry intersection, "N" nearest, "E" centre, "J" point, "P" perpendicular, "T" tangent. |
| `CHMAG f` | Magnify factor. |
| `LOADTOOLBAR file.tbr` | Add a toolbar (same format as in the menu file). |
| `DELTOOLBAR name` | Remove a toolbar. |
| `DXFSETTINGS` | DXF/DWG conversion boxes. |
| `SETVMEM` | Virtual memory box. |
| `SETDIGITIZER "type" "format" "init" C B D P S x1 y1 x2 y2 x3 y3 [x4,y4] [x5,y5] [x6,y6]` | Digitizer setup. |
| `PEN p` | Current pen 1 to 255. **Run:** works. |
| `LINETYPE l p` | Line type (numbered down the line type list) and pen. **Run:** works. |
| `WIDTH w` | Line width in tenths of a mm on paper. **Run:** works. |
| `LINETYPEDLG` | Line type and pen box. |
| `LINESYMBOL "block" repeat` | Lines made of a repeated block, spacing in mm. |
| `SETLINEDEF L P W C S F R G B` | Line and polyline defaults in one go; L type, P pen, W width. |
| `LINESTYLEAPPLY` | Apply the current line style to the selection. |
| `SETLINEDASH` | Define a line type. |
| `TAKELPEN [x,y]` | Copy line settings from the nearest line. |
| `EDITLP "N" [x,y] type pen width [#]` | Restyle one element. |
| `EDITLP "Y" oldtype oldpen oldwidth type pen width [#]` | Restyle matching elements of the selection. |
| `PARLLDEF fresh start end straight close fillet n ...` | Parallel line defaults (flags 1/0, angles, number of lines, then type and pen for each). |
| `PLINEDEF` | Polyline Defaults box. |
| `GEOMPEN pen` | Geometry colour. |
| `GEOMLINEPEN linetype pen` | Geometry line type and colour. |
| `TEXTDEF` | Text Defaults box. |
| `WTEXTPARM height lorg width box spacing "font" pen angle bold italic underline strikeout justify balloon pitch charset` | All text defaults in one go; height in tenths of a mm. |
| `TEXTSTYLEAPPLY` | Apply the current text style to text. |
| `PICKTXTP [x,y]` | Copy settings from the nearest text. |
| `DIMDEF` | Dimension Defaults box. |
| `DIMPARM textheight decimals aspect linefeed witnesspen offset1 offset2 tolerance "A/M" textpen "font" arrowlen arrowwidth ","` | Dimension defaults in one go. |
| `SURVEYDIMSETUP` | Survey dimension box. |
| `ARROWDEF` | Arrow Defaults box. |
| `ARRSIZE length width pen blob slash` | Arrow defaults, sizes in tenths of a mm; pen 256 is By Layer. |
| `EDARROW [x,y] length width pen` | Change one arrow head. |
| `NEWLAYER "name"` | Make a layer current, creating it. **Run:** works. |
| `SHOWLAYER "Walls,ELEC"` | Show these layers. |
| `EDITLAY` | Layer Control box. |
| `SETLAYERDEF name V K P L W X Y` | Set up a layer: visible, locked, pen, line type, width (unused), magnification (X counts). |
| `SETLAYERDEFINDEX index name V K L P W X Y` | The same by position; note L before P here. |
| `LAYNAME "B" "name"` | Name layer B. |
| `LOCKLAYER "name" 1/0` | Lock or unlock a layer. |
| `ALLLAYER "Y/N"` | "N": operations reach all unlocked layers; "Y": only the current one. |
| `LAYERMAG "B" 0.5` | Magnification of a layer. |
| `LAYHIGHL "O/P/R"` | Layer highlighting off, pen 8 or rainbow. |
| `HATCHSYLEAPPLY` | Apply the current hatch style to all hatching. |

### Window commands

| Command | What it does |
|---|---|
| `WINDOWNEW` | Second window on the same drawing. |
| `WINDOWCASCADE` | Cascade the windows. |
| `WINDOWTILEHORZ` | Tile horizontally. |
| `WINDOWTILEVERT` | Tile vertically. |
| `WINDOWCLOSE name$` | Close a window by name. |
| `WINDOWCLOSEALL` | Close all drawing windows. |
| `WINDOWACTIVATE name$` | Bring a window forward. |

### Perimeter commands

These work on the "current object", which holds the perimeter.

| Command | What it does |
|---|---|
| `CLEARWS` | Empty the current object before building a perimeter. |
| `RECTPERIM [x1,y1] [x2,y2] [#]` | Add a rectangle, not grouped as RECT would be. **Run:** works. |
| `LINE` | Ordinary lines also add to the perimeter. |
| `CIRPERIM` | Add a circle, as the Perimeter menu icon does. |
| `OBJPERIM` | Add an object. |
| `INTERSECTPERIM` | Trace by picking elements and intersections. |
| `AUTOPERIM 1/0` | Trace automatically from a point. |
| `PARLLINEPERIM` | Parallel lines round the perimeter (set "around perimeter" in PARLLDEF); clears the current object. |
| `HATCHPERIM` | Hatch the perimeter; opens the Hatch box. |
| `QRYAREAPERIM` | Report area and perimeter. **Run:** a box with area, perimeter, average centre and centroid. |

## Traps in short

1. Axes: first coordinate to the left, second down, until you set Cartesian.
2. 150 KB per drawing.
3. Geometry is in a separate .GEO file that opening does not load.
4. Undo does not reverse Cut; use Paste.
5. A command typed without `[#]` at the end of its points is still waiting.
6. Shortcut keys do nothing while the command line has the cursor.
7. The floating Screen toolbar (right click) blocks typed commands until closed.
8. Select Nodes stays on until you choose Select Normal.
9. Southern-hemisphere drawings need "Negate coordinates" or the 180° twist when exported to DWG or DXF.
10. Saving as DWG, DXF or CEX renames the open drawing.
11. A layer delete cannot be undone and takes the layer's contents with it.
12. A typed `FILLET` can put the arc past the corner, on the wrong side of the second line. Look, and Undo.
13. A typed `ARROW` ends with `[#] [#]`; with one `[#]` it waits for the next arrow.
14. `STORE` and `STOREVIS` in a macro stop to ask for the drawing reference point: click one.
15. A macro that stops at a prompt takes the lines that follow as answers to it. Finish or cancel the prompt before running it again.

**Quitting:** File > Exit, Yes to "Are you sure you want to exit this program?", then for each changed drawing "Drawing ... has changed. Do you wish to save it?".

## Who made it

AllyCAD is by **Knowledge Base Software** of South Africa (copyright 1999-2007 on this version). The package includes its User Guide and Reference Manual as PDFs, the help file `CAD.chm` and `ReadMe.txt`.
