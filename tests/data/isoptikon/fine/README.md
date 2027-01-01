# Isoptikon 2.0: fine test drawings

Isoptikon 2.0, University of Crete, August 1999, for Windows (run in Wine 11.0). We drew all of these ourselves, by mouse, in January 2027. **The `.iso` files are drawings, not CD images.** They add to the first set in `testdata/`.

For each name there is:

- `NAME.iso`, the program's own format;
- `NAME.emf`, the same drawing exported through an EMF frame from -7.2, 5.6 to 7.4, -5.9 (`sheet-size`: to 5.6, -5.9). Shapes outside the frame are still in the file, only hidden. A few characters of leftover memory stand after the title, often pieces of our own file names;
- `pictures/NAME.png`, the program's own screen after the `.iso` was opened again in a new session.

`mixed`, `seg-w1-dotted` and `text` also have a `.bmp` of the same frame.

Numbers are x, y in drawing units; the sheet is 760 by 1000 dots with 50 dots a unit and 0, 0 in the middle, unless said. Unless said, lines are navy (#000080), 2 dots wide and solid, nothing is filled, and nothing is selected. A mouse position is a whole dot, so a typed number can be off by 0.02.

## Segments and lines

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `seg.iso` | Segment -4, -1 to 4, 2. The base |  | pictures/seg.png | yes |
| `seg-active.iso` | The same, saved while selected | seg: the active flag | pictures/seg-active.png | yes |
| `seg-red.iso` | Red | seg: colour | pictures/seg-red.png | yes |
| `seg-w1.iso` | 1 dot wide | seg: width | pictures/seg-w1.png | yes |
| `seg-w1-dotted.iso` | 1 dot wide, dotted | seg-w1: line style | pictures/seg-w1-dotted.png | yes |
| `seg-w6.iso` | 6 dots wide | seg: width | pictures/seg-w6.png | yes |
| `seg-reversed.iso` | Drawn from 4, 2 to -4, -1. Same picture as seg | seg: order of the ends | pictures/seg-reversed.png | yes |
| `seg-moved.iso` | Dragged by 1, 1: -3, 0 to 5, 3 | seg: moved | pictures/seg-moved.png | yes |
| `seg-deleted.iso` | seg and a segment -4, -3 to 4, -3; then seg deleted. Only the second is left | seg: a deleted object | pictures/seg-deleted.png | yes |
| `line.iso` | Endless line through -4, -1 and 4, 2. Stored where it meets the sheet edges | seg: kind | pictures/line.png | yes |
| `seg-perpendicular.iso` | Segment -5, -3 to 5, -1, and one at right angles to it ending at 1, 3 |  | pictures/seg-perpendicular.png | yes |
| `seg-parallel.iso` | The same base, and a parallel segment -2, 1 to 3, 2 | seg-perpendicular | pictures/seg-parallel.png | yes |
| `seg-midline.iso` | Segment -4, -1 to 4, 1 and the endless line at right angles through its middle |  | pictures/seg-midline.png | yes |
| `divide-segment.iso` | Segment -5, 0 to 5, 0 divided in 5: points at -3, -1, 1, 3 |  | pictures/divide-segment.png | yes |
| `intersection.iso` | Circle r 3 at 0, 0, endless line through -5, -1 and 5, 2, and the two crossing points |  | pictures/intersection.png | yes |

## Shapes

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `rect.iso` | Upright rectangle -3, -2 to 3, 2 |  | pictures/rect.png | yes |
| `rect-fill.iso` | The same, filled yellow | rect: fill | pictures/rect-fill.png | yes |
| `rect-noframe.iso` | Filled yellow, no outline | rect-fill: outline | pictures/rect-noframe.png | yes |
| `triangle.iso` | -3, -2; 3, -2; 0, 3 |  | pictures/triangle.png | yes |
| `parallelogram.iso` | -4, -2; 1, -2; 3, 2; -2, 2 |  | pictures/parallelogram.png | yes |
| `rhombus.iso` | "Equilateral": corners -4, -2 and -2, 2, sides 4.47 | parallelogram: kind | pictures/rhombus.png | yes |
| `trapezium.iso` | -4, -2; 3, -2; 1, 2; -2, 2 | parallelogram: kind | pictures/trapezium.png | yes |
| `angle.iso` | Ends 3, -2 and 0, 3, corner -3, -2 |  | pictures/angle.png | yes |
| `angle-viewing.iso` | "Viewing angle" of the segment -2, -1 to 2, -1 from 0, 2.4: saved as an angle, the segment isn't kept |  | pictures/angle-viewing.png | yes |
| `angle-divided.iso` | Angle with corner -3, -2, and the two segments that cut it in three |  | pictures/angle-divided.png | yes |
| `polygon3.iso` | Regular polygon, 3 sides, radius 3 round 0, 0, first corner at 3, 0 |  | pictures/polygon3.png | yes |
| `polygon12.iso` | 12 sides | polygon3: number of sides | pictures/polygon12.png | yes |
| `polygon-many.iso` | 100 sides, radius 4 | polygon3: number of sides | pictures/polygon-many.png | yes |
| `point.iso` | One point at 2, 1 (the default mark, a circle of radius 0.08) |  | pictures/point.png | yes |

## Circles and arcs

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `circle.iso` | Centre 0, 0, radius 2. Base for the sheet drawings |  | pictures/circle.png | yes |
| `circle-negative.iso` | Centre -5, -3, radius 2 | circle: place | pictures/circle-negative.png | yes |
| `circle-small.iso` | Centre 1, 1, radius 0.4 |  | pictures/circle-small.png | yes |
| `circle-zero.iso` | Radius 0: dragged 3 dots, and the end jumped back to the centre (points closer than 0.3 are joined). Only the centre cross shows | circle-small: radius | pictures/circle-zero.png | yes |
| `arc-ccw.iso` | Radius 3 round 0, 0 from 3, 0 to 0, 3; sweep +90 degrees |  | pictures/arc-ccw.png | yes |
| `arc-cw.iso` | From 3, 0 to 0, -3; sweep -90 | arc-ccw: direction | pictures/arc-cw.png | yes |
| `arc-across0.iso` | From 2, -2 to 2, 2, across angle 0; sweep +90, radius 2.828 |  | pictures/arc-across0.png | yes |
| `arc-half.iso` | "Arc 180" from 3, 0 to -3, 0 |  | pictures/arc-half.png | yes |
| `hyperbolic-line.iso` | "Arc-H-Line" through -2, 1 and 3, 3: half circle with centre 1.3, 0 (a line of the hyperbolic half-plane) |  | pictures/hyperbolic-line.png | yes |
| `hyperbolic-segment.iso` | "Arc-H-Segment": only the part from -2, 1 to 3, 3 | hyperbolic-line | pictures/hyperbolic-segment.png | yes |
| `divide-circle.iso` | Circle radius 3, divided in 6 from 0, 3 |  | pictures/divide-circle.png | yes |
| `tangents-point.iso` | Circle radius 2 round -2, 0 and the two tangents from 3, 2 |  | pictures/tangents-point.png | yes |
| `circle-inverted.iso` | Circle radius 3 round 0, 0; circle radius 1 round 4, 2; its inverse in the first, radius 0.474 |  | pictures/circle-inverted.png | yes |
| `order-drawn.iso` | Red circle r 2 round -1, 0, then blue r 2 round 1, 0 |  | pictures/order-drawn.png | yes |
| `order-front.iso` | The same, then the red one brought to the front: it is now last in the file | order-drawn: order | pictures/order-front.png | yes |

## Triangle constructions (triangle -4, -3; 4, -3; -1, 3)

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `tri-medians.iso` | Three medians |  | pictures/tri-medians.png | yes |
| `tri-heights.iso` | Three heights |  | pictures/tri-heights.png | yes |
| `tri-bisectors.iso` | Three bisectors |  | pictures/tri-bisectors.png | yes |
| `tri-incircle.iso` | "Inscribed": the inner circle and the three outer ones |  | pictures/tri-incircle.png | yes |
| `tri-circumcircle.iso` | "Enclosing": centre 0, -1.25, radius 4.366 |  | pictures/tri-circumcircle.png | yes |
| `tri-euler-circle.iso` | Nine-point circle: centre -0.5, -0.875, radius 2.183 |  | pictures/tri-euler-circle.png | yes |
| `tri-euler-line.iso` | Euler line |  | pictures/tri-euler-line.png | yes |

## Copies (triangle 1, 0; 4, 0; 2, 2)

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `tri-base.iso` | The triangle alone |  | pictures/tri-base.png | yes |
| `tri-rotated.iso` | And a copy turned 30 degrees round 0, 0 | tri-base | pictures/tri-rotated.png | yes |
| `tri-homothety.iso` | And a copy 1.5 times as large from 0, 0 | tri-base | pictures/tri-homothety.png | yes |
| `tri-duplicate.iso` | And a duplicate moved by 0.5, -0.3 | tri-base | pictures/tri-duplicate.png | yes |
| `tri-pasted.iso` | Copy and paste: a second triangle exactly on the first. Same picture as tri-base | tri-base: a second object | pictures/tri-pasted.png | yes |
| `tri-mirrored.iso` | And its mirror image in the segment 0, -4 to 0, 4 | tri-base | pictures/tri-mirrored.png | yes |

## Isoptic curves (the points that see two segments under equal or supplementary angles)

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `isoptic-cubic.iso` | Segments -3, 2 to -1, 2.5 and 1, -1 to 1.5, 1: a cubic |  | pictures/isoptic-cubic.png | yes |
| `isoptic-parallel.iso` | Segments -2, 1 to -1, 2 and 1, 0.5 to 2, 1.5: a conic, two pieces | isoptic-axes: without the lines | pictures/isoptic-parallel.png | yes |
| `isoptic-conic.iso` | Segments -2, 0 to -1, 0 and 1, 2 to 2, 2: a conic |  | pictures/isoptic-conic.png | yes |
| `isoptic-singular.iso` | "Singular": sides -2, 2 to -1, 0 and -1, 0 to 2, 1, which share a corner |  | pictures/isoptic-singular.png | yes |
| `isoptic-axes.iso` | isoptic-parallel with "Canonical axes", "Asymptotic", "Middle line" and "Flexes" added: four endless lines | isoptic-parallel | pictures/isoptic-axes.png | yes |

## Text (box -6, 3 to 1, 1, Courier New 12, black, unless said)

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `text.iso` | `Oak lid 12`. The base |  | pictures/text.png | yes |
| `text-bold.iso` | Bold | text | pictures/text-bold.png | yes |
| `text-italic.iso` | Italic | text | pictures/text-italic.png | yes |
| `text-underline.iso` | Underlined | text | pictures/text-underline.png | yes |
| `text-strike.iso` | Struck out | text | pictures/text-strike.png | yes |
| `text-centre.iso` | Centred | text: alignment | pictures/text-centre.png | yes |
| `text-right.iso` | Right | text: alignment | pictures/text-right.png | yes |
| `text-size20.iso` | Size 20 | text: size | pictures/text-size20.png | yes |
| `text-red.iso` | Red | text: colour | pictures/text-red.png | yes |
| `text-font.iso` | Font Tahoma (from Wine) | text: font | pictures/text-font.png | yes |
| `text-accents.iso` | `Café Müller, 25° ± ½, ærø` in Windows-1252 | text: characters | pictures/text-accents.png | yes |
| `text-lines.iso` | Three lines, box down to 0: `Oak lid`, `turn it once`, `oil it twice` |  | pictures/text-lines.png | yes |
| `text-long.iso` | One line of 314 characters (five sentences), box -6, 4 to 6, -3; longer than a 1-byte length | text: long string | pictures/text-long.png | yes |
| `text-empty.iso` | Box drawn, nothing typed: the file holds `<Enter text here.>` | text | pictures/text-empty.png | yes |
| `text-cleared.iso` | One letter typed and erased: an empty string. Nothing shows | text-empty | pictures/text-cleared.png | yes |

## Sheet (the same circle dragged, each in a new session)

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `sheet-units-10.iso` | 10 dots a unit: radius 10 | circle: units | pictures/sheet-units-10.png | yes |
| `sheet-units-10000.iso` | 10000 dots a unit: radius 0.01. "Identify points" was lowered to 0.00001 for this | circle: units | pictures/sheet-units-10000.png | yes |
| `sheet-origin.iso` | Origin at dot 280, 400: the centre is 2, -2 | circle: origin | pictures/sheet-origin.png | yes |
| `sheet-size.iso` | Sheet 900 by 600 dots, origin 450, 300; circle at 0, 0 | circle: sheet size | pictures/sheet-size.png | yes |
| `sheet-marks.iso` | 1 label a unit across, 5 up | circle: marks | pictures/sheet-marks.png | yes |
| `axes-red.iso` | Red axes | circle: axes colour | pictures/axes-red.png | yes |

## Larger

| File | What is in it | Pair of, what differs | Picture | Opened again |
|---|---|---|---|---|
| `points-many.iso` | Segment and circle divided in 150: 299 point marks |  | pictures/points-many.png | yes |
| `mixed.iso` | Circle, rectangle, yellow triangle, red dashed segment, arc, point, hexagon and the text `Everything` |  | pictures/mixed.png | yes |

## Checks

The reader in `new/notes/isoptikon.py` reads all 85 to the last byte. `new/notes/tools/check.py` compares every drawing with the typed numbers, or what follows from them by geometry: no differences. The curve points of the isoptics satisfy the equal-angle rule to 0.00003 radians.

## Not here

- Already in `testdata/`: empty sheet, all line styles, widths, fills, point marks, turned rectangle, no axes, no numbers, common tangents, circles touching three things, circle through three points, formula curves and graphs, locus script results, pictures on the sheet.
- "Radical axis" drew nothing when we tried it.
- Not tried: hyperbolic "Next" and "Orthogonal", orthogonal circles, Apollonian circle, circles tangent with a centre or through points, the group, involution and animation commands for cubics, "Through constants" variants.
- The program has no layers, dimensions, hatching, groups, symbols or other save formats. Text can't be turned.
