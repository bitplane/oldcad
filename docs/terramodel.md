# Using Trimble Terramodel 10.60 (Windows, 2008)

[![The surface of a gravel stockpile as triangles](pictures/terramodel.png)](https://youtu.be/YqhNl0lU4b4)


There's a [film of drawing a gravel stockpile](https://youtu.be/YqhNl0lU4b4) in it.

Terramodel is a surveying, terrain-modelling and road-design program for Windows from Trimble Navigation Limited (copyright 1988-2008; the About box also credits Snowbound Software, Decision Graphics, Inc. and Arthur D. Applegate). This manual covers the program as it runs with the **Field Data** module, which is what you have when no hardware key or licence for the other modules is present, and tells you what the other modules add, going by the program's own help.

## Contents
Running it today · The screen and the command line · A first survey · Selecting objects · File · Edit · View · Draw · Draft · DTM · Reports · Modify · Settings · Cogo · Roads · Window and Help · Keys and aliases · Files · What needs another module · Traps

## Running it today
It is a 32-bit Windows program and runs on Linux under Wine (version 11 works). The InstallShield installer may stop under Wine at "configuring" with `Error Number: 0x8000FFFF` and roll back (it installs a Sentinel key driver on the way). The files can instead be unpacked from the installer's cabinets into two folders side by side, `Terramodel` (the program, `Terramodel.exe`) and `Shared` (formats, mapping files, languages), and the program's DLLs and controls registered with `regsvr32`. **The program folder must be called `Terramodel` and sit beside `Shared`**, or AutoCAD export fails with `Load of 'custom control' fails.` No key is asked for to start; without one the About box lists the module "Field data" only. The installer is labelled 10.61 and carries that update as a separate patch; the unpatched program calls itself 10.60.

## The screen and the command line
Start the program and maximize its window. From top to bottom:

- **Menus**: File, Edit, View, Draw, Draft, DTM, Reports, Modify, Settings, Cogo, Roads, Window, Help. Before a project is open the drawing area is grey and most items are greyed or answer `A project must be loaded before running this command.`
- **Toolbar**: the `L Set` button (layer settings), the current layer, object colour, point colour and line type.
- **Drawing area** (black), with one or more views. The title bar shows the view and project name.
- **Message pane**: every command reports here. Read it: it is where results, counts and most errors appear.
- **Command line**: type a command and press Enter. While a command is running, this line is **replaced by the command's own fields and buttons** (the *command bar*).
- **Status bar**: the command's name, a one-line description of it and what kind of input is wanted.

**Without a key a project is limited to record number 1000 and point number 1000.** A bigger one is refused with `This project file is too big. Maximum record is 297  Maximum record allowed is 1000.  Maximum point is 1017.  Maximum point allowed is 1000.` and a hint to use the System command, although File > System Configuration > System already shows Max objects 150000. Supplied samples such as `FDM_Sample.PRO` and `USStandard1.pro` are over the limit.

**Escape** leaves the command (if a list or selection box is open, the first Escape closes that and the second ends the command). Press Escape before typing a new command, or your text goes into a field of the old one.

**Coordinates are typed north first**: `N,E` or `N,E,Z`. `@N,@E` is relative to the last point. Distances are feet unless you change the units; bearings are written like `N53 07'48"E`. **Positive rotation angles turn clockwise.**

## A first survey
A square plot 100 ft on a side that rises 4 ft from its south side to its north side. Type each line and press Enter.

1. **File > New**. In the file name box type `C:\survey1` and press Enter. This creates `survey1.pro`. (If it asks to save changes to another project, answer as you like.)
2. Type `po`, Enter. The command bar shows Loc, Z, Pn and Name. In **Loc** type each of these, pressing Enter after each: `1000,1000,10` · `1000,1100,10` · `1100,1100,14` · `1100,1000,14`. The message pane answers `Created Point at 1000.00,1000.00,10.00, Pn: 1  View: Plan` and so on. Press Escape.
3. Type `a` (zoom all). Points are drawn as **single dots**, so the screen looks almost empty: they are at the four corners.
4. Type `pl` (polyline). Enter `1000,1000`, `1000,1100`, `1100,1100`, `1100,1000` and `1000,1000` again to close the square. Press Escape.
5. **Reports > Area/Perimeter**. Leave Mode on Line and click a side of the square: `Area: 10000.00 SQ FT (0.23 ACRES)  Perimeter: 400.00 ft`. By hand: 100 x 100 = 10,000 sq ft; 10,000 / 43,560 = 0.23 acre. Escape.
6. **Reports > Geometry inquiry**. Mode Points; click in From and type `1000,1000`, in To type `1100,1100`, press **Inverse**. The bearing is N45°E and the distance 141.42 ft (100 x the square root of 2). Escape.
7. **The contour at elevation 12 by hand.** The ground is a plane, so the 12 ft contour is the straight line half way up: type `pl`, enter `1050,1000` and `1050,1100`, Escape.
8. **File > Export/Upload > ASCII points**. Under "Export to file" type `C:\survey1-points.txt` and keep the output format `P,N,E,Z,D`. Press **Pick points**: right-click in the drawing, choose Window, click two corners round the square (`4 items were selected.`), OK. Then Next, Next, **Export >**, Finish. The file has one line per point: number, north, east, elevation, name.
9. Type `sa` (save), then **File > Exit** (Alt+X). Start the program again, **File > Open**, **click in the File name box** (unlike the New box it does not have the cursor), type `C:\survey1.pro` and press Enter: the square, the contour line and the four points are back.

**Surface and volume.** Terramodel treats **each layer as a terrain model** (DTM) of the 3D points and lines on it, so there is no "build surface" step. **Layer 0 cannot be one**: the volume report stops with `Unable to compute volume isopach.` and the message pane says `Layer 0 is used for collecting duplicate points.  Unable to link.` The survey above is on layer 0, so draw surface data on a layer of its own:

1. Type `ls`, press **New...**, give the name `GROUND`, OK, OK.
2. The new layer is not current yet: press the arrow of the layer box on the toolbar, click `GROUND`, OK.
3. Type `po` and enter a 5 x 5 grid: north and east 1000, 1025, 1050, 1075, 1100, with elevation 10, 12, 14, 16, 18 for the rows from south to north (`1000,1000,10` ... `1100,1100,18`). Escape.
4. Type `earthwork`. Change the first box from **Surface to surface** to **Surface to datum**. If `Layer "" is not a valid DTM surface.` appears, press OK. Press the arrow beside **Surface**, click `GROUND`, OK. Type `10` in **Datum** and press Enter.

The report opens in the editor: `GROUND`, 25 points, datum 10.00, excavation 0.0, **fill 1,481.5 yd3**. By hand: 100 x 100 ft at an average 4 ft above the datum = 40,000 cu ft = 1,481.5 cu yd. The triangle links are then drawn in the plan.

To see a section, type `q` (Quick profile), give **From** `1000,1050` and **To** `1100,1050`, Enter after each: a window shows the straight slope from 10 up to 18, with the vertical exaggeration it chose.

**Contours are not available**: on the same surface `contour` answers `This command requires another module!`.

## Selecting objects
Every command with an **Objs** (or Lines, Bound, Sets, Plines) box selects the same way. The box says **Record**: click on an object (on its line, not inside it); it turns grey and the pane says `1 item was selected.` Click more to add more. **Right-click in the drawing** to change the method: Color, Crossing, Elev, Group, Inside, Layer, Linetype, Name, NearLine, OfLine, Points, Record, Reference, Type, View, Window, Expression, Previous, and the operators EQUALS (=), OR (+), AND NOT (-), XOR (^), AND (*), NOT (!). The down arrow key also steps the method.

| method | how |
|---|---|
| Window | click two opposite corners |
| Layer | click one object of the layer, or press Space for the list "Select by layer(s)" |
| Points | press Space, type point numbers such as `1,3,6-34,35..39` in "Select by point number", Enter |

Then press **OK** in the command bar.

## File
| item | what it does |
|---|---|
| New... (`new`) | creates a project; type the path and name. Asks `Save changes in ...?` if the open one has changed |
| Open... (`open`) | opens `.pro`, `.mp2`, `.aln` or `.rln` files. **The project already open is written first, without asking** |
| Save project (`sa`) | writes `NAME.pro`; the version before is kept as `NAME.~pr` |
| Save project as... | type a new name; for an existing one: `File already exists. Do you want to replace it?` |
| Close project | closes it without leaving the program |
| Project information... | Description, Draftsperson, Revision, Drawing no; shows Created, Last modified, Last plotted |
| Measurement units... | Feet (default), Meters or User defined; Convert units; International foot (0.3048 m, default) or U.S. Survey foot; sheet units (inch); scaling Project to project or Project to sheet |
| System Configuration > | Autosave, Change menus, Command alias, Favorites, Palette+Colormap (colours of objects), System (project and folder settings) |
| Download/Import > | brings data in (below) |
| Export/Upload > | writes data out (below) |
| Geodimeter File Editor, Geodimeter directory/delete files | editing and managing files on a Geodimeter total station |
| Command line | shows or hides the command line |
| Exit (Alt+X) | leaves the program |

There is no Print or Plot entry; plotting is the typed command `plot`, part of another module.

### Importing
Formats in **File > Download/Import**: Import script manager; Trimble 3300; 3600 (Elta, GDM, TDS); 5600 (Elta, GDM, TDS); ASCII points; AutoCAD (dxf or dwg); AutoCAD Import for SCS900; Callidus ASCII; Constructor 100 and 55; DiNi Digital Level; Elta GPS; ESRI (shp); LandScape; LandXML; MicroStation (dgn); Nikon; SCS900 (dxf); Survey Controller; Survey Data Card; TDS Roads layout files; TDS Survey Pro CE; Terramodel (pro); Trimble DTM (ttm); Trimble raw survey data (dc); Trimble Roading 3D (dc); TS315; USGS (dem). Each is a wizard of Next pages ending in **Import >**. **Cancel on any page cancels the whole import.** Afterwards type `a` to see what arrived.

**ASCII points.** A text file with one point per line, for example `1,2000.00,3000.00,25.00,STN` (number, north, east, elevation, description).
1. "Points source file": File(s), and Template (`Shared\Formats\Generic Points.lgr`).
2. "View file contents": Data order `P N E Z D`, which you can edit.
3. "Point settings": Point layer (POINTS); Starting point ID; Undefined Z (-99999); Point ID shift; Use last description if none present; Clip to boundary; Duplicate point IDs: Renumber (default), Make unique, Overwrite or Discard.
4. "Point descriptor expansion" (off).
5. **Import >**: `Total 4 points imported. 4 points imported normally.` Detailed report..., Finish.

**AutoCAD (DXF or DWG).** One page: Import to view (Plan; paper space objects go to the sheet view), the file(s), the conversion mapping file (`default.acf`, with Browse and Edit), **Import >**. It reports `Import of file NAME successful.`

### Exporting
Formats in **File > Export/Upload**: Export script manager; 3300; 3600 and 5600 (Elta, GDM, TDS); ASCII points; AutoCAD (dwg or dxf); Constructor 100 and 55; DiNi; ESRI (shp); MicroStation (dgn); Nikon; SCS900; SiteVision Office (dxf); Survey Controller; Survey Data Card; TDS (dtm); TDS Roads layout files; TDS Survey Pro CE; Terramodel (pro); Trimble DTM (ttm); Trimble Roading 3D (dc); TS315.

**AutoCAD.**
1. "AutoCAD target file": the `.dwg` or `.dxf` file; conversion mapping file; "Create binary DXF"; "Save as version" 10, 11 (default), 13, 14 or 2000.
2. "DTM surface options": Export DTM surface as 3D faces, DTM layer, Show surface triangle edges, Vertical exaggeration.
3. "Point options": Export points as blocks with attributes, Center elevation around point marker, text height and spacing.
4. "Select objects": Explode custom linetypes, Make file 3D, Export from view, then press **Pick objects** and select (Crossing, two corners, OK).
5. **Export >**, `Export operation successful`, Finish.

**Trap: if you do not press Pick objects, nothing is written, and it still says the export was successful.** Lines, arcs and circles come out as POLYLINE, points as POINT.

**ESRI shape.** Shape file name; export objects Points, Sets or Plines; 2D or 3D; common attributes Name, Color, Layer, Attributes; next page (for points): Pick points, Point number, Elevation; then the summary: `ESRI Shape file export was successful.` It writes `.shp`, `.shx` and `.dbf`.

**ASCII points.** "Points target file": Export to file, output format, Pick points. Format codes: P point number, N north, E east, Z elevation, D description (the point's name), X station, O offset, S space, `"text"` for a literal; each may have a width and precision. Next page: point ID, east and north shifts, default units, Undefined Z. Then **Export >**, Finish.

## Edit
| item (command, alias) | order of clicks and prompts |
|---|---|
| Undo (Alt+Backspace), Redo (Alt+Shift+Backspace) | `Undo 4 object(s).` / `Redo 4 object(s).` Switching an object off is not undone by Undo (use Object On) |
| Raw Data Editor | opens the survey-book editor (below) |
| Edit object (`ed`) | click in **Obj**, click the object, **Edit**. For a polyline the bar offers Move (a list of operations), Cp (control point), Loc, OK, Undo, CAD, Close: you edit its vertices |
| Break (`br`) | **Set or pline**: click the line; **Break**: click the place; OK. `Pline broken at element 1.` Repeat keeps the command going |
| Delete line segment | click the segment (the box shows something like `3:3`), OK |
| Clip | Mode (Inside), **Bound**: select the closed line or text, **Objs**: select the lines to be cut, OK |
| Connect | **1st line**: click near the end to be joined; **2nd line**: the same; OK. A new segment joins the two ends and they become one line |
| Convert | **Lines**: select; **To** Set or Pline; Del old; Dup pts ok; Lay (layer); OK. Makes sets from polylines and the reverse. Without Del old the original stays underneath |
| Copy (`co`) | 3d, Lay, **Objs**: select; **From**: click or type a base point; **To**: the destination; OK. `Copied 1 object(s).` |
| MultiCopy (`mc`) | as Copy, but **each destination you enter makes a copy at once**; OK ends |
| Explode (`exp`, `xx`) | "Lines, text or blocks": select; Delete old; **Explode**. A circle gives `Unable to explode objects.` |
| Join (`jo`) | **First object**: click a line; **Select lines**: click the others; OK. For lines of the same type whose ends coincide |
| Renumber points | Compress All, Some (select) or Shift; **Start** number; OK; then `WARNING: This will renumber points in the database. Do you want to continue?` |
| Offset distance (`od`) | **Hal**: click the line; **Dist**: type it; **Side**: Left or Right of the line's direction; **Offset**. Makes a parallel copy (left of a line drawn west to east is north) |
| Offset point | **Hal**: click the line; **Loc**: a point; **Offset**: a parallel copy through that point. `Enter valid object.` means Hal holds no line |
| Trim (`tr`) | To bdy ticked; **Boundaries**: click the cutting line; click in **Line**, then click the line **on the part to be removed**. It is cut at once; pressing Trim again only says `No object found.` |
| Extend (`ex`) | To bdy; **Boundaries**: click the target line; **Line**: click the line near the end to be lengthened. Add pt adds a vertex, Move pt moves the end |
| Station (`sta`) | **Alignment**: click a set or polyline; **Beg. Station**: a number; **Station** |
| Delete (`er`) | **Objs**: select; OK |

Without "To bdy", Trim and Extend work by a distance.

**Raw Data Editor (RDE).** Save first. An "SPAssert" box may appear (`Assertion 'cb <= 0xFFE' failed ... 'RDEmisc'`): press **Continue** (Enter). Do not press Abort or Escape, which can end the program and lose unsaved work. The editor has menus File, Edit, Settings, Report, Help, a survey job header, a LEVEL line and tabs Summary, Reductions, Warnings, Tolerance failures, Assumptions, Results, O-C's, Corrections.

## View
New view (`vnew`), Close view (Ctrl+F4), Restore, Maximize and Minimize view manage the view windows. **All** (Ctrl+A, or type `a`) zooms to everything; Redraw (Ctrl+R, `r`); Magnify (Ctrl+M; `zi` and `zo` magnify by 1.5 and 0.5); Pan (Ctrl+P, `pa`); Zoom window (Ctrl+Z, `z`, `w`); Recenter (`rec`: give the new centre in Loc); Rotate view; Previous view (`p`); Recall view and Save view (`vrecall`, `vsave`) name and bring back a view.

## Draw
| item (command) | order of clicks and prompts; what it makes |
|---|---|
| Point > Point (`po`) | **Loc** (click, or type `N,E` or `N,E,Z`), Z, Pn, Name; Enter or **Point**. `Created Point at 1050.00,1050.00,18.00, Name: TOP   Pn: 5  View: Plan`. The name stays in its box for the next point: clear it |
| Point > Divide line (`div`) | **Line**: pick a line or segment; Num segs; Entire line; Even sta; Insert pts; points are made at equal intervals |
| Set > Set (`s`) | **Loc**: click or type a point, Enter, and repeat. New points are made as you go (`Defined first point in set as 5.`, `Created new set with point 6.`, `Added pn 7 to set.`); a "Creating a point" box (Elev, Name, Pn) may ask for each: press OK. **Close set** joins back to the first; Undo, Settings, New (start another set), Pn (by point number), Add |
| Set > Breakline (`bl`) | **Pn**: pick existing 3D points on the same layer in turn; Settings, Undo, New |
| Set > Trace enclosing boundary | select the **Boundaries** lines, click a **Loc inside set**, OK |
| Set > Interpolated 3D set | **Elevation** (type one or click a point that has it), then **Loc** for each point; the elevations of points between are filled in. Update interp. 3D set: Sets, Modify |
| Arc > Fillet (`f`) | Seg1, Seg2, Radius, Trim |
| Arc > Set curve | pick a set point, type the Radius: puts a curve in a set |
| Arc > Curve | Start, End, Radius, Type: a curve in a polyline |
| Pline > Line (`pl`) | **Loc** for each vertex, Enter or **Create**; Curve, Undo, **Close pline**, New. A polyline has one elevation for the whole line (Modify > Elevation): an elevation typed with a vertex is not kept. Use a Set for a 3D line |
| Pline > Box | click two opposite corners |
| Pline > Circle (`ci`) | **Center loc**, Enter or Tab, **Radius**, Enter. `New circle - Center: 1060.00,1030.00 with Radius: 20.00`. A circle is stored as a polyline with rounded corners (reports call it PLINE, 6 elements) |
| Pline > Arc | Start, End, Radius, Type |
| Pline > Building | Origin, then bearing (Brg) and distance (Dist) side by side |
| Pline > Splined leader line | Beg cp, Next cp, Add Cp, Settings |
| Pline > Plot box | Loc, Brg, Ht, Wid: a rectangle in plotting units |
| Pline > Parabola | press **Settings** first (ranges of x and y, number of increments, bearing), or it answers `Missing parabola settings`; then Origin, A, B, Exp (`y = A - x ^ EXP / B`). Move between the boxes with Tab: Enter creates at once |
| Pline > Polygon | No. Sides, Distance, Center |
| Pline > Xlines | cross-section lines along a Horizontal alignment |
| Pline > VAL from 3D set | Set, Pline, Curr Lay |
| Block (`block`) | the list at the left of the bar holds Create, Settings, Edit, Insert, List, Save, Modify, Multiple, Purge. **Create**: select objects, give **Origin**, press **Name**, then **Create** (the originals stay). **Insert**: choose the block name, **Insert**, then Loc, one Scale and Rot (degrees, clockwise), and **Insert**. For unequal scales or a mirror image use Modify > Scale on the inserted block (X 2, Y 0.5; X -1). External blocks |
| Insert unit block | dialog: 1, 2 or 3 point insertion, rotate, scale |
| Hatch enclosed area (`hat`) | pattern (from `tmodel.pat`), Scale, Obj or Loc inside the boundary |
| Mark vertices | select a Line: marks its vertices |

While a point box is active, **right-click** for one-off snap modes: BrgBrg, BrgDist, Intersect, Center, DxDy, End, Mid, Perp, PI, Point, Quadrant, Tangent, XY, StaElev, Offset beg/end, OffHal, OffInt, OffIntHal, PerpHal, IntHal, Mid2Pt, Fact2Pt, Factor, FactHal, Free, Gravity, Ins, Name, Nearest.

## Draft
| item | prompts; purpose |
|---|---|
| Automated drafting from points | Points, Config file (Browse, Edit): draws from point descriptions |
| Linework from points | Points, Map file, Properties, Create: sets joining like-named points. Lines are not moved to other layers, because each layer is its own DTM |
| Blocks/symbols on points; Points on 3D blocks | Points, Alignment, Settings; Blocks |
| Label points with blocks | Freeze, Settings, Pts, On, Off, Explode, Move, Label |
| Label points with text... | Pts, Settings, Label: "Quick point labels" |
| Label coord. tables | Points, Origin, Settings |
| Label profiles | Select Profiles, Settings |
| Dimensioning (`dim`) | works with Field data, although other text commands do not. Choose **Segment** (click the line in **Seg**) or **Pt - Pt** (two points), then give **Loc**, where the dimension line goes: it is drawn at once, with its length as text (`200.00'`: a line running 100 north and 200 east, dimensioned above it, reads its east length). Pressing **Dim** afterwards draws a second copy on top. The text and its four lines are ordinary objects in a group |
| Label angle-right; Label PI's; Label station values | Set; Hal, Offset; Hal, Offset, Station |
| Crowfoot toggle | Seg. label |

The text-writing commands (`stext`, `text`, labelling of contours, grids, sets and segments) belong to another module; **Dimensioning** is not one of them.

## DTM
Each layer is a terrain model of its own 3D points, sets and breaklines. Objects with no elevation take no part.

| item | prompts |
|---|---|
| Define multilayer DTM (`MultiLayerDTM`) | pick the base layer; a layer list **with the same name as the layer** names the member layers, which then act as one surface. A layer may belong to only one multilayer DTM |
| DTM edge | **DTM Layer**: makes a set round the edge of the surface, which you can edit to control the links there |
| Quick profile (`q`) | **From**, **To** (Enter after each): a window draws the profile, with Layer mask, Grid, All, Zoom, Update, vertical exaggeration (Auto VEF) and Done |
| Earthwork reports (`earthwork`) | first box: **Surface to surface** (First = existing ground, Second = proposed, optional Boundary(s)); **Surface to datum** (Surface, Datum, Boundary(s)); **Stockpile** or **Depression** (measured pile or hole against an assumed base); **Isopach**. **Settings** ("Earthwork volume settings"): Accumulate volumes with previous excavation and fill; shrink/swell factors (1.00); Volume totals only, by depth increment or by elevation range; Index elevation; Save computed isopach (off; ticking it enables Isopach layer, `0` at first, and the point and breakline colours). Layers are picked from the "Layer selection" list; `Layer "" is not a valid DTM surface.` means none was picked. A surface on layer 0 cannot be computed |
| Remove links (`linkset` controls them) | OK removes the DTM's triangle links |
| 3D Visualizer | Dtm Layer, Point objects: a shaded 3D view |

The volume report's own header says which way the signs go: `Where the DTM surface is above the datum the volume is reported as fill. Where the DTM surface is below the datum the volume is reported as excavation.` (The help text states the reverse; the report follows its header.)

Surface commands of other modules, typed: `contour` (contour lines; DTM layer, Settings), `contouratelev`, `labelcontours`, `spot` (elevation of a point on the DTM), `dtmgrid`, `dtmarea` (areas by slope range), `dtmshot`, `dtmpoints`, `slope`, `profile`, `design` (project a design surface with side slopes on the ground), `merge`, `avgend` (average end area volumes), `drape`, `pad`.

## Reports
| item | order; result |
|---|---|
| Identify object (Ctrl+I) | click an object: `PLINE 4  North 1050.00  East 1250.00 / Layer LINES, Color 15, Obj 6, Ref Obj 0,Group 0, Linetype SOLID`; buttons Edit, Delete, Id, Close |
| Area/Perimeter | Mode Line, click a closed line: `Area: 60000.00 SQ FT (1.38 ACRES)  Perimeter: 1200.00 ft`. `Unable to get record's area.` means nothing closed was picked |
| Distance (`d`) | From, To, Accumulate: `64.03 ft (1.28 in @ 1 : 600)` |
| List (`li`) | **Layers** (at once), **Objs**, **Points** (select, then Options and List), **Upts**, **Sets**, **Plines**, **Lots** |
| Identify station | Alignment, Point: station and offset |
| Identify angle | 2 lines or 3 points (Pvt, Ahd, Defl) |
| Geometry inquiry (`in`) | Mode Points, From, To, **Inverse**: `N53 07'48"E  500.00ft`. The old To becomes From, so traverse legs chain |
| Geometry/Stakeout | coordinate geometry reports of Points, Sets, Plines, Radial, Lot summary or HAL; Settings |
| Staked/Monitoring | compares staked (measured) points with design points |
| User defined | Report type, Objs, Setup, User |

Reports open in the program's own editor, **P3Pad**, with File: New, Open, Save, Save As, Print, Print Preview, Page Setup, Close. To keep one, choose **File > Save As** (Alt+F, A). The name box holds `Document.doc`: select all of it before typing, or your text is added in front. The type is Rich Text Format.

The point listing has a column each for Point, North, East, Elev and Name; Options adds or drops Record Number, General Information, Layer, Color, View and Symbol number. The layer report lists colour, point colour, line type and object count, then `Maximum database record: N`.

## Modify
All take an **Objs** selection and OK.

| item (command) | further fields; result |
|---|---|
| Color (`color`) | New color button, "Color selection" (0-63) |
| Elevation > Elevation (`e`) | select **Objs**, type **Elevation**, choose **Absolute** (first radio button, the default: sets that elevation) or Relative (second: adds it), OK. If the objects do not all change by the same amount it asks `Uneven elevation change. Do you want to continue?`: nothing is finished until you answer **Yes**. Absolute 20 on points at 10 and 14 puts them all at 20. `*` as the elevation makes points 2D |
| Elevation > Scale point elevations | a factor (0.305 is offered) |
| Linetype (`l`) | New linetype; only SOLID until others are loaded (Settings > Linetype settings) |
| Move (`m`) | 3D, **From**, **To**. `Moved 1 object(s).`; `No location specified.` if From is empty |
| Name (`n`) | **New name**. Named lines show it in Identify |
| ReLayer (`rel`) | New layer button, "Layer selection" (OK, Cancel, New) |
| Rotate (`ro`) | **Around**, **Angle**; positive is clockwise |
| Scale (`sc`) | **Loc** (base point), X, Y |
| Spline/Despline | Plines: None, B Spline or Overhauser. `1 plines splined.` |
| Set smooth | Sets: Soft, Hard, Sharp or Dead: how the surface is smoothed across the set |
| Object On (`on`) | a hidden object cannot be clicked: right-click, Layer, press Space, pick its layer in "Select by layer(s)", OK, OK |
| Object Off (`of`) | hides the selected objects; this is saved in the file |

Typed relatives: `match` (give objects the properties of another), `mirror`, `elevalong`, `elevrefplane`, `elevrefpt`, `refer`, `textscale`, `textalign`, `textrotate`.

## Settings
| item | what is set |
|---|---|
| Contour settings (`contourset`) | opens although `contour` does not run: labelling (every nth contour, distance 100, text style, border), Normal interval 2.00, Index interval 5, Minimum length 1.00, Splining None / B Spline / Overhauser, depression contours, Normal and Index layers |
| Convention settings | slope ratio as run:rise (4:1) or rise:run (1:4), and other naming and display conventions |
| Layer settings (`ls`, the L Set button) | list of layers; Name, Color, Pt color, Line type; **Visible** (unticked, the layer's objects vanish), Snap, Lock, Isolate, Delete; Select all, Select by Llist, Info, Offsets, **New**; a layer mask (Use mask, Include, Locked layers, Mask); OK |
| Quick layer settings | Layer, Auto All, Visible, isolate, Info |
| Linetype settings | Load, Purge, Done |
| Link settings (`linkset`) | how DTM points are linked into triangles: Elev tolerance for flat triangles 1.00, Maximum edge distance 1000.00, Maximum edge angle 160, Display links and Link color, Remove flat triangles (on), Show triangle slope, Quick contours, Quick isopach generation, Remove link between BLs, Link buffer 2, Link step 10 |
| Layer list settings | named lists of layers |
| Search settings | which kinds of object can be picked |
| Running snaps | point snaps that are always on, and their order of precedence |
| Snap to grid | the cursor snap grid for each view (100.000 x 100.000 at first) |
| Point settings (`pointset`) | Numbering Automatic, or Prompt with or without warnings; Start pn (1); Protect pn in use from deletion; Prompt for name (on); Max integer pn (33554432) |
| Units settings; GPS geodetic system | units; coordinate system for GPS data |
| Display settings; View settings | how objects are drawn; per view: name, coordinate labels, order of X and Y, vertical exaggeration, plot scale |
| Cursor settings | None, Ortho or Perpendicular; snap settings |

To make a layer: click the layer box on the toolbar, "Layer selection" > **New**, fill Name, Color, Pt color, Line type, Visible, Snap, Lock; OK, OK. The new layer becomes current.

## Cogo
**HAL data entry** and **VAL data entry** type in horizontal and vertical alignments (HAL, VAL, New). **HAL editor** (`segedit`) edits or creates a line in the plan view through a table of segments (Obj, New). **Streets** holds these and the VAL editor based on design criteria, which needs another module.

Coordinate geometry commands, typed, of another module: `bbear` (intersection of two bearings), `bdist` (bearing and distance), `ddist` (two distances), `twopl`, `threepc`, `tancircle`, `bfitline`, `bfitcurv`, `traverse`, `trisol` (triangle solver), `curvesol`, `resection`, `rtscale`, `sunstar`, `levels`, `level3w`. With Field data, use typed coordinates, the reports and the right-click snap modes (BrgBrg, BrgDist, Intersect and the rest):

- **Traverse.** `pl`, then `2000,2000`, `@300,@0`, `@0,@400`, `2000,2000`, Escape: 300 ft north, 400 ft east and back. Each number needs its own `@`: typed as `@300,0` after `2000,2000`, the point lands at north 300, east 2000, not at north 2300. Reports > Area/Perimeter gives `60000.00 SQ FT (1.38 ACRES)`, perimeter `1200.00 ft`; `in` (inverse) from `2300,2400` to `2000,2000` gives `S53 07'48"W  500.00ft`.
- **Intersection.** With the line `2300,2000` to `2000,2400` added, type `po`, right-click in the drawing, choose **Intersect**, click one line and then the other: Loc fills with `2150.00,2200.00`. Press Enter to make the point.

## Roads
 Road job workflow guide; Materials; Shape class manager, Shape manager and **Shape editor** (cross-section shapes; `Insufficient data` until a shape class exists); HAL data entry, VAL data entry, HAL manager, VAL manager, Slope manager, HAL editor, VAL editor (design criteria; another module); **Settings > Design, Editor grid**; Road job manager (create, delete, name road jobs); Road xlines (cross-section lines along a Horizontal alignment); Generate DTM (Road, Layer, Settings, Create); road job surfaces; Template manager and editor; XSection manager and editor. Make a road job with a roadway first: without it you get `Templates require a roadjob with a roadway.` or `Cross-Sections require a defined Road Job`.

## Window and Help
**Window**: Coordinate scroll, Toolbar >, Message scroll, Command line, Status bar (ticked when shown); Tile horizontal, Tile vertical (Shift+F4), Cascade (Shift+F5), Arrange icons; Clear message scroll; a list of the views. **Help**: Contents, About. The help is `Tmodwin.hlp` in `Shared\Locale\English (US)`, with `Import-Export.hlp` and `TerramodelMaster.hlp` beside it; it describes every command of every module.

## Keys and aliases
Escape (leave command), Enter (accept), Alt+Backspace (undo), Alt+Shift+Backspace (redo), Ctrl+A, Ctrl+R, Ctrl+M, Ctrl+P, Ctrl+Z (views), Ctrl+I (identify), Ctrl+F4 (close view), Alt+X (exit).

Aliases, from the file `alias.ini`: 2p twopl, 3p threepc, a all, bb bbear, bd bdist, br break, co copy, con contour, cu curve, d distance, dd ddist, div divide, dp dtmpts, dy dynaview, e elevation, ed edit, er delete, ex extend, exp and xx explode, f fillet, hat hatch, hi hide, in geometry inquiry, jo join, l linetype, la label, li list, ls layerset, m move, mc mcopy, mi mirror, mt mtext, n name, no node, od offsetdist, of off, p previous, pa pan, pi pipe, pl pline, po point, q qprofile, r redraw, rec recenter, rel relayer, ro rotate, s set, sa save, sc scale, st stext, sta station, sv vsave, t text, tr trim, vol volume, w zoom window, xl xlines, z zoom. System Configuration > Command alias changes them.

## Files
| file | what it is |
|---|---|
| `.pro` | project. Begins `TERRAMODEL Project File, DBVersion 9.00`, then binary. A small one is about 25 kB |
| `.~pr` | the previous save |
| `.mp2`, `.aln`, `.rln` | also offered by Open |
| `.acf` | AutoCAD conversion mapping |
| `.lgr` | point file templates (`Shared\Formats`) |
| `.rtf` | saved reports |

## What needs another module
Field data gives most of the drawing, editing, import, export and reporting described here. It does not give: **plotting** (`plot`, `plotset`, `carousel`), **text** (`stext`, `text`, `textalong`, `textscale`, `styleset`), **contours and surface tools** (`contour`, `contouratelev`, `labelcontours`, `spot`, `dtmgrid`, `dtmarea`, `dtmshot`, `profile`, `design`, `merge`, `pad`), `autoset`, `gridmake`, `filter`, `stream`, `hatch`, `dynaview`, `mirror`, labelling (`labelsets`, `labelgrid`, `labelseg`, `labelhal`, `draftset`, `ddist`), and the design-criteria VAL editor. These answer `This command requires another module!` (buttons OK, Products); `planset` says `This TML required an additional module`. There are no Hydro, Pipe or Tunnels menus. Some commands that do run: `matrix`, `closefig`, `varioff`, `drape`, `avgend`, `match`, `active`, `gridset`.

The program's full range, from the help, also covers plan sheet assembly (`planset`, `pssheet` and the rest), hydrology (basins, hydrographs, ponds), pipe design, tunnels, roadway design with templates and superelevation, and construction staking reports.

## Traps
- A surface on layer 0 gives no volume: use a named layer.
- Point numbers above 1000 or more than 1000 records: the project will not open again without a key.
- **Save often and keep copies**: Open writes the open project without asking.
- AutoCAD export without **Pick objects** reports success and writes nothing.
- `This command is not available!` (OK, Help) stands where the command line was: press OK. It also appears if you press Enter on an empty line.
- A centred message box must be clicked: Escape does not close it.
- Points are single pixels; a drawing of points looks empty.
- If the current layer is invisible, opening the project says `Layer "CIRC" is not visible.` (with that layer's name): press OK, then make it Visible in Layer settings or choose another layer.
- The File > Open box does not have the text cursor when it appears: click in **File name** before typing.
- Object Off is not undone by Undo.
- In the Raw Data Editor's assertion box press Continue.
- Clear the Name box between points, or names repeat.
- After the program has been ended from outside, the next start shows `AutoSave Recovery`: **Open the AutoSave files now** or **Discard the AutoSave files**.
- Some command bars are wider than the space beside the message pane, so their last buttons are cut off: Enter runs the default button.
