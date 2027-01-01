# CadStd Lite test drawings, one of each

Drawn by us, by typed positions (a few placed by mouse, which the table's numbers allow for), in CadStd Lite 3.7.9 (2023) and,
for the `v5-` files, 3.6.4 (2005), both by John Apperson, under Wine 11. CadStd Lite is the free edition. There are no names,
serial numbers or accounts in the files; the folder in the PostScript files is the neutral `C:\n\`.
They add to the set in `testdata/`, which has the bicycle, all line types and all 16 layers in one file each, and drawings with
a bit of everything.

- `NAME.cad`: the program's own file, version 6 (`v5-`: version 5). `NAME.dxf`: its own DXF export of it (R12), Simplify off.
- `text-accents`, `arc-across-0` and `many-objects` also as `.hpg`, `.svg`, `.ps`, `.pdf`, `.dae`. PS, PDF and SVG from the free
  edition carry the program's grey "NON-COMMERCIAL USE ONLY" line and call themselves CadStd Pro.
- `pictures/NAME.png`: the program's screen after a restart with the file opened again, grid dots off. **All 79 opened.** The title
  bar was checked before each picture. The DXF files were not opened again.
- `../../notes/cadread.py` reads them all; 75 were compared by script with the typed numbers below (not the two ellipses, their v5
  twin, or `dim-auto-simplified`), and polyline-only drawings also with their DXF.

**Unless a row says otherwise:** A4 sideways (297 x 210 mm), millimetres, scale 1:1, 0,0 bottom left, thin line type (2), layer 0,
text size 3, dimension figure across the line with 3 decimals, dimension and leader arrow types 0. X to the right, Y up, mm.
"The shape" is an open polyline 40,40 90,40 90,60.

The two width bytes of an end record are **not** the width of types 1 to 10: most 3.7.9 files here have 90 even for thick lines,
the `v5-` ones 240. See `../../notes/format.md`.

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| line-thin | Line 20,20 to 80,20 | the base | `pictures/line-thin.png` |
| line-thick | The same, thick (type 1) | line-thin: type (the screen shows it only zoomed in) | `pictures/line-thick.png` |
| line-layer1 | The same on layer 1, yellow | line-thin: layer | `pictures/line-layer1.png` |
| line-layer15 | The same on layer 15, brown | line-thin: layer | `pictures/line-layer15.png` |
| line-hidden | The same, hidden type (3) | line-thin: type | `pictures/line-hidden.png` |
| line-negative | Line -100,-50 to -20,-10, all off the sheet | picture zoomed out | `pictures/line-negative.png` |
| line-huge | Line 0,0 to 100000,50000 (100 m) | picture shows where it leaves the sheet | `pictures/line-huge.png` |
| line-not-whole | Line 12.345,6.789 to 98.765,43.21, stored as 12.3444,6.78942 and 98.7654,43.2105 | units of 0.0001 inch | `pictures/line-not-whole.png` |
| polyline-open | 20,20 40,60 60,20 80,60 |  | `pictures/polyline-open.png` |
| polyline-closed | 20,20 80,20 50,60 and back to 20,20 | polyline-open: closed by a repeated point | `pictures/polyline-closed.png` |
| rectangle | 20,20 to 80,60, one polyline of 5 points |  | `pictures/rectangle.png` |
| circle | Centre 100,100, radius 30 |  | `pictures/circle.png` |
| circle-tiny | Centre 10,10, radius 0.05 (stored 0.0508) | picture is a zoom window: the line width makes it a dot | `pictures/circle-tiny.png` |
| circle-radius-changed | Circle 100,100 radius 30, then Change > Entity to radius 50 | circle: radius, undo number | `pictures/circle-radius-changed.png` |
| arc-0-90 | Centre 100,100, radius 30, 0 to 90 degrees |  | `pictures/arc-0-90.png` |
| arc-90-0 | Same clicks with start and end swapped: 90 round to 0 (270 degrees) | arc-0-90: the two angles | `pictures/arc-90-0.png` |
| arc-across-0 | Centre 100,100, radius 50, 323.13 to 36.87 |  | `pictures/arc-across-0.png` |
| arc-3-points | Start 50,50, middle 80,80, end 110,50: centre 80,50, radius 30, 0 to 180 |  | `pictures/arc-3-points.png` |
| arc-ends-middle | Start 50,60, end 110,60, point 80,30: centre 80,60, radius 30, 180 to 0 |  | `pictures/arc-ends-middle.png` |
| ellipse | Centre 150,100, half axes 60 and 30. A polyline of 97 points |  | `pictures/ellipse.png` |
| ellipse-turned | Centre 150,100, first radius to 190,140, second point 130,120. Polyline of 97 points | ellipse | `pictures/ellipse-turned.png` |
| spline | Control points 20,80 50,120 80,60 110,100 |  | `pictures/spline.png` |
| arrow | Head 50,50, then 80,80 110,80. Leader arrow type 0 |  | `pictures/arrow.png` |
| arrow-head-filled | The same with leader arrow type 1 | arrow: header 633 | `pictures/arrow-head-filled.png` |
| text | "HOLE" at 50,50, 0 degrees, size 3 | the base | `pictures/text.png` |
| text-size1 | Size 1 | text: size | `pictures/text-size1.png` |
| text-size5 | Size 5 | text: size | `pictures/text-size5.png` |
| text-45deg | At 45 degrees | text: angle | `pictures/text-45deg.png` |
| text-angle-33.5 | At 33.5 degrees | text: angle | `pictures/text-angle-33.5.png` |
| text-8-letters | "ABCDEFGH": fills one letter record |  | `pictures/text-8-letters.png` |
| text-9-letters | "ABCDEFGHI": needs a second record | text-8-letters | `pictures/text-9-letters.png` |
| text-accents | "Crème brûlée ÄÖÜ äöüß ñ çÇ € £ µ ½" | Windows-1252 | `pictures/text-accents.png` |
| text-long | "PART01 PART02 ... PART20" (139 letters), size 2, at 20,50, running off the sheet | picture zoomed out | `pictures/text-long.png` |
| change-text | "HOLE" changed to "NUT" with Edit > Change > Text | text: the words and undo number | `pictures/change-text.png` |
| dim-horizontal | 20,20 to 80,20, figure at 50,40 (60.000) |  | `pictures/dim-horizontal.png` |
| dim-right-to-left | The points the other way: 80,20 to 20,20 | dim-horizontal: order of points | `pictures/dim-right-to-left.png` |
| dim-vertical | 20,20 to 20,80, figure at 40,50 (60.000) |  | `pictures/dim-vertical.png` |
| dim-diagonal | 20,20 to 80,65, figure at 40,60 (75.001) | the base | `pictures/dim-diagonal.png` |
| dim-text-along | Figure along the line | dim-diagonal: header 605 = 1 | `pictures/dim-text-along.png` |
| dim-text-above | Figure above the line | dim-diagonal: header 605 = 2 | `pictures/dim-text-above.png` |
| dim-accuracy-0 | No decimals (75) | dim-diagonal: header 5FA = 0 | `pictures/dim-accuracy-0.png` |
| dim-arrows-filled | Arrow type 1 | dim-diagonal: header 632 = 1 | `pictures/dim-arrows-filled.png` |
| dim-arrows-ticks | Arrow type 3, ticks | dim-diagonal: header 632 = 3 | `pictures/dim-arrows-ticks.png` |
| dim-auto-simplified | dim-horizontal with "Automatically simplify dimensions during creation": 6 polylines and a text "60.000", no dimension | dim-horizontal | `pictures/dim-auto-simplified.png` |
| unit-inches-fraction | dim-horizontal, then the unit changed (shows 2-3/8") | dim-horizontal: header 5F9 = 6 | `pictures/unit-inches-fraction.png` |
| unit-feet | Feet, decimal (.197') | header 5F9 = 7 | `pictures/unit-feet.png` |
| unit-cm | cm (6.00; the program also set 2 decimals) | header 5F9 = 3, 5FA = 2 | `pictures/unit-cm.png` |
| unit-m | m (.06) | header 5F9 = 4, 5FA = 2 | `pictures/unit-m.png` |
| unit-km | km (.00) | header 5F9 = 5, 5FA = 2 | `pictures/unit-km.png` |
| paper-a | line-thin, then paper A (11 x 8.5 in) | line-thin: header 604 = 1, sheet edges, saved views | `pictures/paper-a.png` |
| paper-e | Paper E (44 x 34 in) | 604 = 5 | `pictures/paper-e.png` |
| paper-a0 | Paper A0 | 604 = 10 | `pictures/paper-a0.png` |
| angles-minutes | line-thin with angles set to minutes and seconds | line-thin: header 65E = 0 | `pictures/angles-minutes.png` |
| shape | The shape | the base | `pictures/shape.png` |
| shape-moved | Moved from 40,40 to 60,70 | shape | `pictures/shape-moved.png` |
| shape-copied | Copied from 40,40 to 40,100 | shape: a second object | `pictures/shape-copied.png` |
| shape-rotated-90 | Turned 90 degrees round 40,40: 40,40 40,90 20,90 | shape | `pictures/shape-rotated-90.png` |
| shape-mirrored-x | Mirror X about x 120, no copy: 200,40 150,40 150,60 | shape | `pictures/shape-mirrored-x.png` |
| shape-mirrored-x-copy | The same keeping the original | shape-mirrored-x | `pictures/shape-mirrored-x-copy.png` |
| shape-mirrored-y-copy | Mirror Y about y 90, keeping the original | shape | `pictures/shape-mirrored-y-copy.png` |
| shape-scaled-2 | Scale 2 about 40,40: 40,40 140,40 140,80 | shape | `pictures/shape-scaled-2.png` |
| shape-array-rect | 3 columns 2 rows, spacing 60 and 40 (6 objects) | shape | `pictures/shape-array-rect.png` |
| shape-array-polar | 3 copies every 90 degrees round 120,120 (4 objects) | shape | `pictures/shape-array-polar.png` |
| shape-stretched | Select > Vertex Win round the two right-hand corners, moved 30 right | shape: two points | `pictures/shape-stretched.png` |
| shape-deleted | The shape and a line 20,100 to 80,100, the line deleted | shape: **no difference, byte for byte** | `pictures/shape-deleted.png` |
| shape-undone | The shape and the same line, then Undo | shape: **no difference, byte for byte** | `pictures/shape-undone.png` |
| change-layer-3 | The shape, then Change > Layer to 3 | shape: layer, undo number | `pictures/change-layer-3.png` |
| change-linetype-hidden | The shape, then Change > Line Type to hidden | shape: type, width bytes, undo number | `pictures/change-linetype-hidden.png` |
| two-lines | Lines 20,20 to 60,20 and 60,20 to 60,60 |  | `pictures/two-lines.png` |
| two-lines-joined | The same after Edit > Join Lines: one polyline | two-lines: same picture, one object | `pictures/two-lines-joined.png` |
| include-once | `shape.cad` put down with Include File at 100,100: points are 100 more | copies, no link or group | `pictures/include-once.png` |
| include-two-turned | At 100,100 unturned and at 200,60 turned 90 degrees (by clicking the angle) | include-once | `pictures/include-two-turned.png` |
| many-objects | 300 triangles (8 x 5) in 20 columns every 14 and 15 rows every 13, from 10,10 (Array 2) | 1200 records | `pictures/many-objects.png` |
| v5-line-thin | 3.6.4: line-thin | line-thin: version byte, width 240, unused bytes in the line type table | `pictures/v5-line-thin.png` |
| v5-arc-across-0 | 3.6.4: arc-across-0 |  | `pictures/v5-arc-across-0.png` |
| v5-ellipse | 3.6.4: ellipse |  | `pictures/v5-ellipse.png` |
| v5-spline | 3.6.4: spline. Starting its B-Spline tool picks line type 11, so this one is type 11, width 240 | spline: type | `pictures/v5-spline.png` |
| v5-dim-diagonal | 3.6.4: dim-diagonal |  | `pictures/v5-dim-diagonal.png` |
| v5-text | 3.6.4: text |  | `pictures/v5-text.png` |

## Not here

- What Lite greys out (radius and angle dimensions, trim, fillet, chamfer, offset and the rest) needs CadStd Pro.
- The program has no hatching, fills, symbols or 3D. Points as objects don't exist.
- Papers B, C, D, A1 and A2, other scales and offsets beyond `testdata/`, the Gedcom family-tree helper, saved views.
