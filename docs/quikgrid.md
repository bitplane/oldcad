# Using QuikGrid 3.1 (Windows 3.1, 1996) and 5.4 (Windows 95 and later, 2009)

[![A clay pit with two hollows](pictures/quikgrid.png)](https://youtu.be/Cu8xkSo-8qU)

John Coulthard's QuikGrid turns measured X, Y, Z points into a surface on a rectangular grid.
You can show contours from above, inspect the surface in 3D, and export either the numerical
grid or geometry. The measurements and the generated grid are separate. Keep the point file
to regenerate the surface and the grid file to preserve a particular result.

This guide covers QuikGrid 3.1 Standard Data and the English interface of 5.4. Coulthard also provides the 5.4 help as a web page.
[QuikGrid documentation](https://www.galiander.ca/quikgrid/quikgrid_doc.html)

There's a [film of drawing a clay pit with two hollows](https://youtu.be/Cu8xkSo-8qU) in it.

## Install and start

- **3.1.** Unzip `qgrid31.zip` to a temporary directory. In Windows 3.1 Program Manager
  choose **File → Run** and run `INSTALL.EXE` from that directory. Keep
  `QUIKGRID.HLP` with the program. The unpacked `QUIKGRID.EXE` and help also ran directly
  together in their own directory under Windows 3.1 in DOSBox-X. Dismiss the evaluation message.
  The Standard Data build handles 16,000 inputs and a grid up to 125 × 125. Its evaluation limits depend on the number of input points. All four export commands
  worked with five points, and native save worked at 100. At 101 the program still gridded
  and displayed the data, but refused to save or export it. **Register** is for an existing registration
  code. **About** identifies the build, and **Help** opens the Windows Help topics.
- **5.4.** Run `qgrid54.exe`, choose the destination, press **Start**, and launch
  `quikgrid.exe` from the installed directory. `quikgridf.exe` has French menus and dialogs, with
  English help. Keep the installed DLL, help and contents files with the program. The package
  contains executables dated 7 December 2009. The 32-bit editor and installer ran under Wine 11 with
  WoW64. The 16-bit 3.1 editor started under Wine's VDM but crashed in its file dialog, so use Windows
  3.1 there. The 5.4 README suggests turning off **Input data in the background** and **Use fast
  screen update** if Wine has trouble. Use the web help if the legacy Help viewer is unavailable.
  [QuikGrid downloads](https://www.galiander.ca/quikgrid/availability.html)

## Make a surface

1. In a plain text editor, save the following as `rise.xyz`. Use spaces, a decimal point and
   one triple on each line. For 3.1, use a DOS-style text file with CRLF line endings and keep
   only the numbers on data lines.

   ```text
   10 20 -2
   30 20 0
   10 35 3
   30 35 5
   20 27.5 9
   ```

2. In 5.4 choose **File → Input scattered data points → Input metric data points**. In 3.1 choose
   **File → Input metric data points**. “Metric” means ordinary decimal coordinates here.
   The program accepts arbitrary consistent units, including feet, or a height channel with
   units different from X and Y. If you have no point file, **File → Load test data** loads
   the built-in demonstration.
3. Wait for the grid, then choose **View → 2d from above** (3.1 **2d Contours**) or
   **View → 3d Surface**. **Alt+2** and **Alt+3** switch views. At a minimum turn on contours or
   a grid style. The first four measurements are rectangle corners and the fifth is a high
   interior point. The height values between them are estimates. Missing stretches of a grid
   or contours can be the intended result of leaving distant or one-sided nodes undefined.
4. To save the computed surface, use **File → Save the current grid → Save the grid in the
   QuikGrid format** (3.1 **File → Save grid to a file**). Type a name ending in `.qg`.
   To reopen it, use **File → Input a grid → Load a QuikGrid grid from file** (3.1
   **File → Load grid from file**). Ordinary metric grids saved by each version
   opened in the other version. Keep grids within the older release's dimensions when
   exchanging files with 3.1.

## File menu and input types

| Command in 5.4 | What it does |
| --- | --- |
| **Process command file** | Runs a plain text `.qcf` script. See the examples below. |
| **Input scattered data points → Metric** | Loads decimal X Y Z and optional comment. Spaces, commas or tabs separate fields. Blank lines are accepted. Select multiple files in the dialog with Shift or Ctrl to load them as one set. |
| **Input scattered data points → Lat/Lon** | Loads latitude first and longitude second in degrees and decimal minutes packed as `ddmm.mmmm` or `dddmm.mmmm`, with hemisphere letters such as `N4512.00 W07330.00 -2`. X in the grid is longitude, Y latitude. |
| **Input scattered data points → NOAA/NGS** | Reads latitude and longitude as separate degree, minute and decimal-second fields, followed by the value. |
| **Input scattered data points → NOAA/NOS** | Reads packed integer latitude and longitude in degrees, minutes and fractional seconds, then the value. The marine survey conventions can use positive west longitude. Check orientation against known points. This is **Input NOS data points** in 3.1. |
| **Input scattered data points → DCA** | Reads survey records starting with a point number, then easting, northing, height and optional description. DCA is also a direct File item in 3.1. |
| **Input scattered data points → DXF** | Reads DXF point data as input for a new grid. To see an exported drawing as geometry, open it in a DXF viewer. |
| **Input scattered data points → Submetrix** | Reads binary sonar survey `.sxp` point files. |
| **Load test data** | Loads the built-in tiny example for experimenting. |
| **Input a grid → QuikGrid / 1-Degree USGS DEM / ER Mapper** | Loads an existing surface. DEM means legacy 1-degree USGS DEM. The documented DEM import reduces display resolution and makes minimum-height interiors undefined to help outline water. ER Mapper needs a compatible `.ers` and its adjacent raster. |
| **Input outline data / Clear outline data** | Adds or removes lines over the map without recalculating the surface. Notes on the input format follow below. |
| **Save data points to a file** | Saves current measurements, with edits and comments, as metric or Lat/Lon text. Excluded or cropped-away points are omitted. The active input coordinate swap is reflected in the written order. |
| **Save the current grid / Export** | Writes the computed surface or drawing. See the output table below. |
| **Print / Exit** | Prints the current display through Windows or closes QuikGrid. Save anything you need before exiting. |

For fixed columns in 5.4, put `X`, `Y`, `Z` and optionally `C` on a header line
at the character positions where those fields start. For geographical columns use `LAT`
and `LON`. This overrides the free-form field positions. The fixed-width comment ends at
its first blank. In normal metric input everything after the three coordinates becomes a comment.
In 3.1 the metric reader accepts several triples on one line and expects whitespace-separated
numbers. An appended word in the test file caused it to stop with a read error on the following line.

An outline file is plain text. Two fields mean X Y and the line sits at the grid's minimum Z.
Three fields specify its own Z. Add a fourth field or trailing words to title that point on the
display. Enter a blank line, `# -b` or `nan nan` to start a separate stroke. Use signed decimal
degrees (west negative) for geographical outlines. Multiple chosen files also break the pen
between files. Start by loading the grid, then the outline. Clear an old outline before switching
to a region far away. The outline stays visible even if it would be behind the surface in 3D.

## Save and export

| Command | Output and how to open it |
| --- | --- |
| **Save grid in the QuikGrid format** | `.qg`, the numeric X and Y axes, heights and undefined nodes. This is the portable grid. Title, display options, raw points, outlines and extra layers are separate. |
| **Save grid as x,y,z triplets** | `.xyz`, one line per defined node by default. The output options in 5.4 can include undefined nodes with a chosen marker. **Input metric data points** reads these back as measurements and computes a new grid. Use `.qg` for a direct grid round trip. |
| **Save grid in the ER Mapper format** | A text `.ers` plus a binary raster with the same basename and no extension. Keep them together. QuikGrid 5.4 reads its own pair via **Input a grid → Load an ER Mapper raster file**. The 3.1 **Save grid in ER Mapper format** command writes a different registration header. The 3.1 menu has no ER Mapper import and 5.4 rejected the 3.1 pair. The export writes 0 for every node that is at the lowest input height (a minimum of −2 came out as 0 in both releases; in 5.4 a flat surface at 7 came out all zeros). The raster also assumes evenly spaced grid lines. Keep the `.qg` for the original values. |
| **Save grid in the Surfer GRD format** | 5.4 writes Surfer's text DSAA variant. Use Surfer or a DSAA reader to open it. Its undefined value defaults to `-99999` and can be changed under **Output Options**. |
| **Export a DXF file** | Unrotated 3D drawing from the enabled grid, contour lines, data points and outline. DXF layers separate them, and each contour elevation gets its own layer. The 3.1 command is **Generate a DXF file**. Titles, colours and the titles of outline points are not written. Open and zoom to extents in a DXF viewer. |
| **Export a DXF 3D Face file** | 5.4 writes triangles as DXF `3DFACE` entities. The file dialog uses `.3df`; use `.dxf` if the receiving application filters by that suffix. In a test with vertical factor 60 the `.3df` heights were unchanged, unlike VRML. On a flat surface (all heights equal) this export crashed the program under Wine. |
| **Export a VRML file** | 5.4 writes ASCII VRML 1.0 `.wrl` with a coloured surface if the coloured grid is selected. Axes and outlines can be included. Use a reader supporting VRML **1.0**. This export can shift the minimum Z to zero even with the vertical factor set to zero. A flat surface crashed this export too under Wine. |

DXF **Export a DXF file** uses `LINE` by default. Select **Use Polylines for DXF output**
for connected polylines, and **Never label DXF contour polylines** if you need uninterrupted
contours rather than gaps for label text. The display settings also affect whether measured
points and their text are included. DXF preserves XYZ coordinates without applying the screen
rotation, with no coordinate system declaration. DXF grid and contour colours are unavailable
from these export commands. A dense grid can make a large DXF or VRML file. In 5.4
**Triangulate VRML output** can be unchecked to save ordinary four-corner cells.

## View, window and inspection

- **View → with contours** toggles isolines independently of the surface style. Choose
  **with transparent grid** for a see-through wire surface, **with hidden surface grid** for
  a wire surface with the back hidden, or in 5.4 **with hidden coloured grid** for coloured
  cells. Toggle the selected grid style off for contours alone. **with data points** shows
  source measurements if the current grid was built from a point file.
- **View → Edit all view options** in 5.4 changes several things with one redraw. These
  include projection and visible features, contour labels and whether to keep contour lines
  visible in 3D, axes, colour legend, text size, manually positioned Z axis end labels, black
  and white, fast screen update, speed arrow size and volume difference. The Help gives a text size range of 60 to 200. Z label limits of zero and zero restore
  automatic labels. **Program status** reports the loaded data and grid. 3.1 has
  **with corner coordinates** and **black and white display** directly under **View**.
- **View → as latitude/longitude data** displays longitude and latitude in degrees and minutes
  instead of plain decimal numbers. It also affects the geographic mode used when writing
  files. **Check Lat/Lon XYZ saves before relying on them:** 5.4 wrote `N450 W7330 0` for
  45° 0′ N 73° 30′ W, without the zero padding of `N4500.00 W07330.00`, and its own Lat/Lon
  import then refused the file. Keep the original points, or save XYZ with this view off. Use the numeric longitude sign to check orientation, since the reopened western
  test grid showed a signed axis label ending in E. Input can reset the option, so check it after loading. In 5.4 a command-file
  Lat/Lon import followed by `View as LatLon on` wrote the `LatLonData` flag when saving a
  `.qg`. DXF uses decimal degrees.
- Click with the left button to zoom towards a spot. **Window → Fit to screen (unzoom)**
  (**Home**) clears zoom in 5.4. **Previous zoom** steps back, **Freeze zoom level (Pan)** turns
  clicks into repositioning at fixed scale, and **Negative zoom** turns clicks into zoom-out.
  **Page Up / Page Down** zoom around the centre and the arrow keys pan. The same operations
  are listed under **Window**, with left, right, up and down separately. In 3.1 the **Zoom**
  menu has **Unzoom** (Ctrl+U), **Freeze zoom level** (Ctrl+F), **Previous zoom** (Ctrl+P) and
  **Negative zoom** (Ctrl+N).
- In 3D, **Edit → Angle** sets **Above** (tilt), **About** (rotation around Z) and the
  perspective distance in multiples of the X span. In 5.4 a distance of zero gives an
  orthographic view. 3D scrollbars rotate the view. In 5.4 Shift+arrows rotate in 10° steps
  and Ctrl+arrows in 1° steps.
- Right-click a node or measurement while in 2D or transparent 3D. The dialog reports the
  nearest grid location or data point and the nearest contour *by elevation*. Switch off
  hidden surface in 3D if right-click does nothing. Edit a point's comment, Z or inclusion
  in generation, then use **OK**. Regenerating recalculates the grid from the measurements.
  You can also change a grid node's Z, subject to the grid's existing minimum.
  **Edit → Right mouse button options** in 5.4 selects the type of object and a shorter
  point-information dialog.
- **Window → Copy to clipboard as bitmap / metafile** in 5.4 transfers the picture for
  pasting into Windows applications. The bitmap excludes the window frame and menus.
  Metafile is vector artwork, with text support depending on the receiving application.
  3.1 uses **Edit → Copy to clipboard** (Ctrl+C) and supplies a metafile. Print and
  clipboard are picture routes separate from numerical grid saves.

## Edit and gridding options

| Setting | Effect |
| --- | --- |
| **Title** | Adds a heading to the picture. |
| **Colour of Features** (5.4) | Chooses individual drawing colours. The continuous colour mapping takes precedence for coloured contours. |
| **Colour Map** (5.4) | Sets the low, middle and high values. Default blending is blue, green and red. Leave the midpoint blank to calculate it, clamp values beyond the range to the endpoints, reverse the ramp, or choose a monochrome-to-white ramp. |
| **Contour Intervals and Labels** (5.4) | Sets distance between bold lines, the number of thin lines between them, label precision and separation, and coloured contours. A bold interval of zero gives thin lines only, with the count set by the thin-line field. Label visibility is also a View switch. In 3.1 **Contour Intervals** accepts either a count, or explicit start, increment and end. Changing the count lets the program work out the interval again. |
| **Angle** | Changes the viewpoint as above. |
| **Number of grid lines** (5.4) | Enters the number of X and Y lines, with spacing recalculated. |
| **Grid Line Coordinates** | Set start, increment and end for each axis. Preview the line count or let QuikGrid fill the fields from the whole input or the zoomed 2D view. In 3.1 this dialog also handles the dimensions. |
| **Grid Generation Options** | Changes sampling, search, edge handling and undefined node filling. In 3.1 **Automatic grid size ratio** is here. |
| **Output Options** (5.4) | Choose blank or tab separators, whether XYZ writes undefined nodes, the XYZ/GRD undefined value, DXF line or polyline output, DXF label suppression, points on elevation-based DXF layers, six or twelve significant digits for DXF and Z scaling of 3DFACE and VRML. Also controls VRML triangulation. |
| **Input Options** / **Data Input Options** | Choose point sampling and whether to ignore DCA zero heights. 5.4 adds background reading, skip bad or incomplete lines, old-style metric/NOS input, discard comments, swap X/Y, reverse Z, automatic ratio and maximum, rounded metric coordinates, and custom field positions. |
| **View Data Point Options** | Show marks, sequential numbers, XY, Z or comments. In 5.4 choose whether points are connected in input order and whether only points inside the grid show. |
| **Vertical Scale Factor** / **Surface z-ratio** | Sets the displayed Z range as a percentage of the X range. The documented default is 60%. Zero uses the input Z values at the same scale as X and Y. The 5.4 export switch applies this scaling to VRML (the 3DFACE heights stayed unscaled in a test). |
| **Right mouse button options** (5.4) | Selects what inspection shows. |
| **Zoom and Pan Options** (5.4) | Sets the step sizes for zoom (default 150%) and pan (default 10% of the view). |

In 5.4 free-form input field positions are counted from one. `2 1 3 4` exchanges X and
Y with comments at position four. Set the comment position to zero to discard comments.
NOAA/NGS has distinct position fields since its latitude and longitude each use three columns.
Automatic grid sizing is roughly the square root of point count times the ratio on each axis.
The “nice” coordinate option can round spacing and take the automatic grid beyond the nominal
maximum. Changes to input options apply to the next import. A **Set above as preference**
button, where offered, changes subsequent starts.

The help describes interpolation as an inverse-distance-squared average of the closest source
measurement in each of eight surrounding sectors. A node can be undefined even inside the
rectangle. **Distance cutoff** and **Edge sensitivity** use percentages of an estimate
of the average point spacing. Distance limits the search. Edge sensitivity checks for four or
more consecutive empty sectors when the nearest point is beyond its threshold.
**Scan bandwidth cutoff** also limits the search when further candidates add too little weight.
A larger distance can fill gaps and slow generation. The five-point example has 19 valid nodes
on a 5 × 5 grid with distance 900 and edge 5. Distance 12 with the same other settings
leaves only the five exact hits. **Set undefined grid loc'ns to** assigns a value while
generating. Filling gaps changes the surface. Contouring an interpolated grid can give
isolines that pass on the unexpected side of a real measurement.

In **Grid Generation Options**, sampling every nth point during generation keeps the original
measurements available. Sampling in **Input Options** discards the other records before they
are loaded. For a large set, turn off automatic generation, load all the measurements, generate
a coarse grid with sampling, zoom into the area of interest in 2D, set the grid to that area,
then generate with sampling set back to 1. The progress dialog reports whether it is sorting
or generating and the average search width and shells. Cancelling generation can leave a
partial grid. The 5.4 help lists 8,000 × 8,000 grid lines and 1,000 contours as limits.
Point capacity depends on memory.

## Grid and Function menus in 5.4

- **Grid full dataset** returns the gridding extent to the loaded measurements.
  **Grid 2d view** recomputes a grid for the zoomed 2D area. **Crop 2d view** instead takes a
  subset of the existing grid and discards points outside it. Reopen the original to undo a crop.
- **Set colour map to grid extents** resets the ramp from the current elevation range.
  **Full resolution** (*), **Increase resolution** (+), **Decrease resolution** (−) and
  **Automatic grid resolution** (Ctrl+A) adjust how many grid lines are drawn. Automatic
  resolution shows progressively more grid lines as you zoom in.
- **Lock current grid as template** reuses the same axes for the next point file in this
  session. **Save current grid as default template** also loads it on future starts.
  **Stop loading default template** turns off the saved startup layout.
- **Generate grid automatically** controls whether changes trigger gridding. **Generate grid now!**
  runs it on demand. These two commands are in **File** in 3.1.
- **Function → Copy grid to speed / direction / colour layer and lock template** keeps the
  current Z array in the chosen auxiliary layer and fixes the shared coordinates. For wind,
  load and copy the speed data, load and copy the directions in degrees (0 north, arrows show
  the direction wind comes from), and optionally load another set such as pressure. View the
  arrows in 2D and adjust their size in the view options. Unlocking the template removes the
  auxiliary layers.
- To compare two surfaces, load the first, copy to the **colour layer**, and load the second
  on the locked template. With the coloured grid shown, the new heights determine the shape
  and the first grid supplies colour wherever both grids are defined. **Colour layer =
  colour layer − grid** changes the colours to differences. **Volume difference** gives
  positive, negative and total differences. The help says this subtraction leaves the
  preceding volume totals in place. Unlock to return to the current grid's colour map.
- **Set minimum / maximum grid z to undefined leaving a border** removes flat extreme
  interiors while keeping extreme nodes next to different heights. **Set undefined grid
  intersections to minimum / maximum z** fills the existing gaps with that height.
  Save a new grid name if you want to keep the input surface as well.

## Automating 5.4

Use one command per line in a `.qcf` and open it with **Process command file** or pass it as
the sole argument to `quikgrid.exe`. Commands are case-insensitive and can use the program's
Canadian **Colour** or **Color**. Use absolute paths to avoid inheriting the last dialog's
directory. For example, with the five-point file saved as `C:\terrain\rise.xyz`:

```text
Edit Grid Template 10 5 30 20 3.75 35
Edit Grid Generation Distance 900
Edit Grid Generation Edge 5
File Input Metric C:\terrain\rise.xyz
Edit Contour Lines 2 1 1
View with Hidden Coloured Grid
File Save Grid QuikGrid file C:\terrain\rise.qg
```

The template numbers are X start, step, end, then Y start, step, end. **Contour Lines**
takes the bold interval, thin lines per interval and precision. A separate command such as
`Contour 6 BOLD LABEL "High" COLOUR 255 0 0` defines an individual contour at any
elevation. Give one such command per level. The ordinary interval dialog cannot edit these
custom levels.

The Help's command list covers metric, Lat/Lon and Submetrix imports, native grid and outline
loading, clearing the outline, QG and GRD saves, DXF, 3DFACE and VRML exports, and **File Exit**.
It also documents switching 2D/3D and view features, setting angle, colour map, input sample
and field positions, edge and distance parameters, title, vertical scale and layer operations.
**Window Size** sets the window size, **Margin** sets the drawing margin in pixels,
**Restricted Menu** leaves only View and Window, and **Window Copy to clipboard as bitmap and
Exit** (or **metafile**) returns a picture to a calling application. Blank script lines are
allowed. Loading/gridding from a script may keep the program busy until the operation finishes.

With two command-line arguments, for example `quikgrid.exe rise.xyz rise.qg`, QuikGrid
reads the input, makes the requested export and exits. A single input argument normally
opens a view. Documented input associations include `.qcf` (older `.cmd`), `.qg`, `.dem`,
`.dca`, `.dxf`/`.3df`, `.ll`, `.nos`, `.out` and `.xyz`. An unrecognised input
suffix is treated as metric text. Output suffixes select `.qg`, `.ers`, `.dxf`, `.3df`,
`.xyz`, `.grd` or `.wrl`. An unrecognised output suffix gives XYZ. These associations
also apply to dragging a file onto the program icon. If a format is ambiguous, explicitly
choose its import command from File.

Some things to know about 5.4:

- `quikgrid.exe points.xyz out.ers` (or `out.xyz`) wrote the file and exited. With a `.qg` as the input, QuikGrid only opened it and wrote nothing.
- In a command file write `File Input LatLon`; `File Input Lat/Lon` gave **Invalid command encountered**.
- `Edit Grid Template` needs at least 3 grid lines on each axis (**Number of grid lines is too large or less than 3**). A 3 × 3 grid saved and exported, but QuikGrid drew only its axes; 4 × 4 drew normally.
- Give `Edit Contour Lines` a label precision above 0: with 0 the labels read like `1e+01`. The quotes of `BOLD LABEL "High"` show on the label and go into the DXF text.
- There is no command for saving ER Mapper or XYZ; use the File menu.
