# Using TerrainMap 2.0 (Windows 95 / NT, 1996)

[![Contours of a knoll for a stock tank](pictures/terrainmap.png)](https://youtu.be/Cbe8cyqOkgM)

TerrainMap is a small terrain modelling program by Yiping Song of Waukesha, Wisconsin. You give
it survey points (x, y and height) and it joins them into triangles, draws contour lines,
makes a grid of heights (a digital elevation model), and shows the ground in 2D or 3D. It can
also start from contour lines or from a grid. It is not a drawing program: you cannot draw
lines or add text by hand.

The About box says *TerrainMap 2.0, October 1, 1996*; the files in the download are dated up to
12 November 1996. This page is about that shareware version.

**It saves**, and what it saves opens again after a restart: `.TGC`, `.TIN`, `.GRD` and `.CTO`
files. **It cannot export to text** in the shareware version, and some analyses stop at their
dialog.

There's a [film of drawing a stock tank site on a knoll](https://youtu.be/Cbe8cyqOkgM) in it.

## Read this first

- **Type the file extension yourself.** The Save boxes do not add one. If you type `HILL` for
  File > Save, Save TIN and Save Contour in turn, each one silently replaces the file `HILL`,
  and only the last is left. Type `HILL.TGC`, `HILL.TIN`, `HILL.CTO`.
- **Nothing asks before it is lost.** Saving over an existing file, File > Close and File > Exit
  give no warning and no "save changes?" question.
- **A height of exactly 0 is left out when the program looks for the lowest point.** With
  heights of 0, 20 and 50, contouring starts at 20 and no lines appear between 0 and 20. If all
  the points but one are at 0, you get no contours at all. Use `0.001` for zero, or add the same
  amount (100, say) to every height. Negative heights work.
- **Contours that were imported from a text file and saved with Save Contour (`.CTO`) load as a
  blank window.** Save them with **File > Save** (`.TGC`) instead, or choose
  Contour > Contour Setting and press OK before Save Contour. To recover a blank one, use
  Contour > Contour To TIN, which draws the triangles made from its lines.
- **File > Close All removes both toolbars** and the status bar, and File > New does not bring
  them back. The menus still work. Restart the program to get the toolbars again.
- **A `.TGC` file holds triangles and contours only.** Save a grid with Grid > Save Grid.
  Voronoi polygons cannot be saved at all.
- **Grid > Grid To Contour can freeze the program on a very small grid**, such as 3 x 2 points.
  5 x 5 works. Save first.
- **Points that all lie on one line make no TIN**, and no file is written.
- **View > Fit fills the window to the last pixel**, so the outer edges of the model may not
  show. Zoom out one step after Fit.

## The models and their files

TerrainMap works with these kinds of model of the same piece of ground.

| Model | What it is | File | Save with | Load with |
|---|---|---|---|---|
| **TIN** (triangulated irregular network) | Your points, joined into triangles. The surface is flat across each triangle. | `.TIN` | TIN > Save TIN | TIN > Load TIN |
| **Contours** | Lines of equal height | `.CTO` | Contour > Save Contour | Contour > Load Contour |
| **Grid** (DEM, digital elevation model) | Heights at evenly spaced rows and columns | `.GRD` | Grid > Save Grid | Grid > Load Grid |
| **TIN with contours** | The two together, the program's main drawing file | `.TGC` | File > Save | File > Open |
| **Voronoi polygons** | Around each point, the area that is nearer to it than to any other point | `.VOR` (see below) | none | none |

`VOR` files: the program's own texts include *Save As VOR File*, *Open As VOR File* and
`VOR FILES(*.VOR)`, but no menu or button leads to them in this version.

All four file types are binary files of TerrainMap's own. File > Open takes only `.TGC`.

You can turn one model into another:

| From | To TIN | To contours | To grid | To Voronoi |
|---|---|---|---|---|
| TIN | | TIN > TIN To Contour | TIN > TIN To Grid | TIN > TIN To Voronoi |
| Contours | Contour > Contour To TIN | | Contour > Contour To Grid | |
| Grid | Grid > Grid To TIN | Grid > Grid To Contour | | |

## From survey points to contours

This is the usual job: a list of measured points in, a contour map out.

**1. Type the points** into a text file, one point per line: x, y, height, separated by spaces.
For example, nine points on a small hill. Save this as `FIRST.XYZ` with Notepad.

```
0 0 101
100 0 103
200 0 102
0 100 104
100 100 112
200 100 105
0 200 102
100 200 106
200 200 103
```

**2. Start TerrainMap**, press **ACCEPT** on the *Shareware Legal Note*, and close the
*Getting Started...* box.

**3. File > New** opens an empty window. Make it bigger with its maximise button if you like.

**4. TIN > XYZ To TIN.** Pick `FIRST.XYZ` and press **Open**. The points appear joined into
triangles, and the window takes the file's name.

**5. TIN > TIN To Contour.** The box *Input Elevation and IntervalZ* shows the lowest and
highest x, y and height (here MinZ 101, MaxZ 112). Put **StartZ** `100` and **Interval** `2`,
and press **OK**. Contours at 102, 104, 106, 108 and 110 replace the triangles on the screen.
Every fifth line counting from StartZ (here 110) is an **index contour**, red; the others are
blue.

**6. View > Display Setting.** Tick **Show/Hide** beside *Triangles* to see the triangles
again, beside *Contour Label* to write the height on the index contour, and beside
*Point Label* to write `[x,y,z]` at every point. Press **OK**.

**7. View > Fit**, then **View > Zoom Out** and click once in the drawing.

**8. Save.** **File > Save** and type `FIRST.TGC`. If you want the parts on their own too,
**TIN > Save TIN** as `FIRST.TIN` and **Contour > Save Contour** as `FIRST.CTO`. The button in
these boxes says *Open* although you are saving.

**9. Later:** **File > Open** and pick `FIRST.TGC`. The triangles and contours come back. The
label settings are not kept.

The program's own *Getting Started...* box gives a bigger example with the sample
file `ELEV5040.XYZ` that comes with it (about 5000 points): TIN > XYZ To TIN, then TIN To
Contour with interval 1, then Display Setting. That works and makes a detailed contour map.
Another of its recipes asks for a file `2520.xyz`, which is not in the download; use
`ELEV5040.XYZ`.

## Getting and starting it

`TMAP20.ZIP` (261 KB) is at
[the Internet Archive](https://archive.org/download/TMAP20_ZIP/TMAP20.ZIP). It was first
uploaded by the author to Simtel as `/pub/simtelnet/win3/math/tmap20.zip`.

It needs Windows 95 or Windows NT 3.51 or later. There is no installer: unzip it
into a folder and run `TMAP.EXE`. It also runs today under Wine 11 on Linux.

The zip holds the program, two read-me files (`README.TXT`, `TMAP20.TXT`) and sample data:
`ELEV5040.XYZ` and `XYZ.XYZ` (points), `CONTOUR.TXT` (contours), `GRID.TXT` (a 20 x 20 grid)
and `BRKLINES.TXT` (a break line). There is no help file and no printed manual.

No key or serial number is needed. The start-up note says:

1. This is the shareware version of TerrainMap software.
2. Any use other than demo of the software is PROHIBITED.
3. The license is NOT transferable.
4. It shall not be used for production or in any way for profit.

It offered single-user, unlimited-user, API, source code and educational licences of a
commercial version.

### What the shareware version will not do

| Command | What happens |
|---|---|
| All five commands of the Export menu | *Shareware limitation: This function is not available for shareware version* |
| Shaded-relief mapping | **Add Source** and **Delete Current** are greyed (one light only) |
| Linear profile | **Redraw** and **Export** are greyed |
| Slope mapping analysis | **Draw Slope Map** and **Calculate Area** are greyed |
| Area Calculator | **Calculate Area** is greyed |
| Volume Calculator | **Calculate Volume** is greyed |

A line of advertising also scrolls across the top of each window, and the status bar says
*Shareware edition*. The read-me says the number of points is not limited.

## The screen

From the top: the title bar, the menus, two rows of toolbar buttons, the work area with one
window for each model, and the status bar. The status bar describes the command you point at,
and shows the x and y under the mouse (and z, over a TIN).

Each window has its own model, view, layers and 3D settings. Buttons and commands that make no
sense for the model in the window are greyed. To keep a model while you load another, do
File > New first.

There are no keyboard shortcuts beyond the usual Alt and the underlined letter.

### Toolbar

| Button | Command | Button | Command |
|---|---|---|---|
| NEW | File > New | FIT | View > Fit |
| ADD | Benchmarks > Add Point | MOV | View > Move |
| XYZ | TIN > XYZ To TIN | IN | View > Zoom In |
| BRK | Import > Breaklines in ASCII | OUT | View > Zoom Out |
| T2C | TIN To Contour | SEL | View > Zoom By Region |
| T2G | TIN To Grid | V2D | View > 2D View |
| T2V | TIN To Voronoi | V3D | View > 3D View |
| C2T | Contour To TIN | ROT | View > 3D Setting |
| C2G | Contour To Grid | SET | View > Display Setting |
| 3x3 | Grid > Smooth 3 x 3 | MOD | View > Auto Redraw |
| G2T | Grid To TIN | UPD | View > Force Redraw |
| G2C | Grid To Contour | SHD | Shaded-relief mapping |
| ImT | Import > XYZ in ASCII | PRO | Linear profile |
| ImC | Import > Contours in ASCII | SLP | Slope mapping analysis |
| ImG | Import > Grids in ASCII | ARA | Area Calculator |
| ExP, ExT, ExC, ExG, ExV | Export: points, triangles, contour, grid, Voronoi | VOL | Volume Calculator |

## Text files the program reads

Make them with any text editor, with ordinary Windows line ends.

### Points (`.XYZ`)

One point per line, `x y z`, separated by spaces. Read it with **TIN > XYZ To TIN** or
**Import > XYZ in ASCII**, which do the same. No header and no point numbers.

The units are whatever you use; x, y and z are taken to be in the same ones.

### Contours (`.TXT`)

For each line, its height, the number of corners, and one `x,y` pair per line:

```
ELEV = 10.000000
NVERTS = 4
0.000000,0.000000
100.000000,0.000000
100.000000,100.000000
0.000000,0.000000
```

Repeat the first corner at the end to close a line. Read it with **Import > Contours in
ASCII**.

### Grid (`.TXT`)

Seven header lines, then the heights:

```
OriginX = 0.000000
OriginY = 0.000000
OriginZ = 101.000000
NROWS = 4
NCOLS = 5
GridWidth = 25.000000
GridHeight = 25.000000
    101.0000    102.0000    103.0000    104.0000    105.0000
    111.0000    112.0000    113.0000    114.0000    115.0000
    121.0000    122.0000    123.0000    124.0000    125.0000
    131.0000    132.0000    133.0000    134.0000    135.0000
```

`NROWS` and `NCOLS` count heights, and `GridWidth` and `GridHeight` are the spacing between
them. **The first row of numbers is the bottom of the map** (lowest y), and each row runs from
left to right. A long row may be wrapped over several lines, as in the sample `GRID.TXT`. If
your file starts with the top row, import it and then use Grid > Flap > Upper-Left as origin.
Read it with **Import > Grids in ASCII**.

The program's messages for a bad grid are *Elevation data doesn't match with DEM header info*
and *The selected ASCII grid file is not valid format*.

### Break lines (`.TXT`)

A break line is a ridge, ditch, kerb or other sharp edge that the surface should follow.

```
COLOR = 255, 0, 0
NVETRS = 3
10.0 50.0 130.0
50.0 50.0 130.0
90.0 50.0 130.0
```

`NVETRS` is spelled like that; spell it the same way. Each line after it is `x y z`. First load
a TIN, then use **Import > Breaklines in ASCII**. The break line's points are added to the TIN
and the triangles are made again. The window is not redrawn at once: do View > Fit, and the new
triangles and the line appear. **Break Lines** in Display Setting shows or hides the line. In a
saved TIN its points are ordinary points; the line
itself is not stored. Put one break line in each file: of a file with two blocks only the first is
read. Import several files one after the other.

## Menus

### File

| Command | What it does |
|---|---|
| New | A new, empty window called *Untitled* |
| Open | Opens a `.TGC` file (TIN and contours) |
| Save | *Save As TGC File*: saves the TIN and the contours. Contours with no TIN can be saved this way too. |
| Close | Closes the current window, without asking |
| Close All | Closes all windows (and removes the toolbars until you restart) |
| Print | Opens *Print Setup* (printer, paper, orientation). Whether anything prints is uncertain: printing to a file printer produced no file. With no printer set up, Windows asks you to install one. |
| Exit | Leaves the program, without asking |

### View

| Command | What it does |
|---|---|
| Fit | Fits the whole model to the window |
| Move | Press the left button, drag and release to move the model |
| Zoom In, Zoom Out | Then click in the drawing to zoom one step |
| Zoom By Region | Then drag a box round the part you want to see |
| 2D View | The map seen from above |
| 3D View | The model seen as a surface, using the 3D Setting |
| 3D Setting | See below |
| Display Setting | Layers and colours, see below |
| Auto Redraw | On (ticked) when the program starts. Turns redrawing after each change on or off |
| Force Redraw | Draws the window again |

#### 3D Setting

- **RatioZ**: how much heights are stretched. It starts at **20**, which can throw a small or
  steep model right out of the window. Set it to `1` to begin with and raise it until the
  relief shows well.
- **Rotations X, Y, Z**: angles in degrees, all 0 at first. With all at 0 the view is not much
  use. Try X `-60`, Z `30`.
- **Hidden line removal**: hides the lines behind the surface. The effect is clear on a grid;
  on a gently sloping TIN you may see little difference.

For a good 3D picture: make a grid (TIN > TIN To Grid, 21 rows by 21 columns or so), choose
3D View, set RatioZ, X and Z, tick Hidden line removal, then Fit.

#### Display Setting

Each line has a colour square and most have a **Show/Hide** box:

| Layer | Shows | Colour at first |
|---|---|---|
| Background | (colour only) | white |
| Triangles | the TIN | green |
| Contours | the ordinary contour lines | blue |
| Grids | the grid | light grey |
| Voronoi | the Voronoi polygons | grey |
| Points | the points | black |
| Contour Label | the height written on index contours | red |
| Shading | the shaded relief | dark green |
| Point Label | `[x,y,z]` at each point | red |
| Slope Map | the slope map | (no square) |
| Break Lines | imported break lines | (no square; `COLOR` in the break line file) |

Click a colour square for the **Color Palette** and click a colour; OK closes the box. The *Contour
Label* colour is also the colour of the index contour lines. A layer's box is greyed until
there is something of that kind to show.

The conversions change which layers are ticked, so that you see the new model. Tick the others
again here if you want them together.

### TIN

| Command | What it does |
|---|---|
| Load TIN | Loads a `.TIN` file |
| Save TIN | Saves the triangles and points as a `.TIN` file |
| XYZ To TIN | Reads a text file of points and triangulates it |
| TIN To Contour | Draws contours from the triangles |
| TIN To Grid | Makes a grid of heights from the triangles |
| TIN To Voronoi | Draws the Voronoi polygons of the points |

**TIN To Contour** asks for **StartZ** and **Interval** (0 and 2 at first; the box then keeps
your last values). Contours are made at StartZ plus whole numbers of intervals, between the
lowest and highest point, and every fifth one from StartZ is an index contour. To have index
lines at round numbers, use a round StartZ. Which lines are red is not kept the way you chose
it: after reopening a file the program decides again, and a drawing contoured at interval 10
comes back with all lines red.

**TIN To Grid** shows the *Grid Property* box: the width and height of the model, **Cols** and
**Rows** (100 x 100 at first), and the spacing that results (*GridWidth*, *GridHeight*). Rows
and Cols count heights, so 5 x 5 on a model 100 wide gives a spacing of 25.

**TIN To Voronoi** draws the polygons with a dot for each point. They are for looking at: no
command saves them.

The program's messages include *The Selected File Is Not A TIN File*.

### Grid

| Command | What it does |
|---|---|
| Load Grid, Save Grid | `.GRD` files |
| Grid To Contour | Contours from the grid, with the same StartZ and Interval box |
| Grid To TIN | Two triangles for each cell of the grid |
| Smooth | 3x3, 5x5, 7x7, 9x9, 11x11, 13x13, 15x15 |
| Flap | Upper-Left, Upper-Right, Lower-Right as origin |

**Smooth** evens out the heights at once, with no box and no undo. Bigger numbers look at a
wider neighbourhood and flatten more: peaks get lower. It does not treat the edges evenly (the
top row and a few rows at the bottom, about half the number chosen, are left as they were). Save
the grid first if you may want the original.

**Flap** turns the heights about within the grid:

| Command | Effect |
|---|---|
| Upper-Left as origin | top and bottom rows change places (mirrored top to bottom) |
| Upper-Right as origin | turned by 180 degrees |
| Lower-Right as origin | mirrored left to right |

It is meant for data whose first value belongs in a different corner from the lower left.

### Contour

| Command | What it does |
|---|---|
| Load Contour, Save Contour | `.CTO` files. See the warning above about imported contours. |
| Contour To Grid | The *Grid Property* box, then a grid covering the area of the contours |
| Contour To TIN | Triangles through the corners of the contour lines |
| Contour Setting | Opens the StartZ and Interval box again |

### Analyses

Load or make a TIN first.

- **Shaded-relief mapping**: *Setup Light Sources* shows the model's limits, the position of the
  light (**X, Y, Z**) and its **Brightness** (300). Press OK to see the triangles filled in
  shades of the Shading colour, in the 3D view with your 3D settings. The picture can come out
  as large flat patches that show only part of the relief, so do not expect too much.
- **Linear profile**: click once at each end of a line across the model (two different places).
  A red line appears and then the *Profile* graph, with the lowest and highest heights, the two
  end points, **RatioZ** (20) and **Divisions** (100). At RatioZ 20 the curve can run off the
  graph, and **Redraw** is greyed.
- **Slope mapping analysis**: shows six slope classes, each with a minimum, maximum and colour.
  As offered they are 0, 0.016667, 0.033333, 0.05, 0.066667, 0.083333 and 1 (rise over run).
  The buttons that would draw the map are greyed.
- **Area Calculator** and **Volume Calculator**: show the box that holds the model and let you
  type a smaller one (*User-Defined Bounding Cube*). The calculate buttons are greyed, so these
  give no results.

### Import

**XYZ in ASCII**, **Contours in ASCII**, **Grids in ASCII** and **Breaklines in ASCII** read
the text files described above. The file boxes for the last three look for `*.TXT`.

### Export

**XYZ**, **Triangles**, **Contour**, **Grid** and **Voronoi in ASCII**. All refused by the
shareware version. The program also holds a *Grid Export Method* box, offering a choice of
which corner the exported grid starts from.

### Benchmarks

| Command | What it does |
|---|---|
| Add Point | Then click in a window to place points; the triangles are remade after each click |
| Waveform, Hemisphere, Spiral | Each opens a new window with a ready-made mathematical surface |
| Random 10,000 Triangles | Makes random triangles and reports the time in the window's title |
| Random 20,000, 40,000, 80,000 | The same, bigger (the menu spells the last "Traingles") |
| Random 1,000,000 Triangles | Asks first: *Need 46 megabytes memory (physical and virtual in total) to form 1 million triangles, proceed ?* |
| Benchmarks... | The author's timings on a 120 MHz Pentium with 16 MB under Windows NT 3.51: 1.442 seconds for 10,000 triangles up to 14.491 seconds for 80,000 |

**Add Point is not for surveying.** You cannot type the position or the height: the point goes
where you click, and the program makes up its height. It is for watching the triangulation
work. Use a `.XYZ` file for real points.

### Arrange

**Cascade** stacks the windows. **Icons** lines up minimised windows.

### Help

| Command | What it shows |
|---|---|
| About... | Version and copyright |
| Shareware Note | The start-up note again |
| You should know | A legal notice, with the author's address |
| Getting Started... | Four short recipes: trying triangulation by clicking, contours from points, a grid from points, and changing the display |

There is no other help.

## How to

**Make a contour map from points**: see the walkthrough above.

**Make a grid (DEM) from points**: TIN > XYZ To TIN, then TIN > TIN To Grid, then Grid > Save
Grid.

**Make contours from a grid**: Grid > Load Grid (or Import > Grids in ASCII), then Grid > Grid
To Contour.

**Make a surface from contour lines**: Import > Contours in ASCII, then Contour > Contour To
TIN or Contour To Grid. File > Save keeps the result.

**Smooth a jagged contour map**: TIN To Grid, Grid > Smooth, Grid To Contour.

**See the ground in 3D**: View > 3D Setting (set RatioZ and rotations), View > 3D View, View >
Fit. View > 2D View goes back to the map.

**Keep everything**: the `.XYZ` file you typed, `File > Save` for TIN and contours, and
Grid > Save Grid for a grid. With no text export in this version, your own input files are the
only copy of the data that other programs can read.

## What it is good at, and what it isn't

Good at turning a list of points into triangles and contours quickly, and at looking at the
result. The author claims very fast triangulation. It is not a mapping or drafting
program: no drawing tools, no titles, grid lines, scale or north arrow, no coordinate systems or
units, and in this version no way to get results out except its own files and, perhaps, the
printer.
