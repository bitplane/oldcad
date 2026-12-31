# Using RoadEng 3.138: Survey/Map, Terrain and Location Design (16-bit Windows, 2002)

[![A haul road over its culvert, in section](pictures/roadeng-early.png)](https://youtu.be/Ybb_LMH3Y6A)

RoadEng is a set of Windows programs by Softree for designing low-volume and forest roads. You type or import a survey,
model the ground, and lay a road over it with cross-sections and cut and fill quantities. This guide is about version
3.138 (the makers: Softree Technical Systems Inc., West Vancouver, B.C.) used **without the hardware security key** (the "hardlock", a plug for the parallel port).

There's a [film of drawing a culvert under a haul road](https://youtu.be/Ybb_LMH3Y6A) in it.

## The three programs

| | Survey/Map (SURVEY.EXE) | Terrain (TERRAIN.EXE) | Location Design (LOCATION.EXE) |
|---|---|---|---|
| What it is for | Field notes of a traverse (a line of survey shots), its map, area and closing error | Drawings made of "features" (lines and points with X, Y, Z), surface model, contours, volumes | Road design along a traverse: profile, plan, cross-sections, earthworks |
| Mode without the key | Demonstration mode (the About box says so) | **FreeWare mode**: mapping, drafting and import. You can switch to demonstration mode to see the rest | Demonstration mode |
| What it saves | Traverses (.DB1), "Ver 1 Traverse" (.RD), maps (.MAP), DXF of a traverse or map, screen layouts | Terrain files (.TER) and screen layouts, in FreeWare mode only | Screen layouts only. **No designs** |
| What it refuses, in its own words | Printing a map: "Demonstration mode: print/plot not allowed." Saving as "Softree ASCII(*.ASC)": "Demonstration mode: this function not permitted." | FreeWare mode has no export, terrain model or volume items in its menus. In demonstration mode: "Demonstration mode: save not allowed." and "Demonstration mode: print/plot not allowed." | Save: "Demonstration mode: save not allowed." Printing and every drawing or data export: "Demonstration mode: print/plot not allowed." |

The help describes demonstration mode in general like this: hard copy is disabled, saving design work is disabled, and
the number of stations is limited; it warns "You can't save design work if you are running in demonstration mode (your
work will be lost)." For Survey/Map the help says only one page (20 stations) of notes may be saved. Location's
help speaks of a limit of 12 stations; in practice the large sample design supplied with the program opens and can be
edited.

To see which mode a program is in, click the **?** button on the tool bar (the About box). Survey/Map's shows
"DEMONSTRATION MODE"; Terrain's, in FreeWare mode, shows no mode at all.

## Getting it running

- The download is one self-extracting installer, RoadEng31.exe. The installer is a 32-bit program; the three programs it
  installs are 16-bit Windows programs.
- A way that works today: **Windows 3.1 inside DOSBox-X**. Run the installer somewhere that can run 32-bit Windows
  programs (Wine will do for the installing, though the programs themselves do not run in Wine). Answer: any name and
  company, password blank, **No key**, folder C:\RoadEng, "Typical". Then copy the RoadEng folder to the Windows 3.1
  disk as C:\ROADENG, and copy ROADENG.INI from the installing system's Windows folder into C:\WINDOWS.
- Start it with C:\ROADENG\BIN on the DOS path: `win C:\ROADENG\BIN\SURVEY.EXE` (or TERRAIN.EXE, LOCATION.EXE).
- The help also gives installation for Windows 95 and NT 4.0.

## Things common to all three

- **Module menu** switches program: "To Survey/Map Screen", "To Terrain", "To Location Design". A program you leave stays
  running as an icon at the bottom of the screen.
- **Units** are metric or imperial (feet), chosen at installation and changeable in Module > Setup....
  The guide writes metres.
- **Module > Setup...** holds: Units Distance ("Metric (meters)"), Slope ratio ("Run:Rise (where rise=1)"), Print Margin
  (% of narrow page dimension, 5), Menus..., Dialog Background Color ("silver"), "Right mouse menu selection", Edit
  Symbols..., Edit Linetypes..., "Save As Default for all Modules". Menu names and items differ a little between the
  three programs.
- **Right mouse button** in drawing windows changes the mouse cursor (mode) rather than opening a menu.
- **Keys.** Alt and the underlined letter open the menus. F1 is help.
- **Screen layouts** (which windows, which columns, scales) are files of their own, saved and retrieved from the File
  menu; the box on the tool bar lists them.
- When typing in a coordinate box, a double click does not select the old number. Press End and Backspace until it is
  empty, or you get the new digits glued to the old ones.
- After a file dialog appears, wait a moment before typing on a slow or emulated machine, or the first letters are lost.

# Survey/Map

## First job: a closed square traverse

1. Start SURVEY.EXE. Only File, View, Module and Help are there until a document exists. The About box (**?**) says
   "DEMONSTRATION MODE".
2. **File > New...** (Ctrl+N), **Traverse Document**, OK.
3. "Untitled Traverse 1" opens with station 0.0 at the bottom, the cursor in its **SSL** (side slope left) cell. Entries
   stack **upward**. The white row just above station 0.0 is the first shot, already marked FS with slope 0.
4. Click that row's **Fore Azim** cell. Type `90`, Tab, type the slope distance `100`, Tab, type the slope `0`, Tab.
   H.D. (horizontal distance, grey) is computed, and station 100.0 appears with the cursor in its SSL cell.
5. For each further shot click the Fore Azim cell in the new white row above and type the same way, with azimuths `180`,
   then `270`, then `0`, each with distance `100` and slope `0`. The last station is 400.0.
6. **Coordinates > Calculate Area** says "Area of closed traverse  1.00  Ha".
7. **File > Save As...**, "Choose Traverse save name:", type `square`, OK. This writes SQUARE.DB1, .DB2, .DB3, .KY1 and
   .KY2 (by default in C:\ROADENG\BIN). All five belong together.
8. **View > Quick Map** draws the square in a window "Untitled Map 1".
9. **File > Exit**. **It does not ask about the unsaved map**; to keep a map, save it first with File > Save As.
10. Start again. SQUARE.DB1 is at the top of the File menu's recent files (or use File > Open...). The table returns with
    all four shots; the ground type column reads OB.

## The traverse window

Columns include Station, Typ, Fore Azim, H.D., S.D. (slope distance), Slp.(%), SSL Slp.(%)/S.D., SSR, GND (ground type)
and Label; which show, and in what order, is set in Edit > Current Field Options. Click a cell once to edit it; double
click opens a larger entry box for most columns.

- **Typ**: FS is a foreshot, **RS** a radial side shot, **IFS** an intermediate foreshot. Double click the cell for a list. A radial shot: click the Typ cell, type `RS`, Tab, azimuth, distance, slope. The station does not advance (it
  is numbered like "358.8:1"). An IFS is measured from the last ordinary station and adds no chainage.
- **Side slopes**: type a number in SSL or SSR; `-20` shows as `-20/..`.
- **Label**: click the Label cell to use it. Tabbing from GND lands in Fore Azim, and text there gives "Invalid Azimuth
  (must be from -360 to 360)". The text stays in the cell after the message: erase it.
- **Creek**: "A x B" is culvert height by width in metres (feet); for a pipe, the diameter alone in mm (inches). The size becomes a culvert when the traverse is used in Location Design, with its length under the fill worked out (left and right of the centre line, see *Edit Culverts*).

## Survey/Map menus

**File**: New (Ctrl+N: "Traverse Document" or "Map Document"), Open, Close, Save (Ctrl+S), Save As, Backup Directory
(copies every file of one folder to another), Delete File(s) (deleting a map keeps its traverses), Save
and Retrieve Traverse Screen Layout, Print Traverse (Ctrl+P; prints only the columns shown), Print Preview,
Print Setup, recent files, Exit.

Save As types for a traverse: Traverse (.DB1), "Ver 1 Traverse (*.RD)" (with an .IRD beside it), "Softree ASCII(*.ASC)"
(refused without the key), AutoCAD .DXF.

**Edit**
- *Current Field Options* (Ctrl+O), "Traverse Entry Options": units for azimuth and slope; decimals for station and
  distance (1); azimuth format "Decimal Degs (0 to 360)"; slope "% Slope"; Tab/Enter Sequence; Automatic Extended Entry
  (fore and back shot azimuths, instrument and target heights, multiple side shots, ground layers); Columns, Widths,
  Horizontal Angle Options, Font, Save As Default. *Entry mode* opens the same dialog.
- **Check the fill slope first.** With feet as the unit, Overburden can start with a fill slope of 10%, so the fill never meets the ground and the section shows a slope error. Choose for example 1 1/2:1 under *Fill* in the Ground Types Editor.
- *Ground Types View/Edit*, "Ground Types Editor": OB Overburden (default), GR Gravel, HP Hard Pan, FR Fractured Rock,
  SR Solid Rock, each with cut and fill angles (for example cut 400.0% (1/4:1)) and expansion factors; New, Delete, Save,
  Get. The help warns that the supplied values are not definitive.
- *Assign Ground Types*: ground types and layers along the traverse.
- *Survey Information*: Desc., Crew, Unit, Date, Start Station, Station ID, Start Index, Initial Backshot. It also shows
  Length, Number of shots, Area and Closing Error %.
- *Plot Information*, "Linetypes and Symbols": Color, Line type, Symbols.

**Station**: *Delete Station* (Ctrl+D) asks for a start and end station and removes the shots between; *Insert
Station* (Ctrl+I) puts a blank station above the current one; *Insert File* puts another traverse, or part of
one, after the current station, optionally reversed, and marks the new stations "+"; *Jump to Station* (Ctrl+J)
asks for a station number.

**Coordinates**
- *Set/Get XYZ*: "Coordinates at Station 0.0": Easting X, Northing Y, Elevation Z, Set Absolute, Clear Absolute. A new
  traverse starts at (0, 0, 100). An *absolute* station keeps the coordinates you give it.
- *Adjust XYZ*: recalculates from the survey, sharing the error between absolute points by the compass rule; normally
  automatic.
- *Calculate Area*: for a traverse that does not close it first says "Warning: area calculated for traverse that is not
  closed."
- *Remove Absolutes* (all but the start) and *Remove Relative TA's* (turning angles).
- *Close Traverse*: "Confirm closing traverse". The last station is set to the first and made absolute, the others are
  adjusted by the compass rule. A report follows, for example "Deviation to ABSOLUTE station 358.8 / 2-D: Deviation 0.97
  Error 0.27% / 3-D: Deviation 1.14 Error 0.32%".
- *Join To Existing Traverse*: "Join to Traverse", "at Station Number", Change Dir.

**View**: Quick Map, Toolbar, Status Bar.

## Maps

A map document (.MAP) shows one or more traverses. It does not hold them: the traverses must be in the same folder as the
map.

- **File > Title Block Setup**: title block at top, Border, border thickness (mm/10), Area Labels, title, four comment
  lines.
- **File > Save As**: "Map File (.MAP)" or "Autocad Format (*.DXF)". DXF first asks "Select layers for DXF export" (0,
  TRAVERSE, SECTION1-3, RS, SYM, HUB, COMMENT, CULVERT, GND1-3, SSL, SSR; Select All/None, Edit Layer, Rotate/Translate,
  Section Extension, Text Viewing Scale 500, Save as default).
- **Edit**: Undo Coord Adjustment; *Add/Remove Traverses* ("Map Traverses"); *Coord Adjustment* moves traverses in the
  map; *Edit Labels* toggles label editing, in which you click a label and drag it or its end handles.
- **View > Options**, "Map View Options": Scale (1:5000), Rotation (deg), Section Lines, Creeks, Radial Shots,
  Coordinates (hardcopy), North Arrow, Labels, Grid, Save as default, Change Default Font.
- **View > Change Coordinates**: "Map Centre Coordinates", X (Easting), Y (Northing), "Center using extents".
- **View > Magnification**: Double (200%), Halve (50%), Zoom in (Ctrl+Z, drag a box), End Zoom (Ctrl+A). The hand lens
  buttons do the same. They change the screen only, not the printed scale.
- **File > Print Map** (Ctrl+P) is refused without the key.
- With the map window active Ctrl+O does nothing; use the Open button or the menu.

The Window menu (New Window, Cascade, Tile Horizontally, Tile Vertically, Arrange Icons) arranges several views.

## Files, settings and traps

- A traverse is the five files .DB1 .DB2 .DB3 .KY1 .KY2; copy, move and rename them together. The help's mention of
  "Raima Error Messages" suggests they are a Raima database.
- Opening an old "Version 1" .RD file asks "Data Base is in Version 1 format. Do you wish to convert?" OK writes the new
  database files and **removes the .RD and .IRD**. Copy them first if you still need the old version.
- Traverses from RoadEng version 2 open, but some things are ignored: culvert direction and gradient, label formatting,
  linetypes and symbols, initial backshot; version 2 itself keeps only the first radial shot, as RP.
- File > Exit does not ask about a map made with Quick Map and never saved.
- ROADENG.INI in the Windows folder holds the defaults: folders, units (`units=10000.0` is metres, 3048.0 imperial),
  colour, print margin.
- With both fore and back azimuths entered, the program can correct for magnetic anomalies if "Automatic Magnetic Anomaly
  Adjustment" is on under Horizontal Angle Options.

# Terrain

Terrain keeps a drawing as **features**: each is a named set of points, joined by lines ("Connected") or not, with or
without elevations. A file (.TER) holds the features; with a surface model it can also give contours and volumes.

## FreeWare mode and demonstration mode

Without the key Terrain starts in **FreeWare mode**: the function groups "Mapping and Drafting" and "Import" are on, and
it saves. The others appear in **Module > Setup... > Menus...** ("Menu Customization"), marked "(Demo mode only)":
Digitizing, Export, Mult-Plot Output Sheet Generation, Profile Window, Profile Drafting and Design, Surface Generation and
Contouring, Volume Calculation and Reporting, Cable Analysis, Enhanced Mapping and Drafting.

To look at them: click a group, tick "Select function", OK. The program asks "This configuration will cause the program to
revert to Demo Mode.  You will not be able to save changes. Do you wish to continue?" OK, then OK in Setup. The menus
change at once. Leave "Save As Default for all Modules" unticked and the next start is FreeWare mode again. **Draw,
import and save in FreeWare mode first; only then switch.** The help says that once in demonstration mode you cannot
switch back.

| | FreeWare mode | Demonstration mode |
|---|---|---|
| File | no export items | adds Export Feature(s)..., Export Active Window Drawing... |
| Edit | no model or volumes | adds Calculate Terrain Model..., Volumes (Calculate..., Display...); Copy to Clipboard gets a submenu |
| Menu bar | File Edit View Module Window Help | adds Cable Analysis |
| Window > New Window | Plan | Profile, Plan, Status, Cable Data, Multi-Plot |
| Saving | works | "Demonstration mode: save not allowed." (Export Feature(s) too) |
| Export Active Window Drawing | absent | "Demonstration mode: print/plot not allowed." |

There is no 3D view. "(3D)" in a profile window's title means the feature has elevations.

## First job: a 100 x 50 rectangle, typed

1. Start TERRAIN.EXE. If it asks about an internet tutorial, answer No. You have a "Status" window and a plan window
   "Plan:1". The title is "Terrain - untitled1".
2. **Edit > Digitize/Draw New Feature...** (Ctrl+F). In "New feature properties" type the Name `square` (it replaces
   "feature"). **Connected** and **Elevations** are already ticked. Click **Keyboard**.
3. "Modify Current Point Coordinates" opens, with "Feature: square-0" and point 1 at 0, 0, 0 already in the list. The X
   box is selected. Press Tab twice to reach Z, type `10`, click **Update List**.
4. For each of the other corners: click **Add** (a new row appears, X selected), type X, Tab, Y, Tab, Z, then click
   **Update List**. The corners are `100 0 10`, `100 50 10`, `0 50 10` and, to close it, `0 0 10`. On a slow machine,
   check that the new row is there before typing: if the Add click was missed, the digits can land in "# Decimals"
   ("Please enter an integer between 0 and 6."); put 2 back there and click Add again.
5. Click **OK**. The rectangle appears, and Status shows Elev 10.0, Area (Ha) 0.5 and Length 300.0.
6. **File > Save As...**, "Terrain model save name:", type "Terrain File (*.TER)", name `square`, OK. SQUARE.TLT (the
   screen layout) is written beside SQUARE.TER.
7. **File > Exit**, start TERRAIN.EXE again, **File > Open...** (Ctrl+O, "Terrain model to retrieve:"), type `square`,
   Enter. The rectangle returns with the same area and length.

## Drawing and editing

**With the mouse**: choose the Draw New Feature button; the cursor is a pencil. For each point click the left
button twice (two single clicks, not a double click): the first captures the point, the second anchors it. A point is
joined to the nearest segment; click near the end to lengthen the line. Esc or Del while a point is captured replaces or
removes it. The right button steps through the pencil (add), arrow (select) and edit cursors. In the arrow mode, click a
feature to select it or drag a box around several; unconnected features can only be picked at a point. In edit mode, click
a point to capture it, move, click again.

Keys: Tab / Shift+Tab next and previous feature; Ctrl+N / Ctrl+B next and previous point; PgUp, PgDn (with Shift:
sideways) scroll; Shift+arrows scroll a little.

**Feature properties** (the New dialog, and Ctrl+E later, "Modify feature properties"): Name (shown as name-number, e.g.
SQUARE-0), Display, Connected (off: separate dots), Elevations (off: the Z box is greyed; such "draped" features are not
used for a surface), Breakline (with Spacing, default 10.00: a sharp change of slope that triangles of the model
must not cross), Negative Area (the area counts as minus, for islands; Status shows e.g. -0.5).

**Layers** are not stored separately: a layer is a name pattern, such as `ST??????` for all streams.

## Terrain menus

**File**: Clear (empties to "untitled"), Open, Save, Save As (overwriting asks "file already exists. Do you wish to write
over it?"), Delete File(s), Import, Export Feature(s) (demonstration only), Retrieve / Save Screen Layout, Delete Screen
Layout File(s), Print Active Window (Ctrl+P), Print Preview Active Window, Export Active Window Drawing (demonstration
only), Printer Setup, recent files, Exit.

Print Preview asks "Plot multi-page montage? Choose NO to plot current page only." The page carries "TERRAIN Plan",
the scale, the page number, the file path and the date; buttons Print..., Next Page, Prev Page, Two Page, Zoom In, Zoom
Out, Close. Print... asks the montage question again. In demonstration mode hard copy is disabled.

**Edit**
- *Undo* (Ctrl+U) names what it will undo, for example "Undo Coordinate".
- *Digitize/Draw New Feature* (Ctrl+F). *Append to Current Feature* adds points to the current one.
- *Select Feature(s)*: All, By Layer, By Name, By Range, By Boundary, By Property. Selected features are drawn magenta.
- *Delete Selected Feature(s)*.
- *Modify Selected Feature(s)*:
  - Properties (Ctrl+E).
  - Labels: which labels the features carry.
  - Linetypes (Ctrl+L), "Plan Window Feature Formatting": Color, Line type ("0 - solid", "2 - dot"...), Symbols ("None",
    "Cross"...), Hatch type ("None", "Vertical"...), "Also Set Profile". Adding point symbols may ask "Do you wish to reset
    point formatting".
  - Move/Size (Ctrl+M): a box with eight handles; drag inside to move, a side handle to stretch, a corner to scale.
  - Duplicate (Ctrl+D): copies and goes into move/size mode.
  - Move/Size/Rotate...: "Move Distance" X Y Z, "Size as percentage of current size" X% Y% with Maintain aspect ratio,
    "Rotation parameters" Degrees, X origin, Y origin (preset to the centre of the selection). Positive degrees turn
    counterclockwise.
  - Shuffle Display Order: To Front, To Back.
  - Break: At Current Point (Ctrl+Q, splits the one selected feature in two); At Current Feature (splits
    wherever the current feature crosses; needs the Enhanced group).
  - Join Two Features (Ctrl+J): joins the nearest ends; greyed unless two are selected.
  - Reverse/Close: reverses the point order or closes the line.
  - Interpolate Points: adds points along the lines.
  - Shape: modifies the shape.
  - Intersect with Current Feature: adds points where features cross the current one.
  - Buffer: a new feature offset sideways from the selected one; Enhanced group only.
- *Modify Current Point*: Coords (the point table: click a row, change the boxes, Update List, OK); Comment ("Add Comment
  Text to Current Point", "Comment Label"; the text is drawn at the point, and 31 characters is refused with "Field too long"); Labels (Ctrl+G, "Label Selection and
  Formatting": Azimuth, Comments, Contour Labels, Culvert Size, DXF Labels, Elevations...; Display, Offset Left/Right,
  Offset (mm.), Angle Absolute, Degrees, Font size, Font, Get Defaults, Advanced); Symbols (Ctrl+W). Labels and Symbols
  are greyed while the Status window is the active one.
- *Copy to Clipboard* (in demonstration mode: Selected Feature(s), or Active Window Graphics, Ctrl+C).
- *Calculate Terrain Model*, *Volumes*: demonstration mode, see below.
- *Select with mouse*, *Insert Points with mouse*, *Edit Points with mouse*, *Edit Labels with Mouse*, *Add Labels with
  Mouse*: the mouse modes.

**View**: Active Window Options; Next Point, Next Feature; Current Feature to Profile (F5); Magnification 200%, 50%, Zoom
To Window, End Zoom (Ctrl+A), also on the hand lens buttons; Repaint All; Toolbar; Status Bar; Default Font; Background
(other terrain files shown behind the drawing).

"Plan Window Options": Scale (5000.0 at first), Rotation (deg), Fixed Window, Scroll Bars, North arrow, Tin Points,
Labels, Grid, Snap to point, Snap to grid, Background, Triangles None/All/Boundary, General Options. A scale of 1000 with
North arrow and Grid gives a readable grid ("20:E", "40:N").

**Window**: New Window, Cascade, Tile Horizontally, Tile Vertically, Arrange Icons. **Help**: Terrain (F1), Survey/Map,
web links (long dead), About.

**Edit Symbols** (Setup): tabs Symbols, Symbol items, Text items; Square, Cross, Circle, Triangle and more are built in and
cannot be deleted; New, Duplicate, Delete, Shift up/down, Save, Open, Rotatable, Sizeable; file Normal.sym. **Edit
Linetypes**: "0 - solid", "1 - dash", "2 - dot", "3 - dash-dot", "4 - dash-dot-dot", "5 - thick (medium)" and more; file
Normal.lin.

## Importing

**File > Import...** works in FreeWare mode. The list has Softree-Terrain File, Softree-Terrain ASCII
(ID,Stn,X,Y,Z,Comment), Softree-Map Document, Softree-Traverse Document, DXF Import File, Bitmap Image Files, ASCII
(X,Y,Z,comment) and more, with Options..., Coordinates..., Import from clipboard and "Save All Options as Default".

- **Points from a text file**: choose "ASCII (X,Y,Z,comment)". One point per line, `20,0,105`, DOS line ends. The file box
  looks for *.ASC; you can type another name. All points arrive as **one unconnected feature** named after the file.
  Coordinates with more than 6 significant digits must be reduced.
- **DXF**: only POINT, LINE, ARC, CIRCLE, 3DLINE, 3DFACE, POLYLINE and TEXT are read; anything else is dropped without a
  message. For contours the DXF points need elevations.
- **Traverses and maps** become part of the drawing; later changes in Survey/Map do not follow.
- **Terrain files** can be merged this way; a surface model in the imported file is ignored.
- **Bitmaps**: BMP, JPG, TIF.
- Other text layouts can be defined in FILEINP.PRM in the RoadEng folder; the help calls this a job for a programmer.

## Surface, contours, profile, volumes (demonstration mode; nothing can be saved)

**Edit > Calculate Terrain Model...**, "Terrain Calculation": Calculate triangles, Calculate contours, Remove all existing
contours, Calculate surface properties; Triangles: Maximum side length (5000.0), Minimum (0.50), Point Selection;
Contours: Interval, Start, End (filled from the data), Smoothing, Labeling (first label space 20.0 mm, next 80.0). The
contour boxes are greyed until "Calculate contours" is ticked. Set the plan scale to the output scale before labelling.
View options > Triangles: All shows the triangle net dashed.

**Window > New Window > Profile** opens a section along a feature (title like "PTS25-0 (3D) (Current Feature) -
Profile:1"), elevation against distance; for unconnected points only dots. Up to 10 profile windows. View >
Current Feature to Profile (F5) changes the feature shown; greyed without a profile window or with more than one.

**Volumes**: between two surfaces. Build a model for each, in separate files; open the upper one; Edit > Volumes >
Calculate, where Surface A is the open file and Surface B is chosen by name or Browse. An option saves the line where the
two surfaces cross as features named SSCT. Edit > Volumes > Display reports the result. Neither is available until the
open file has a model.

## Files and traps

- .TER holds the features, the symbol and linetype names and the label formats; .TLT beside it is a text file with the
  screen layout, the units (`units=10000` metres, `units=3048` feet) and, under `[Datum]`, the coordinate offset.
- Keep the two together. With large coordinates such as 500000, 5450000 the .TER only holds what's left after the
  offset is taken away, and the offset is in the .TLT (`offset=500000,5.45e+006`).
- Files from earlier RoadEng versions open; version 3 files cannot be read by version 2 (use DXF).
- In the point table, check that **Add** has made its new row before typing (see the first job).
- Opening or clearing with unsaved changes asks "Do you wish to save changes to current Terrain?"
- The recent-files list may not show a file just saved until the program has been closed and started again.

# Location Design

**Nothing you design can be saved without the key, and File > Exit closes the program without asking: every change is
gone.** Keep notes or screen pictures of anything you want to remember.

A **design** (.DSN) lies on a traverse made in Survey/Map. The surveyed line is the **P-line** (preliminary); the road you
design is the **L-line** (location), described by horizontal and vertical offsets from the P-line. Several designs can
share one traverse; the design needs the traverse files too. Cross-sections of the ground come from the
traverse's side slopes.

## First job: try a design on the supplied sample

1. Start LOCATION.EXE. **File > Open...** (Ctrl+O), "Select design for retrieval:", type
   `C:\ROADENG\DATA\SAMPLES\METRIC.DSN`, Enter. Loading can take a minute or more on an emulated machine.
2. You get a **Profile** window (ground and road grade, ground layers, culverts such as "800 DIA", the Mass Haul (cu.m.)
   curve), a **Plan**, a **Section** and a **Data** window. The current station (442.0 on opening) has a red cross.
3. Set the road height there: **Edit > Enter Offsets...** (Ctrl+E), "Station 442.0: Define P-Line offsets". At a station
   without a point of its own the boxes are grey: **tick "Profile Point"**, type `4` in Vertical Offset, OK.
4. A grade point is added. Section and Data show V.Offset 4.0 and Cut Dp. -4.0 (a minus cut is fill), new grades either
   side (10.5 before, -6.0 after), and the profile and mass haul curve are redrawn.
5. Move a grade point by mouse: in the Profile window choose **Edit > Existing Point** (or step the right button to the box
   cursor), click the point to capture it, move it, click again to anchor.
6. Look at the plan on paper layout: click the Plan window, **File > Print Preview Plan**, and answer No to "Plot
   multi-page montage?". **Close** (Alt+C) returns.
7. Try **File > Save** (Ctrl+S): "Demonstration mode: save not allowed."
8. **File > Exit.** The program closes at once: the change is lost and nothing asks about it.

To start your own design instead: **File > New...**, "Select P-Line traverse for use in new design:" (.DB1). A traverse
with very sharp corners (a square, say) gets "Station 280.0 turn > 90deg, horz alignment not supported near this hub."
(with the station in question); split such a bend into shorter shots with smaller turns.

## Windows

- **Profile**: the vertical alignment. **Plan**: the horizontal alignment.
- **Section** (only one): the cross-section at the current station, with P-Stn, L-stn, Grd.Nxt %, Grd.Lst %,
  V.Offset, Ssl, Ssr, Super L/R, F Slope L/R.
- **Data**: a table by station: P-Stn, Cut Dp., Grade, V.Brk and more.
- **Multi-Plot**: an output sheet (plan and profile sheets, title blocks) built from sub-views: Plan, Profile, Section,
  Data, Rectangle, Legend, Scale Bar, Image, placed with the mouse; the layout can be saved as a screen layout, and fits
  one paper size.

Window > New Window offers these five; Cascade, Tile and Arrange Icons arrange them. The menus change with the active
window.

## Menus

**File**: New, Open, Close, Save and Save As (refused), Backup Directory, Delete File(s), Retrieve / Save Screen Layout,
Delete Screen Layout File(s), Print and Export (refused) and Print Preview for the active window ("Print Plan", "Export
Plan Drawing", "Print Preview Plan"; for Data: "Print Data Window", "Export Data to Ascii", "Print Preview Data"), Print
Setup, recent files, Exit.

- Print Preview asks "Plot multi-page montage? Choose NO to plot current page only." It shows the sheet ("ROADENG Plan",
  "Scale 1:2000", "P. 1", file path, date) with Print, Next/Prev Page, Two Page, Zoom and Close; its Print button is
  refused.
- Export Data to Ascii, "Ascii Data Export": File or Clipboard, Delimiter "Tab", Start, End, "Include title row(s)". You
  can fill it in and name a file, then it is refused and nothing is written.
- Save Screen Layout works (a .DLT file). Supplied layouts: normal, plan, profile, horz, report, fedaid_b.

**Edit**
- *New Point* and *Existing Point*: enter or change points; the right button toggles.
- *Enter Offsets* (Ctrl+E): "Define P-Line offsets" for the current station: Profile Point with Vertical Offset, Plan
  Point with Horizontal Offset (greyed where there is no such point).
- *L-line Points* (tool button "L"), *Reporting Points* (button "?"): which kind of point the mouse works on. L-line
  points define the alignment; points made in Plan cannot be changed in Profile, and the reverse. **Reporting
  points** only add a cross-section at a station, which also makes earthwork figures more accurate.
- *Curvatures*: curves, see below.
- *Edit Labels with Mouse*.
- *Auto Generate*, "Auto Generate/Delete": Fixed Intervals, Survey Stations, Assignment Intervals, Remove Existing Points,
  Station Range, Point Types Report / Profile / Plan.
- *Auto Balance*: moves the alignment vertically or horizontally in a station range so that sections come out balanced,
  all cut or all fill, one section at a time without regard to its neighbours. Vertical curves must be removed from the
  range first.
- *Recalculate All*: all sections and earthworks.
- *Copy Window to Clipboard* (Ctrl+C).
- *Edit Templates*: BR8 Bridge (8m Deck), CW1 Curve widening small radius, CW2 large radius, DF DEFAULT TEMPLATE, TOL
  Turnout Left, TOR Turnout Right; Edit, Del, Add; Defaults Save/Get. The "Template Editor" has Road Left/Right Width
  (5.0), ditch Width (0.3) and Depth (0.5), cut and fill slopes (Auto takes them from the ground types), Disable Cut/Fill
  and a picture of the section. "+" under Road opens "Template - Road Parameters": Slope % L/R, Daylighting Distance,
  Surfacing Layer 1-3 Depth, Fill Slope %, Shoulder L/R. Closing the list asks "Recalculate road alignment?"
- *Edit Ground Types*: the table saved with the traverse; a change affects every design on it.
- *Edit Culverts* (Ctrl+D), "Culvert Editor": P-Line station list, type (e.g. "Creek Crossing"), Description,
  Diameter/Height (mm), Width, Length Autocalc, Orientation by Cut Depth (to structure bottom) or Fill Depth (to finished
  grade), Depth, Default Skew, Default Gradient, Jump To Current Station, Add report points at each culvert; Add, Delete.
- *Assign Templates, Fill Types, Site Prep, Sub Horizons, Mass Haul Borrow/Waste*: give station ranges their own template,
  fill material, site preparation, soil layers or borrow and waste.

**View**: Options of the active window (Ctrl+W); Jump to Station (Ctrl+J; scrolls Profile and Plan, and updates Section
and Data only with "Update Cross section", which adds a reporting point); Next Station (Ctrl+N, back Ctrl+B; with
a point captured, puts it on a surveyed station); Magnification (Double, Halve, Zoom To Window Ctrl+Z, End Zoom
Ctrl+A); Toolbar; Status Bar.

## How to

**Grade points.** In the Profile window, New Point: each click inserts a point. Do not put two points almost on top of each
other: 0.1 m apart can give a grade of -1204.7 %. Existing Point: click to capture, Delete removes the captured point.

**Plan points.** Maximise the Plan window, step the right button to the pencil, click, move, click: a point off the P-line,
and the road is redrawn through it. The view recentres.

**In the section.** With Vert Alignment or Horz Alignment ticked in View > Section Options, choose Existing Point, click the
road centre at subgrade, move up and down or sideways, click again. On a curve the program asks whether to delete the
curve.

**Horizontal curves.** Make the two straights first, choose Edit > Curvatures, click the corner (PI) in the Plan window.
"Curve Parameters" shows "Maximum value" of the radius; Circle with a radius draws the curve with BC and EC labels. The
parabola choices are greyed in Plan. At a corner turning much more than 90 degrees nothing happens and no message appears:
use two curves.

**Vertical curves**: the same with the Profile window and a grade break (VPI). Choose Circle (radius), Parabola
(radius at vertex) or Parabola (K parameter). K is curve length divided by the change of grade in percent: 2 % to 6 % over
40 m is K = 10.

## How the quantities are worked out

A cross-section is made at every grade, plan and reporting point by shifting the nearest surveyed section. Stripping is
removed if chosen, the template is fitted using the slope angles and ditches, and cut and fill areas are found for each
ground layer; volumes follow, with expansion and compaction factors. Accuracy suffers where the P-line turns sharply.

# The files

| File | What it is |
|---|---|
| .DB1 .DB2 .DB3 .KY1 .KY2 | one traverse (all five) |
| .RD .IRD | "Ver 1 Traverse" |
| .MAP | map document |
| .TER | terrain |
| .TLT | screen layout beside a .TER (text) |
| .DSN | road design |
| .DLT | screen layout saved from Location |
| Normal.sym, Normal.lin | symbols and linetypes |
| ROADENG.GND | default ground types |
| FILEINP.PRM | text import formats |
| ROADENG.INI (in the Windows folder) | defaults |
