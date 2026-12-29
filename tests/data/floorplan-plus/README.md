# FloorPlan Plus test drawings

Drawn by us in FloorPlan Plus for Windows 2.0 (IMSI, 1995) and, for `OLD*`, Floorplan Plus for Windows 1.0e
(ComputerEasy International, 1992; product development manager Jerry Foster). Windows 3.1. Default styles, U.S. units,
building level 1. Every `.FP2`/`.FPW` was opened again after a restart; its picture is in `reopened/`.
2.0 pictures are zoomed out once after opening; 1992 pictures twice.

Each 2.0 drawing has a `.DXF` of the same name (File > Export > DXF, all layers). The DXF is in inches. Its x runs from 0 to the
right and its y from 0 downwards (all y values are zero or negative), although the header gives positive
extents. Sizes below are the extents.

| Name | Exactly what is in it |
|---|---|
| LINE | one line, horizontal, 204" (17'), colour bright blue |
| LINERED | as LINE, colour red (the only difference) |
| RECT | one rectangle 204" x 108" (closed, 4 points), bright blue |
| POLY | one regular polygon, 5 sides (the default) |
| POLY6 | one regular polygon, 6 sides; centre and clicked radius as POLY |
| ARC | one quarter arc, radius 108" (11 points) |
| CIRCLE | one circle, diameter 144" (stored as 32 points) |
| ELLIPSE | one ellipse 216" x 96" (32 points) |
| FILL | one filled shape, rectangle 204" x 108", solid fill |
| AREA | one area, triangle 204" wide x 156" high, style "Carpeting" |
| FREEHAND | one freehand stroke, 10 points |
| WIRE | one wire/pipe run, style "PVC Pipe", 204" across and 60" down |
| FLOOR | one floor, 204" x 108", style "Cement slab" |
| STAIR | one straight staircase, 204" x 36", default settings, no railing chosen |
| SPIRAL | one spiral staircase, diameter 120", default settings, bottom step at 0 degrees, top at 90 |
| RAIL | one railing 204" long, style "Standard Railing" |
| TEXT | the text `SAMPLE TEXT`, horizontal, Arial |
| TEXTVERT | the same text, reading upwards |
| DIMEN | one dimension line reading 17' |
| WALL | one wall 17' long, "Exterior, 6\" thick, 16\" centers", with its automatic dimension line (17') |
| WALLNODM | the same wall without a dimension (auto wall dimensioning off) |
| WALLCORN | two such walls meeting in a corner: 17' across and about 13' down; no dimensions |
| WALLDOOR | WALLNODM plus door "Int. Left Hinge 2'8\"" |
| WALLWIN | WALLNODM plus window "Double Pane 6'" |
| SYMBOL | one library symbol "Appliance : Clock Radio" (10.5" x 6.25"), library Appliances/Fixtures |
| SYMOWN | our own symbol "Test table" loaded once from OURSYMS.LIB: a rectangle 8' x 5' (96" x 60") with a circle inside |
| LEVELS | two levels. Level 1: two 6" walls meeting in a corner and a rectangle 8' x 5'. Level 2: one line 12' (144") long. View scale 1" = 4', grid 2' |
| OLDLINE | 1992: one line, light blue, about 100" long (1000 DXF units) |
| OLDWALL | 1992: one wall "Standard Exterior Wall - 6\"", same ends as OLDLINE |

Other exports: `WALLDOOR.CSV` (Estimator file), `WALLDOOR.TXT` (materials list: 1 wall 17', 14 studs; 1 door),
`WALLDOOR.WMF`, `TEXT.WMF`, `RECT.WMF`. The 1992 `.DXF` files seem to be in tenths of an inch (the 6" wall is 60 wide).
The `.WMF` files were written but not opened in another program.

From the second round:
- `OURSYMS.LIB`: our own symbol library "Test symbols" with one symbol "Test table" (part number T-1, category Test).
  Checked after a restart: copied into the program folder, it shows in Load symbol with a preview.
- `OURSYMS.TXT`: the catalog the program wrote for it (Symbols > Write symbol catalog).
- `LEVELS.DXF` (exported from level 1, "All layers") holds the walls and the rectangle and **not** the level 2 line.
- `LEVELS.PS`: LEVELS printed from level 1 to a file with the Windows PostScript driver (all layers, map to black, fit
  to page). The level 2 line is not on it.
- `reopened/LEVELS.png` is level 1, `reopened/LEVELS-L2.png` level 2 (walls of level 1 in grey).
