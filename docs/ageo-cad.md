# Using AGeo-CAD 0.78b (Amiga, 2000): survey points to terrain, contour maps and 3D views

[![A knoll for a wind charger, coloured by height](pictures/ageo-cad.png)](https://youtu.be/_PgCzorsvKo)

AGeo-CAD ("GeoTechnical CAD") is an Amiga program by João Pedro Falcão Ralha, © 1996-2000, distributed on Aminet. You give it points with heights (a land survey), and it works out a grid of heights from them. From that grid it draws a contour chart, a height-colour chart, a 3D block and exports. It is not a line-drawing CAD: there are no line, circle or text drawing tools for a plan.

It is an unfinished beta, and the author says so. Several menu items answer "Not Implemented yet", one export ends the program, and another loses data. Each is noted below where you meet it. **Save often.**

There's a [film of drawing a knob for a wind charger](https://youtu.be/_PgCzorsvKo) in it.

## Running it

**What it needs**: AmigaOS 2.1 or later (3.0+ recommended), 2.5 MB of memory (4 MB or more for real use), and the fonts XEN and XHelvetica from the MagicWB package, which are not in the archive.

**In an emulator:** it runs in FS-UAE set up as an A1200 with Kickstart 3.1, Workbench 3.1 and 8 MB of fast RAM. Unpack the archive and copy the whole `Ageocadv0.78b` drawer to the Amiga's hard disk. There is no installer.

**Without MagicWB:** copies of the Workbench courier and helvetica fonts, renamed to XEN and XHelvetica, let it run. The ruler figures and point labels then lose part of a digit (30 can look like `.0`). The real fonts, from `util/wb/MagicWB21p.lha` on Aminet, put this right.

**Start it** from a Shell, in its own drawer:

    Stack 60000
    ageo-cad0.78b

Choose a screen mode when asked (PAL 640×512 interlaced with 16 colours works well), and click the opening picture to go on. You get an empty project: a map 400 m wide and 300 m deep with a grid.

## The screen

- **Menu bar** (hold the right mouse button): Project, Edit, Tools, Operations, Settings, Windows, Works.
- **Map window.** The title is the project's name. X runs to the right and **Y runs downwards**; the top left corner is 0,0. Rulers along the top and left show metres.
- **Tools window.** Two columns of seven buttons, then the pointer's position (x:, y:) in map metres.
- **Scaling window.** The map scale, `+` and `-` to zoom, `S`, `Layer`, the zoom percentage, and results of measuring.
- **Scale window.** A scale bar.

**Info boxes** such as "Not Implemented yet" or "Save failed" stop the program until you click the picture button inside the box.

**Closing the map window quits the program at once, without asking.**

### Tool buttons

| Row | Left column | Right column |
|---|---|---|
| 1 | GEO CAD (program logo) | Catalog |
| 2 | Load | Theme (altitude) chart |
| 3 | Add point | Print |
| 4 | Groups | Marker |
| 5 | Erase point | Project settings |
| 6 | Isometric view | Profile |
| 7 | Interpolation | UNDO |

(Matched from the button pictures and the program's help texts.)

**Help:** the program's guide says to press Help or F1 and then pick a menu item or button to read about it.

## First job: from points to a contour map

1. Start the program. (If a project is already open, choose Project > New from the menu.)
2. Choose **Tools > ADD Point** (Amiga+D). Move the pointer over the map, watching x: and y:, and click at about **x 60, y 60**.
3. A small window **Z-value** opens. It has a slider (0 to 200) and number boxes. Click the whole-number box, delete what is there, type **20**, press Return, then **close the window** with its close gadget. The height belongs to the point you just clicked, and is printed beside it.
4. ADD Point **stays on**: just click the next place, set the height, Return and close. Add:
   - x 330, y 60, height 40
   - x 180, y 150, height 150
   - x 60, y 240, height 30
   - x 330, y 240, height 20

   It is still on after the last one, so **a stray click on the map adds another point** (take it off with UNDO).
5. **Save the points:** Project > Save (Amiga+S). In the requester "Save a Taq File:", set the drawer, type a name ending in `.Taq` and click OK. The map window takes the file's name.
6. Choose **Operations > Interpolation** (Amiga+I). A window "Interpolating..." counts up. On a plain A1200 emulation this can take two or three minutes for the standard 40 × 30 grid. Wait for it to close. This takes from some seconds to a few minutes, depending on the grid, the points and the machine.
7. Choose **Operations > Theme Chart** (Amiga+H). In "Altitude Chart Options" leave **Contour** and **Fit Window** as they are and click **OK**. The screen "Heights" shows the hill as dotted contour lines labelled 40 to 140. Close it with the window's close gadget.
8. **Quit** with Project > Quit (or the map window's close gadget). Start the program again, choose Project > Load (Amiga+L) and pick your file. The five points are back with their heights.

The file holds the points and settings only. **Run Interpolation again** after loading, before any chart or export.

## Project menu

| Item | Keys | What it does |
|---|---|---|
| New | Amiga+N | Empty project, titled "Novo Projecto". **No "are you sure" question.** |
| Load | Amiga+L | Opens a `.Taq` project. |
| Save | Amiga+S | Saves the project as `.Taq`. |
| Save as > Taq / GDEM / GDSM | | GDEM and GDSM answer "Not Implemented yet". |
| Import > ... | | See "Importing". |
| Export > ... | | See "Exporting". |
| Print | Amiga+] | See "Printing". |
| About | Amiga+A | Version, author, processor, chipset, OS version and free memory. |
| Quit | Amiga+Q | Closes the project, frees memory and discards the height grid and clipboard (program's guide). |

Amiga+N and Amiga+M are also the Amiga's own screen keys. If they flip to Workbench, use the menu.

The program's guide says Save also writes a `.gdem` file beside the `.Taq` when a height grid exists. In 0.78b only the `.Taq` is written.

## Points

**Add a point:** Tools > ADD Point (Amiga+D), click, set the height, Return, close the Z-value window. The tool stays on, so each further click on the map adds a point until you choose another tool. The box keeps the last height, so for several points of one height you only need to close the window. Close it before the next point, or your next clicks miss. The small picture under x: and y: shows which tool is on (a pencil for adding).

**Erase a point:** Tools > Erasor (Amiga+E), then click the point. The program's help says the click may be up to 2 pixels off.

**Change a height:** Tools > Edit Point (Amiga+Z), click the point, type the new height, Return, close. The box does **not** show the point's present height; it shows the last value used, or 0. To read a height, look at the label or use Edit > Select Point. Clicking a **drill hole** with Edit Point opens its log again.

**Limits on heights:** a height above Max Height is cut to Max Height (5000 became 200). For heights below zero, first set **Min Height** below zero in Settings > Project: with Min Height 0, typing -5 gave -1.

**Move a point:** Tools > Move Point, then **drag** the point to its new place with the left button held. Clicking the point and then clicking the new place does nothing.

**UNDO:** the button at the bottom right of the Tools window. There is no menu item or redo. **It removes the point that was added last, whatever you did last.** After moving or trying to erase something, it does not put that back; it deletes your newest point. Use it only straight after adding.

**Markers** (named places without a height): choose Tools > Add Marker and click the map. A small **Marker** window shows the marker's number and **Marker Name** (standard `Marco #1`, `Marco #2`, ...). Click the name box, clear it (Amiga+X), type the name (12 characters at most) and press Return; the window closes and a cross with the name is left on the map. The tool stays on, so the next click on the map places another marker. Markers are saved in the `.Taq` file and come back on loading. The Marker window does not always open; the marker then keeps its standard name.

**Drill holes:** choose Tools > Add Drill hole (Well) and click the map. A window **Underground layers LOG** (with the X and Y of the hole) opens, partly in Portuguese: **Cota** (ground height) with **Get Height**, **Nomenc.** (the hole's name, standard `S-00`), **Adicionar** (add a sample), **Editar** (edit), **Apagar** (delete), and columns for number, depth, symbol, description of the ground, geotechnical parameters, tests and water level.

Adicionar opens the sample window: **Descricao** (description), **Profundidade** (depth in cm; 150 is listed as 1.5), **Tipo** (starts as Solo, soil), **Alteracao** W1-W5 (weathering), **Fraturacao** F1-F5 (fracturing), boxes for soil test values (W, e, Cc, gamma, cohesion, LL, LP, IP, sieves #10 and #40), **Simbologia**, and **OK!** / **CANCEL**. After OK!, close the log window with its close gadget: the hole is a small square on the map. The hole, its name, Cota and each sample's depth and description are saved in the `.Taq` file, and come back when you open the log again with **Edit Point**. **Tipo, Alteracao and Fraturacao are not saved:** setting them changes nothing in the file.

Check the **Cota** decimal box: after a point had been edited to 75.5, drill holes given a Cota of 65 and 28 came out as 65.5 and 28.5. A new hole may also be offered the name typed for the hole before.

## Groups and lines

Tools > Add Element (Amiga+G) opens a window with **Group Name**, a type (Contour line, Water course, Artificial Structures, Geologic Layer, Other motive, No Group), a height and a counter. The program's guide says: choose a type and height, name the group, close the window, add its points, then start the next group, and the previous one is drawn; choose No Group to stop.

**In 0.78b no line appears, and groups are not saved in the `.Taq` file.** The points are kept as ordinary points. The program's own help says it "totally ignores attributes" for groups. Do not rely on groups to record anything.

Tools > Define Group does nothing visible.

## Selecting and measuring (Edit menu)

| Item | Keys | What it does |
|---|---|---|
| Select distance | Amiga+. | Measure between two clicks. |
| Select area | Amiga+\ | Mark a rectangle. |
| Select Point | Amiga+, | Show a point's data. |
| Select Element | Amiga+- | Meant to select a group (element). Groups do not work, see above; clicking a marker or a point only makes the Scaling window show `0.000 Mts`. |
| UnSelect | Amiga+W | Drop the selection. |
| Cut, Copy, Paste | Amiga+X, C, V | The program's guide says they move or copy the selected area through a clipboard. **In 0.78b they changed nothing:** Cut only removes the selection rectangle, leaving every point, and Copy then Paste adds none. |
| Erase | Amiga+B | Meant to erase the selected area (guide). The points stayed. Use Tools > Erasor. |

**Measure a distance:** choose Select distance, click the start, click the end. A line is drawn, and the Scaling window shows the length and direction, for example `240.000 Mts` and `90.000 Deg` for a line running to the right.

**Measure an area:** choose Select area and drag a rectangle. The Scaling window shows its size in `Mts^2`. This selection is also what Topo.Profile works on.

**Look up a point:** choose Select Point and click it. A window **Located** shows **Alt** (height), **Lat** (this is X), **Lon** (this is Y), **Element** (group number) and **Layer**. It is for reading only: it disappears at your next click, even a click inside it.

## Interpolation (Operations menu)

**Interpolation** (Amiga+I) builds the height grid that charts, 3D views and exports use. According to the program's guide, each cell is an average of the five nearest points, weighted by distance. The result is therefore smoother than your data: in the first job the peak of 150 comes out as 143 in the grid, and sharper terrain loses more.

The grid's size is Cols × Rows in Settings > Project (standard 40 × 30, which on the 400 × 300 m map is 10 m a cell). A smaller grid is much faster.

**Clear Buffer** (Amiga+D is shown in the menu, the same letter as ADD Point) is, going by its name and the guide, for throwing away the computed grid.

## Theme Chart (altitude chart)

Operations > Theme Chart (Amiga+H), after Interpolation. "Altitude Chart Options" has:

- **0 / 90 / 180 / 270 Deg:** which way up (at 0 north is at the top, says the guide).
- **25% to 200%**, or **Fit Window**.
- **Countor div.:** slider for the contour interval.
- **Contour**, **Colour**, **Optimized** (enhanced colour) or **Col.+Cont.**
- **OK** shows it, **Save IFF** writes a picture, **Print** prints, **Cancel** goes back.

With **Colour**, OK first opens "Preview Palette Options"; click OK there. The screen "Heights" then shows the grid as squares, black (low) to green (high), with an "Altitude" box giving the lowest and highest height, the scale and the zoom. The contour slider shows its number beside it as you move it.

**Save before trying other settings:** Colour with 90 Deg, 50% and a moved contour slider ended the program with an empty "System Request" box.

Save IFF asks for a file name (starting in the `Images` drawer), then opens "Preview Palette Options": a colour ramp with Copy, Move, Range, R G B sliders, OK, Load, Save and Cancel. OK draws the chart, with a legend giving the lowest and highest height, scale and zoom, and writes a screen-sized IFF picture.

## 3D Preview

Operations > 3D Preview:

- **Isometric** (Amiga+1): a block model. "Model Aspect" offers the four directions, 25% to 200% or Fit Screen, **Scanline** (wire model) or **Colour**, then OK, Save IFF, Print, Cancel. A palette window follows; click OK there too.
- **Sub Aerial** (Amiga+2): the key opens the same "Model Aspect" window (0 to 270 Deg, 25% to 200% or Fit Screen, Scanline or Colour, OK, Save IFF, Print, Cancel).
- **User DEFined**: another view, with the same kind of options according to the program's guide.

The program's guide warns that previews can run out of chip memory.

## Topo.Profile (cross-section)

1. Edit > Select area, and drag a rectangle across the part to be cut. The section runs along the rectangle's longer axis (program's guide).
2. Operations > Topo.Profile (Amiga+#).
3. In "Drawing Aspect" set what you want, and click OK.

Without a selected area you get the box "No range selected!". The settings, with their starting values: **V.exag** and **H.scale** (50%), **V.space** (20) and **H.space** (30) (label spacing), **V.Grid** and **H.Grid**, **Scale Mode** (Normal, Scale set, Proportional), **Orientation** (Long. or Transv.), **Interpolation type** (Spatial), **Res.** (1:1), **Well Projection**, **OPTIONS**, **Use Element**, **Use Art.Struct.?**, and a **Distance** slider and box.

The result, "Topograpic profile preview", shows the height line over distance, with a "Total Area" figure underneath. It works straight from the points, without running Interpolation first. Close it with the close gadget.

## Settings menu

**Program** (Amiga+Shift+P): "Program Options": **RTG sup.** (Unactive / Active), **Bitmap in** (Chip RAM / Fast RAM), **Preview Display** (opens "Select Screen Mode"), **Preview Width**, **Preview Height** (640 × 512) and **Preview Colours**; then OK, SAVE (the window stays open) and Cancel. **Trap:** if you press Cancel in the screen mode requester, the three preview boxes fill with nonsense (such as 2064, 2830, 21474). Press Cancel in Program Options too. The guide adds that if the program complains about any screen mode, setting width and height to 640 × 300 may help.

**Project** (Amiga+P): "Project window":

- **Place, Survey by, Comment:** free text, saved in the file.
- **Begin X, Begin Y, Dist. X, Dist. Y:** the area (standard 0, 0, 400, 300).
- **Grid Div.:** spacing of the screen grid (20). It is not saved with the project.
- **Taq.pts.:** most points allowed (50). Raise it for a larger survey.
- **Cols, Rows:** size of the height grid (40, 30).
- **Max Height, Min Height:** 200 and 0. They set the range of the colour chart: for low ground lower Max Height (60 for a hill of 58), or the chart is nearly black.
- **Orientation:** in 0.78b this button opens the **Item Colours** window.
- **Scale 1:** the rulers show positions multiplied by this figure (at 1:150 the 400 m map reads 60000 across). The stored points do not change. Saved with the project.
- **Units** (the program's guide lists km, m, cm, miles, feet, inches or none; the step after Mts is Cmts). Saved with the project.
- **Begin X / Y** may be negative. Points are stored relative to them, so changing Begin moves the ruler figures and leaves the points where they are on the map. The Dist. boxes did not take a figure as large as 60000.
- **Show:** what is written beside a point: point number, height, both or nothing.

**Statistics** (Amiga+Shift+S): "Not Implemented yet".

**Catalog:** meant as a list of layers, points, groups and markers, with Add, Rem, Edit and Move (guide and help, which calls it "still in development"). In 0.78b choosing it, or pressing the Scaling window's `Layer` button, shows nothing.

**Printer:** see "Printing".

**Scale** (Amiga+[): "Scale Settings", with a sample scale bar and two sliders with number boxes, **Pixels** and **Measure** (1 to 100): so many pixels stand for so many map units (guide). Close this window before going back to the menus.

**Item Colours:** a row of **Colours available**, and buttons for **BackGround, Points, Markers, Ghosted, Selected, Grid, Scale**, each with its present colour beside it. Click an item's button, then a colour in the row. Four ready-made sets: **AGeo-CAD def.**, **B/W default**, **AutoCAD def.** (black background) and **Cycas def.** Close the window with its gadget; the map takes the new colours when it is next redrawn (switching Rullers in the Windows menu does it). The colours are not saved with the project, and neither are the zoom or whether the grid is shown.

## Windows menu

Entries: **Toolbar** (Amiga+T), **Zoom** (the Scaling window, Amiga+Z), **Scale** (the scale bar), two called "None", **Rullers** (Amiga+R) and **Grid** (Amiga+@). **Rullers** and **Grid** switch the rulers and the screen grid off and on. Choosing **Toolbar** or **Zoom** changes the tick but the window stays on the screen, and choosing **Scale** does nothing visible. Several of these keys are also used in the Tools and Works menus, so use the menu.

Zooming: `+` in the Scaling window doubles the view (200%) and `-` halves it again. Scroll bars at the window's edges move around the enlarged map.

## Works menu

**Tunneling** (Amiga+T), **Roads** (Amiga+R) and **Underground log** (Amiga+U) are the start of engineering functions the author had not finished; the readme calls the geotechnical tools incomplete and partly in Portuguese, and says to ignore them. **Underground log** opens a window "Underground log index" with the buttons **UP**, **DOWN** and **COMBINE**. Close it with its close gadget before going on: while it is open other menu choices may do nothing.

## Importing

Project > Import opens "Import options": Format, Begin X/Y, Dist. X/Y, Cols, Rows, Max and Min Height, Default height, N Groups, Scale 1:, Division, Zoom, Fetch, and a **Filename** button. Set the numbers to match your data, pick the file, then **close the window** to run the import. Save your project first. The program's guide itself warns: "Avoid import functions as they are not 100% working."

| Import | State in 0.78b |
|---|---|
| Ascii Array | "Not Implemented yet". |
| Binary Array | Reads the file but **gets the grid wrong**. A 20 × 15 file of signed 32-bit big-endian whole numbers (1200 bytes), imported as Cols 20, Rows 15, came in with its values in the wrong cells, half of them missing, and the last seven rows full of 8224. |
| Colour Ilbm | The window says "ILBM bitmap". Nothing changes on the map. |
| Ilbm Map | Puts a picture, such as a scanned contour map, behind the grid to trace over. It has **Scanned RES** (dpi) and **Units** settings, which decide how large the picture and the map's scale come out; set them to match your scan. |
| Vista DEM | For uncompressed Vista DEM files. The file requester starts at a volume called `Vista:`; if the system asks for that volume, click Cancel and choose your own drawer. |

There is no import of a list of x, y, height points. Enter points with ADD Point.

## Exporting

Run Interpolation first: the exports write the height grid, not your points.

| Export | State in 0.78b |
|---|---|
| Binary Array (`.bin`) | **Correct. Use this one.** |
| Ascii Array (`.asc`) | **Loses data:** rows 0 to 10 and column 0 are missing. |
| Colour Ilbm (`.iff`) | Writes a picture, one pixel for each grid cell, 8 bit planes. |
| Gray Ilbm | "Not Implemented yet". |
| Vista DEM (`.scape`) | **Ends the program** with "Array Subscript out of Range", leaving an unusable file. **Save first**, and don't use it. |

The program's guide calls Ascii the only trustworthy export. For 0.78b it is the other way round.

**The Binary Array file** has no header. It holds Rows × Cols signed 32-bit big-endian whole numbers, row by row, starting at Y = 0 and X = 0. A cell is Dist. X ÷ Cols wide. For a 40 × 30 grid the file is 4800 bytes. To get a text table on another computer:

    python3 -c "import struct,sys;d=open(sys.argv[1],'rb').read();v=struct.unpack('>%di'%(len(d)//4),d);[print(*v[i:i+40]) for i in range(0,len(v),40)]" file.bin

(change 40 to your number of columns).

**The Ascii file**, for what it is worth, is comma-separated numbers, Rows − 10 lines of Cols values each: line 1 holds grid row 11 from column 1, ending in a 0; the last line is all zeros.

## Printing

Project > Print (Amiga+]) is unfinished. The program can write a PostScript file, **`Ram:Ageo-CAD.eps`**, titled with the project's name, but the file obtained from an empty project held only the PostScript header and no drawing, and choosing Print does not always leave a file. Look for it in `Ram:` afterwards, and don't count on it. To get a picture of your work, use Theme Chart > Save IFF, or the 3D view's Save IFF.

The program's help and guide describe printing of charts and previews on the Amiga's printer as early work, tested only on a black-and-white Seikosha.

Settings > Printer, "Printing Options": 100, 200, 300 or 400 DPI; **Width** and **Height** in mm, either **As Above** (your figures) or **Best Suited**; **Unactive / Active**; OK, Cancel.

## The project file (`.Taq`)

Text lines ending in line feed, then binary records, all big-endian. Lines, counting from 0: 0 the version (` AGeo-CAD v0.78 B`); 1 is -1 when there is a background picture, else 0; 2 the picture's path (it stays in memory after New, so trust line 1); 3 the scale; 6 Place; 7 Survey by; 8 Comment; 9 Units (1 Mts, 2 Cmts); 10 Show (1 to 3); 11 the most points allowed; 13 the number of records (points, markers and drill holes together); 14 Rows; 15 Cols; 17 Max Height; 18 Min Height; 19 Begin X; 20 Dist. X; 21 Begin Y; 22 Dist. Y.

Each record is 44 bytes: `FF 00` (point or drill hole) or `00 00` (marker), then X, Y and height as signed 16.16 fixed point, X and Y counted from Begin X and Begin Y. The last 8 bytes are memory addresses, so two saves of the same project differ. Read only as many records as line 13 says: a project with none still has 44 bytes after the text. A marker's record is followed by 34 bytes, the first 16 holding its name. A drill hole has a non-zero address in bytes 24-27 and is followed by its log: 58 bytes (Cota: whole part in bytes 0-1, thousandths in bytes 4-5; hole name from byte 26), then 126 bytes for each sample (depth in cm in bytes 0-1, description from byte 2, address of the next sample in bytes 122-125, 0 for the last). Bytes 10-13 of the log are 0 when it has no sample. The height grid and the groups are not stored.

The sample projects in the `PROJECTS` drawer load and show their points. The quick start in the program's guide uses `Encosta`: load it, open the isometric view, choose Colour, and click OK twice.

## Traps, in short

- Save before anything experimental. Vista DEM export ends the program.
- Closing the map window quits without asking, and New clears without asking.
- Reload, then run Interpolation again before charts or exports.
- Use Binary export, not Ascii.
- Groups are neither drawn nor saved; no lines join your points.
- ADD Point stays on: a stray click adds a point.
- UNDO deletes the newest point, even after a move.
- Close the Z-value window before clicking the next point: with it open, a click on the map adds another point.
- Opening a project can end the program with a box "Unable to Free Memory" (seen once, opening a 100-point project after another one with drill holes). Restart and open it first.
- Choosing Add Element after New, when drill holes had been made, ended the program twice ("Uninitialized Window").
- Interpolation time grows with the points: about 15 seconds for a few points and 6 minutes for 200.
- A colour chart with changed angle, size and contour settings can end the program.
- Don't cancel the screen mode requester in Program settings without cancelling the whole window after it.
- "Save failed" has occurred once when saving right after an interpolation; saving again under another name worked.
