# IBM CAD/3SX 3.0.1 (DOS): finer test drawings

161 drawings, made in IBM CAD/3SX 3.0.1 (unregistered shareware; the program names IBM CAD, Boulder, CO in its files) with typed coordinates, played from a startup macro (`WORKING\AUTOEXEC.MAC`), one original drawing per file, saved with Compress+Save unless said otherwise. Coordinates are inches unless said otherwise. All files were opened again in a fresh session with Get Drawing; each picture shows that reopening, with the file name typed by the macro at the top left.

For each `name`: `name.dwg` (native, version 3.0), `name.plt` (HP-GL, Start Plot from the reopened drawing, factory plot settings: 1:1, Points off), `pictures/name.png`.

Other outputs: `col-all.tif`, `hat-hole.tif`, `dm-horiz.tif`, `big-126.tif` (Save Raster Image; these TIFFs lack the StripByteCounts tag); `tx-3line.txt`, `tx-accnt.txt`, `tx-long.txt` (Files → Text File → Export Text of the picked entry, so tx-3line.txt holds the first line only; code page 437, CR LF); `mine.sym` (symbol library). The older set in the folder above is separate.

Reader and check: `../../notes/tools/ibm-cad-dwg.py`, `../../notes/tools/check-fine.py` (compares typed numbers with what the reader returns). Format: `../../notes/format.md`.

## Lines, colors and line types

Unless said otherwise: one line from (1, 1) to (4, 3), white, solid, width 0, on LAYER 1 of VIEW 1.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| ln-base | The base line. |  | yes |
| sav-line | The same line written with Save Drawing. The file is byte for byte ln-base. | ln-base: nothing differs | yes |
| col-blue | Blue (color code 4). | ln-base: color | yes |
| col-yel | Yellow (color code 5). | ln-base: color | yes |
| col-cyan | Cyan (color code 6). | ln-base: color | yes |
| col-brwn | Brown (color code 15). | ln-base: color | yes |
| col-all | 15 horizontal lines, color codes 1 to 15 from the bottom up: White, Red, Green, Blue, Yellow, Cyan, Magenta, D.Blue, Orange, Purple, D.Green, Turq., Mustard, Gray, Brown. Line i (from 0) runs from (1, 0.5+0.3i) to (3+0.1i, 0.5+0.3i). |  | yes |
| lt-long | Line type LONG-DASH (code 2). | ln-base: line type | yes |
| lt-med | Line type MEDIUM-DASH (code 3). | ln-base: line type | yes |
| lt-dot | Line type DOTTED (code 6). | ln-base: line type | yes |
| lt-dashd | Line type DASH-DOT (code 5). | ln-base: line type | yes |
| lt-phant | Line type PHANTOM (code 7). | ln-base: line type | yes |
| lt-centr | Line type CENTER (code 8). | ln-base: line type | yes |
| lt-break | Line type BREAK-LINE (code 23). | ln-base: line type | yes |
| ln-wide | Line width 0.1. | ln-base: width | yes |
| ln-rev | Drawn from (4, 3) to (1, 1). | ln-base: direction | yes |
| ln-neg | From (-2, -1.5) to (4, 3). Saved after Zoomall. | ln-base: start | yes |
| ln-huge | From (0, 0) to (1000000, 500000). Saved after Zoomall. |  | yes |
| ln-small | From (1, 1) to (1.001, 1.0005). Saved after Zoomall. |  | yes |
| ln-frac | From (1.2345678, 1.0000001) to (3.1415927, 2.7182818). |  | yes |

## Paths, polygons and points

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| pl-open | One connected line: (1,1) (2,3) (3,1) (4,3). |  | yes |
| pl-close | One connected line closed by returning to its start: (1,1) (2,3) (4,2) (1,1). |  | yes |
| ln-dbl | Line → Special → Double, spacing 0.25, from (1,1) to (4,3): one closed path (1,1) (4,3) (4.14,2.79) (1.14,0.79). |  | yes |
| ln-inf | Line → Special → Infinite twice, at (2,2) and then (1,1): two horizontal construction lines, Y = 2 and Y = 1, stored from X = -1e11 to 1e11. |  | yes |
| ln-bisec | Lines (1,1)-(4,1) and (1,1)-(1,4), and their Bisector from (1,1) to (5.5,5.5). |  | yes |
| ln-perp | Line (1,1)-(4,2), and a Perpendicular Segment from (2,3) to (2.3,2.1). |  | yes |
| ln-tang | Circle center (3,2) radius 1, and a Tangent line from it to (1,4). The tangent point is about (3.41, 2.91). |  | yes |
| poly-3 | 3-sided polygon, center (3,2.5), radius point (4,2.5) on a corner. |  | yes |
| poly-8 | 8-sided polygon, center (3,2.5), radius point (4,2.5) on a corner. |  | yes |
| poly-6v | Hexagon, center (3,2.5), corner at (4,2.5). |  | yes |
| poly-6f | The same numbers with Radius to Flats: a flat side is 1 from the center. | poly-6v: radius to flats | yes |
| poly-dbl | Polygn → Double, 6 sides, thickness 0.25, center (3,2.5), radius point (4.5,2.5): two nested hexagons. |  | yes |
| poly-dbf | The same with Filled chosen: the ring between them is solid. | poly-dbl: fill | yes |
| pt-three | Three points at (1,1), (2,1) and (3,2). White. They show as faint single dots at normal size, and the plot is empty (Plot → Points is off). |  | yes |
| pt-red | The same three points in red. Same remark. | pt-three: color | yes |

## Circles, arcs, ellipses and splines

Arcs are stored counter-clockwise from their start angle.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| circ-dia | Diameter Circle: center (2,2), diameter 2. |  | yes |
| circ-2p | Two Point Circle through (2,2) and (4,2): center (3,2), radius 1. |  | yes |
| circ-3p | Three Point Circle through (4,2), (3,3), (2,2): center (3,2), radius 1. | circ-2p: way of drawing | yes |
| arc-rad | Radius Arc, angles 0,90. Center (3,2), radius 1, from 0 to 90 degrees. |  | yes |
| arc-wrap | Radius Arc, angles 300,60 (across 0). Center (3,2), radius 1, from 300 to 60 degrees. | arc-rad: angles | yes |
| arc-long | Radius Arc, angles 90,0 (270 degrees). Center (3,2), radius 1, from 90 to 0 degrees. | arc-rad: angles | yes |
| arc-low | Radius Arc, angles 180,270. Center (3,2), radius 1, from 180 to 270 degrees. | arc-rad: angles | yes |
| arc-diam | Diameter Arc, angles 0,90, diameter 2. Center (3,2), radius 1, from 0 to 90 degrees. | arc-rad: way of drawing | yes |
| arc-3pa | Three Point Arc (4,2) (3,3) (2,2): upper half, 0 to 180 degrees about (3,2), radius 1. |  | yes |
| arc-3pb | Three Point Arc (4,2) (3,1) (2,2), picked clockwise: stored as 180 to 0 degrees, the lower half. | arc-3pa: side | yes |
| ell-30 | Ellipse by inclination 30 degrees: center (3,2), axis point (4.5,2). Other semi-axis 1.5·cos 30 = 1.299. |  | yes |
| ell-two | Two Axis Ellipse: center (3,2), first semi-axis 1.5, second axis point (3,2.5). |  | yes |
| ell-rot | Two Axis Ellipse: center (3,2), first semi-axis 1.5, second axis point (2.7,2.4), so it lies tilted. | ell-two: second axis point | yes |
| ell-part | Partial Ellipse from 30 to 200 degrees, inclination 60, center (3,2), axis point (4.5,2). |  | yes |
| spl-3 | Spline through (1,1), (3,3), (6,1). |  | yes |
| spl-tan | Spline through (1,1), (2,2), (3,0), with Define Initial Angle 90 degrees. |  | yes |

## Hatching and fill

Box is (1,1)-(4,3). Hatch lines are stored in the file as geometry.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| hat-base | Box with Cross Hatch, spacing 0.25, angle 45. |  | yes |
| hat-ang0 | Angle 0. | hat-base: angle | yes |
| hat-sp50 | Spacing 0.5. | hat-base: spacing | yes |
| hat-cust | Custom Cross Hatch, on/off counts 2,1, spacing 0.25, angle 45. | hat-base: custom counts | yes |
| hat-patn | Pattern Fill: the box filled with copies of a triangle (5,1) (5.2,1.3) (5.4,1), spacing 0.5,0.5, offset 0.1,0.1. The source triangle stays beside it. |  | yes |
| hat-hole | Box (1,1)-(4,3) and box (2,1.5)-(3,2.5) joined with Group → Sequenced Link, then hatched (0.2, 45): the inner box is a hole. Linked, saved, reopened and hatched, because hatching straight after the link gave STACK-ERROR. |  | yes |
| fill-cir | Circle center (3,2) radius 1 with the default magenta fill. |  | yes |
| fill-red | Box filled red (Color → Fills). |  | yes |
| fill-off | Box filled and then Un-fill: the fill flag is off, the fill color stays 7 in the record. | fill-red: fill removed | yes |

## Text

Unless said otherwise: "TEXT Ab12" at (1,2), font DRAFTING, width 0.2, height 0.2, no rotation or slant, bottom left, color Cyan (the default).

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| tx-base | The base text. |  | yes |
| tx-high | Height 0.5. | tx-base: height | yes |
| tx-wide | Width 0.4. | tx-base: width | yes |
| tx-rot90 | Rotation 90. | tx-base: rotation | yes |
| tx-rot33 | Rotation -33.5. | tx-base: rotation | yes |
| tx-slant | Slant 20. | tx-base: slant | yes |
| tx-dfix | Font DRAFTFIX. | tx-base: font | yes |
| tx-dimen | Font DIMEN. | tx-base: font | yes |
| tx-dimfx | Font DIMENFIX. | tx-base: font | yes |
| tx-just5 | Justification Center Center, anchor (3,2). |  | yes |
| tx-just9 | Justification Top Right, anchor (3,2). | tx-just5: justification | yes |
| tx-color | Yellow. | tx-base: color | yes |
| tx-3line | Three entries FIRST LINE, SECOND LINE, THIRD LINE from (1,3), line spacing 0.25. Each is its own shape. |  | yes |
| tx-3sp | Line spacing 0.6. | tx-3line: line spacing | yes |
| tx-long | 76 characters: A-Z, 0-9, a-z and punctuation, from (0.2,2). It runs off the screen and continues in a second geometry record. |  | yes |
| tx-accnt | Code page 437 characters: é à ç ä ö ü Ä Ö Ü ß ° ± µ, with spaces between groups. |  | yes |
| tx-symb | The literal characters %%d %%p %%c | # & @ $ ^ ~. No escape codes are interpreted. |  | yes |
| tx-empty | An empty entry: a text shape with no characters. Nothing shows. |  | yes |
| tx-edit | "TEXT Ab12" changed with Edit Text to "EDITED 99". | tx-base: string | yes |

## Dimensions and leaders

Dimension text is font DIMEN. "Box" is (1,1)-(4,3); the horizontal dimension is on its bottom corners with the dimension line 0.5 below.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| dm-horiz | Box with Linear Horizontal, reads 3.000. |  | yes |
| dm-vert | Linear Vertical on the right side, reads 2.000. |  | yes |
| dm-paral | Line (1,1)-(4,3), Linear Parallel, reads 3.606. |  | yes |
| dm-angle | Lines (1,1)-(4,1) and (1,1)-(3,3), Angular, reads 45.000°. |  | yes |
| dm-diam | Circle center (2.5,2.5) radius 0.75, Diameter, reads φ1.500. |  | yes |
| dm-radin | Same circle, Radius → Inside-Head, reads R0.750. |  | yes |
| dm-radot | Radius → Outside. | dm-radin: layout | yes |
| dm-ordin | Box, Ordinate Horizontal from (1,1) to (4,1): reads 3.000. |  | yes |
| dm-fill | Terminator FILLED-ARROW. | dm-horiz: terminator | yes |
| dm-slash | Terminator SLASH. | dm-horiz: terminator | yes |
| dm-dot | Terminator DOT. | dm-horiz: terminator | yes |
| dm-tsize | Term Size 0.25. | dm-horiz: terminator size | yes |
| dm-prefx | Prefix "ABT ", suffix " TYP". | dm-horiz: prefix and suffix | yes |
| dm-tol | Tolerance ON, upper 0.005, lower 0.002: 3.000 +0.005 +0.002 as the program shows it. | dm-horiz: tolerance | yes |
| dm-limit | Limits ON, upper 0.005, lower -0.002: 3.005 over 2.998. | dm-horiz: limits | yes |
| dm-alt | Alternate units Millimeters: 3.000 [76.200]. | dm-horiz: alternate units | yes |
| dm-scale | Dimen Scale 2: reads 6.000. | dm-horiz: scale | yes |
| dm-boxed | Boxed text ON. | dm-horiz: boxed text | yes |
| dm-above | Above Line ON. | dm-horiz: text above the line | yes |
| dm-rottx | Vertical dimension with Rotated text ON. | dm-vert: text rotation | yes |
| ld-plain | Leader: arrow (1,1), bend offset (1,1), end offset (1,0), text NOTE. |  | yes |
| ld-box | The same, Boxed. | ld-plain: box | yes |
| ld-ball | Leader ending in a Balloon holding 7. |  | yes |
| ld-datum | Datum leader with upper text A and lower text B. |  | yes |

## Editing

Three lines = (1,1)-(2,3), (2.5,1)-(3.5,3), (4,1)-(5,3). V = one path (1,1) (2,3) (3,1.5) (5,3). An erased shape does not appear in the shape table of these compressed saves.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| ed-base | Three lines. |  | yes |
| ed-erase | Middle line erased. | ed-base: erase | yes |
| ed-vbase | V. |  | yes |
| ed-ersv | Erase Single Point removed the vertex (2,3). | ed-vbase: erase vertex | yes |
| ed-erss | Erase Segment removed the middle segment: still one shape, with a pen-up code at (3,1.5). | ed-vbase: erase segment | yes |
| ed-move | Middle line moved by (0, 1.5). | ed-base: move | yes |
| ed-mvpt | Move Single Point: vertex (2,3) moved by (0.5,1) to (2.5,4). | ed-vbase: one vertex | yes |
| ed-copy | Middle line copied by (0, 1.5). | ed-base: copy | yes |
| ed-mcopy | Box with Multiple Copy placed twice: boxes starting at (1,1), (1.5,1.5), (2,2). |  | yes |
| ed-array | Box (1,1)-(1.5,1.5), Repeat 3 by 2 at spacing 1,1. |  | yes |
| ed-circ | Circle center (4,2.5) radius 0.25, Repeat Circularly about (3,2.5), 6 over 360 degrees. |  | yes |
| ed-rot | Box rotated 30 degrees about (1,1). |  | yes |
| ed-flipv | V mirrored about the vertical line X = 3. | ed-vbase: flip | yes |
| ed-flipd | The same with Duplicate: both. | ed-flipv: duplicate | yes |
| ed-fliph | V mirrored about the horizontal line Y = 2. | ed-vbase: flip | yes |
| ed-scale | Circle center (2,2) radius 0.5 scaled 2,1 about (1,1): it becomes an ellipse at (3,2). |  | yes |
| ed-pts | Box converted to Points. |  | yes |
| ed-cspl | V converted to a spline. | ed-vbase: convert | yes |
| ed-cline | Circle center (3,2) radius 1 converted to Lines (shape kind 257). |  | yes |
| ed-offs2 | Circle center (3,2) radius 1 with Double Offset 0.25: radii 0.75, 1, 1.25. |  | yes |
| ed-corn | Path (1,1) (1,3) (4,3) with Fillet → Corner radius 0.5. |  | yes |
| fil-2ln | Two lines (1,3)-(1,1)-(3,1) filleted with radius 0.5, both trimmed: an arc and two lines. |  | yes |
| ed-link | Three separate lines of a triangle (1,1) (4,1) (2.5,3) joined by Sequenced Link: one shape. |  | yes |
| tr-base | Lines (1,2)-(5,2) and (3,1)-(3,3). |  | yes |
| ed-trim | The horizontal line trimmed at the vertical one: (1,2)-(3,2). | tr-base: trim | yes |
| ed-cut | The horizontal line cut in two at X = 3. | tr-base: cut | yes |
| bo-base | Boxes (1,1)-(3,3) and (2,2)-(4,4). |  | yes |
| bo-union | Merge → Union. | bo-base: union | yes |
| bo-inter | Intersection. | bo-base: intersection | yes |
| bo-diff | Difference, first minus second. | bo-base: difference | yes |
| md-color | Three lines, middle one changed to red with Modify → Color. | ed-base: color | yes |
| md-ltype | Modify → Line Type: short dash on the middle one. | ed-base: line type | yes |
| md-width | Modify → Width 0.1 on the middle one. | ed-base: width | yes |
| name-two | Three lines with Draw → Name: LEFT on the first, RIGHT on the third. | ed-base: names | yes |

## Symbols

Library mine.sym: FLAG = triangle (1,1) (2,1) (1,2) with reference (1,1); RING = circle center (3,2) radius 0.5 with reference at its center.

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| sym-lib | The source geometry, from which FLAG and RING were saved. |  | yes |
| sym-one | FLAG at (3,2), angle 0, scale 1,1. |  | yes |
| sym-two | FLAG at (1,1) and (3,2). | sym-one: second instance | yes |
| sym-rot | FLAG at (3,2) turned 90 degrees. | sym-one: angle | yes |
| sym-uneq | Scale 2,0.5. | sym-one: scale | yes |
| sym-mirr | FLAG placed, then Flip → Vertical about X = 3. The triangle is symmetrical, so the outline matches sym-rot. | sym-one: mirror | yes |
| sym-both | FLAG at (1,1) and RING at (4,2), turned 45 and scaled 1.5,1.5. |  | yes |
| sym-nest | Two FLAG instances (the second turned 180) saved together as the pattern symbol PAIR, which is then placed in a new drawing at (2,2). Stored extents are (0.5,1.5)-(1.5,2.5) and (1,1)-(2,2). |  | yes |

## Layers, views, notes, settings and size

| File | Contents | Pair of, and what differs | Opened again |
| --- | --- | --- | --- |
| ly-one | Lines (1,1)-(4,1) and (1,2)-(4,2), both on LAYER 1. |  | yes |
| ly-two | The second on a new layer named OUTLINE. | ly-one: layer | yes |
| ly-name1 | The second on a layer named HIDDEN DETAIL (an ordinary visible layer). | ly-two: layer name | yes |
| ly-three | Lines at Y = 1, 2, 3 on LAYER 1, SECOND (red) and THIRD (green). |  | yes |
| ly-back | Third line drawn after Set Active Layer back to LAYER 1: layers 1, 2, 1. | ly-three: third line | yes |
| vw-ref | Line (1,1)-(4,3) in VIEW 1. New view DETAIL with point of reference (2,1), holding a line typed as (0,0) to (1,1): stored (2,1)-(3,2). |  | yes |
| notes | The base line with two Drawing Notes, FIRST NOTE LINE and SECOND NOTE 123. | ln-base: notes | yes |
| merged | Circle center (3,2) radius 1, then Merge Drawing of ln-base. |  | yes |
| gr-on | Box with Grid set active and visible (default spacing 0.25). |  | yes |
| ax-rot | Axis Rotation 30, then a line typed as (1,1) with offset (3,0). The stored points are rotated. |  | yes |
| un-mm | Linear Units Millimeters: line (25,25)-(100,75). Stored in millimetres. |  | yes |
| un-m | Meters: line (1,1)-(4,3). Stored in metres. The plot is empty (off the sheet at 1:1). | un-mm: unit and numbers | yes |
| un-ftin | FeetInchFrac: first point 1',1', offset 3',2'. Stored in inches: (12,12)-(48,36). Plot empty. |  | yes |
| sav-two | A line (1,1)-(4,3) and a circle center (3,2) radius 1, written with Save Drawing. |  | yes |
| big-100 | 10 by 10 circles of radius 0.15, first center (0.4,0.4), spacing 0.5,0.4. |  | yes |
| big-126 | 14 by 9 circles of radius 0.08, first center (0.25,0.25), spacing 0.35: 126 shapes, the most this unregistered copy accepts. |  | yes |

## Not here, and why

- DXF and IGES: the program has no such export. IFF: no writer in the DOS menus. CGM: no CGM driver in this copy. Printer output (Start Print): not configured.
- 3D solids, surfaces and projections: described in the help, absent from the DOS menus seen.
- Aligned (fixed angle) dimension: the macro stopped with "incorrect macro input". A leader with More Points saved an empty drawing. Sketch driven by typed points did not draw a trace. Line Options → Arrowhead added a second long line instead of a head. None of these were kept.
- Image placement, symbol Rename/Delete/Replace/Edit, Merge View, Hide (a display operation), locked layers (no such command), spline end angle.
- Drawings beyond 126 shapes: "MAXIMUM NUMBER OF SHAPES REACHED".
