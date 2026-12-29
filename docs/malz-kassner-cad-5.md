# Using Malz++Kassner CAD 5 Professional (Windows, 2001)

Malz++Kassner CAD is a 2D drawing and drafting program for 32-bit Windows, made by Malz++Kassner GmbH of Braunschweig, Germany, the maker of the later CAD6. This manual is about **CAD 5 Professional**, version 5e of 10 August 2001, in its English edition (installer `MKCAD5ProEnglish.exe`).

## The demo: what it refuses

The evaluation copy was good for 30 days, and this build also carries an end date. Run today, it says at start:

> "ATTENTION! - ATTENTION! - ATTENTION! The trial version of this application has expired end of April, 2002! It is NO LONGER POSSIBLE TO SAVE files, or to print or copy data to the clipboard without garbling! We want to remind you at this point that it is ILLEGAL to use this software longer than 30 days without unlocking it. ..."

The title bar then reads **[Locked Version]** instead of [Test Version]. In practice:

| You try | What happens |
|---|---|
| File > Save | the file box and the title box appear as usual, then "Demo or Locked Version. Saving impossible." (only button: Cancel) |
| Export > Coordinates (TXT) | the same message |
| Library > Generate Parts List | the dialogs work; at the last OK the same message, and no file is written |
| File > Export > Enhanced Metafile | "Demo or Locked Version. The metafile will contain a grid!" (Continue / Cancel). The file is written with red horizontal and blue vertical lines across the drawing |
| Print, copy to the clipboard | garbled, according to the start notice |

So you can draw, open, import and look, but **work is lost when you quit**. Unlocking (**Help > Order & Unlock...**, fields *User Name* and *Unlock Code*) needs a code from the maker.

## Running it today

It runs under Wine (Wine 11, 32-bit program).

- Run the installer `MKCAD5ProEnglish.exe` under a **German locale** (`LANG=de_DE.UTF-8`); without it setup stops. In setup choose **Complete Installation**, **Continue**, **Yes**, then **Skip** the unlock disk and **Skip** the shortcuts.
- It installs to `C:\mkcad5`; drawings and samples are in `C:\mkcad5\Drawing`.
- If menus open but clicks, buttons or drags are ignored, set the string `GrabPointer` to `N` under `HKCU\Software\Wine\X11 Driver`.
- Under Wine, start boxes and messages can end up **behind** the main window. A start notice left open there disturbs hotkeys and popup menus: if keys behave oddly, look for a hidden box and close it.
- Under a German locale the file boxes' own labels are German (*Suche in*, *Dateiname*, *Dateitypen*, *Öffnen*, *Abbrechen*); the program itself is English.

## Starting and the screen

At start you get, in turn: "IMPORTANT NOTE!" (web site and telephone), the expiry notice above, the **Order & Unlock...** box (*Cancel* to go on), and **Welcome to CAD 5!** with *Tour*, *Tutorial*, *Reference* and *Continue*.

The window has:
- the **menu bar**: File, Edit, Configure, Shape, Draw, Construction Aid, Trimming, Text, Library, Extra, Help;
- the **top bar**: new, open, save and print buttons; boxes showing the current **layer** (*Drawing* at start), a second layer setting, the **coordinate system** (*Scale 1:1, Inches* at start) and the current **pen** (*\*Standard*); at the right, buttons that show or hide the floating windows;
- the **left toolbar** (the *Panel*): snap and drawing buttons, a large button showing the current command, and the list of line widths and pens;
- rulers, the drawing area, and the sheet as a dashed pink frame with its number. The origin is the sheet's lower left corner;
- the **status line**: x and y (also dx, dy, l for length and a for angle while drawing), memory used, **Command=** and **Input=**. **Read Input= whenever you are unsure what to do**: it names the point or object the program is waiting for;
- the **Overview** window, showing the whole drawing.

A new drawing is one A4 sheet upright, scale 1:1, and in this edition **its unit is inches**.

## The basics

### Choosing commands
Menus open with a click. A letter at the right of a menu entry is also a hotkey that pops up that submenu at the mouse pointer: **L** Line, **G** Tangent, **P** Polygon, **K** Circle, **O** Circular Arc, **R** Hatching, **W** Move / Copy, **D** Rotate, **T** Trim Object, **F** Surface / Curve, **X** Text, **M** Dimension, **Y** Block, **U** Move Points, **Z** Zoom. Then type the number or letter of the entry. A command stays active, so you can repeat it, until you choose another. Regular Polygon, Ellipse and the other entries without a letter are reached through the menus.

### Mouse and keys
- **Left click**: give a point or pick an object.
- **Right click** while input is under way ends or cancels it. With nothing under way it opens the *graphic menu* (a palette of icons); close it with **Esc** before typing anything else.
- **Esc** takes back the last point, and leaves boxes and menus.
- **Space** redraws.
- **Return** while a point is asked for opens **coordinate typing** in the status line. Keys you press then go into the number field, not to commands; **Esc** leaves.

### Choosing objects
When the status line says **Choose Objects**:
- **click an outline**: the object is taken and the command runs at once;
- **hold Ctrl and click** several; the command runs when you release Ctrl;
- **hold Shift and click two corners**: everything in that rectangle;
- **Shift+Q** (or F10): everything;
- F11 or Q: the previous selection again; F12: the permanent selection.

When two objects, or two solutions of a construction, lie under the pointer, a box appears: "Choose Object - Circle (1 of 2)", with its layer and pen, "You can also use the Arrow keys, (Shift+)Tab, or Del.", and **OK**, **Next >>**, **Delete**, **<< Previous**, **Cancel**.

### Snapping
Hold **Shift** while clicking a point to snap to a point of an object; **F6** keeps snapping on. **Extra > Snap Modes** sets what is caught:

| Entry | Catches | On at start |
|---|---|---|
| 0 Snap Active (F6) | snapping without Shift | no |
| 1 Center | centres | no |
| 2 Quadrant | quadrant points | no |
| 3 Edge | any point of an outline | no |
| 4 Corner / End-Point | corners and ends | yes |
| 5 Intersection | intersections | yes |
| 6 Construction Aid | construction geometry | yes |
| 7 Marking | point marks | yes |
| 8 Other Point | other defining points | no |
| 9 Relative | a point relative to a caught one | no |

Below them are *Dialog* and *Parameters*. The keys 1-9 are shown beside the entries.

### Units, grid, typed values
To work in millimetres: **Configure > Coordinate Systems > 2 Edit...**, press **Unit...**, set **Length** to *Millimeter*, OK, then OK. The coordinate system keeps its old name, *Scale 1:1, Inches*, but measures in mm.

For exact points use the **position grid**: in the same box press **Position Grid...**, set *X-Grid* and *Y-Grid* (buttons Off, 0.01 ... 10.0, or type), then switch it on with **Configure > Coordinate Systems > 6 Position Grid Active** (F4). Clicks and the x, y display then jump to the grid. Under Wine prefer the menu entry to the F4 key.

The decimal mark is a **point**. To type a point's coordinates press **F8**, or Return; Enter confirms, Esc leaves.

## A first drawing

A plate with a round hole, hatched, dimensioned and labelled, in millimetres. Start the program and clear all the start boxes first.

1. **Units.** *Configure > Coordinate Systems > 2 Edit...*; press **Unit...**; set *Length* to **Millimeter [mm]**; OK.
2. **Grid.** In the same box press **Position Grid...**; press the **10.0** button under *X-Grid* and under *Y-Grid*; OK; OK. Then *Configure > Coordinate Systems > 6 Position Grid Active*. Clicks now land on steps of 10 mm; watch x and y in the status line.
3. **Plate.** Press **P**, then **4** (*Polygon > Rectangle*). Click at x=20 y=190, then at x=100 y=260.
4. **Hole.** Press **K**, then **1** (*Circle > Standard*). Click the centre at x=60 y=230, then x=70 y=230 (radius 10).
5. **Hatching round the hole.** Press **R**, then **2** (*Generated Surface*). Hold **Ctrl**, click the rectangle's left side and then the circle, release Ctrl. *Input=* asks for a reference point. Click x=30 y=230 (near the left side), then x=40 y=230 (near the circle), then **right-click**, which runs the command. 45 degree hatching fills the plate and leaves the hole open. **Give both points**: with only the first, the hatching runs straight across the hole.
6. **Dimension.** Press **M**, then **1** (*Length, Points*). Click the lower left corner (x=20 y=190), the lower right corner (x=100 y=190), then below the plate at y=170. The figure **80** appears.
7. **Label.** Press **X**, then **1** (*Standard*). Type `PLATE 80 x 70`, press **OK**, and click at x=20 y=150. Then press **L**, **1**, since the text command stays active.
8. **Check.** *Text > Determine Values > 2 Straight Line*; holding Shift, click the lower left and the upper right corner. The box reads dx 80.0, dy 70.0, l 106.3015, a 41.1859. OK.
9. **Keep a copy.** Press **Ctrl+E**, then **2** (or *File > Export > Enhanced Metafile*). Hold **Shift** and click two corners round everything. In the file box give a name (for example `C:\mkcad5\plate.emf`), press **Speichern** (save), then **Continue** at the grid warning.
10. **Try to save.** Choose another command (**L**, **1**), press **Ctrl+S**, give a name, then OK in the box for title, subject, author and comment. The demo answers "Demo or Locked Version. Saving impossible."
11. **Quit** (*File > Exit*, Alt+F4). "The drawing »New Drawing« has changed. Save it?": **No**.
12. **Get it back.** Start again, *File > Import > 2 Enhanced Metafile (\*.EMF)...*, choose your file. The plate arrives as objects, centred on the page, under the demo's red and blue grid.

Do not use *Hatching > 1 Objects* for a part with a hole: it hatches straight across it.

## Menu reference

Entries are listed as the program shows them, with their numbers or hotkeys. Quoted words after a command are its *Input=* prompts, in order.

## File

| Entry | What it does |
|---|---|
| New... (Ctrl+N) | new drawing. A changed drawing is asked about first ("The drawing »New Drawing« has changed. Save it?" Yes / No / Cancel), then "Which template shall be used for the new drawing?" (Default Template / Choose Template... / Cancel) |
| Open... (Ctrl+O) | box "Open Drawing... [Ctrl+O]", starting in `C:\mkcad5\Drawing`, with extra buttons **Paths >**, **Options...**, **Info...** and help |
| Save (Ctrl+S), Save As... | file box "Save Drawing [Ctrl+S]", then a box with *File Name, Title, Subject, Author* ("Created by a Test Version"), *Creation Time, Last Modification, Comment*; the demo refuses at OK |
| Drawing List... (C) | up to 14 recently used drawings |
| Import (Ctrl+I) | add a file's contents to the current drawing, below |
| Export (Ctrl+E) | write chosen objects to another file, below |
| Miscellaneous | **Destroy Drawing** (removes it from memory *and deletes its file*), **Create Duplicate** (a `.DUP` copy beside a named drawing), **Load Duplicate**, **Archive Drawing** (a version holding its external parts), **Autosave** (at an interval) |
| Print... (Ctrl+P), Print Section | print the drawing, or a rectangle given by two corners; needs a Windows printer |
| Exit (Alt+F4) | quit; unsaved work is asked about |

### What it opens
The *Dateitypen* (file type) list of the Open box has: All Files, MKCAD Drawings (\*.mkd), Duplicates (\*.dup), **TVG 4 Drawings (\*.t4g)**, Enhanced Metafiles, Windows Metafiles, All Known Bitmap Types, bmp, jpg, pcd, pcx, png, ras, tga, tif, wbmp, and Coordinates (\*.txt).

- Drawings from the **4.x versions (`.t4g`, header `Malz++Kassner TVG 4.50;`)** open correctly, with lines and their widths, colours, rectangles, arcs, ellipses, splines, text, dimensions, hatching, layers and blocks. Their units and layer names stay as saved (for example *Maßstab 1:1, Millimeter* and layer *Zeichnung*), and a dimension saved as 99,46 shows as 99.46.
- Older generations are not in the list. The program folder has converters `t2g_t3g.exe` and `t3g_mkd.exe` (their help file is `convert.hlp`).
- **No DXF, DWG or HP-GL.** The help mentions DXF, but this installation has no such filter. Opening a `.dxf` answers "The file ... is seemingly a bitmap. Please use the command »File >Import...« to open it.", and Import has no DXF entry either.

### Import
| Entry | Notes |
|---|---|
| 1 Malz++Kassner CAD (\*.MKD) | merge objects, blocks and settings from a drawing; **Options** chooses which elements |
| 2 Enhanced Metafile (\*.EMF) | converted to drawing objects. A metafile written by this program arrived complete, **centred on the page**, not at its old coordinates |
| 3 Windows Metafile (\*.WMF) | converted to drawing objects, placed at once |
| 4 Bitmap (\*.\*) | a picture. Asks "Shall the bitmap be embedded into the drawing (instead of including only a reference)?" Yes / No / Cancel, then a position (lower left corner); then the file box opens again, leave it with Esc |
| 5 -Embed Bitmaps | store linked pictures inside the drawing |
| 6 -Update | reload all pictures from disk |
| A Coordinates (\*.TXT) | points, inserted as markings |

**Coordinate text files.** The first line must be exactly `Malz++Kassner TXT 5.00;` and the last `999;`, with one point per line between, for example:

    Malz++Kassner TXT 5.00;
    ,20.0,200.0;
    ,60.0,280.0;
    999;

Otherwise you get "The file ... is using an unknown format. It can possibly be opened using the command »File >Import...«." (even from Import). The numbers are read as millimetres **measured from the middle of the page**, not from the origin.

### Export
Entries: **1 Malz++Kassner CAD (\*.MKD)** (chosen objects and elements into a new drawing), **2 Enhanced Metafile (\*.EMF)**, **3 Windows Metafile (\*.WMF)**, **A Coordinates (\*.TXT)** (refused by the demo).

"Choose Objects": hold Shift and click two corners, or Shift+Q. A file box follows ("Please click the "Options" button to edit the settings of this file command."), then, in the demo, the grid warning. The export command **stays active** afterwards; choose another command before clicking about.
 Plug-ins and editions can add BMP and other export; they are not in this installation.

## Edit

| Entry | What it does |
|---|---|
| Undo (Ctrl+Z) | take back the last change to objects; step by step |
| Redo (Ctrl+A) | only directly after Undo |
| Delete Undo Information | free the undo memory |
| Cut (Ctrl+X), Copy (Ctrl+C) | chosen objects to the Windows clipboard; garbled in the demo |
| Paste (Ctrl+V) | insert the clipboard's contents |
| Comment | notes on the drawing: **Create** (reference point, then the note's centre), **Edit** (click its outline), **Delete** (no question; Undo restores), **Parameters**, **Display**, **Foreground**, **Delete All**, **Import**, **Export** |
| Drawing Details... | title, author and other details of the drawing |
| Edit Variables... | the drawing's global variables |
| Command Queue... (H) | the last 20 commands, to run one again |

## Configure

### Page Frames
A drawing can have several numbered sheets; choose a sheet size in the **Page Formats** box. **New...** (then place the crossed rectangle), **Edit...** (change its size), **Move...**, **Activate...**, **Sort...** (renumber), **Delete...**, **Reset Status** (delete all but the first and move it to the origin). Commands that need a sheet ask for its number when there are several. Changing frames never changes the objects. *Activate*, *Sort* and *Delete* are grey while there is only one.

### Coordinate Systems
- **1 List...** (Shift+F11): pick the current system.
- **2 Edit...**: the list holds *\*Standard*, *Scale 1:1, Inches* (current), *1:10, Inches*, *1:100, Meters, Architect.*, *1:100, Yards*, *1:5, Inches*, *1:50, Meters, Architect.*, *1:50, Yards*. Buttons **View...**, **Origin...**, **Unit...**, **Numbers...**, **Display Grid...**, **Position Grid...**, OK, Activate, New..., Name..., Delete, Cancel. *Unit...* has **Length** (Micrometer to Mile, including Millimeter, Mil, Inch, Foot, Decipoint ...), **Line** and **Angle**.
- **3 Set Origin** (Shift+U): click the new origin.
- **4 Display Grid Active** (F3), **5 -Edit...** (Shift+F3): a visible grid.
- **6 Position Grid Active** (F4), **7 -Edit...** (Shift+F4): points jump to the grid. The box has *X-Grid*, *Y-Grid* and *Grid Type* (none, rectangular ...).

### Layers
Layers and pens are separate. A new drawing has *\*Standard*, *Block*, *Construction Aid*, *Dimension*, *Documentation\\* (a folder with *Block*, *Construction Aid*, *Dimension*, *Drawing*, *Hatching*, *Marking*, *Text*), *Drawing* (current), *Hatching*, *Marking*, *Text*.
- **1 List...** (Shift+F12): pick the current layer.
- **2 Edit...**: "Properties for Screen and Output Identical", **Screen...**, **Output...**, the ticks **Display**, **Output**, **Freeze**, **Ignore**, **Shade**, and **Selection...**, **New...**, **Copy...**, **Name...**, **Delete**, **Close**, **Activate**, **Apply**, **Reset**, **Layer Status >**, **Output to File...**
- **3 Defaults...**: which layer each kind of object goes to.
- **4 Reset Status**: display and output every layer, unfreeze, stop ignoring and shading.
- **5 Undo**: takes back the last change of *Display, Output, Freeze, Ignore, Shade* made with the management commands.

### Layers -Management (V)
Change layers by clicking objects on them.

| Entry | Effect on the clicked object's layer |
|---|---|
| Select | makes it current (works on frozen layers too) |
| Edit | opens its properties |
| Assign | the other way round: moves the chosen objects to the current layer |
| Disable / Enable | set / clear Freeze, Ignore and Shade Down together |
| Freeze / Melt | objects cannot / can be chosen |
| Ignore / Use | not / again used for snapping |
| Shade Down / Light Up | show grey / in colour |
| Hide | not displayed and not output |
| Hide All Except | hides every other layer |
| Concentrate On | disables every other layer |

### Pens
A new drawing has *\*Standard* and folders *0.25 mm\\* (blue), *0.35 mm\\* (green), *0.5 mm\\* (red), *0.7 mm\\*, *1.0 mm\\*, each with Solid Line, Dashed Line, Dash-Dot Line Narrow and Wide. The pen list in the left toolbar picks one with a click.
- **1 List...** (Shift+F10), **2 Edit...** (the same box as for layers, plus **Properties...** and **Assigned Layer >**), **3 Defaults...** (pen per object kind), **4 Line Patterns...** (Shift+F8; define dash patterns), **5 Reset Status**, **6 Undo**.
- **Pens -Management**: the same fourteen entries as for layers, acting on the clicked object's pen.

### Zoom (Z)
| Key | Entry | Shows |
|---|---|---|
| 1 | Section (A) | the rectangle given by two corners |
| 2 | Pan (keypad *) | move the view with the mouse |
| 3 | Overview (B) | all objects as large as possible (the page if empty) |
| 4 | Original Size | true size, after the screen size is set in Options > General |
| 5 | Factor... | box "Zoom Factor:" |
| 6 | Active Page (Shift+Home, S) | the current sheet |
| 7 / 8 | Next / Previous Page (Shift+PageDown / PageUp) | |
| 9 | Go to Page... | |
| 0 | All Pages (Shift+End) | |
| A | Previous View (keypad /) | up to 20 views back |
| B / C | Double / Halve Zoom (keypad + / -) | |

### Drawing Settings
**Screen...** (Shift+B) opens "Edit Drawing Settings..." with tabs **Screen**, **Output** (Shift+A), **Precision** (Shift+G) and **Colors** (Shift+X). The Screen tab has, under *Display*: Contour, Filling, Original Point, Evaluate Variables, Bitmaps, Markings, Boundary Lines, Blocks, Size Drivers; line display (no pattern, or original width, zoom independent or dependent); *Decimal Separator* (comma or point); *Additional Information*: Point Markings, Direction Arrows, Object Numbers; and "Show Permanently Selected Objects Only". Screen settings do not affect output; Output settings do not affect the screen.

### Other entries
| Entry | What it does |
|---|---|
| Template > Open..., Save As..., Save As Default | a template holds page format, layers, coordinate systems, pens, line patterns and drawing settings. The default one is `MKCAD5.MKD` |
| Program Status... | information about the running program |
| Windows > Rearrange | tidy the floating windows |
| Windows > Enlarge Window 2-4 (Shift+2..4) | swap an extra drawing window with the main one |
| Windows > Display Overview (Shift+V), Panel (Shift+L), Status (Shift+S), Toolbox (Shift+W), Property Window (Shift+J), Block Window (Shift+Y), Guide (Shift+R) | show or hide; Overview, Panel, Status, Property Window and Guide are ticked at start. Which are shown is remembered |
| Options > Windows... (Shift+P), General..., Paths..., File Options..., Time Format..., Block Window..., Key Assignment... (Shift+T), Mouse Button Usage... (Shift+M), Skin... | dialog looks; memory and monitor size; default folders; loading and saving behaviour (the help warns that wrong values can do harm you notice only later); date format; block window; keys; right and middle button (graphic menu or text menu); appearance |
| Options > Open..., Save As..., Apply CAD 4 Options..., Restore Default Values... | load or save an options file, take over a CAD 4 installation's options, or reset. Loaded values take effect at the next start |
| Register File Extension... | open `.mkd` files by double click |

## Shape

| Entry | What it does |
|---|---|
| Edit Properties (J) | "Choose Objects", then "Edit Object Properties - *kind*" (a rectangle is a *Surface*), tab *Object*: Layer, Pen, Line Style (Pattern, widths 0 .13 .18 .25 .35 .5 .7 1.0, "Width: [mm]", colour), Line End Cap / Line Join, Filling Style, a **Fix** tick beside each, **Duplicate** |
| Copy Properties (Shift+C), -Defaults | give the properties of one object to others; *Defaults* sets which properties are copied |
| Edit Text / Attributes (E) | click a text, frame text, reference text, dimension text, block attribute, position number or comment |
| Delete Objects (Del) | "Choose Objects"; deleted at once, no question |
| -Modify | move, scale, rotate and distort chosen objects directly with the mouse, together with the Property Window |

### -Move / Copy (W)
- **1 Standard**: "Choose Objects", "Enter Reference Point", "Enter Target Point". **Hold Ctrl while clicking the target to copy** instead of move.
- **2 Perpendicular**, **3 Parallel**: the movement is held at right angles, or parallel, to an identified object.
- **4 Relative...**: box "Horizontal: [mm]", "Vertical: [mm]", "Duplicate".

### -Scale
**Factors...**: buttons 0.5, 0.707, 1.0, 1.414, 2.0, or "Horizontal Factor" and "Vertical Factor", with *Scale Dimension Texts*, *Scale Line Widths*, *Duplicate*. Scaling is about the objects' centre. **Proportional**, **Non-Proportional** (fit to a rectangle you give) and **Reference Distance** (make one distance a new length).

### -Rotate (D)
**1 Center...**: buttons 0 to 315 in steps of 45, "Rotation: [deg]" (positive is anticlockwise), *Duplicate*; turns about the objects' centre. **Arbitrary** and **Reference Points** take centre and angle from points.

### -Reflect, -Distort
Reflect **Horizontal** flips each chosen object in place as soon as it is chosen; **Vertical** likewise top to bottom; **Line** ("Choose Objects", "Identify Reference Line") and **Points on Line** mirror about a line. Distort **Horizontal** or **Vertical**: "Choose Objects", "Enter Reference Point", "Enter Angle"; a rectangle becomes a parallelogram.

### -Align
"Choose Objects" first.
- **1, 2, 3 Centered, Page** Horizontal / Vertical / Both: centre the selection, as one item, on the sheet.
- **4, 5, 6 Centered, Frame** Horizontal / Vertical / Both: the same within a rectangle you give.
- **7, 8, 9 Horizontal, Left / Middle / Right** and **0, A, B Vertical, Top / Middle / Bottom**: "Identify Reference Line"; each object is moved on its own so that its side or middle meets that line.

### Move Points (U)
- **1 Standard**: "Choose Points" (click the defining points, for instance a corner), "Enter Reference Point", "Enter Target Point". The connected lines follow.
- **2 Perpendicular**, **3 Parallel** (held to an identified object), **4 Relative...** (typed horizontal and vertical amounts), **5 Single Point** (one point of one object, also for objects the others cannot change).

### Group and Change Order
- **Group > 1 Create Group**: "Choose Objects"; they then act as one. **2 Ungroup**.
- **Change Order** (drawing order): **1 To Back**, **2 Behind Object**, **3 Before Object**, **4 To Front**.

## Draw

### Line (L)
The tool at start-up is *1 Standard*.

| Key | Entry | Input |
|---|---|---|
| 1 | Standard | "Enter Start-Point", "Enter End-Point" |
| 2 | On Straight Line | "Identify Reference Line", start, end: both points are dropped onto the line's extension |
| 3 | Horizontal | "Enter Reference Point" (sets the height), start, end |
| 4 | Vertical | reference point (sets the x), start, end |
| 5 | Mid-Perpendicular | identify a line, start, end: drawn on its mid-perpendicular |
| 6 | Perpendicular | "Identify Reference Object" (line, circle or ellipse), "Enter Reference Point", start, end |
| 7 | Parallel | "Identify Reference Line", reference point (sets the distance), start, end |
| 8 | Parallel, Numerical... | box "Distance: [mm]", then the same four |
| 9 | Angle to Line... | box "Angle: [deg]", then the same four |
| 0 | Bisector of Angle | "Identify Reference Line 1", "Identify Reference Line 2", start, end |
| A | Tangential Append | "Identify Reference Object", "Enter End-Point": continues it in its direction |
| B | Perpendicular Append | the same, at right angles |
| C | Center Cross | "Identify Reference Circle / Ellipse", "Enter Point": a horizontal and a vertical line through the centre; the point sets their size |
| D | Polyline | start, "Enter Point" ...; right click ends; the chain stays open |
| E | Zigzag Line | two points; the size of the teeth follows the line width |

### Tangent (G)
| Key | Entry | Input |
|---|---|---|
| 1 | Object - Point | "Identify Reference Circle / Ellipse", "Enter Point" |
| 2 / 3 | Object - Point, Horizontal / Vertical | the same; a level or upright line ending on the circle |
| 4 | Object - Point - End-Points | a tangent through a point, with freely chosen ends |
| 5 | Angle - Object - End-Points | type an angle, then circle and ends |
| 6 | Object - Object | click two circles or ellipses; if there are several solutions a box asks which |

### Polygon (P)
Polygons are closed, fillable *surfaces*. **1 Triangle** ("Enter Corner 1" to "3"), **2 Quadrangle** (four corners), **3 Parallelogram** (three corners, the fourth follows), **4 Rectangle** (two opposite corners, sides level and upright), **5 Arbitrary** (start point, points ..., right click closes it).

### Regular Polygon
The help calls it *Polyeder*. **Standard...**: box "Number of Sides:" (6), "Enter Center", "Enter Radius", "Enter Angle". **Inner Radius - Center...**: box "Number of Sides:" and "Inner Radius: [mm]" (10.0), "Enter Center", "Enter Angle". **On Circle**, **Circumcircle**, **Diameter** and **Side Length - Center** define the circle or size in the ways their names say.

### Circle (K)
| Key | Entry | Input |
|---|---|---|
| 1 | Standard | "Enter Center", "Enter Radius" |
| 2 | On Circle | "Identify Reference Circle": a second circle on top of it |
| 3 | Circumcircle | "Enter Point 1 on Circle" to "3" |
| 4 | Diameter | the two ends of a diameter |
| 5 | Incircle | "Enter Corner 1" to "3" of a triangle |
| 6 | Concentric | "Identify Reference Circle", "Enter Radius" |
| 7 | Tangential | "Identify Reference Object", "Enter Reference Point", "Enter Center" |
| 8 | Object - Point - Point | touching a line or circle, through two points |
| 9 | Object - Object - Point | touching two, through a point |
| 0 | Object - Object - Object | touching three |
| A | Radius - Point - Point... | box "Radius: [mm]", two points |
| B | Radius - Object - Point... | typed radius, touching an object, through a point |
| C | Radius - Object - Object... | typed radius, touching two |

With more than one solution the "Choose Object" box asks which to keep. Text that is not a number in a value box answers "This field does not contain a valid term."

### Circular Arc (O)
Arcs run anticlockwise unless the direction is toggled with **F2**.
- **Standard**: "Enter Center", "Enter Radius", "Enter Start-Angle", "Enter End-Angle".
- **On Circle**: identify a circle, then the two angles.
- **Circumcircle**: "Enter Start-Point", "Enter End-Point", "Enter Point on Arc".
- **Diameter**: the two ends of a diameter, then the angles.
- **Concentric to Circle**: identify, "Enter Radius", angles. **Concentric to Circle Part**: identify an arc, "Enter Radius"; the angles are those of the reference.
- **Tangential Append**: "Identify Reference Object", "Enter End-Point". The arc may go the long way round; F2 changes the direction. **Perpendicular Append**: the same, leaving at right angles; an end point exactly beyond the reference's end can give nothing.
- **Radius - Point - Point...**, **Radius - Object - Point...**, **Radius - Object - Object...**: a typed radius, as for circles.

### Ellipse, Elliptical Arc
- **Ellipse > Rectangular**: "Enter Center", "Enter Point on Frame". **Rotated**: the same, then "Enter Angle". **Distorted**: centre, "Enter Point 1 on Ellipse", "Enter Point 2 on Ellipse" (half-axes at any angle). **On Ellipse**: on top of an existing one.
- **Elliptical Arc > Rectangular**: centre, frame point, "Enter Start-Angle", "Enter End-Angle". **Distorted**, **On Ellipse**.

### Arc Mode (Shift+O)
**Arc** (ticked at start), **Sector**, **Segment**: the shape of circle and ellipse parts drawn from then on. **Toggle Arc Mode** (Shift+F2) steps through them; **Toggle Arc Direction** (F2).

### Bézier Curve, Freehand Line, Spline
- **Bézier Curve > Standard**: "Enter Start-Point", "Enter Pivot 1", "Enter End-Point", "Enter Pivot 2". **Tangential Append** and **Perpendicular Append** start from an existing object.
- **Freehand Line**: click the start, move, click the end (right click also ends); the stroke is kept as a chain of lines.
- **Spline**: start, points ..., right click ends; the curve passes through them.

### Curve and Surface
A **Curve** is an open chain of lines, arcs and Bézier pieces; a **Surface** is a closed, fillable outline of the same, and may have several outlines (holes). After the start point a box appears:

| Group | Buttons |
|---|---|
| Line | 1 Sharp (unrestricted) Join, 2 Relative Polar... |
| Circular Arc | 3 3 Points, 4 Smooth (tang.) Join - Ending Point, 5 Center Absolute - Ending Angle, 6 Center Relative Polar - Radian... |
| Bézier Curve | 7 Sharp (unrestricted) Join, 8 Smooth (tangential) Join |
| Starting point | 9 New Contour |

with a "Direction: [deg]" field and **Insert**, **Continue**, **Cancel**. **Click the buttons**: a typed digit goes into the *Direction* field.

### Equidistant
A line at the same distance from every part of an object. Box "Distance: [mm]" and "Round Edges", then "Identify Object", "Enter Reference Point" (which side). Outside a rectangle with *Round Edges* the corners come out rounded.

### Hatching (R)
- **1 Objects**: "Choose Objects": the chosen outlines' areas together (their union) are hatched at once, at 45 degrees by default. Holes are *not* left open.
- **2 Generated Surface**: "Choose Objects" (Ctrl+click the outlines, then release Ctrl), "Enter Reference Point": give points inside the wanted area, then **right-click, which runs the command**. Think of paint poured at each point, spreading until it meets a chosen outline. For a plate with a hole give **one point near the outer outline and one near the hole**; a single point near the outer side hatches across the hole. An outline that only touches another may give nothing, without a message.
- **3 Hatching Type List** (Shift+F7): choose the current type; **4 -Edit...** define types; **5 -Line Sequences...** the line sets used by types and by Multiline; **6 -Set Fixed Point**: the anchor for hatching made of blocks.

### Sample Plug-In
**Star (Polyline)...**, **Star (User Object)...**, **About...**: an example of a program extension.

## Construction Aid
Construction aids are helper geometry on their own layer, for drawing against and snapping to.

| Entry | What it does |
|---|---|
| Display Construction Aid (F9) | show or hide it (ticked at start) |
| -Freeze (Shift+F9) | so it cannot be chosen |
| -Background (ticked) | draw it behind the objects |
| -Delete Completely | remove all construction aids at once |
| Marking | "Enter Position": a point mark |
| Division | **1 Distance**, **2 Object** (along an outline), **3 Array** (a parallelogram field): marks at the division points |
| Multiple Copy | **1 Markings**, **2 Rotation**, **3 Gradual**, **4 Distance**, **5 Object**, **6 Array** |

The help also describes construction lines, tangents, circles and ellipses (the same methods as under Draw). **This installation's menu does not have them.**

**Division > Distance**: "Enter Start-Point", "Enter End-Point", then a box. Pick one method with its *Active* button: **Linear** (*Segments*, 2 at start), **Logarithmic** (*Decades*), **Golden Section** (*Divisions*), **Geometric** (*Initial Length* with *Fixed Factor* or *Fixed Number*), **Arithmetic** (*Initial Length* with *Fixed Summand* or *Fixed Number*), or **Relation** (your own list of proportions: *Insert*, *Append*, *Replace*, *Delete*). OK puts a red cross at each division.

**Multiple Copy > Array**: "Choose Objects", "Enter Reference Point", "Enter Corner 1", "Enter Corner 2", "Enter Corner 3" (the field), then the same box twice, "..., First Edge" and "..., Second Edge", for the spacing along each side; OK each time.

The other Multiple Copy entries: **Markings** puts a copy at each chosen mark; **Rotation** round a centre, turning the copies; **Gradual** by a fixed step; **Distance** along a divided distance; **Object** along an identified object. Each starts with "Choose Objects" and a reference point.

## Trimming

### Trim Object (T)
"Identify Object to be Trimmed" first.

| Key | Entry | Then |
|---|---|---|
| 1 | Cut Out | click the part to lose, then "Enter Point 1", "Enter Point 2": the piece between is removed |
| 2 | Split | a point: the object becomes two (it looks unchanged) |
| 3 | Resolve Completely | "Choose Objects": breaks them into lines, circles and arcs |
| 4 | Length / Radius to Point | click near the end to move, then "Enter Point" |
| 5 | Length / Radius to Object | "Identify Reference Object": the line is lengthened or cut to meet it |
| 6 / 7 | Angle to Point / to Object | change a line's direction, or an arc's start or end angle |
| 8 | Invert Orientation | reverses the direction; nothing visible changes |

### Surface / Curve (F)
| Entry | What it does |
|---|---|
| Generate Surface | a surface from chosen outline pieces |
| Assemble Surface, Assemble Curve | build one from open pieces identified one by one |
| Union (A=A+B) (key 4) | "Identify Areal Object 1", "... 2": one outline round both |
| Intersection (A=A×B) | the part covered by both |
| Difference (A=A-B) (key 6) | the first without the second |
| Split Non-Overlapping | cut overlapping areas into separate ones |
| Combine Outlines / Split into Outlines | several areas' outlines into one surface, and back |
| Set Starting Point | move where an outline starts |
| Edit | insert, transform or delete the pieces of a curve or surface |

Areas here are circles, ellipses and their sectors and segments, and surfaces.

### Corners and joins
- **Connect Objects**, **Connect Objects Tangentially**: trim two lines, arcs or elliptical arcs so that they make one continuous outline.
- **Chamfer Edge > Object - Object...**: box "Angle: [deg]" (45.0), "Length: [mm]" (2.0); "Identify Object 1 to be Trimmed", "... 2 ...". Lines that fall short are extended.
- **-Round, Outer Arc > Object - Object...**: box "Radius: [mm]" (5.0), the same two clicks.
- **-Round, Inner Arc**: a hollowed corner.
- Each of the three also has **One Edge** (one corner of a curve or surface) and **Complete** (all its corners). Only corners of two straight lines qualify.

### Transform Object to
**Invert** (show the other part of a circle or ellipse), **Zigzag Line**, **Circle**, **Circular Arc**, **Circular Sector**, **Circular Segment**, **Ellipse**, **Elliptic Arc**, **Elliptic Sector**, **Elliptic Segment**, **Curve** (open, cannot be filled), **Surface**. Identify the object.

### Clipping
**Create, Inside / Outside / Both**: choose the objects, then a fillable object as the clipping area: only what is inside, only what is outside, or one of each. **Resolve** turns a clipping area back into a surface and a block instance.

## Text (text and dimensions)

### Text (X)
- **1 Standard...**: box "Text >Standard...": the text, "Font" (Arial), "Font Heigth:" (sic; 5.0 mm), "Rotation", "Char. Distance", "Line Distance" (1.0), "Compression" (1.0), "Slant", "Tabulator Distance" (4.0), "Underline", "Insert >", alignment and writing-direction buttons. OK, then "Enter Position". The command stays active. Up to 8000 characters, several lines.
- **Frame**: text fitted into a rectangle you give, which may be turned.
- **Reference...**: text with a reference (leader) to a point.
- **Resolve**: turns characters into curves or surfaces.

**Dimension Line > Straight / Curved** draws a line or arc with end symbols on its own.

### Dimension (M)
| Key | Entry | Input |
|---|---|---|
| 1 | Length, Points | "Enter Start-Point", "Enter End-Point", "Enter Dimension Line Position" |
| 2 | Length, Object | "Identify Reference Line", line position |
| 3 / 4 | Distance, Object - Point / Object - Object | |
| 5 | Radius, Points | centre and radius by points |
| 6 | Radius, Object | "Identify Reference Line / Circle", "Enter Dimension Line Orientation", "Enter Dimension Line Position", "Enter Dimension Position" |
| 7 | Diameter, Points | |
| 8 | Diameter, Object | like 6; gives a figure such as Ø20 |
| 9 | Angle, Points | ends of two legs |
| 0 | Angle, Line - Line | "Identify Reference Line 1", "... 2", line position: for example 30.96° |
| A | Angle, Circle Part | |
| B / C | Arc Length, Points / Circle Part | |
| D | Coordinates | "Enter Reference Point", "Enter Dimension Position": labelled (80;260) |

How many clicks a dimension asks for depends on the settings; follow *Input=*.

### Calculate
**Area**: "Choose Objects", "Enter Dimension Position": the area is written into the drawing (a circle of radius 20 mm gives 1256.64; the unit sign in front showed as a euro sign under Wine). **Perimeter / Length**: the same for lengths.

### Dimension Parameters and Edit Dimension
**Dimension Parameters...** sets the style of new dimensions; change existing ones with *Edit Properties*. **Edit Dimension**: **Dimension Orientation**, **Line Position**, **Extension Line End-Point**, **Number Rotation**, **Number Position**, **Recalculate Dimension** (after a change of scale or units), **Edit Texts** (including tolerances).

### Determine Values
Shows values in a box without changing the drawing.
- **2 Straight Line**: two points: "dx =", "dy =", "l =", "a =" (for 50 by 30: 58.3095 and 30.9638).
- **5 Radius**: click a circle: radius and related values.
- **Coordinates**, **Distance Object - Point**, **Distance Object - Object**, **Relative Angle**, **Area / Perimeter**.

**Font Management...** sets fonts and loads the program's own fonts.

## Library

### Block (Y)
- **1 Insert...**: box "Block >Insert...": open the **+** at "\* Internal Block List" (or a library) and click a block; a preview appears. Set "Scaling:" (buttons 0.1 to 10) and "Rotation: [deg]" (buttons -90 to 180). Ticks: *Transmit Instance Layer to Block*, *Apply Block Layer to Instance*, the same two for the pen, *Copy Local Attributes* (on), *Edit Local Attributes*, *Retain Block Scaling*, *Adjust Line Width*. OK, then "Enter Position": the block follows the pointer. **Each click places another** until you choose another command. OK with no block picked places nothing.
- **2 Create (Insertion Point)**: "Choose Objects", "Enter Reference Point", then a box: type the name over "\*New Block" and press Return. Ticks: *Replace Objects by Instances* (off), *Retain Standard Attributes* (on), *Edit Attributes*, *Edit Properties*, *Resolve Properties* (on). OK. A name already used asks "Block »...« already exists. Replace?".
- **3 Create (Frame)**: as above, but a frame sets the block's extent; needed only for blocks used as characters.
- **4 Edit...**: delete, copy, rename blocks and folders, edit attributes and properties; takes effect at once.
- **Resolve Block Instances**: replace instances by their objects, keeping position, angle and scale.

### Position Number
- **1 Assign**: "Choose Objects" (for example a block instance), "Enter Reference Point" (where the leader starts), then the position of the balloon; box "Position Number:". A numbered circle with a leader is drawn, and the objects and number become a group.
- **2 Delete**, **3 Reorder** (close gaps in the numbering).

### Generate Parts List...
Box: "Output File" (`untitled.txt`, ANSI or ASCII, Browse...); "Blocks to be Regarded" (All Blocks in Drawing, Permanently Selected Blocks Only, Library); "Grouping" (Each Instance Separately, Equal Instances Together, Position Numbers Separately, Position Numbers Together); Continue..., Options..., Cancel. **Continue** shows "Available Attributes" (\*00 Block Name, \*01 Library Name, \*02 Line / Position Number, \*03 Number, #AutoPosNum); move the wanted columns into "Output Attributes" with **Append** or **Insert**, tick "Generate Header" if wanted, OK. The demo then refuses: "Demo or Locked Version. Saving impossible."

### Other entries
**Clean Up Internal Block List** deletes unused blocks after asking; **Convert External Blocks...** copies library blocks into the drawing (grey when there are none); **Replace Block Name...** and **Replace Library Name...** swap which block or library instances point to; **Library Management...** loads, saves, updates and removes libraries; **Create Library Listing...** is a plug-in that lists a library (all but the grey states from help).

## Extra

| Entry | What it does |
|---|---|
| Identify > 1 Extended Identification on/off (Tab) | keep identifying and un-identifying objects until you finish |
| Identify > 2 Identify All (F10, Shift+Q), 3 Previous (F11, Q), 4 Use Permanent Selection (F12) | ready-made selections; hidden and frozen layers are left out |
| Identify > 5 Active Page, 6 Area | all on the sheet, or in a rectangle |
| Identify > 7 -Toggle Area Mode (Shift+F6), 9 Discard Identification (Shift+Tab) | must objects lie wholly inside an area, or only reach into it; drop the selection |
| Permanent Selection > Set, Clear, Invert | mark a group of objects to reuse with F12 |
| Selection Filter (0), -Parameters... (Shift+0) | restrict selection to certain kinds, layers, pens and so on |
| Coordinate Entry (F8) | type a point |
| Previous Point (Esc) | take back the last point |
| Change Parameters... (Shift+Esc, N) | the running command's options |
| Finish Command, Cancel Command | end a command that takes any number of points; give it up |
| Duplicate / Multiline (F7), -Parameters... | while changing objects: work on a copy. While drawing: several parallel or concentric lines at once |
| Ortho Mode (F5), -Parameters... (Shift+F5) | right-angle drawing |
| Snap Modes | above; **Parameters** sets the snap radius and tolerance in pixels |
| Menu | Workflow Manager, Graphic Menu, Standard Menu (Alt) |
| Control Keys | menu versions of Space (redraw), the mouse buttons, the arrow keys, Home / End / Page Up / Page Down (scroll the view by 90%) |

## Help
**Contents of Reference...**, **Help on Active Command...** (F1), **Help Cursor** (Shift+F1, then click a thing), **How to Use Help...**, **Order & Unlock...**, **Important Information...**, **About Malz++Kassner CAD...**. The reference is `mkcad5.hlp`, a Windows Help file; a system without a `.hlp` viewer needs one added.

## Files

| Kind | What it is |
|---|---|
| `.mkd` | CAD 5 drawings |
| `.t4g` | CAD 4.x drawings, opened directly |
| `.dup` | duplicate copy of a drawing |
| `MKCAD5.MKD` | the default template for new drawings |
| `.emf`, `.wmf` | metafile import and export |
| `.txt` | coordinate import; parts list output |
| bitmaps (`.bmp .jpg .pcd .pcx .png .ras .tga .tif .wbmp`) | opened or imported as pictures |

## Traps
- **Nothing can be saved in the demo.** Do not put real work into it.
- **The default unit is inches.** Change it under *Coordinate Systems > Edit > Unit* before typing sizes.
- **Commands stay active** (text, export, block insert): choose another command before clicking about.
- **Right click** with nothing to cancel opens the graphic menu, and **Return** opens coordinate typing; both swallow hotkeys. Esc.
- With no box where you expect one, **typed letters run commands**.
- In *Generated Surface* a right click **runs** the command.
- *Hatching > Objects* covers holes.
- In the Curve / Surface box use the mouse, not digit keys.
- An exported metafile from the demo carries a grid across the drawing.
