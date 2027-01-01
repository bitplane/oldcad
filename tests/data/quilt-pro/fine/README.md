# Quilt-Pro 1.0: one kind of thing per file

Made in Quilt-Pro (by Quilt-Pro Systems, 1994; the program calls itself version 1.1) under
Windows 3.1, as drawings of our own. A second set beside `../`, which holds the first one and
which these compare with (`testdata/...` below).

- Drawings were clicked at 100% zoom with Grid Snap on (half inch grid), unless the table says
  otherwise. Positions are inches from the top left of the work area, x right, y **down**.
- Unless said: one patch, white fill (colour 16), black solid pen 1.
- Every file was opened again after the program had been restarted. The picture in
  `pictures/` is the program showing it, with the file name in the title bar: drawings at
  100% (BIG at fit), layouts as they open (fitted). Blocks were opened after File > New,
  because Block > Open adds a block to whatever is on the screen.
- A project (`.PRJ`) is opened with File > Open Project, a block (`.BLK`) with Block > Open.
- The program writes no export format.

| File | What is in it | Objects | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|---|
| `RECT.PRJ` | rectangle (0.5, 0.5) to (2.5, 1.5) | 1 |  | RECT.png | yes |
| `CIRCLE.PRJ` | circle, centre (1.5, 1.5), radius 1; points stored as positions | 1 |  | CIRCLE.png | yes |
| `OVAL.PRJ` | oval, centre (2, 1.5), half width 1.5, half height 0.5; 48 points | 1 |  | OVAL.png | yes |
| `EQTRI.PRJ` | equilateral triangle, base (0.5, 2) to (2.5, 2) | 1 |  | EQTRI.png | yes |
| `HEXAGON.PRJ` | hexagon, left corner (0.5, 1.5), right corner (2.5, 1.5) | 1 |  | HEXAGON.png | yes |
| `LONGDIA.PRJ` | long diamond, tips (0.5, 1.5) and (2.5, 1.5) | 1 |  | LONGDIA.png | yes |
| `SHORTDIA.PRJ` | short diamond, same tips | 1 | LONGDIA: the type | SHORTDIA.png | yes |
| `LINE.PRJ` | line (0.5, 0.5) to (2.5, 1.5) | 1 |  | LINE.png | yes |
| `POLYGON.PRJ` | L-shaped polygon, six corners | 1 |  | POLYGON.png | yes |
| `PIE90.PRJ` | pie, centre (2, 2), start (3, 2), end (2, 1): a quarter | 1 |  | PIE90.png | yes |
| `PIE270.PRJ` | pie clicked the other way round, start (2, 1), end (3, 2): three quarters | 1 | PIE90: start and end exchanged | PIE270.png | yes |
| `PIEFLIP.PRJ` | PIE90 after Flip Vert: centre (2, 1), start (2, 2), end (3, 1) | 1 | PIE90: flipped (start and end change places) | PIEFLIP.png | yes |
| `ARC90.PRJ` | arc, centre (2, 2), from (3, 2) anticlockwise to (2, 1) | 1 | PIE90: type only | ARC90.png | yes |
| `ARC270.PRJ` | arc from (2, 1) anticlockwise to (3, 2): three quarters | 1 | ARC90: direction | ARC270.png | yes |
| `ARC0.PRJ` | arc across 0 degrees, from -45 to +45 degrees, radius 0.707 | 1 |  | ARC0.png | yes |
| `ARCFLIP.PRJ` | ARC90 after Flip Horiz: centre (3, 2), start (3, 1), end (2, 2) | 1 | ARC90: flipped (start and end change places) | ARCFLIP.png | yes |
| `ARCROT.PRJ` | ARC90 turned a quarter turn anticlockwise | 1 | ARC90: turned | ARCROT.png | yes |
| `POINTARC.PRJ` | ARC90 with its end dragged by Point to (1, 1), off the circle: it only gives the direction (135 degrees) | 1 | ARC90: end point | POINTARC.png | yes |
| `POINTCIR.PRJ` | circle whose right point was dragged by Point to (3.5, 1.5). The program draws the ellipse in the box of points 2 to 5, so point 1 is no longer the middle | 1 | CIRCLE: one point | POINTCIR.png | yes |
| `SIZEDCIR.PRJ` | CIRCLE made half as big with Size: centre (2, 2), radius 0.5, stored as positions | 1 | CIRCLE: sized | SIZEDCIR.png | yes |
| `CIRCSM.PRJ` | circle drawn at 100% zoom, centre (1.5, 1.5), radius 0.5. Points 2 to 5 are stored as **offsets from the centre**, and the program reopens it **centred on (0, 0)**: see the picture | 1 | CIRCLE: radius | CIRCSM.png | yes |
| `CIRCZOOM.PRJ` | the same circle drawn at 200% zoom: stored as positions and reopens where it was drawn | 1 | CIRCSM: only the zoom it was drawn at | CIRCZOOM.png | yes |
| `CIRC2.PRJ` | a circle of radius 1 at (1.5, 1.5) and one of radius 0.5 at (3.5, 1.5); the second is stored as offsets and reopens at (0, 0) | 2 |  | CIRC2.png | yes |
| `OVALROT.PRJ` | OVAL turned a quarter turn | 1 | OVAL: turned | OVALROT.png | yes |
| `RECT90.PRJ` | RECT turned a quarter turn about (1.5, 1): negative y, and 0.001 rounding | 1 | RECT: turned | RECT90.png | yes |
| `ROT15.PRJ` | RECT turned 15 degrees anticlockwise, with Rotation Increments 15 | 1 | RECT: turned | ROT15.png | yes |
| `ORIGIN.PRJ` | square (0, 0) to (1, 1) | 1 |  | ORIGIN.png | yes |
| `ROTNEG.PRJ` | ORIGIN turned 45 degrees: negative coordinates | 1 | ORIGIN: turned | ROTNEG.png | yes |
| `MOVED.PRJ` | the square (0.5, 0.5)-(1.5, 1.5) moved by (1, 0.5) | 1 | testdata/BASE.PRJ: moved | MOVED.png | yes |
| `COPIED.PRJ` | the same square and a copy of it made with Copy, 1.5 to the right | 2 |  | COPIED.png | yes |
| `DELETED.PRJ` | two squares drawn, the left one deleted: it is gone from the file | 1 | testdata/TWO.PRJ: one deleted | DELETED.png | yes |
| `UNGROUP.PRJ` | two squares grouped and ungrouped again: both group -1 | 2 | testdata/GROUPED.PRJ: ungrouped | UNGROUP.png | yes |
| `TWOGRP.PRJ` | four squares in two groups, numbered 2 (top pair) and 3 (bottom pair) | 4 |  | TWOGRP.png | yes |
| `NESTED.PRJ` | two squares grouped, then all three grouped: one group (5), no nesting is kept | 3 |  | NESTED.png | yes |
| `BACK.PRJ` | a red square (0.5-1.5) with a blue one (1-2) drawn over it, then the blue one sent to the back: blue is now first in the file | 2 | testdata/OVERLAP.PRJ: order | BACK.png | yes |
| `PAINTED.PRJ` | the white square, selected and painted red (colour 5) | 1 | testdata/RED.PRJ: painted afterwards | PAINTED.png | yes |
| `BLACK.PRJ` | square filled with colour 1, black | 1 | testdata/BASE.PRJ: fill | BLACK.png | yes |
| `COL256.PRJ` | fill (223, 32, 63) and pen (159, 55, 40) picked from the 256-colour boxes, pen 3 wide | 1 | testdata/BASE.PRJ: colours, width | COL256.png | yes |
| `FABRIC16.PRJ` | square filled with the fabric in place 16 | 1 | testdata/FABRIC.PRJ: place | FABRIC16.png | yes |
| `WIDE5.PRJ` | pen 5 wide | 1 | testdata/WIDE.PRJ: width | WIDE5.png | yes |
| `DASH3.PRJ` | dashed pen 3 wide. The file says dash; Windows draws a wide dashed line solid | 1 | testdata/DASH.PRJ: width | DASH3.png | yes |
| `INVIS.PRJ` | no pen and no fill: the picture shows nothing but the grid, and the square is in the file | 1 | testdata/NOPEN.PRJ, NOBRUSH.PRJ | INVIS.png | yes |
| `FINE.PRJ` | Snap off: rectangle from 13/96 inch to (113/96, 86/96), i.e. clicks on odd screen dots | 1 |  | FINE.png | yes |
| `TINY.PRJ` | one square; a second one 6 dots (1/16 inch) across was also drawn and is not in the file | 1 |  | TINY.png | yes |
| `BIG.PRJ` | rectangle 40 x 30 inches, drawn zoomed out | 1 |  | BIG.png | yes |
| `TITLE40.PRJ` | square; title typed as 40 characters, 29 kept | 1 | testdata/BASE.PRJ: title | TITLE40.png | yes |
| `NOTITLE.PRJ` | square saved with an empty title | 1 | testdata/BASE.PRJ: title | NOTITLE.png | yes |
| `ACCENT.PRJ` | square; accented title, Windows ANSI bytes | 1 | testdata/BASE.PRJ: title | ACCENT.png | yes |
| `MANY.PRJ` | 240 squares of 1/4 inch, 24 across and 10 down from (0, 0), each row filled with the next colour, 1 to 10 | 240 |  | MANY.png | yes |
| `MIX.PRJ` | red square and green right triangle (grouped, group 1), blue circle (centre (2.5, 1), radius 1), hexagon in fabric 16, magenta pie with dashed pen, line 4 wide, Bezier curve, four-cornered polygon | 8 |  | MIX.png | yes |
| `ONESQ.BLK` | block: one white square, as testdata/BASE.PRJ | 1 | testdata/BASE.PRJ: kind of file | ONESQ_BLK.png | yes |
| `CURVES.BLK` | block: circle (1.5, 1.5) r 1, pie (4, 1.5) r 1, arc (1.5, 3.5) r 1, Bezier (3, 3.5), (3.5, 2.5), (4.5, 4.5), (5, 3.5), oval (5, 2.5) 1 x 0.5 | 5 |  | CURVES_BLK.png | yes |
| `HST.BLK` | block: half square triangle, red (1, 1), (1, 3), (3, 1) and blue (3, 3), (3, 1), (1, 3) | 2 |  | HST_BLK.png | yes |
| `LAY11.PRJ` | layout, one 4 inch block, no border or sash (block: testdata/TESTBLK.BLK, as in all below) | 4 | testdata/LAYOUT.PRJ: 1 x 1 | LAY11.png | yes |
| `LAYBIG.PRJ` | layout, 10 x 10 blocks, empty border 2 and sash 1: 53 x 53 inches, 711 objects | 711 |  | LAYBIG.png | yes |
| `LAYSASH.PRJ` | 2 x 2 blocks, sash 1, no border | 24 | testdata/LAYOUT.PRJ: sash | LAYSASH.png | yes |
| `LAYBORD.PRJ` | 2 x 2 blocks, border 2, no sash | 31 | testdata/LAYOUT.PRJ: border | LAYBORD.png | yes |
| `LAYRECT.PRJ` | 3 across, 2 down; block width 4, height 6: 12 x 12 inches. LA stores the height first | 24 |  | LAYRECT.png | yes |
| `LAYFLIP.PRJ` | 2 x 2, top left block flipped left to right | 16 | testdata/LAYOUT.PRJ: one block | LAYFLIP.png | yes |
| `LAYROT.PRJ` | 2 x 2, top left block turned a quarter turn anticlockwise | 16 | testdata/LAYOUT.PRJ: one block | LAYROT.png | yes |
| `LAYPAINT.PRJ` | 2 x 2, the red patch of the top left block painted colour 14, magenta (Affect Individual) | 16 | testdata/LAYOUT.PRJ: one patch | LAYPAINT.png | yes |
| `LAYTWO.PRJ` | Repeating Sequence 2: TESTBLK in the left column, HST.BLK in the right | 12 | testdata/LAYOUT.PRJ: second block | LAYTWO.png | yes |
| `BORDFIT.PRJ` | 2 x 2, border 2 with testdata/TESTBOR.BOR, Specific Count 3 at the sides and 4 at top and bottom: 12 x 12 inches | 53 | testdata/QUILT.PRJ: fitting | BORDFIT.png | yes |
| `ONPBORD.PRJ` | On Point with empty border 2 and sash 1: 16.31 inches square | 55 | testdata/ONPOINT.PRJ: border, sash | ONPBORD.png | yes |

## Same picture, different file

NOTITLE, TITLE40, ACCENT and TINY show the same square: only the title differs, and TINY's
second square was never stored. PAINTED shows what ../RED.PRJ shows, and ONESQ.BLK what ../BASE.PRJ
shows. INVIS shows nothing by design. DASH3 looks solid because Windows draws it so.

## What isn't here

- An empty drawing: the program refuses to save one ("Can't Save: No patches to save").
- Text, dimensions, hatches, layers, symbols, 3D: the program has none.
- A new border or sash design of our own beyond `../TESTBOR.BOR` and `../TESTSAS.SAS`, a new
  palette, fabrics beyond `../MYCHECK.BMP`, and printing (see `../printed/`).
- A hole in a shape: the program has no such thing.
