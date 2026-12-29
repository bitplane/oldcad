# Test drawings made in Trimble Terramodel 10.60 (Field Data module), under Wine

Terramodel is by Trimble Navigation Limited (© 1988-2008). Coordinates are written north,east,elevation.

| file | contents |
|---|---|
| test1.pro | layer 0: one 2-point line and one box, placed by clicking (coordinates arbitrary) |
| test1.dxf | the same, DXF AC1009: 2 POLYLINE |
| points.pro | layer 0: five points: P1 1000,1000,10; P2 1000,1100,12; P3 1100,1000,14; P4 1100,1100,11; TOP 1050,1050,18; point numbers 1-5 |
| points.dxf | the same, AC1009: 5 POINT |
| points.shp .shx .dbf | the same, ESRI point shape file, 2D, with name, layer, point number, elevation |
| shapes.pro | layer 0: polyline 1000,1000 → 1000,1100 → 1100,1100; circle centre 1060,1030 radius 20; arc from 1010,1060 to 1040,1060 radius 25. Layer LAYER2: circle centre 1080,1020 radius 10 |
| shapes.dxf | the same, AC1009: 4 POLYLINE |
| shapes.dwg | the same, AutoCAD 2000 (AC1015) |

Pictures, each the .pro opened again after a restart: `test1-reopened.png`, `points-reopened.png` (the points are single pixels), `shapes-reopened.png`.
shapes.dwg and shapes.dxf were imported back into new Terramodel projects (File > Download/Import > AutoCAD): both "successful", and the same shapes appear on screen. The layer name LAYER2 is present in imported-dwg.pro; which object is on it was not checked in the program. No other program checked the DWG.

| file | contents |
|---|---|
| imported-dwg.pro | a new project after importing shapes.dwg; nothing else done. Pair with shapes.pro (same drawing, drawn by hand) |
| points4-pnezd.txt | our ASCII input, CRLF, `point,north,east,elevation,description`: four points at the corners of 2000,3000 - 2040,3050 (STN, PEG, PEG, PEG) |
| imported-ascii.pro | those four points imported (layer POINTS, defaults), then one polyline around them by typed coordinates (5 control points, first repeated; current layer 0). Before the import, a set of two points (and a third) was drawn and undone, and an import cancelled, so the file may hold deleted records |

Pictures after a restart: `imported-dwg-reopened.png`, `imported-ascii-reopened.png` (the square; the points are single pixels). The .pro files hold their own path under C:\d (imported-ascii.pro: `C:\d\asc.pro`). points.pro was saved once more by the program after the shape export (after its picture was taken).
The .pro files contain the word "user" (the generic account of the container).

## Fourth pass
| file | contents | differs from |
|---|---|---|
| lines-edited.pro | Offset distance 50 left of the long east-west line (copy at north 1050); MultiCopy of the north-south line from 1000,1200 to 1000,1300 (two copies on top of each other); Break of the long line at east 1312.17; Connect of the two short lines into one of 3 vertices (1200,1100 / 1200,1000 / 1300,1100); Extend and then Delete line segment (no net change) | lines.pro |
| sets-edited-layer-hidden.pro | triangle splined (B Spline; looks unchanged, and the reader no longer finds it); closed set of 3 points (no elevation, all named `1300,1200` by a slip at the keyboard) at 1300,1000 / 1300,1200 / 1450,1200 on layer CIRC; Set smooth Sharp run on it; Convert set to polyline with the set kept; points renumbered 101-107; layer CIRC (circle, set, polyline) made invisible. Elevation 100 was run on points 1-4 but did not change them. Opening it shows `Layer "CIRC" is not visible.` | base.pro |
| survey-square.pro | the guide's example: points 1-4 at 1000,1000,10 / 1000,1100,10 / 1100,1100,14 / 1100,1000,14 (no names), a closed square round them, a line 1050,1000-1050,1100; layer 0 | |
| survey-square-points.txt | File > Export/Upload > ASCII points from survey-square.pro | |

Pictures after a restart: `lines-edited-reopened.png`, `sets-edited-layer-hidden-reopened.png`, `survey-square-reopened.png`.

## Third pass (pairs that differ in one operation)
Coordinates north,east. `name-reopened.png` is each file opened again after a restart (the points are single pixels). `tools/tmread.py` output agrees with the table for the geometry it reads.

| file | contents | differs from |
|---|---|---|
| base.pro | points P1 1000,1000,10; P2 1000,1100,12; P3 1100,1100,14; P4 1100,1000,11 (layer 0, numbers 1-4); triangle 1200,1000 / 1200,1400 / 1500,1000 closed, layer LINES; circle centre 1050,1300 radius 50, layer CIRC; colour 15 | |
| base-circle-moved.pro | circle moved to 1050,1500 (Modify > Move) | base.pro |
| base-circle-relayered.pro | circle on layer LINES (Modify > ReLayer); looks the same on screen | base.pro |
| base-relayered-colour.pro | triangle colour 1, dark red (Modify > Color) | base-circle-relayered.pro |
| base-relayered-circle-off.pro | circle turned off (Modify > Object Off); still invisible after reopening | base-circle-relayered.pro |
| lines.pro | layer 0: 1000,1000-1000,1400; 900,1200-1100,1200; 1200,1000-1200,1100; 1200,1100-1300,1100 | |
| lines-trimmed-joined.pro | first line cut back at the second (ends 1000,1200; Edit > Trim); third and fourth joined into one of 3 vertices (Edit > Join) | lines.pro (two operations) |
| base-points-export.txt | File > Export/Upload > ASCII points from base.pro, format P,N,E,Z,D | |

Each .pro holds the path it was saved under in the workshop (C:\d\...), which is not the name it has here.

## Surface, elevation change and intersection

| file | contents | differs from |
|---|---|---|
| dtm-grid-5x5.pro | 25 points, numbers 1-25, on layer GROUND: a 5 x 5 grid at north and east 1000 to 1100 every 25 ft, elevation 10, 12, 14, 16, 18 by row from south to north. Saved after an Earthwork surface-to-datum report (datum 10: 1,481.5 yd3), so it holds what that left, including the triangle links | |
| survey-square-elevation20.pro | survey-square.pro with Modify > Elevation 20, Absolute, on everything: points 1-4 at elevation 20 (the two lines were in the selection too) | survey-square.pro |
| intersection.pro | layer 0: polyline 2000,2000 / 2300,2000 / 2300,2400 / 2000,2000; line 2300,2000 to 2000,2400; point 1 at their crossing, 2150,2200, no elevation, placed with the Intersect snap | |

Pictures of each opened again after a restart: `dtm-grid-5x5-reopened.png` (the points are single pixels), `survey-square-elevation20-reopened.png`, `intersection-reopened.png`.
