# Test drawings made in FelixCAD 3.1b evaluation (Felix Computer Aided Technologies GmbH, Berlin, 1997)

Drawn by us on 29 December 2026 in an empty new drawing (inch defaults, layer 0, unless said). Each `NAME.flx` (FLX 3.0) has `NAME.dxf` (R12, written by FelixCAD from that drawing); the last three rows also have an R14 DWG. `screenshots/FILE.png` shows each file opened again after a restart; the black area is the drawing, about 0 to 13.6 units across.

| Name | Exactly what is in it |
|---|---|
| line | LINE (1,1)-(5,3) |
| line-end54 | LINE (1,1)-(5,4). Pair with line |
| line-3d | LINE (1,1,0)-(5,3,2). Pair with line |
| line-layer-walls | as line, on layer WALLS (made in Layer Manager). Pair with line |
| line-color-red | as line, entity colour 1 (red) |
| line-thick | as line, thickness (Z extrusion) 1.5 |
| linetype | LINE (1,1)-(8,3), linetype DASHDOT from APPLIC\INCH.LIN (all seven linetypes of that file are loaded) |
| circle-r2, circle-r3 | CIRCLE centre (5,4), radius 2 and 3 |
| arc | ARC through (3,3), (5,5), (7,3): centre (5,3), radius 2, 0 to 180 degrees |
| rectangle | RECTANGLE (2,2)-(7,5); a closed polyline |
| ngon6 | NGON, 6 sides, side from (4,3) to (6,3); closed polyline |
| ellipse | ELLIPSE centre (5,4), first axis point (8,4), second (5,6); written as a closed polyline |
| polyline | POLYLINE (2,2) (6,2) (6,5), open |
| polyline-closed | the same, closed with C. Pair with polyline |
| polyline-arc | POLYLINE (2,2) (5,2), then Arc option to (5,5) (bulge 1.0; a bulge of 0.414214 is also on the last vertex) |
| chain | CHAIN (2,2) (6,2) (6,5); DXF has a polyline |
| point | POINT (3,3) |
| ring | RING inner diameter 1, outer 2, centre (5,4); polyline with width 0.5 |
| face2d | 2DFACE corners in the order (2,2) (6,2) (2,5) (6,5): a filled rectangle; DXF SOLID |
| face3d | 3DFACE (2,2,0) (6,2,1) (6,5,2) (2,5,3) |
| poly3d | POLY3D (2,2,0) (6,2,1) (6,5,2) |
| text-h02, text-h05 | TEXT "Test 123" at (2,3), bottom left, style STANDARD, height 0.2 and 0.5 |
| text-rot45 | as text-h05, angle 45 degrees |
| hatch-a0, hatch-a45 | RECTANGLE (2,2)-(7,5) hatched ANSI31, factor 1, associative, angle 0 and 45; DXF has the hatch as an INSERT of a block |
| dim-hor | DIMHOR from (2,3) to (7,3), dimension line through (4,5), text 5.00 |
| dim-ver | DIMVER from (2,2) to (2,6), through (4,4), text 4.00 |
| dim-ali | DIMALI from (2,2) to (6,5), through (3,5), text 5.00 |
| part-insert | part MARK (circle centre (3,3) radius 1 and line (2,3)-(4,3), base (3,3)) and one insert of it at (3,3); the defining objects were removed |
| att-insert | rectangle (1,1)-(3,2) with an attribute definition (name PARTNO, request "Part number?", value 100, height 0.2, at (1.2,1.3)) made into part TAG (base (1,1)) and one insert of it at (2,4) with attribute value 100. Also `att-insert.wmf` (WMFOUT, Extents) and `att-insert.bmp` (BMPOUT, Extents, 138x68 pixels, the offered size); the last two were not reopened |
| spline | POLYLINE (2,2) (4,5) (6,2) (8,5) (10,2), then SPLINE with 8 segments (B-spline). Also `spline-r14.dwg` (saved as AutoCAD R14) |
| poly-wide | POLYLINE from (2,2) to (8,2) to (8,5), width 0.3 at start and end. Also `poly-wide-r14.dwg` |
| viewport | LINE (1,1)-(5,3) and CIRCLE centre (6,4) radius 1.5 in model space; then layout mode with one viewport from (1,1) to (8,7); saved in layout mode, and all three files reopen in layout mode. Also `viewport-r14.dwg` |

## One larger drawing in every Save As format
`all-flx30.flx`, `all-flx21.flx`, `all-r12.dwg`, `all-r13.dwg`, `all-r14.dwg`, `all.dxf`: line (1,1)-(4,3); circle (6,4) r1.5; arc (8,1) (9,2) (10,1); hexagon side (2,6)-(3,6); rectangle (4,6)-(6,8) hatched ANSI31; ellipse centre (8,6), points (10,6) and (9,7); trapezoid at (2,4), insertion angle 2, first diameter 1, length 1, second 0; chain (10,2) (11,2) (11,3) closed; polyline (11,5) (12,5) then arc to (12,7); point (1,8); 2DFACE (7,7) (8,7) (8,8) (7,8), which draws as a bow tie; rings at (12.5,1) with inner/outer 0.50/1.00 and at (12.5,3) with 0.4/0.8; text "Test 123" height 0.2 at (1,0.3); horizontal dimension (4,6)-(6,6); radius dimension on the circle (R1.50).

## Note
Every FLX holds the paths `C:\T\NAME` (the folder used) and `C:\FELIX31\...`; no names or accounts.

## The water wheel from the film

Drawn by us on 30 December 2026. Inches. A 48 inch rim (circles of radius 24 and 20 about 0,0), hub radius 5, a 3 inch square axle, six spokes 3 inches wide (two lines each), and twelve inserts of the part PADDLE (1.5 x 5 inches, outer end at radius 29; the part was first 6 inches long and then redefined), all yellow with thickness 10. Below, a cyan rectangle (-36,-31)-(36,-26) with a level-line hatch for water. Green dimensions (DIMTYPE scale 14): 58.00, R24.00, 2.00. White text: `WATER WHEEL`, `12 PADDLES 5 PROUD`, `6 SPOKES 3 WIDE`.

| File | Written as |
|---|---|
| waterwheel.flx | FLX 3.0, the save made in the film |
| waterwheel-flx21.flx | FLX 2.1 |
| waterwheel-r12.dwg, -r13.dwg, -r14.dwg | AutoCAD R12, R13, R14 |
| waterwheel.dxf | DXF (AC1009) |

Each was opened again after a restart; `screenshots/FILE.png` is that picture.
