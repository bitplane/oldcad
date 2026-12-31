# DeltaCad 2.4: one thing per file

Made in DeltaCad 2.4 (Midnight Software, August 1997) under Wine 11, with typed coordinates. Each NAME has NAME.DC (the program's own file) and NAME.DXF (its only export), and a picture of each opened again in a restarted program: pictures/NAME.png and pictures/NAME-dxf.png. Colors are palette numbers. The files were saved by driving the menus, so coordinates below are what was typed. "Offset" means relative to the previous point.

The older pairs in ../ are not repeated here.

| Files | What is in it | Pair of: what differs | Pictures (DC, DXF) |
| --- | --- | --- | --- |
| EMPTY | Blank Default sheet. |  | DC, DXF |
| LINE | Line (0,0)-(2,1). The base for most pairs. | empty | DC, DXF |
| LINE-REVERSED | Same line picked from (2,1) to (0,0). The file does not differ in geometry. | line: pick order | DC, DXF |
| LINE-FALLING | Line (0,1)-(2,0). | line: slope | DC, DXF |
| LINE-FALLING-REVERSED | The falling line picked from (2,0). | line-falling: pick order | DC, DXF |
| LINE-NEGATIVE | Line (-3,-2)-(-1,-0.5). | line: negative | DC, DXF |
| LINE-FRACTION | Line (0.1234,0.5678)-(2.3456,1.9999). | line: four decimals | DC, DXF |
| LINE-LARGE | Line (10000,20000)-(15000,22500). | line: large | DC, DXF |
| LINE-TINY | Line (0,0)-(0.0003,0.0002). | line: tiny | DC, DXF |
| LINE-CONTINUED | Continued line (0,0), (2,0), (2,1), (1,1.5). Stored as three lines. | line | DC, DXF |
| LINE-CONTINUED-CLOSED | Continued line (0,0), (2,0), (1,1.5), (0,0). | line-continued: closed | DC, DXF |
| TWO-LINES | Lines (0,0)-(2,1) and (0,-1)-(2,0). | line: second object | DC, DXF |
| LINES-SLOPES | 17 lines from (0,0) to (2,0), (2,.25), (2,.5), (2,1), (2,1.5), (2,2), (1.5,2), (1,2), (.5,2), (.25,2), (0,2), (-1,2), (-2,2), (-2,1), (-2,.25), (-2,-1), (1,-2), in that order. For the slope bits of the line subtype. | line | DC, DXF |
| COLORS-ALL | 16 horizontal lines x -3 to -1, from y=2 downwards by 0.25, in palette order, colors 0 to 15. | line: color | DC, DXF |
| LINE-GREEN | line in color 2. | line: color | DC, DXF |
| LINE-BLUE | line in color 4. | line: color | DC, DXF |
| LINE-WHITE | line in color 15 (white, so the picture is blank). | line: color | DC, DXF |
| STYLE-HIDDEN | line, Hidden pattern (1). | line: pattern | DC, DXF |
| STYLE-CENTER | line, Center pattern (2). | line: pattern | DC, DXF |
| STYLE-PHANTOM | line, Phantom pattern (3). | line: pattern | DC, DXF |
| STYLE-CUTTING | line, Cutting pattern (4). | line: pattern | DC, DXF |
| STYLE-BREAK | line, Break pattern (5). | line: pattern | DC, DXF |
| STYLE-STITCH | line, Stitch pattern (6). | line: pattern | DC, DXF |
| STYLE-ARROW | line, Arrow pattern (7). Arrowhead at (0,0), the first pick. | line: pattern | DC, DXF |
| STYLE-DOUBLE-ARROW | line, Double Arrow pattern (8). | style-arrow | DC, DXF |
| ARROW-REVERSED | Arrow line picked from (2,1): arrowhead at (2,1). | style-arrow: pick order | DC, DXF |
| ARROW-FALLING | Arrow line (0,1) to (2,0), head at (0,1). | style-arrow: slope | DC, DXF |
| ARROW-FALLING-REVERSED | Arrow line (2,0) to (0,1), head at (2,0). | arrow-falling: pick order | DC, DXF |
| ARROW-UP | Arrow line (0,0) to (0,1.5), head at the bottom. | style-arrow: vertical | DC, DXF |
| ARROW-DOWN | Arrow line (0,1.5) to (0,0), head at the top. | arrow-up: pick order | DC, DXF |
| ARROW-LEFT | Arrow line (2,0) to (0,0), head at (2,0). | style-arrow: horizontal | DC, DXF |
| WEIGHT-THIN | line, Thin (weight 0). | line: weight | DC, DXF |
| WEIGHT-THICK | line, Thick (weight 2). | line: weight | DC, DXF |
| POINT | Permanent red point (1,0.5). | empty | DC, DXF |
| POINT-BLACK | The same point in black. | point: color | DC, DXF |
| POINTS-EQUALLY-SPACED | Equally Spaced: (0,0), offset (0.5,0.25), Enter twice. The file holds three points, (1,0.5), (1.5,0.75), (2,1); the first two typed positions are not in it. | point | DC, DXF |
| POINTS-MID | Mid Points tool between (0,0) and (2,1), 3 interior points. | point | DC, DXF |
| POINT-TEMPORARY | line, then a Temporary point at (1,-1). The point is saved all the same. | line | DC, DXF |
| CIRCLE | Center-Radius circle, centre (1,0), radius 0.625. | empty | DC, DXF |
| CIRCLE-BOX | Box circle from corner (0,0) with offset (2,2). | circle: tool | DC, DXF |
| CIRCLE-3POINTS | Three Points circle: (1,0), offset (-1,1), offset (-1,-1). | circle: tool | DC, DXF |
| CIRCLE-FILLED | circle with the Filled style (pattern 9). | circle: fill | DC, DXF |
| CIRCLE-RED | circle in color 1. | circle: color | DC, DXF |
| ARC | Center-Radius Arc, centre (0,0), radius 1, first pick (1,0), sweep typed 90 with the pointer on the clockwise side: quarter from (0,-1) to (1,0). | empty | DC, DXF |
| ARC-CLOCKWISE | The same with -90 typed. The pointer still sets the side, and the result is 270 degrees from (0,1) to (1,0). | arc | DC, DXF |
| ARC-270 | Sweep 270 typed, same result as arc-clockwise. | arc-clockwise | DC, DXF |
| ARC-ACROSS-ZERO | Centre (0,0), first pick (1,-1), sweep 90: from -45 to 45 degrees, radius 1.4142. | arc: crosses 0 | DC, DXF |
| ARC-3POINTS | Three Point Arc (1,0), (0,1), (-1,0). | arc: tool | DC, DXF |
| ARC-3POINTS-REVERSED | Three Point Arc (-1,0), (0,1), (1,0). Differs in the subtype only. | arc-3points: pick order | DC, DXF |
| ELLIPSE | Centre (0,0), axis angle 0, radii 1.5 and 0.5. | circle | DC, DXF |
| ELLIPSE-90 | The same with axis angle 90. | ellipse: angle | DC, DXF |
| ELLIPSE-135 | The same with axis angle 135. | ellipse: angle | DC, DXF |
| ELLIPSE-FILLED | ellipse, Filled. | ellipse: fill | DC, DXF |
| ELLIPSE-PARALLELOGRAM | Parallelogram ellipse: corners (0,0), offset (2,0), offset (1,1). | ellipse: tool | DC, DXF |
| ELLIPTICAL-ARC | Elliptical Arc (0,0), offset (0.75,1.25), offset (1.75,-0.75). | empty | DC, DXF |
| ELLIPTICAL-ARC-REVERSED | The same three points from the far end. Differs in the subtype only. | elliptical-arc: pick order | DC, DXF |
| RECTANGLE | Corners (0,0) and (2,1). | empty | DC, DXF |
| RECTANGLE-CENTER | Center tool: centre (1,0.5), offset (1,0.5). Same rectangle. | rectangle: tool | DC, DXF |
| RECTANGLE-RED | rectangle in color 1. | rectangle: color | DC, DXF |
| RECTANGLE-HOLE | Filled rectangle (0,0)-(2,1) with a filled white circle, centre (1,0.5), radius 0.25, on top. The only kind of hole the program has. | circle-filled | DC, DXF |
| PARALLELOGRAM | Corners (0,0), offset (2,0), offset (0.5,1). Stored as a polygon. | rectangle | DC, DXF |
| TRIANGLE | (0,0), offset (2,0), offset (-0.5,1). | rectangle | DC, DXF |
| HEXAGON | Multi-Sided: centre (0,0), 6 sides, corner (1,0). | triangle | DC, DXF |
| POLYGON | Polygon (0,0), (2,0), (2,1.5), (1,0.75), (0,1.5): concave. | triangle | DC, DXF |
| POLYGON-FILLED | polygon, Filled. | polygon: fill | DC, DXF |
| POLYLINE-MANY-VERTICES | Polygon with 41 points in a zigzag (x step 0.1, y +-0.5). | polygon: size | DC, DXF |
| SPLINE-OPEN | Spline through (0,0), offsets (1,1), (1,-0.5), (1,0.5). | line | DC, DXF |
| SPLINE-CLOSED | Continuous Spline through (0,0), offsets (2,0), (0.25,1.75), (-2.5,-0.25). | spline-open | DC, DXF |
| TEXT | "SLOT A" at (0,0), DejaVu Math TeX Gyre 12 pt (Wine's default). | empty | DC, DXF |
| TEXT-SIZE-18 | 18 point. | text: size | DC, DXF |
| TEXT-ANGLE-45 | Angle 45. | text: angle | DC, DXF |
| TEXT-ANGLE-NEGATIVE | Angle typed -90, stored 270. | text: angle | DC, DXF |
| TEXT-CHAR-SPACING | Extra inter-character spacing 0.1. | text: spacing | DC, DXF |
| TEXT-RED | Color 1. | text: color | DC, DXF |
| TEXT-FONT-SANS-BOLD | DejaVu Sans Bold. | text: font | DC, DXF |
| TEXT-FONT-SANS-BOOK | DejaVu Sans Book. | text-font-sans-bold: style | DC, DXF |
| TEXT-TWO-FONTS | "SERIF" at (0,0) in the default font, "SANS" at (0,-1) in DejaVu Sans Bold: two font table entries. | text | DC, DXF |
| TEXT-JUST-CENTER | Justification button Center. | text: justification | DC, DXF |
| TEXT-JUST-RIGHT | Justification button Right. | text: justification | DC, DXF |
| TEXT-JUST-FULL | Justification button Full. | text: justification | DC, DXF |
| TEXT-ANCHOR-TOP-RIGHT | Insertion point dot top right. | text: anchor | DC, DXF |
| TEXT-ANCHOR-MIDDLE-CENTER | Insertion point dot middle centre. | text: anchor | DC, DXF |
| TEXT-ACCENTS | cafe with e acute, u umlaut, o slash, degree, plus-minus, pound, in Windows-1252. A capital O slash was sent and arrived lower case. | text: accents | DC, DXF |
| TEXT-FRACTION | The fraction codes \(3/8) and \(3\8) typed as text. Stored literally. | text | DC, DXF |
| TEXT-LONG | 30 words, 209 characters, from (-4,0). | text: length | DC, DXF |
| TEXT-MULTILINE | Multi Line, width 2, three typed lines (Ctrl+Enter). | text | DC, DXF |
| TEXT-MULTILINE-CENTER | The same, Center. | text-multiline: justification | DC, DXF |
| TEXT-MULTILINE-SPACING | Extra inter-line spacing 0.2. | text-multiline: spacing | DC, DXF |
| TEXT-WRAPPED | Multi Line, width 1, "ONE TWO ... EIGHT" wrapped by the program. Wraps are stored as NUL bytes. | text-multiline | DC, DXF |
| DIM-HORIZONTAL | Horizontal dimension, origins (0,0) and (2,0), label (1,1). | empty | DC, DXF |
| DIM-RED | Color 1. | dim-horizontal: color | DC, DXF |
| DIM-PRECISION-0 | Precision 0. | dim-horizontal: precision | DC, DXF |
| DIM-PRECISION-4 | Precision .0001. | dim-horizontal: precision | DC, DXF |
| DIM-FRACTION | Precision "3 5/16". | dim-horizontal: precision | DC, DXF |
| DIM-FEET-INCHES | Precision 3'-2 3/8", origins (0,0) and (38.375,0). Subtype 1, label with fraction codes. | dim-horizontal: units | DC, DXF |
| DIM-ARROWS-OUT | The other arrow direction. | dim-horizontal: arrows | DC, DXF |
| DIM-TEXT-18 | Dimension font 18 pt. | dim-horizontal: size | DC, DXF |
| DIM-PARALLEL | Angled dimension (0,0), (3,2), line angle 30, label offset (-1,0.75), text Parallel to Dimension (weight byte 2). | dim-horizontal | DC, DXF |
| TWO-OBJECTS | line and a circle centre (1,0) radius 0.625. | line | DC, DXF |
| GROUP-SIMPLE | two-objects made into group PAIR, default base point. | two-objects: grouped | DC, DXF |
| GROUP-BASEPOINT | Base point set to (1,0) before grouping. | group-simple: base point | DC, DXF |
| GROUP-MOVED | group-simple moved (Move Objects, 1,0.5 typed). | group-simple: moved | DC, DXF |
| GROUP-ROTATED | group-simple rotated 90. | group-simple: angle | DC, DXF |
| GROUP-SCALED | group-simple scaled 0.5. | group-simple: scale | DC, DXF |
| GROUP-MIRRORED | group-simple mirrored in a line x=-0.5 (the line stays). | group-simple: mirrored | DC, DXF |
| GROUP-NESTED | Group INNER (two-objects) and a line (0,-1)-(2,-1), grouped as OUTER. | group-simple: nesting | DC, DXF |
| LINE-MOVED | line moved with 1,0.5 typed. | line: moved | DC, DXF |
| LINE-COPIED | line copied to offset (0,-1) with the Copy switch. | two-lines | DC, DXF |
| LINE-ROTATED | line rotated 90 about its centre. | line: rotated | DC, DXF |
| LINE-SCALED | line scaled 2 about its centre. | line: scaled | DC, DXF |
| LINE-MIRRORED | line mirrored in a line x=-0.5. | line: mirrored | DC, DXF |
| LINE-RECOLORED | line, then color 1 set on the selection. | line: color changed after drawing | DC, DXF |
| LINE-ERASED | two-lines with the second one erased: it is gone from the file. | two-lines: erased | DC, DXF |
| LINE-ERASED-ALL | line, erased. Same size as empty. | empty | DC, DXF |
| LINE-SPLIT | line split at its middle. | line: split | DC, DXF |
| CORNER-BEFORE | Lines (0,0)-(2,0) and (3,0.5)-(3,2). | two-lines | DC, DXF |
| CORNER | The two joined with Create Corner. | corner-before | DC, DXF |
| CHAMFER | Create Chamfer, length 0.5: three lines. | corner | DC, DXF |
| FILLET | Create Radius, radius 0.5: two lines and an arc (arc subtype 0). | corner | DC, DXF |
| ZORDER | Filled red rectangle (0,0)-(2,1), then filled blue (1,0.5)-(3,1.5). | rectangle | DC, DXF |
| ZORDER-TOP | The red one brought to the front: the records change places. | zorder: order | DC, DXF |
| LAYER-SECOND | New layer HOLES, line on it. | line: layer | DC, DXF |
| LAYER-TWO-LINES | A line on default and one on HOLES. | two-lines: layer | DC, DXF |
| LAYER-OFF | layer-two-lines with HOLES turned off. | layer-two-lines: visibility | DC, DXF |
| LAYER-RENAMED | The default layer renamed OUTLINE. | line: name | DC, DXF |
| LAYER-EMPTY | A second layer SPARE with nothing on it. | line: layer table | DC, DXF |
| LAYERS-THREE | Lines on default, HOLES and NOTES. | layer-two-lines | DC, DXF |
| LINE-CHANGE-LAYER | line moved to HOLES with Change Layer. | layer-second | DC, DXF |
| SCALE-2 | Drawing scale 2. | line: scale | DC, DXF |
| SCALE-MM | Drawing scale 25.4, line (0,0)-(50.8,25.4). | line: scale | DC, DXF |
| INIT-VIEW | Drawing Init Size and Pos.: X 1.5, Y 0.5, scale 2. | line: header view | DC, DXF |
| DRAWING-DATA-ARROW | Drawing Data: arrow length 0.5. (Saving the dialog also rounds the hidden gap 0.03125 to 0.0313.) | line: header | DC, DXF |
| DRAWING-DATA-ALL | Every Drawing Data value changed: extension gap .11, extra .22, text gap .33, leader .44, short arrow .55, dashes and gaps .61 to .73 (phantom, centre, hidden, cutting, stitch, break), variable .74 and 1.75, arrow .76, ratio 4.5, thickness .031 .032 .033, no view scaling, Actual Thickness (thin is stored as -0.031). | line: header | DC, DXF |
| TEMPLATE-SIZE-A-LANDSCAPE | The program's SIZE_A_L border template with our line. | line: template | DC, DXF |
| TEMPLATE-SIZE-D | The program's SIZE_D template with our line. | line: template | DC, DXF |
| EVERYTHING | A line, point, circle, arc, ellipse, rectangle, triangle, spline, filled pentagon, text and dimension. |  | DC, DXF |
| MANY-POINTS | 299 points by Equally Spaced from (-4,-2), step (0.025,0.01). | point | DC, DXF |
| MANY-LINES | 200 vertical lines from x=-4 step 0.04, heights 1.0 to 3.7 repeating every ten. | line | DC, DXF |

## Symbol library

TAGGED.SYM: section Marks with two symbols. "Circle tag" is a circle (radius 1) with the text TAG at its centre; "Half moon" is a Three Point Arc (1,0), (0,1), (-1,0) and the line (-1,0)-(1,0). Pictures: Circle tag, Half moon. ../LINEBOX.SYM and ../FIXTURE.SYM cover one symbol and nested groups.

## Seen in the pictures and exports

- DXF drops arrowheads, circle, ellipse and rectangle-hole fills (the filled rectangle and polygon stay as SOLID) and turns splines into chords. White lines come back black.
- Multi Line text goes out as one DXF TEXT per line. On reopening, the lines of the multiline, centred and wrapped samples sit on top of each other.
- The DXF importer of 2.4 overflows on large coordinates: LINE-LARGE.DXF holds the right numbers, but reopens with one end wrong (saved again, 22500 came back as -20449.6729), so LINE-LARGE-DXF looks steep.
- LINE-TINY fills the window as a blob because the fitted view magnifies the line width. LINE-WHITE (native) is white on white. The point pictures were taken at view scale 1, the others after View All and one zoom out.

## What is not here

- Printing: there is no printer in this setup, and printing writes no drawing file. Copy puts a metafile and bitmap on the Windows clipboard, which were not captured.
- Ellipses have no unequal scaling in groups (a group has one scale). No hatching, symbol attributes, freehand or 3D exist in this program.
- Fonts are the ones Wine offers (DejaVu), so no Windows 95 face names.
- The Tangent circle, the Angled, Perpendicular, Parallel line tools and Multiple Windows make ordinary records and were left out. Diameter, radius, angle, leader and oblique dimensions are in ../.
