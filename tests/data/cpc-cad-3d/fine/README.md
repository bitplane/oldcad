# CAD 3D (DIMensionNEW / Idealogic, Amstrad CPC, 1986): finer test files

45 bodies, each made by us in the program on an emulated CPC 6128 (MAME 0.285, keys sent by script), one fresh start per body. Designed and produced by DIMensionNEW (San Adrián de Besós), marketed by Idealogic S.A. (Barcelona).

Each body is two AMSDOS binary files with their 128-byte header, as they lie on the disk: NAME.BIN (points) and NAME1.BIN (description, 697 bytes). The program writes no other format of a body: no older versions, no export. Its screen picture and printer output are in the set one folder up. Format: ../../notes/format.md, reader: ../../notes/tools/cad3d.py.

Unless the table says otherwise, the name in the file is the file name, date 01/01/86, time 12.00, password CAD.

**Typed**: the outline as X,Y corners (F on the first, U on the others, then E, which joins back to the first), then the answers to the seven treatment questions for each plane: F = FACTOR, A = ALFA, B = BETA, G = GAMMA, X = INCX, Y = INCY, Z = INCZ; answers not listed were 0. A new plane starts from the outline of the one before. The base is CUBE.

Each body was loaded again in a fresh machine. The bytes in memory after loading were compared with the .BIN file (all equal). Its picture shows the program's load screen with the name, above the view in Proyec turned to BETA 20, GAMMA 30. `*.views.png` and `*.dims.png` are the program's Cota screen (plan, elevation, side; then dimensions) for three of them: CUBE's elevation dimension reads 60; ORDER's read 15, 40, 75, 80, 119 (X distances from the leftmost point, in whole units: the file has 14.6, 39.7, 74.6, 79.5, 119.2).

| Files | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| CUBE.BIN, CUBE1.BIN | base: square (-30,30) (30,30) (30,-30) (-30,-30); plane 0 INCZ 40, plane 1 INCZ -40 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | - | pictures/CUBE.png | yes |
| ZDEEP.BIN, ZDEEP1.BIN | CUBE with plane 1 at INCZ -80 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -80 | CUBE: INCZ of plane 1 | pictures/ZDEEP.png | yes |
| ZBACK.BIN, ZBACK1.BIN | CUBE with the two planes in the other order: -40 then 40 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z -40; Z 40 | CUBE: order of planes | pictures/ZBACK.png | yes: looks like CUBE on screen (same wire frame); the planes are stored in the other order |
| ZNEG.BIN, ZNEG1.BIN | both planes at negative depth: -40 and -120 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z -40; Z -120 | CUBE: both INCZ | pictures/ZNEG.png | yes: looks like CUBE (the program centres the body before showing it); Z is what differs |
| ZZERO.BIN, ZZERO1.BIN | both planes at INCZ 0 (two planes on top of each other) <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 0; Z 0 | CUBE: both INCZ | pictures/ZZERO.png | yes |
| INCX.BIN, INCX1.BIN | CUBE, plane 1 also INCX 25 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; X 25 Z -40 | CUBE | pictures/INCX.png | yes |
| INCY.BIN, INCY1.BIN | CUBE, plane 1 also INCY 25 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Y 25 Z -40 | CUBE | pictures/INCY.png | yes |
| ALFA30.BIN, ALFA301.BIN | CUBE, plane 1 also ALFA 30 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; A 30 Z -40 | CUBE | pictures/ALFA30.png | yes |
| ALFAM30.BIN, ALFAM301.BIN | CUBE, plane 1 also ALFA -30 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; A -30 Z -40 | ALFA30: sign | pictures/ALFAM30.png | yes |
| BETA30.BIN, BETA301.BIN | CUBE, plane 1 also BETA 30 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; B 30 Z -40 | CUBE | pictures/BETA30.png | yes |
| GAMMA30.BIN, GAMMA301.BIN | CUBE, plane 1 also GAMMA 30 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; G 30 Z -40 | CUBE | pictures/GAMMA30.png | yes |
| FACUP.BIN, FACUP1.BIN | CUBE, plane 1 also FACTOR .5 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; F 0.5 Z -40 | CUBE | pictures/FACUP.png | yes |
| FACTWO.BIN, FACTWO1.BIN | CUBE, plane 1 also FACTOR 1 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; F 1 Z -40 | FACUP: factor | pictures/FACTWO.png | yes |
| FACMIR.BIN, FACMIR1.BIN | CUBE, plane 1 also FACTOR -2 (turned through the centre) <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; F -2 Z -40 | CUBE | pictures/FACMIR.png | yes |
| TIP.BIN, TIP1.BIN | pyramid: plane 1 FACTOR -1, so all its points are one point <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; F -1 Z -40 | CUBE | pictures/TIP.png | yes |
| ORDER.BIN, ORDER1.BIN | plane 1 with all seven answers: FACTOR .5 ALFA 30 BETA 20 GAMMA 10 INCX 15 INCY -12 INCZ -40 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; F 0.5 A 30 B 20 G 10 X 15 Y -12 Z -40 | CUBE | pictures/ORDER.png | yes |
| FRAC.BIN, FRAC1.BIN | fractions: plane 0 INCX .1 INCY .25 INCZ 33.3; plane 1 INCX -.25 INCY -.15 INCZ -.05 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: X 0.1 Y 0.25 Z 33.3; X -0.25 Y -0.15 Z -0.05 | CUBE | pictures/FRAC.png | yes |
| ZBIG.BIN, ZBIG1.BIN | large depth: INCZ 3000 and -3000 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 3000; Z -3000 | CUBE | pictures/ZBIG.png | yes: only long lines in the picture: the body is far wider than the screen once turned |
| TRI.BIN, TRI1.BIN | triangle (0,30) (30,-20) (-30,-20) <br>Typed: (0,30) (30,-20) (-30,-20) / planes: Z 40; Z -40 | CUBE | pictures/TRI.png | yes |
| HEXAGON.BIN, HEXAGON1.BIN | six-cornered outline <br>Typed: (-20,35) (20,35) (40,0) (20,-35) (-20,-35) (-40,0) / planes: Z 40; Z -40 | CUBE | pictures/HEXAGON.png | yes |
| STAR.BIN, STAR1.BIN | ten-cornered star <br>Typed: (0,50) (12,16) (48,16) (19,-6) (29,-40) (0,-20) (-29,-40) (-19,-6) (-48,16) (-12,16) / planes: Z 40; Z -40 | CUBE | pictures/STAR.png | yes |
| BOWTIE.BIN, BOWTIE1.BIN | outline that crosses itself <br>Typed: (-30,30) (30,-30) (30,30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/BOWTIE.png | yes |
| DUPPT.BIN, DUPPT1.BIN | CUBE with U pressed twice at the second corner (a point stored twice) <br>Typed: (-30,30) (30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/DUPPT.png | yes: same points as CUBE: the second U added nothing. Picture as CUBE |
| TINY.BIN, TINY1.BIN | square 1 by 1, planes at INCZ .5 and -.5 <br>Typed: (0,1) (1,1) (1,0) (0,0) / planes: Z 0.5; Z -0.5 | CUBE | pictures/TINY.png | yes: the picture is a dot: the body is 1 unit wide |
| WIDE.BIN, WIDE1.BIN | corners outside the drawing window: (-150,100) (150,100) (150,-100) (-150,-100) <br>Typed: (-150,100) (150,100) (150,-100) (-150,-100) / planes: Z 40; Z -40 | CUBE | pictures/WIDE.png | yes |
| ARCUP.BIN, ARCUP1.BIN | arc from (-30,0) to (30,0), height 30, then (30,-40) (-30,-40) <br>Typed: (-30,0) arc to (30,0) h 30 (30,-40) (-30,-40) / planes: Z 40; Z -40 | - | pictures/ARCUP.png | yes |
| ARCDOWN.BIN, ARCDOWN1.BIN | ARCUP with height -30 <br>Typed: (-30,0) arc to (30,0) h -30 (30,-40) (-30,-40) / planes: Z 40; Z -40 | ARCUP: sign of the height | pictures/ARCDOWN.png | yes |
| ARCFLAT.BIN, ARCFLAT1.BIN | ARCUP with height 0 <br>Typed: (-30,0) arc to (30,0) h 0 (30,-40) (-30,-40) / planes: Z 40; Z -40 | ARCUP: height | pictures/ARCFLAT.png | yes |
| ARCBACK.BIN, ARCBACK1.BIN | arc drawn right to left: (30,0) to (-30,0) height 30, then (-30,-40) (30,-40) <br>Typed: (30,0) arc to (-30,0) h 30 (-30,-40) (30,-40) / planes: Z 40; Z -40 | ARCUP: direction drawn | pictures/ARCBACK.png | yes |
| ARCTILT.BIN, ARCTILT1.BIN | arc on a sloping chord from (-30,-30) to (30,30), height 20, then (30,-30) <br>Typed: (-30,-30) arc to (30,30) h 20 (30,-30) / planes: Z 40; Z -40 | CUBE | pictures/ARCTILT.png | yes |
| CIRCLE.BIN, CIRCLE1.BIN | two arcs: (-30,0) to (30,0) height 30, then back to (-30,0) height -30 <br>Typed: (-30,0) arc to (30,0) h 30 arc to (-30,0) h -30 / planes: Z 40; Z -40 | ARCUP: two arcs | pictures/CIRCLE.png | yes |
| PLANES3.BIN, PLANES31.BIN | three planes, INCZ 40, 0, -40 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z 0; Z -40 | CUBE: one plane more | pictures/PLANES3.png | yes |
| PLANES8.BIN, PLANES81.BIN | eight planes, INCZ 70 down to -70 in steps of 20 <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 70; Z 50; Z 30; Z 10; Z -10; Z -30; Z -50; Z -70 | PLANES3: number of planes | pictures/PLANES8.png | yes |
| NEWSHAP.BIN, NEWSHAP1.BIN | CUBE, but on the new plane the second corner is moved to (50,50) before placing it <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 [point 1 moved to (50,50)] | CUBE | pictures/NEWSHAP.png | yes |
| NEWCLOS.BIN, NEWCLOS1.BIN | CUBE, but on the new plane the closing corner (first = last point) is moved to (-50,50) <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 [point 4 moved to (-50,50)] | NEWSHAPE: which corner | pictures/NEWCLOS.png | yes |
| RECTIFY.BIN, RECTIFY1.BIN | CUBE, then Rectif on object 0 plane 0: its second corner moved to (50,50), placed at INCZ 40 again <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/RECTIFY.png | yes |
| TWOSAME.BIN, TWOSAME1.BIN | two identical cubes, one object on top of the other <br>Typed: object 0: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 <br>object 1: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/TWOSAME.png | yes: picture as CUBE: the two objects cover each other |
| OBJ3.BIN, OBJ31.BIN | three objects: a square (2 planes), a triangle (3 planes, INCZ 20 0 -20), a pentagon (2 planes, INCZ 60 and 50) <br>Typed: object 0: (-60,30) (-20,30) (-20,-10) (-60,-10) / planes: Z 40; Z -40 <br>object 1: (10,40) (50,40) (30,70) / planes: Z 20; Z 0; Z -20 <br>object 2: (0,-10) (40,-10) (50,-40) (20,-60) (-10,-40) / planes: Z 60; Z 50 | - | pictures/OBJ3.png | yes |
| TURNED.BIN, TURNED1.BIN | CUBE, turned in Proyec (BETA 20 GAMMA 30) and moved with Desp before saving <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/TURNED.png | yes: picture as CUBE; some coordinates are 0.1 off (turning there and back is rounded) |
| ABCDEFG.BIN, ABCDEFG1.BIN | CUBE saved with a 7-letter name and 12-letter date, time and password <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/ABCDEFG.png | yes: picture as CUBE; text fields differ |
| BLANKS.BIN, BLANKS1.BIN | CUBE saved with date, time and password left empty <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/BLANKS.png | yes: picture as CUBE; text fields differ |
| LONGNAM.BIN, LONGNAM1.BIN | CUBE saved with name LONGNAMEXYZ (file LONGNAM) and 15 letters typed for date and password <br>Typed: (-30,30) (30,30) (30,-30) (-30,-30) / planes: Z 40; Z -40 | CUBE | pictures/LONGNAM.png | yes: picture as CUBE; text fields differ |
| OBJ20.BIN, OBJ201.BIN | 20 objects, the most allowed: 8 by 8 squares on a 5 by 4 grid, x -60.. step 30, y 45.. step -30, INCZ 10 and -10 | - | pictures/OBJ20.png | yes |
| MANYPT.BIN, MANYPT1.BIN | outline with six arcs (135 points a plane), four planes INCZ 45 15 -15 -45 <br>Typed: (-60,40) arc to (-20,40) h 20 arc to (20,40) h -20 arc to (60,40) h 20 (60,-40) arc to (20,-40) h -20 arc to (-20,-40) h 20 arc to (-60,-40) h -20 / planes: Z 45; Z 15; Z -15; Z -45 | - | pictures/MANYPT.png | yes |
| MIX.BIN, MIX1.BIN | a bit of everything: a hexagon prism, a tent with an arc and a tip, a star turned by ALFA 18 <br>Typed: object 0: (-90,35) (-50,35) (-30,0) (-50,-35) (-90,-35) (-110,0) / planes: Z 30; Z -30 <br>object 1: (-20,0) arc to (30,0) h 30 (30,-40) (-20,-40) / planes: Z 30; F -0.5 Z 0; F -1 Z -30 <br>object 2: (80,30) (87,10) (108,10) (91,-3) (97,-23) (80,-11) (63,-23) (69,-3) (52,10) (73,10) / planes: Z 20; A 18 Z -20 | - | pictures/MIX.png | yes |

## Checked against the files
All coordinates of all 45 agree with the typed numbers after the treatment formula in format.md, to 0.05 (rounding to one decimal), except TURNED (0.1, see its row). Arcs were checked at their ends only.

## Not here
- Depth beyond the 16-bit range: INCZ 4000 (stored it would be 40000) and -4000 were tried; the program did not finish the second plane, so there is no file. 3000 works (ZBIG).
- A body of one plane: the program offers no save until an object has two planes.
- Colours, line styles, layers, text in the body, dimensions, symbols: the program has none. Text written in Proyec is only on the screen and printout (see ../PRINT.PRN).
