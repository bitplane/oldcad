# Test drawings from Elite Software Drawing Board 6.01.195 (2011 demo)

Made by us in the program (Elite Software Development, Bryan, Texas; drawing control MetaDraw by Bennet-Tec). Page Letter, portrait, scale 1/4" = 1'-0" (from the 8.5 x 11 quarter-scale template, its border deleted), units feet and inches. Coordinates are x right, y down from the page's top left corner. Every `.dbp` except `imported-dxf` and `blank` was opened again after a restart and looked as drawn; `pictures/NAME.png` shows it then.

Most drawings have `.dbp` (own format), `.wmf`, `.emf`, `.mdp` (MetaDraw). The box used by the basic shapes is (5,10) to (15,15) feet, 10 x 5.

| name | exactly what is in it |
|---|---|
| blank | nothing |
| line | one line (5,10) to (15,10). Also `.bmp` (gzipped, 11 MB unpacked) and `.dxf` |
| line-uncompressed | the same line, saved with "Compress drawing file when saving" off: the `.dbp` is a bare MDRP file. `.dbp` only |
| rectangle, rounded-rectangle, ellipse | one shape filling the box; white fill, black solid line, width 0 |
| arc, pie, chord | dragged over the box: a quarter of an ellipse, centre (5,15), radii 10 and 5 |
| bezier | four control points on a straight diagonal of the box (it was dragged, so it looks like a line) |
| polyline, polygon | three points, not snapped to the grid, about (5,10), (15,10), (10,15). polyline: order (5,10) (10,15) (15,10), open. polygon: (5,10) (15,10) (10,15), closed |
| dimline | dimension line (5,10) to (15,10), text 10'-0" |
| text | the text `TEST` at about (5,11.8), Arial, size 53.3 as the program reports it. Very small on screen |
| rectangle-line-red | rectangle, line colour red. Pair with rectangle |
| rectangle-fill-green | rectangle, fill colour bright green. Pair |
| rectangle-dashed | rectangle, Line Style "Dash". Pair |
| rectangle-width3 | rectangle, Line Width 3. Pair (looks the same on screen) |
| line-on-layer | the line, on layer "Floor Plan" instead of (None). Pair with line |
| pie-rotated | pie, then Format > Rotate Right. Pair with pie. The properties panel still says width 10, height 5 |
| group | a rectangle (5,10)-(15,15) and an ellipse about (17,10)-(27,15), then Format > Group |
| two-sheets | line on sheet "Default", rectangle about (5,20)-(15,25) on a second sheet "Upper floor" (current; the other sheet shows grey) |
| all | line, rectangle, rounded rectangle, ellipse, arc, pie, chord, bezier, polyline, polygon, one empty text, dimension line, the text `TEST TEXT 123` or part of it (not checked which). Also `.dxf` |
| imported-dxf | `hand-written-input.dxf` (ours, typed by hand: a LINE (0,0)-(100,50) and a CIRCLE at (50,50) radius 20) imported with units Inches. It came in much larger than expected and mostly off the page; the picture is from right after import |

## The DXF files hold no objects
`line.dxf`, `all.dxf` (AutoCAD 14), `all-r10.dxf` (AutoCAD 10) and `imported-dxf-export.dxf` have an empty ENTITIES section. So did every single shape above, and `all` with everything selected. Only `hand-written-input.dxf` has entities, and the program did not write it.

`line.bmp.gz`: the line drawing exported by the program as BMP, compressed by us with gzip.
