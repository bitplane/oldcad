# Original MaxonCAD drawings

Saved in MaxonCAD 2.5. The `.mcdraw` files use the **MaxonCAD 2.0**
button, `.v1` and `angle-v1` use **MaxonCAD 1.x**, and `.dxf` uses
**DXF-Format**. The names and the short drawing labels are the only
user-entered strings. Coordinates below use millimetres, with Y up.

| Drawing | Contents |
|---|---|
| `empty` | A new 1:1 drawing with no objects. |
| `line` | One line, (10, −22) to (42, −22), entered in the number fields. |
| `slope` | One line, (10, −22) to (42, −11), entered in the number fields. Compared with `line`, the only geometry change is the end Y coordinate. Both drawings were named when created, so the layer names also differ. |
| `angle` | Two disconnected lines. The first runs from (33.338, −111.919) to (142.478, −111.919). The second runs from (142.478, −42.069) to (88.900, −22.225). |

The `angle` editions were all opened in MaxonCAD after a fresh boot.
They showed both lines with the same orientation.

## Additional fixtures

| Drawing | Contents |
|---|---|
| `curve` | One circle at (40.481, −30.163), radius 19.844. An arc at (90.091, −59.531), radius 25.797, angles 0 and π/2. An arc at (70.490, −97.593), radius 21.248, angles 5.9384 and 9.2387 radians. An ellipse at (153.591, −31.750), radii 23.018 and 21.431. A turned ellipse at (147.638, −102.394), radii 19.843 and 15.081, angle 0.40489 radians. |
| `outline` | Rectangle with corners (28.575, −26.194) and (76.200, −63.500), a turned regular six-sided polygon, and an open chain with three segments. |
| `strokes` | Four parallel lines, X from 33.338 to 169.466. At Y −26.194 the default pen, at −43.656 the changed colour, at −61.119 also the changed pattern, and at −78.581 also the changed width. |
| `layers` | Layer `layers` has a horizontal line from (38.497, −39.688) to (155.575, −39.688). Layer `detail` has a sloping line from (46.434, −63.500) to (135.731, −84.931) and text `Plate A` at (50.403, −105.569), height 3.500. |
| `plate` | Rectangular plate with corners (36.909, −30.163) and (153.591, −107.156). Circles at (68.263, −66.675), radius 11.906, and (123.428, −73.819), radius 14.685. The horizontal dimension displays `117` and the radius dimension displays `R15`. |
| `hatch` | Rectangle with corners (35.719, −24.606) and (167.481, −107.950), with 51 clipped diagonal hatch strokes. |
| `bracket` | Six-segment stepped outline. The vertices in draw order are (45.244, −28.575), (164.703, −28.575), (164.703, −75.406), (119.063, −75.406), (119.063, −116.681) and (45.244, −116.681). Circles at (73.819, −53.181) and (132.159, −50.006) have radii 9.922 and 7.541. |
| `parts.mclib` | One symbol named `pad`, a rectangle with local corners (0, 0) and (55.166, −39.688). |
| `angle.eps` | The same two lines as page output. |
| `output/angle.iff`, `output/angle.tif` | The same page as two 595 × 842 pixel, 72 DPI raster exports. Each raster decodes to 249 set pixels. |
| `placed` | Two instances of `pad` at (57.944, −38.894) and (125.016, −76.200), with the default orientation. The binary drawings reference `parts.mclib` by filename. DXF expands both instances into eight lines. |

The `outline` hexagon has vertices (152.489, −30.879),
(134.682, −14.477), (111.574, −21.698), (106.273, −45.321),
(124.080, −61.723) and (147.188, −54.502). The open chain follows
(35.322, −95.250), (74.613, −84.931), (68.263, −122.238) and
(96.044, −124.619).

An EPS and a raw PostScript page export accompany each drawing. They use the drawing’s
default scale and A4 page. The empty test contains the page setup only.

`marks` contains three points, one freehand line and one elliptical
arc. The points are a dot at (35.719, −30.163), a cross at
(54.769, −34.131) and a circle mark at (72.231, −39.688). The
freehand line starts at (40.481, −86.519) and has fourteen stored
steps. The arc is centred at (147.638, −64.294), with radii 24.209 and
22.225 and angles 0 and π/2. The 1.x and DXF copies omit the point
marks. DXF stores the two curves as polylines.

Every drawing also has a `.hpgl` plot stream made through the Plotter
dialog. Its page uses the default landscape paper size and 0.025 mm
plot step. `parts.v1lib` is the older library export of the same
rectangular symbol.

The `pictures` directory has a view of each native, legacy and DXF
drawing after reopening, named for the file shown.
`pictures/parts.v1lib.png` shows a placement from the legacy library.

## Construction, annotation and editing fixtures

These drawings were made in the full MaxonCAD 2.5 release. The coordinates
below are millimetres. A curved feature has its centre and radius listed
first. Its angle limits, where listed, are in radians.

| Drawing | Contents |
|---|---|
| `wall-before` | Four independent lines from **Neue Doppellinie**. The capped strip is 10.000 mm wide, with x limits 32.544 and 160.734 and y limits −48.100 and −38.100. |
| `wall-opening` | The same strip after **Ausbruch zeichnen** with D set to 18. The two jamb lines are at x 96.721–96.722 and 114.720–114.721. Each of the two long edges becomes two line segments. Both end caps remain. The 0.001 mm differences across each jamb occur in the saved file. |
| `corners-before` | Two independent right angles made from four lines. The left one runs from (37.306, −65.881) through (92.075, −65.881) to (92.075, −23.019). The right one runs from (112.316, −65.881) through (165.497, −65.881) to (165.497, −23.019). |
| `corners` | The same two corners after editing. The left uses **Element runden > zwei Elemente**, with a 10.000 mm fillet at (82.075, −55.881), from about 4.7123 to 6.2833. The right uses **Linie fasen > zwei Linien**, with a 2.000 mm setback on each leg. Its chamfer runs from (163.497, −65.881) to (165.497, −63.881). |
| `construction` | A midpoint-defined line from (32.148, −30.956) to (72.628, −30.956), a three-point circle at (136.574, −38.755) with radius 17.643, and two arcs. A line from (174.625, −45.244) uses the centre snap to end at the circle centre. A diagonal line from (111.919, −141.288) uses the intersection snap to end at (61.119, −125.413), the intersection of two other orthogonal lines. |
| `annotation` | Two sloping lines meet at (100.806, −42.069). A parallel dimension displays `72` and an angular dimension displays `122.41°`. There is one standalone straight dimension line, one standalone curved dimension line, an arrow leader, a dot leader and three labels `LEFT`, `CENTRE` and `RIGHT` entered with their respective alignments. The three labels use 3.500 mm text height. |
| `arrays` | The original two-line corner is (39.688, −31.750) → (50.006, −19.844) → (50.006, −31.750). **mehrfach kopieren > Verschieben** generates three additional corners at horizontal increments of 35.321 mm. |
| `combined` | **Zeichnung hinzuladen** adds the four lines of `wall-before` on the second, imported layer `wall`. The original layer `combined` holds one circle centred at (131.366, −76.994), radius 19.050, and remains active. |
| `cut-lines` | Two independent editing examples. The upper horizontal was split at (81.359, −31.750) using **Trennelement**. Its two pieces run from x 37.703 to 81.359 and 81.359 to 170.259. The lower horizontal was trimmed against its crossing line using **ein Element** and now runs from (37.703, −85.725) to (109.934, −85.725). Both vertical cutters remain. |

The arcs in `construction` use **2 Punkte | Mitte** and **3 Punkte**.
The former is centred at (131.567, −97.827) with radius 20.833 and
angles 0.0094 and 1.5804. The latter is centred at (59.949, −76.200)
with radius 17.501 and angles 3.1870 and 6.0544. The horizontal
reference line runs from (35.322, −125.413) to (84.138, −125.413).
The vertical reference line runs from (61.119, −107.156) to
(61.119, −144.463).

The finishing settings in `annotation` are stored in group or stroke
records. The angle dimension is a group containing two extension lines,
a curved dimension line and its text. The freestanding curved
dimension line has the same native `MARC` tag. The two leaders use
`MLIN` records with different end-style fields. The legacy annotation
file reaches an undecoded record in the workshop reader. MaxonCAD
reopens it with the angular annotation and arc visible.

Every drawing in this table includes the three drawing formats, EPS, raw
PostScript, HP-GL, and the 72 DPI IFF and TIFF pages in `output/`.
The raster exports use **mittiger Ausschnitt** to centre the page region.
The native, 1.x and DXF files were reopened in fresh MaxonCAD sessions.
The corresponding views are in `pictures/`, named for the file shown.
The EPS and PostScript pictures are Ghostscript renders, the HP-GL
pictures show the pen strokes traced from the plot commands, and the
IFF and TIFF pictures show the decoded bitmaps. These five are page
output formats. The image files omit the CAD geometry needed to edit a
drawing.

## bunkhouse (drawn for the film)

`bunkhouse.mcdraw` (2.0), `bunkhouse.v1` (1.x), `bunkhouse.dxf`, `bunkhouse.eps` where present, and our own library `Pickers.mclib` (one symbol, Kiste). Scale 1:50, millimetres. Room 7200 x 4800 inside with 200 walls (Doppellinie), a 900 door opening with the Türe symbol, a 1200 window opening with one line; layer Furniture with five Bett symbols (needs `Innenarch.mclib` from the program's BIB drawer), one chest drawn as a rectangle 800 x 400 and four Kiste placements, a table and two benches as rectangles, and dimensions 7200, 4800, 1050. Wall and dimension points were typed; furniture was placed by mouse, so it is within a few tens of mm of round figures. Picture `pictures/bunkhouse.mcdraw.png` is the 2.0 file loaded again; the other formats were not reopened.
