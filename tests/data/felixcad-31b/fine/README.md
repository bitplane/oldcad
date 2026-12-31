# Fine test drawings made in FelixCAD 3.1b (Felix Computer Aided Technologies GmbH, Berlin, 1997, Windows 95)

184 drawings, one kind of thing in each, made on 31 December 2026 with the evaluation version (30 days) under Wine 11. Drawn by us in empty new drawings: inch defaults, layer 0, unless said. Same names and coordinates as the FelixCAD 5 set (`programs/felixcad/new/testdata/fine`) where both have the thing, so the two can be compared.

**How they were made.** Commands typed at the program's own command line or sent from its Lisp (`(command "LINE" "1,1" "5,3" "")`), and for the rows marked *entmake* the object or table entry was made with Lisp's `entmake`/`tblmake`, because the command only works through a dialog. The program itself wrote every file.

**Files of each drawing**

| File | What |
|---|---|
| `NAME.flx` | FLX 3.0, the program's own format |
| `NAME-flx21.flx` | FLX 2.1 (`SAVEAS21`) |
| `NAME-r12.dwg` | AutoCAD R12 |
| `NAME-r13.dwg`, `NAME-r14.dwg` | AutoCAD R13 and R14, for 55 of the drawings, one of each kind |
| `NAME.dxf` | DXF, R12 |
| `NAME.wmf` | Windows metafile of the drawing's extents |
| `listings/NAME.txt` | the program's own listing of the tables and every object (`tblnext`, `entget`), written before the save. Angles in radians, six decimals |
| `pictures/NAME.png` | the FLX 3.0 file opened again after the program was closed and restarted |

**Opened again.** Every FLX 3.0 file, after a restart; all show what the table says. The other formats were opened again for a sample: `all`, `hatch-a0`, `dim-hor`, `text-accent`, `part-nested`, `att-insert`, `polyline-bspline` and `viewport` in all five; they look the same as the FLX 3.0, except `viewport-flx21`, which is empty (see below). The WMF files were not opened. For all DXF files the kinds and numbers of objects agree with the listings.

## Lines, layers, line types

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| empty | nothing | |
| line | LINE (1,1)-(5,3) | the base for most rows here |
| line-end54 | (1,1)-(5,4) | line: end y |
| line-3d | (1,1,0)-(5,3,2) | line: end z |
| line-negative | (-1,-1)-(-5,-3). Outside the opening view, so the picture is empty | line: signs |
| line-large | (1000000,2000000)-(5000000,3000000), then ZOOMFIT | line: size |
| line-small | (0.001,0.001)-(0.005,0.003), then ZOOMFIT | line: size |
| line-fraction | (1.234567890123,1.1)-(5.3333333333333,3.7) | line |
| lines-two | line, then (1,3)-(5,1) | line: second object |
| lines-swapped | the same two, drawn in the other order | lines-two: order |
| lines-chained | one LINE command: (1,1) (5,3) (7,1); two objects | |
| line-deleted | line and (1,3)-(5,1), the second deleted before the save | line, lines-two |
| line-moved | line, MOVE by (1,2) | line |
| line-rotated | line, ROTATE 90 about (1,1) | line |
| line-mirrored | line, MIRROR about x = 6, original kept | line |
| line-layer-walls | line on layer WALLS, layer colour 7 | line: layer |
| line-layer-doors | line on layer DOORS | line-layer-walls: name |
| line-layer-blue | WALLS with layer colour 5 | line-layer-walls: layer colour |
| line-layer-off, -frozen, -locked | WALLS colour 5, switched off, frozen, locked; current layer 0. The first two show nothing | line-layer-blue: layer state |
| line-layer-dashdot | WALLS colour 5, layer line type DASHDOT | line-layer-blue: layer line type |
| layers-three | layer 0 (1,1)-(5,3), WALLS colour 1 (1,2)-(5,4), DOORS colour 3 (1,3)-(5,5) | |
| line-color-red, -blue, -200, -byblock | line, own colour 1, 5, 200, 0 | line, and each other: colour |
| line-thick | line, thickness 1.5 | line |
| line-elevation | line drawn with ELEVATION 2: z is 2 at both ends | line |
| linetype | (1,1)-(8,3), own line type DASHDOT; all seven of `APPLIC\INCH.LIN` loaded | |
| linetype-loaded | the same line, continuous, the seven loaded | linetype |
| linetype-border | BORDER | linetype |
| linetype-ltscale2 | LTSCALE 2 | linetype |
| many-400-lines | 400 short lines, 20 by 20, from (1,1), 0.5 apart in x and 0.4 in y (*entmake*) | |

## Circles, arcs, points

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| circle-r2, circle-r3 | CIRCLE centre (5,4), radius 2, 3 | radius |
| circle-thick | thickness 1.5 | circle-r2 |
| circle-ucs | coordinate system with origin (2,1), turned 90 about X; circle centre (3,3) radius 2 in it. Seen edge on | circle-r2: direction (0,-1,0) |
| arc | ARC (3,3) (5,5) (7,3): centre (5,3) radius 2, 0 to 180 | |
| arc-reversed | the same points from the other end. Stored the same | arc |
| arc-across0 | centre (5,4) radius 2, from 300 to 60 through 0 | arc |
| point | POINT (3,3). One dot | |
| point-thick | thickness 1.5 | point |
| point-style | PDMODE 34, PDSIZE 0.5 | point |

## Polylines and faces

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| rectangle | RECTANGLE (2,2)-(7,5) | |
| ngon6, ngon5 | NGON with 6, 5 sides, side (4,3)-(6,3) | number of sides |
| trapezoid | insertion (2,4), angle 0, first diameter 3, length 5, second 1. Four LINEs | |
| ellipse | centre (5,4), points (8,4) and (5,6). A closed polyline of 31 points | |
| polyline | POLYLINE (2,2) (6,2) (6,5) | |
| polyline-closed | closed with C | polyline |
| polyline-arc | (2,2) (5,2), then arc to (5,5) | polyline: bulge |
| polyline-thick | thickness 1.5 | polyline |
| polyline-fillet | FILLET, radius 0.5 | polyline |
| poly-wide | (2,2) (8,2) (8,5), width 0.3 | |
| poly-taper | width 0.2 to 0.6 | poly-wide: widths |
| polyline-five | (2,2) (4,5) (6,2) (8,5) (10,2) | |
| polyline-bspline | the same after SPLINE, 8 segments | polyline-five |
| polyline-curve | the same after PCURVE, 3 steps, tension 0.5 | polyline-five, polyline-bspline |
| chain, chain-closed | CHAIN (2,2) (6,2) (6,5), open and closed | closing |
| ring | RING inner 1, outer 2, centre (5,4) | |
| ring-disc | inner 0, outer 2 | ring |
| face2d | 2DFACE (2,2) (6,2) (2,5) (6,5) | |
| face2d-triangle | three corners | face2d |
| face2d-thick | thickness 1.5 | face2d |
| face3d | 3DFACE (2,2,0) (6,2,1) (6,5,2) (2,5,3) | |
| face3d-hidden-edge | first edge hidden (*entmake*) | face3d |
| poly3d, poly3d-closed | POLY3D (2,2,0) (6,2,1) (6,5,2) | closing |
| polyface | PFACE, corners (2,2,0) (6,2,0) (4,5,0) (4,3,3), faces 1-2-4, 2-3-4, 3-1-4 | |
| mesh3x2 | polygon mesh 3 by 2: (2,2,0) (2,5,0) (4,2,1) (4,5,1) (6,2,0) (6,5,0) (*entmake*) | |
| hide-source | 3DFACE (2,2) (6,2) (6,5) (2,5) at z 0 and LINE (1,3,-1)-(8,4,-1) | |
| hide-result | what HIDE makes of it: lines only, the hidden ones on layer HIDE | hide-source |

## Text (all *entmake*; style STANDARD, font TXT)

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| text-h02, text-h05 | `Test 123` at (2,3), height 0.2, 0.5 | height |
| text-other | `Test 124`, height 0.5 | text-h05: last letter |
| text-rot45 | angle 45 | text-h05 |
| text-center, -right, -middle, -top-left, -middle-left, -bottom-left, -top-right, -middle-center | height 0.5, that alignment at (5,3) | each other: alignment |
| text-aligned, text-fit | between (2,3) and (8,3), height 0.5 | alignment |
| text-wide2 | width factor 2 | text-h05 |
| text-slant15 | slant 15 | text-h05 |
| text-backward | mirrored, at (8,3) | text-h05 |
| text-upside-down | | text-h05 |
| text-accent | `é ü ° ø`. The é is stored, but the font has no shape for it | |
| text-codes | `%%c20 45%%d %%p0.1 %%uunder%%u` | |
| text-space | one space. Nothing to see | |
| text-empty | an empty text and line | line |
| text-long | about 205 letters, height 0.1, at (1,3) | |
| text-two-lines | `First line` at (2,5), `Second line` at (2,4); two objects | |
| text-style-simplex, text-style-complex | style NOTES with font SIMPLEX, COMPLEX | font |
| text-style-vertical | style NOTES, vertical, at (2,8). Stored as vertical, but the program draws it level | text-h05 |
| text-style-set | style NOTES: SIMPLEX, fixed height 0.3, width 1.5, slant 15 | text-style-simplex: style |

## Hatches (RECTANGLE (2,2)-(7,5), pattern ANSI31, unless said)

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| hatch-a0, hatch-a45 | angle 0, 45 | angle |
| hatch-scale2 | factor 2 | hatch-a0 |
| hatch-ansi37 | pattern ANSI37 | hatch-a0 |
| hatch-circle | in a circle (5,4) radius 2 | hatch-a0: outline |
| hatch-hole | rectangle with circle (4.5,3.5) radius 1 left out | hatch-a0 |
| hatch-exploded | exploded to lines, factor 4 | hatch-a0 |

## Dimensions

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| dim-hor | DIMHOR (2,3) (7,3), line through (4,5): 5.00 | base for the `dim-hor-` rows |
| dim-ver | (2,2) (2,6) through (4,4): 4.00 | |
| dim-ali | aligned (2,2) (6,5) through (3,5): 5.00 | |
| dim-rot30 | turned 30, the same points through (3,6) | dim-ali |
| dim-rad, dim-dia, dim-center | circle (5,4) radius 2: radius, diameter (picked at (7,4)), centre mark | kind |
| dim-angle3p | vertex (2,2), (7,2), (6,6), arc through (5,3.5) | |
| dim-angle-lines | the angle between LINE (2,2)-(7,2) and LINE (2,2)-(6,6) | dim-angle3p |
| dim-ord-x | ordinate X of (3,2), leader to (3,5) | |
| dim-ord-x-side | X of (3,2), leader to (7,2) | dim-ord-x: leader |
| dim-ord-y | Y of (3,2), leader to (7,2) | dim-ord-x-side: X or Y |
| dim-hor-text | typed text `about 5` | dim-hor |
| dim-hor-scale2 | DIMSCALE 2 | dim-hor |
| dim-hor-ticks | DIMTSZ set to 0.2 with `setvar`. It is stored, but the program still drew arrows | dim-hor |
| dim-hor-slash, dim-hor-circle | slashes, filled circles instead of arrows, chosen in the DIMTYPE dialog | dim-hor: end marks |
| dim-hor-suffix | DIMPOST `<> mm` | dim-hor |
| dim-hor-tolerance, dim-hor-limits | +0.1, -0.2, as tolerance, as limits | each other, dim-hor |
| dim-hor-alternate | DIMALT, millimetres in brackets | dim-hor |
| dim-hor-above | DIMTAD, text above the line | dim-hor |
| dim-hor-colors | line 1, extension 3, text 5 | dim-hor |
| dim-hor-loose | DIMASO 0: plain lines and text from the start | dim-hor-exploded |
| dim-hor-exploded | exploded afterwards | dim-hor |
| dim-style | saved style BIGTEXT, text and arrows 0.3 | dim-hor |
| dim-moved-text | text moved to (6,5.5) | dim-hor |
| dim-oblique | extension lines at 60 | dim-hor |
| dim-chain | (2,3) (4,3) through (3,5), continued to (7,3) | |
| dim-baseline | the same, from the first point | dim-chain |

## Parts and attributes

MARK is a circle (3,3) radius 1 and a line (2,3)-(4,3), base (3,3). TAG is a rectangle (1,1)-(3,2) and an attribute PARTNO, "Part number?", value 100, height 0.2, at (1.2,1.3), base (1,1).

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| part-define | MARK defined, not inserted. Nothing to see | |
| part-insert | MARK at (3,3) | part-define |
| part-insert-s2, -xy, -r45, -mirrored | scale 2; X 2 Y 3 Z 2; angle 45; X scale -1 | part-insert |
| part-insert-twice | at (3,3) and (7,5) | part-insert |
| part-insert-exploded | exploded | part-insert |
| part-nested | PAIR, holding MARK at (3,3) and at (6,3) turned 90, inserted at (4,4) | |
| part-byblock | contents colour 0, inserted with colour 1 and colour 5 | |
| part-file | MARK written out with PARTEXP; only this one file, no thumbnail | |
| xref | `C:\T\LINE.FLX` attached as BASE at (2,1), and a circle (6,4) radius 1.5. Needs `line.flx` in `C:\T` | |
| group | line and circle in the group G1, "line and circle" | |
| att-define | the attribute definition alone (*entmake*, as the next three) | |
| att-define-invisible, -constant, -preset | with that setting | att-define |
| att-partdef | TAG defined, not inserted. Nothing to see | |
| att-insert | TAG at (2,4), value 100 | att-partdef |
| att-insert-250 | value 250 | att-insert |
| att-insert-invisible | invisible attribute | att-insert |
| att-insert-r45-s2 | angle 45, scale 2 | att-insert |
| att-insert-two | a second attribute COLOUR, "Colour?", `red`, at (1.2,1.6) | att-insert |

## Settings, views, layout (each with `line`, unless said)

| Name | Exactly what is in it | Pair and what differs |
|---|---|---|
| units-architectural | LUNITS 4, LUPREC 4, with DIMHOR (2,5) (7.5,5) through (4,6) | |
| units-decimal4 | LUNITS 2, LUPREC 4, the same | units-architectural |
| angle-units-radians | AUNITS 3, AUPREC 3 | line |
| angle-base90, angle-clockwise | ANGBASE 90; ANGDIR 1 | line |
| limits-a4 | limits (0,0)-(210,297) | line |
| grid-snap | grid and snap on, SNAPUNIT 0.5,0.25 | line |
| base-point | INSBASE (1,2,0) | line |
| user-values | USERI1 1234, USERR1 56.75 | line |
| current-settings | current layer WALLS (colour 5), colour 3, thickness 1.5, elevation 2, text size 0.7 set after the line was drawn | line |
| view-named | saved view CORNER, height 4, width 6, centre (3,2) (*tblmake*) | line |
| view-iso | line and circle seen from (-1,-1,1) | |
| ucs-named | saved coordinate system TILTED: origin (2,1,0), X (1,0,0), Y (0,0,1) (*tblmake*) | line |
| ucs-current | coordinate system moved to (2,1) first, so the line is stored as (3,2)-(7,4) | line |
| xdata | extended data for OLDTEST on the line: `hello`, 42, 2.5, (7,8,9), 100000 (*entmake*) | line |
| paper-space-line | line and circle (6,4) radius 1.5; LINE (0.5,0.5)-(9,0.5) on the layout | |
| viewport | line and circle; one viewport (1,1)-(8,7) on the layout; saved on the layout | |
| viewport-model | saved in the model | viewport |
| viewports-two | viewports (1,1)-(6,7) and (7,1)-(12,7) | viewport |
| light-point, light-spot, light-distant | a light LAMP at (5,5,3) aimed at (3,2,0), 20% ambient; a part on layer RENDER_LIGHTS | kind of light |
| all | LINE (1,1)-(4,3), CIRCLE (6,4) r 1.5, ARC (8,1) (9,2) (10,1), hexagon side (2,6)-(3,6), ELLIPSE (8,6) (10,6) (9,7), POINT (1,8), 2DFACE (7,7) (8,7) (8,8) (7,8) (a bow tie), RING 0.5/1 at (12.5,1), text `Test 123` height 0.2 at (1,0.3), DIMHOR (4,6) (6,6) through (5,7) | |

## Things a reader should know
- `paper-space-line`, `viewport`, `viewport-model` and `viewports-two` in FLX 2.1 are **empty**. The program itself drops everything when a drawing with a layout is saved as 2.1.
- The program stores an ELLIPSE, RECTANGLE, NGON, CHAIN and RING as polylines, so nothing in the file tells them apart.
- Two saves of one drawing differ in a few bytes: memory addresses and the time.
- Every file holds the paths `C:\T\NAME` (the folder used) and `C:\FELIX31\...`; no names or accounts.

## Not here, and why
- Printing or plotting: this setup has no printer.
- BMP: `BMPOUT` writes only a small picture of the screen; `../att-insert.bmp` is one.
- R13 and R14 for every drawing: they go only through the Save As dialog, so one of each kind was made.
- Four-point angles, SKETCH, raster pictures and the shaded output of RENDER were not made. The format of the dimension style record is not worked out, though `dim-style` holds one.
- Paragraph text, solids, true ellipses and splines: the manual describes none (RTEXT was not tried).
