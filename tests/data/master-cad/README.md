# Test drawings for Master CAD 1.00 (Atari ST, 1987; Jaime Jerez, Hernan Pisani, Luis F. Alvarez; INDI C.A., published by Michtron)

Made by us in the program. Units are the default meters; coordinates are (x,y) in Plan view; every plain line is stored as a wall from
z=0 to z=3 (the default limit planes) unless said. Grid 1, snap on (except where typed). Pictures (`NAME.png`) show each file
opened again in a freshly started program.

| File | Contents |
|---|---|
| KEYLINE.OBJ | one line (2,3)-(7,5), coordinates typed on the keyboard |
| BOX.OBJ | rectangle x -13..-8, y 5..7 |
| BOXROT.OBJ | BOX moved down 5 (Move), then rotated 90 clockwise about (-5,2): x -7..-5, y 5..10. Same element count as BOX |
| BOXCOPY.OBJ | BOXROT plus a Copy of it 12 to the right (x 5..7) |
| BOXCN.OBJ | a 2 x 2 square (x -13..-11, y 4..6) plus 3 copies made with Copy n, 4 apart |
| BOXCROT.OBJ | rectangle x 2..4, y 5..6 plus a Copy Rotate 90 counterclockwise about (0,0) |
| TRI.OBJ | right triangle (Polygon) (-6,5) (-2,3) (-6,3) |
| TRIHFLIP.OBJ | TRI after H-Flip about x=0; differs from TRI only in the flip |
| SQUARE.OBJ | rectangle x -3..3, y -2..3, z 0..3 |
| PLANES.OBJ | the same rectangle with limit planes set by Planes > Normal (CUT): z 9.85..12. Differs from SQUARE only in z |
| SPIN.OBJ | a rectangle drawn in Front view in 360 Spin mode about the vertical axis at (0,0): a ring, radius 4, z 6..8, 72 faces |
| APPEND.OBJ | rectangle x -6..-2, y 0..3 (object 0), then File > Append of BOX.OBJ (object 1) |
| GROUP.OBJ | APPEND after Select All and Process > Group: same points, both object numbers become 2. Differs from APPEND only in that |
| HICON.OBJ | the same rectangle x -6..-2, y 0..3 drawn between planes z 8 and 11 in HI-CONTAIN mode: 4 walls and a 5-point lid at z 11 (kind 1) |
| ANGLED.OBJ | the same rectangle with Planes > Front Angled, LOW-CONTAIN: lower plane level at z 4, upper plane sloped (z 9 at x -6, 10 at x -2), floor polygon at z 4 |
| POINTS.OBJ | a rectangle with corners moved by Select > Points + Move, then one side moved alone by Select > Elements + Move: an open irregular shape, 4 elements |
| SPINCCW.OBJ | CounterCW SPIN, 90 degrees from the +X direction about (0,0), of a rectangle radius 4..6, z 9..11: 5 segments, 20 faces, open ends |
| TOOLS.fx80.prn | TOOLS.PRF printed by OUTPUT.PRG with the FX80 driver: the bytes sent to the parallel port (Epson graphics), scale 1:100. No picture of its own |
| HIONLY.OBJ | rectangle x -6..-1, y 0..3 drawn between planes z 8 and 11 with HI-CONTAIN only (CUT off): one 5-point polygon at z 11, no walls. HIONLY.png is the exception: the screen when it was saved, not reopened |
| TOOLS.OBJ | polyline (-13,7)(-10,7)(-10,5)(-7,5); triangle (Polygon) (-4,7)(0,7)(0,4); circle (Regular Polygon, 18 sides) centre (6,5) radius 3; clockwise 90 arc from (-13,-1) about (-10,-1); counterclockwise semicircle (-6,-1) to (0,-1); text `TEST 123` at (12,-5); a horizontal dimension `3.00` from (-13,7) to (-10,7) |
| TOOLS.PI3 | screen of TOOLS saved as Degas picture |
| TOOLS.PRF | print file of TOOLS (page frame near the middle of the screen, so `123` of `TEST 123` falls outside). TOOLS.PRF.png is OUTPUT.PRG's preview |
| TOOLS.hpgl | TOOLS.PRF plotted by OUTPUT.PRG (HP Color Pro, ANSI A, scale 1:100), captured from the serial port. Cancelled at "Insert New Page" |

Not made: textures, dimension types 1 and 3, other units.

## FERRY.OBJ: the drawing from the film

A ferry waiting shelter, saved in the film and opened again after a restart (`FERRY.png`, Front view, zoom 1:100).
Eight-sided floor, radius 4, z 0..0.9 (CUT + HI-CONTAIN); eight 0.2 x 0.2 posts, z 0.9..3.5 (Copy Rotate n); seven rail walls,
z 1.1..1.8, one side open; a 360 spun roof (Spin Step 8; profile (4.4,3.4) (4.4,3.6) (0.6,5.2) (0.6,5.8) (0,6.5) in Front view);
all of that turned 22.5 degrees clockwise about (0,0). Then two steps (x -1..1; y -3.7..-4.2, z 0..0.3, and y -3.7..-4, z 0..0.6),
a flood mark post (x -4.8..-4.6, y -3.2..-3, z 0..0.7) and four flat figures 1.8 tall (FRONT-CONTAIN): one near y -7.4 on the
ground, a copy of it on the floor near y -1.4, and two more 1.7 and 3.4 to its right (Copy n).
