# CNC-Trailblazer 3 finer test drawings

CNC-CAD-CAM Package 3 (August 1995) by Brian Pfaffl, Northland Multisoft. 49 drawings made in Trailblazer by typing positions and clicking route points, in DOSBox-X. Numbers are unitless drawing units; window X and Y -5…5 unless the row says otherwise, output setup `X Y I J`, diameter flag 0, start word G20, 5 places unless the row says otherwise.

Every `.SRC` (`TOOL12`: `.S12`) was opened again after a restart. `pictures/NAME.png` is that screen (the program does not show the file name on it; the script typed the name, and the picture was compared with the screen at save time); `pictures/NAME-cnc.png`, where present, is the generated code in CNC-Transedit (`-at01`, `-at12`: a tool block).

Each drawing has: `.SRC` the editable source; `.CNC` the combined program; `.@01` the tool block, only where there is a plotted path. A drawing with no path has a `.CNC` of just `M00` and `%`.

`settings/*.DAT` are the `CODE.DAT` output setups: default, 3places, diameter, g21, axes-xz. The `.SRC` does not contain them (`DIAG`, `DIAG3`, `DIAGDIA` sources are identical).

"Path" is the plotted route, stored after `PLOT`. Construction lines are infinite.

| Name | Contents | Pair / what differs | Picture | Reopened |
|---|---|---|---|---|
| VLINE1 | V line X=1 | base | source cnc | yes |
| VLINE2 | V line X=-2 | VLINE1: X | source | yes |
| HLINE1 | H line Y=1 | VLINE1: type | source | yes |
| CIRC1 | circle (0,0) r2 | base | source | yes |
| CIRC2 | circle (0,0) r3 | CIRC1: radius | source | yes |
| CIRC3 | circle (1,-2) r3 | CIRC2: centre | source | yes |
| ANG30 | angled line through (0,0), 30° | base | source | yes |
| ANG120 | through (0,0), 120° | ANG30: angle | source | yes |
| ANGNEG | through (1,1), -45° | ANG30: point, sign | source | yes |
| PARH1 | H 0; parallel to it at +2 (stored as ANGLE through (0,2), 0°) | base | source | yes |
| PARH2 | H 0; parallel at -2 | PARH1: sign | source | yes |
| PARA1 | 30° line through (0,0); parallel at +1 (ANGLE through (-0.5,0.866)) | PARH1: angled reference | source | yes |
| TCC1 | circles (-2,0) r1 and (2,0) r1; tangent picked at (-2,1), (2,1): ANGLE through (2,1), 0° | base | source | yes |
| TCC2 | same circles; tangent picked at (-2,1), (2,-1): ANGLE through (0,0), -30° | TCC1: second pick | source | yes |
| TCA1 | circle (0,0) r2; line from it at contact 90°, line angle 0° | base | source | yes |
| TCA2 | contact 45°, line angle -45° | TCA1: both angles | source | yes |
| CAC1 | circle (0,0) r2; circle at 0° of it, radius 1 (at (3,0)) | base | source | yes |
| CAC2 | radius typed -1 (at (1,0), inside) | CAC1: sign | source | yes |
| RLL1 | V 0, H 0; radius 1 between them: circle (1,1) | — | source | yes |
| RCC1 | circles (-2,0) r1, (2,0) r1; radius 3 between them: circle (0,-3.4641) | — | source | yes |
| DELH | V 1 and H 1 entered, then V 1 deleted: only H 1 (name is a misnomer) | HLINE1: has had a deletion | source | yes |
| SEG1 | V 0, H 0, V 2; path (0,0)→(2,0) | base | source cnc at01 | yes |
| SEG2 | V 0, H 0, H 2; path (0,0)→(0,2) | SEG1: direction | source cnc | yes |
| SEG3 | V 0, H 0, V -2; path (0,0)→(-2,0) | SEG1: sign | source cnc | yes |
| CODE1 | SEG1 plus added word F100 on point 1 | SEG1: code | source cnc | yes |
| CODEMAX | SEG1 plus ABCDEFGHIJKLMNOP typed on point 1 (12 kept) | CODE1: length | source cnc | yes |
| TOOL12 | SEG1 saved as tool 12 (.S12, .@12, block N12, no start word G20) | SEG1: tool | source cnc at12 | yes |
| SEGMM | SEG1 with start word G21 | SEG1: CNC only | source cnc | yes |
| SEGDIA | SEG1 with diameter flag 1: CNC end X0.0 Y2.0 | SEG1: CNC only | source cnc | yes |
| SEGZ | SEG2 with second axis named Z | SEG2: CNC only | source cnc | yes |
| DIAG | V 0, H 0, V 2, 30° line; path (0,0)→(2,1.1547), 5 places | base | source cnc | yes |
| DIAG3 | same, 3 places (Y1.155) | DIAG: CNC only | source cnc | yes |
| DIAGDIA | same, diameter flag 1 (X2.3094 Y2.0) | DIAG: CNC only | source cnc | yes |
| MBASE | V 0, H 0, circle r2; path (0,0)→(2,0)→(0,2)→(0,0), the middle move a straight chord (G01) | base | source cnc | yes |
| MARC | same, but (2,0) picked on the circle: G02 the long way (270°) to (0,2) | MBASE: arc | source cnc at01 | yes |
| MARCCW | counterclockwise selected: G03 quarter arc (90°) | MARC: direction | source cnc | yes |
| MIRX | MARC mirrored in X: (-2,0), G03 to (0,2) | MARC: mirror X | source cnc | yes |
| MIRY | MARC mirrored in Y: (2,0), G03 to (0,-2) | MARC: mirror Y | source cnc | yes |
| SWAPXY | MARC with X and Y exchanged: (0,2), G03 to (2,0) | MARC: swap | source cnc | yes |
| MARCBACK | MARC mirrored in X twice | MARC: one flag byte | source cnc | yes |
| WINDOW | V 1; window X -2…12, Y -1…6 | VLINE1: window | source | yes |
| BIG | window ±2000; V 1234.5, H -999.125, circle (0,0) r1500 | large numbers | source cnc | yes |
| BIGP | window ±2000; V 0, H 0, V 1500, H 1200; path (0,0)→(1500,0)→(1500,1200). Plot rows are longer than usual | BIG: values ≥1000 in plot rows | source cnc | yes |
| SMALL | V 0.123456789, H -0.000012, circle r0.001 (too small to see), circle (1.5,-1.25) r2.75 | small numbers | source cnc | yes |
| ARC2 | V 0, H 0, circles (-1,0) r2 and (1,0) r2; path (0,0)→(1,0)→G03→(0,1.73205)→straight→(-1,0)→(0,0), counterclockwise selected | two-circle point: both circle groups filled | source cnc | yes |
| FILLET | V 0, H 0, V 4, H 3, radius 1 in the corner (circle (3,2)); path (0,0)→(4,0)→(4,2)→G02 (270°)→(3,3)→(0,3)→(0,0) | base | source cnc | yes |
| FILLETCC | same with counterclockwise selected: G03 quarter arc, a proper rounded corner | FILLET: direction | source cnc | yes |
| ALL | V 0, H 0, V -3, H 3, circle (2,-2) r1, 45° line through (-4,-4), parallel to V -3 at -1 (X=-4); path round the square (0,0),(-3,0),(-3,3),(0,3) | a bit of everything | source cnc | yes |
| MANY | 100 V lines and 100 H lines at -4.95, -4.85 … 4.95; 20 circles r0.5 at X -4,-2,0,2,4 and Y -3,-1,1,3; 220 records | many objects | source cnc | yes |

Some pictures are the same on purpose: `DELH` and `HLINE1` (both only H 1); `SEG1`, `CODE1`, `CODEMAX`, `SEGMM`, `SEGDIA`, `TOOL12` (they differ in code or setup only), `SEG2` and `SEGZ`; `DIAG`, `DIAG3`, `DIAGDIA`; `MARC`, `MARCBACK`, `SWAPXY` (the swapped three-quarter arc covers the same pixels).

## Not here

- Text, dimensions, layers, colours, line styles, hatching, symbols and 3D: Trailblazer has none.
- An empty drawing: saving one says `File not found` and writes nothing.
- The circle-and-line tangent tool: registered version only.
- Zoom: a view setting, not tried as a saved property. Printer output: no printer was set up. Trailblazer has no DXF or plot-file export.
- Two tools in one program: see `../FEEDBOX.*`.
- Values of 10000 and more.

## Reading

`../../read_src.py` reads all 49 sources; geometry, window, path ends and added words agree with the typed values, and the 77 path rows agree with the `.CNC` files. Format notes: `../../format.md`.
