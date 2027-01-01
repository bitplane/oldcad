# Fine test drawings, Trimble Terramodel 10.60 (Field Data module), under Wine

Terramodel is by Trimble Navigation Limited (© 1988-2008). Made by typing positions into a new project for each file, saved with `sa`. Coordinates are written north,east[,elevation]; units are feet unless noted. Objects are on layer 0, colour 15 (yellow) unless noted.
Each `.pro` was later opened again (a copy, after a restart) with its picture in `pictures/NAME.png`; `dxf/NAME.dxf` is the program's own AutoCAD R11 DXF export of that opened drawing (everything visible picked by a window). The plain first set is in `..`.
The `.pro` holds the path it was saved under in the workshop (`C:\d\NAME.pro`), and the generic account name `user`. Read them with `../../notes/tools/tmread.py`; format in `../../notes/format.md`.

| file | contents | pair of / what differs | opened again | DXF |
|---|---|---|---|---|
| empty.pro | new project, nothing drawn |  | yes | - |
| point-2d.pro | point 1000,2000, no elevation, number 1 |  | yes | - |
| point-3d.pro | point 1000,2000,12.5, number 1 | point-2d: elevation | yes | - |
| point-named.pro | the same point named STN1 | point-3d: name | yes | - |
| point-number-500.pro | the same point numbered 500 | point-3d: number | yes | - |
| point-negative.pro | point -1234.5678,-9876.5432,-3.25 | point-3d: values | yes | - |
| point-large.pro | point 12345678.125,98765432.5,30000 | point-3d: values | yes | - |
| points-300.pro | 300 points: 15 rows north 1000..1140 step 10, 20 columns east 2000..2190 step 10, elevation 100+row+column/100, numbers 1-300 (row by row) |  | yes | - |
| line.pro | one two-vertex polyline N1000,E2000 - N1100,E2200 |  | yes | yes |
| line-3d.pro | the same line typed as 1000,2000,10 and 1100,2200,25: the vertex elevations are not stored | line: nothing in the object record | yes | yes |
| line-elevation-15.pro | line, then Modify > Elevation 15 Absolute | line: polyline elevation | yes | - |
| line-negative.pro | line -500,-700 - -400,-500 | line: values | yes | - |
| line-colour-1.pro | line changed to colour 1 (Modify > Color) | line: colour | yes | - |
| line-dashed.pro | line changed to linetype DASHED (loaded from the program's list) | line: linetype | yes | - |
| line-named.pro | line named WALL-A (Modify > Name) | line: name | yes | - |
| line-moved.pro | line moved from 1000,2000 to 1050,2050 | line: position | yes | - |
| line-rotated-90.pro | line rotated 90 (clockwise) about 1000,2000: now ends N800,E2100 | line: position | yes | - |
| line-copied.pro | line copied from 1000,2000 to 1050,2000: two lines | line: a second record | yes | - |
| line-deleted.pro | line drawn, then Delete: no object record left | empty / line | yes | - |
| line-layer2.pro | line on a new layer WALLS (current layer when drawn) | line: layer | yes | yes |
| two-layers.pro | line on layer 0, and line 1000,2200-1100,2000 on WALLS |  | yes | yes |
| layer-hidden.pro | two-layers with WALLS not Visible | two-layers: layer status | yes | yes |
| layer-locked.pro | two-layers with WALLS locked | two-layers: layer status | yes | yes |
| layer-renamed.pro | two-layers with WALLS renamed ROOF | two-layers: layer name | yes | yes |
| pline-open.pro | polyline (1000,2000) (1000,2100) (1050,2150) (1100,2100) |  | yes | - |
| pline-closed.pro | the same, then Close pline: fifth vertex = first | pline-open: closed | yes | - |
| box.pro | box polyline (1000,2000) (1100,2000) (1100,2300) (1000,2300) (1000,2000) |  | yes | yes |
| box-scaled.pro | box, Modify > Scale about 1000,2000 with X 2, Y 0.5: north 1000..1050, east 2000..2600 | box: scaled unevenly | yes | yes |
| box-splined-bspline.pro | box, Modify > Spline/Despline B Spline (looks unchanged) | box: spline flag, vertex type 4 | yes | yes |
| box-splined-overhauser.pro | box, Spline Overhauser (looks unchanged) | box: vertex type 6 | yes | yes |
| polygon.pro | Pline > Polygon: 6 sides, distance 50, centre 1000,2000 |  | yes | yes |
| building.pro | Pline > Building: origin 1000,2000, bearing N90E, distance 100, then 50, then 100, then OK (which repeats the last distance and closes): (1000,2000) (1000,2100) (950,2100) (950,2000) (1050,2000) (1000,2000) |  | yes | yes |
| plot-box.pro | Pline > Plot box at 1000,2000, height 2", width 3": corners (1000,2000) (1100,2150) |  | yes | yes |
| parabola.pro | Pline > Parabola, origin 1000,2000, A 10, B 100, Exp 2 (x 0..100, y 0..100, 10 increments, N90E): (1000,1990) (1010,1991) (1020,1994) (1030,1999) |  | yes | yes |
| spline-leader.pro | Pline > Splined leader line: 1000,2000, 1050,2050, 1000,2100; colour 1 |  | yes | - |
| circle.pro | circle centre 1050,2150 radius 50 |  | yes | yes |
| circle-r25.pro | circle centre 1050,2150 radius 25 | circle: radius | yes | yes |
| arc.pro | Pline > Arc (start, end, radius): 1050,2120 to 1050,2180 r50 | stored as start, tangent intersection 1072.5,2150 with r50, end | yes | yes |
| arc-reversed.pro | the same from 1050,2180 to 1050,2120: bulges the other way (1027.5,2150) | arc: direction | yes | yes |
| arc-east.pro | arc 1020,2150 to 1080,2150 r50, across north-south bearing (1050,2127.5) | arc: orientation | yes | yes |
| arc-3point.pro | Pline > Arc, 3 Point: 1050,2120, 1080,2150, 1050,2180 (a half circle of radius 30) |  | yes | yes |
| set.pro | set through points 1000,2000, 1000,2100, 1100,2200 (the set creates the points) |  | yes | yes |
| set-closed.pro | the same, Close set | set: closed | yes | yes |
| set-3d.pro | the same points with elevations 10, 15, 20 | set: point elevations | yes | yes |
| block-defined.pro | block SQC defined from a box 1000,2000-1010,2010, a line 1000,2000-1010,2003 and a circle centre 1005,2005 r5 (origin 1000,2000; the originals stay in the drawing), plus points 990,1990 and 1020,2060 |  | yes | yes |
| block-inserted.pro | block-defined plus SQC inserted at 1000,2030, scale 1 | block-defined: one reference | yes | yes |
| block-rotated-30.pro | inserted with Rot 30 | block-inserted: rotation | yes | yes |
| block-scale-2.pro | inserted with Scale 2 | block-inserted: scale | yes | yes |
| block-scaled-x2-y05.pro | inserted, then Modify > Scale about 1000,2030 with X 2, Y 0.5 | block-inserted: uneven scale | yes | yes |
| block-mirrored.pro | inserted, then Modify > Scale with X -1, Y 1 | block-inserted: mirrored | yes | yes |
| block-inserted-twice.pro | inserted at 1000,2030, and at 1000,2050 with Rot 90 | block-inserted: two references | yes | yes |
| dim-segment.pro | line, plus Draft > Dimensioning of its segment: a 200.00' dimension (east distance) | line: dimension | yes | yes |
| dim-points.pro | line, plus a Pt-Pt dimension between 1000,2000 and 1100,2200 | dim-segment: how picked | yes | yes |
| units-meters.pro | line, then Measurement units set to Meters (not converted) | line: units | yes | - |
| project-info.pro | line, Project information: description "Test drawing: one line", draftsperson "nobody" | line: project text | yes | - |
| everything.pro | layer WALLS: polyline (1000,2000) (1100,2000) (1100,2200). Layer 0: circle 1050,2100 r25; arc 1000,2120 - 1000,2180 r40; set through points 1020,2020,10 / 1040,2040,11 / 1020,2060,12; box 1070,2130-1090,2170; point CTRL 1080,2040,15; Pt-Pt dimension 1000,2000-1000,2200 |  | yes | yes |

## Reader and DXF
`tmread.py` reads every object record in the set; its numbers agree with the table. In the 34 files that have a DXF, every straight vertex and point of the reader is in it. Curves differ by design: the project stores the tangent intersection and a radius, the DXF arc end points with bulges.
- `box-splined-overhauser.dxf` holds a POLYLINE with no vertices (as the program wrote it).
- Not read: block definitions (stored apart, own layout), the settings tables other than layers and linetypes, units and project text (found by offset, see format.md).
- DXF is missing where the export was left out to finish in time: empty, line-colour-1, line-copied, line-dashed, line-deleted, line-elevation-15, line-moved, line-named, line-negative, line-rotated-90, pline-closed, pline-open, point-2d, point-3d, point-large, point-named, point-negative, point-number-500, points-300, project-info, spline-leader, units-meters.

## Not here
- Text, hatch, contours, plotting, mirror command: another module in Field Data (dimension text is the only text).
- Attributes on blocks, unit blocks from the supplied library, external block files, nested blocks: not tried.
- Surfaces/DTM, trimmed/joined lines, offset, object off, DWG/DXF/shape imports: covered in `..`.
- HAL/VAL alignments, road jobs, fillet, breaklines, interpolated sets, DGN/DWG/shape exports of this set: not made (DWG, DXF, DGN and shape samples are in `..`).
