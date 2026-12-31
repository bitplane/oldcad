# T-CAD-Y fine test drawings (31 December 2026)

T-CAD-Y V 295020 by T. S. Rose ("Terry"), Atari ST, 1990. Made in the program, in Hatari (colour ST, medium resolution, 4 MB,
EmuTOS 1.4 US), on a copy of the disk with the two file names repaired (see `notes/how-to.md`). Driven by script through the
menus; nothing was edited afterwards.

The program makes **pictures, not objects**. Its formats are `.TEX` (the whole 550 x 175 sheet), `.PEX` (a rectangle of it),
`.POL` (the corners of the last polygon) and `.MAT` (a materials list, text). It has no DXF, plot or older-version export.

All positions below are **sheet pixels as read from the file**: x = column from the left, y = row from the top. A pixel is 1 inch
across and 2.236 inches up on the start-up 45.0*32.0 sheet. The clicks were screen positions (x+1, 2*(y+10)); the emulated
pointer often sat one row higher, so the rows here are the file's, not the typed ones. "Ink" is the box round all the pixels
that are not in EMPTY.TEX.

**Opened again:** after a restart each of the 80 `.TEX` files was loaded with CONFIG > LOAD and the screen compared with the
reader's decode: all 80 match to the pixel (columns 2..545, rows 0..172). Each `.PEX` was put down with part L and matched to the
pixel; each `.POL` was put down with poly L. `pictures/NAME.png` is that screen (`-pex`, `-pol` for the other two). The clock,
memory figure, pattern sample and grid text on it belong to the running program, not to the file. `.MAT` files cannot be
loaded by the program.

## .TEX

| file | exactly what is in it | pair: what differs | ink | picture | opened again |
|---|---|---|---|---|---|
| EMPTY.TEX | the start-up sheet, nothing drawn (only the program's own line along the top and down the right) | - | none | pictures/EMPTY.png | yes |
| DOT.TEX | one pixel: PEN, one click | EMPTY | x 100..100, y 40..40 | pictures/DOT.png | yes |
| LINE.TEX | one line, style 1, width 1, (100,39)-(300,89) | the base for the next 8 | x 100..300, y 39..89 | pictures/LINE.png | yes |
| LINEW3.TEX | the same line, width set with the right button level with entry 3 of the S line list | LINE: width | x 99..301, y 39..89 | pictures/LINEW3.png | yes |
| LINEW6.TEX | the same line, width set level with entry 6 | LINE: width | x 99..301, y 38..90 | pictures/LINEW6.png | yes |
| LINEST2.TEX | the same line, style 2 (long dashes) | LINE: style | x 100..300, y 39..89 | pictures/LINEST2.png | yes |
| LINEST3.TEX | the same line, style 3 (dots) | LINE: style | x 100..300, y 39..89 | pictures/LINEST3.png | yes |
| LINEST4.TEX | the same line, style 4 (dash, dot) | LINE: style | x 100..299, y 39..89 | pictures/LINEST4.png | yes |
| LINEST5.TEX | the same line, style 5 (dashes) | LINE: style | x 100..299, y 39..89 | pictures/LINEST5.png | yes |
| LINEST6.TEX | the same line, style 6 (dash, dot, dot) | LINE: style | x 100..300, y 39..89 | pictures/LINEST6.png | yes |
| LINE2.TEX | LINE and a second line (100,89)-(300,39) crossing it | LINE: one object more | x 100..300, y 39..89 | pictures/LINE2.png | yes |
| CLINE.TEX | continuous line (100,39)-(200,39)-(200,89)-(100,89), 3 segments | - | x 100..200, y 39..89 | pictures/CLINE.png | yes |
| BOX.TEX | BOX (100,39)-(220,79), shown by the program as about 10'0" x 7'5" | the base for fills | x 100..220, y 39..79 | pictures/BOX.png | yes |
| BOXROUND.TEX | the same box, BOX picked with both buttons: rounded corners | BOX: corners | x 100..220, y 39..79 | pictures/BOXROUND.png | yes |
| CIRCLE.TEX | CIRC, centre (200,89), radius 60 across | - | x 140..260, y 62..116 | pictures/CIRCLE.png | yes |
| ELLIPSE.TEX | ELLI, centre (200,89), half-width 100, half-height 20 lines | - | x 100..300, y 69..109 | pictures/ELLIPSE.png | yes |
| ARCHUP.TEX | ARCH, ends (100,89) and (300,89), pulled up towards (200,39) | - | x 100..300, y 65..89 | pictures/ARCHUP.png | yes |
| ARCHDOWN.TEX | ARCH with the same ends, pulled down towards (200,109): the program drew only the two end pixels | ARCHUP: direction | x 100..300, y 89..89 | pictures/ARCHDOWN.png | yes |
| TRIANGLE.TEX | TRIA (100,109) (300,109) (200,39), as clicked to within a row | - | x 100..300, y 40..109 | pictures/TRIANGLE.png | yes |
| PARALLEL.TEX | PARA (100,39) (300,39) (150,89); the program added the fourth corner (350,89) | - | x 100..350, y 40..89 | pictures/PARALLEL.png | yes |
| PEN.TEX | PEN dragged fast (100,89)-(200,49)-(300,89): separate pixels | PENSLOW: speed | x 100..300, y 50..89 | pictures/PEN.png | yes |
| PENSLOW.TEX | PEN dragged slowly (100,89)-(140,69): a joined stroke | PEN: speed | x 100..140, y 70..89 | pictures/PENSLOW.png | yes |
| FAN.TEX | PAT on, LINE from (100,39), pointer led by way of (300,39), (300,59), (300,79) to (300,89): the stretching line leaves its trail | LINE: PAT | x 100..300, y 39..89 | pictures/FAN.png | yes |
| FILLWEAV.TEX | FILL on, pattern 1 of the first set, BOX | BOX: fill | x 100..220, y 39..79 | pictures/FILLWEAV.png | yes |
| FILLSOL.TEX | the same, pattern 2 of the first set (solid) | FILLWEAV: pattern | x 100..220, y 39..79 | pictures/FILLSOL.png | yes |
| FILLCHK.TEX | the same, pattern 6 of the first set (checks) | FILLWEAV: pattern | x 100..220, y 39..79 | pictures/FILLCHK.png | yes |
| FILLBRIK.TEX | the same, pattern 2 of the second set (brick) | FILLWEAV: pattern | x 100..220, y 39..79 | pictures/FILLBRIK.png | yes |
| SFILLCHK.TEX | BOX drawn hollow, then S FILL inside with pattern 6. Pixel for pixel the same as FILLCHK | FILLCHK: way of filling | x 100..220, y 39..79 | pictures/SFILLCHK.png | yes |
| FILLCIRC.TEX | CIRCLE drawn with FILL on, pattern 6 | CIRCLE: fill | x 140..260, y 62..116 | pictures/FILLCIRC.png | yes |
| TWOBOX.TEX | a solid box (100,39)-(220,79), then with FILL off a hollow box (160,59)-(300,99) | INVERT: INVERT | x 100..300, y 39..99 | pictures/TWOBOX.png | yes |
| INVERT.TEX | the same, the second box drawn with INVERT on: its lines are white where they cross the black | TWOBOX: INVERT | x 100..300, y 39..99 | pictures/INVERT.png | yes |
| BLANK.TEX | a checked box, then with FILL and BLANK on a box (140,49)-(180,69): a white hole without outline | FILLCHK: one object more | x 100..220, y 39..79 | pictures/BLANK.png | yes |
| ERASED.TEX | a solid box, then ERASE dragged slowly along (100,59)-(220,59) | FILLSOL: erased | x 100..220, y 39..79 | pictures/ERASED.png | yes |
| UNDO.TEX | BOX, then a circle, then UNDO. Only the box is left: same picture as BOX | BOX | x 100..220, y 39..79 | pictures/UNDO.png | yes |
| BRICKS.TEX | bricks over the area (100,114)-(300,64) | - | x 100..300, y 65..114 | pictures/BRICKS.png | yes |
| STEPSL.TEX | steps: tread 10, riser 8, 6 steps, left button direction (\), placed at (150,49) | STEPSR: direction | x 145..195, y 46..66 | pictures/STEPSL.png | yes |
| STEPSR.TEX | the same with the right button direction (/) | STEPSL: direction | x 95..145, y 46..66 | pictures/STEPSR.png | yes |
| FSBOX.TEX | F/shape box, width 96, height 48 (inches), placed at (200,64), which became its bottom left | - | x 200..296, y 43..65 | pictures/FSBOX.png | yes |
| FSCIR.TEX | F/shape cir, radius 48, placed at (200,64), its centre | - | x 152..248, y 44..86 | pictures/FSCIR.png | yes |
| FSELL.TEX | F/shape ell, "width" 96, "hight" 48: these came out as the half-width and half-height | FSBOX: shape | x 104..296, y 44..86 | pictures/FSELL.png | yes |
| FSDIAM.TEX | F/shape diam, width 96, height 48, placed at (200,64), its left point | FSBOX: shape | x 200..296, y 54..75 | pictures/FSDIAM.png | yes |
| TEXT.TEX | "Test 123", type 0, angle 0, size 13, at the click (100,89) | the base for text | x 101..162, y 78..89 | pictures/TEXT.png | yes |
| TEXTBOLD.TEX | type 1 | TEXT: type | x 101..163, y 78..89 | pictures/TEXTBOLD.png | yes |
| TEXTLITE.TEX | type 2 (light) | TEXT: type | x 101..162, y 78..89 | pictures/TEXTLITE.png | yes |
| TEXTSLNT.TEX | type 4 (slanted) | TEXT: type | x 103..168, y 78..89 | pictures/TEXTSLNT.png | yes |
| TEXTUNDL.TEX | type 8 (underlined) | TEXT: type | x 100..164, y 78..91 | pictures/TEXTUNDL.png | yes |
| TEXTOUTL.TEX | type 16 (outlined) | TEXT: type | x 100..177, y 77..90 | pictures/TEXTOUTL.png | yes |
| TEXTSM.TEX | size 6 | TEXT: size | x 101..162, y 83..89 | pictures/TEXTSM.png | yes |
| TEXTBIG.TEX | size 26 | TEXT: size | x 102..225, y 66..89 | pictures/TEXTBIG.png | yes |
| TEXT90.TEX | angle 900: reads upwards | TEXT: angle | x 89..100, y 27..88 | pictures/TEXT90.png | yes |
| TEXT180.TEX | angle 1800: upside down, at (300,89) | TEXT: angle and place | x 238..299, y 89..100 | pictures/TEXT180.png | yes |
| TEXT270.TEX | angle 2700: reads downwards, at (100,39) | TEXT: angle and place | x 100..111, y 41..102 | pictures/TEXT270.png | yes |
| TEXTLONG.TEX | "The quick brown fox jumps over the lazy dog 0123456789 !#$%()+=" at (50,89): cut off at the right edge of the sheet | TEXT: length | x 51..548, y 76..91 | pictures/TEXTLONG.png | yes |
| SHAPE.TEX | TRIA (120,39) (120,79) (180,79), lopsided on purpose | the base for the next 5 | x 120..180, y 40..79 | pictures/SHAPE.png | yes |
| COPIED.TEX | SHAPE, then COP/MOV: the area (100,34)-(200,84) copied 200 to the right | SHAPE: copy | x 120..380, y 40..79 | pictures/COPIED.png | yes |
| MOVED.TEX | the same with COP/MOV picked with both buttons: moved, nothing left behind | COPIED: move | x 320..380, y 40..79 | pictures/MOVED.png | yes |
| TURNED.TEX | SHAPE, then Tur: a copy turned 90 degrees, put 200 to the right. The broken lines and the stray line on top are the program's own | SHAPE: turn | x 120..407, y 40..79 | pictures/TURNED.png | yes |
| MIRRTB.TEX | SHAPE flipped top to bottom (h-MIR-V, click) | SHAPE: mirror | x 120..180, y 39..78 | pictures/MIRRTB.png | yes |
| MIRRLR.TEX | SHAPE flipped left to right (h-MIR-V, both buttons) | SHAPE: mirror | x 120..180, y 40..79 | pictures/MIRRLR.png | yes |
| PARTS.TEX | a checked box (100,39)-(220,79); the four .PEX files below were cut from it | FILLCHK | x 100..220, y 39..79 | pictures/PARTS.png | yes |
| PARTPUT.TEX | empty sheet with PARTBOX.PEX put down by part L, its top left at (300,89) | - | x 310..430, y 93..133 | pictures/PARTPUT.png | yes |
| POLY2.TEX | POLY with 2 points (100,39) (200,39); POLY2.POL saved from it | - | x 100..200, y 39..39 | pictures/POLY2.png | yes |
| POLY3.TEX | POLY (100,39) (200,39) (200,89); POLY3.POL | POLY2: one point more | x 100..200, y 39..89 | pictures/POLY3.png | yes |
| POLY5.TEX | POLY (100,39) (250,20) (350,69) (300,129) (140,110), left open; POLY5.POL | - | x 100..350, y 20..129 | pictures/POLY5.png | yes |
| POLYCLOS.TEX | POLY (100,39) (200,39) (200,89) and back on (100,40): the program then also drew a line to where the right button was pressed (400,139); POLYCLOS.POL | POLY3: closed | x 100..400, y 39..139 | pictures/POLYCLOS.png | yes |
| POLYLOAD.TEX | POLY3.POL put down by poly L, first corner at (300,89) | POLY3: loaded | x 300..400, y 89..139 | pictures/POLYLOAD.png | yes |
| MATCONC.TEX | MAT concrete, "readymix", depth 0.5, price 50, BOX; MATCONC.MAT. Same picture as BOX | BOX | x 100..220, y 39..79 | pictures/MATCONC.png | yes |
| MATGLASS.TEX | MAT glass, "plain", size 0, price 00.68, BOX; .MAT says 76 s.ft, 51.68. The sheet is just the box | MATBRICK: material only | x 100..220, y 39..79 | pictures/MATGLASS.png | yes |
| MATBRICK.TEX | MAT bricks, "common", Single, 28.00 per 100, BOX; .MAT says 28 off, 7.84 | MATGLASS: material only | x 100..220, y 39..79 | pictures/MATBRICK.png | yes |
| MATTIMB.TEX | MAT timber lengths, "soft", 4*2, price 00.44, a line (100,109)-(400,109); 25 ft, 11 | - | x 100..400, y 109..109 | pictures/MATTIMB.png | yes |
| MATTWO.TEX | MAT glass twice: "plain" at 00.68 over BOX, "obscure" at 01.20 over a box (250,39)-(370,79) | MATGLASS: a second item | x 100..370, y 39..79 | pictures/MATTWO.png | yes |
| EDGES.TEX | a box and its diagonal clicked as close to the corners of the sheet as the pointer goes, (2,1)-(546,172) | - | x 2..546, y 2..172 | pictures/EDGES.png | yes |
| BOXG45.TEX | GRID 45.0*32.0 (dots every 12 columns = 1 ft), then BOX | BOX: grid dots | x 2..542, y 3..170 | pictures/BOXG45.png | yes |
| GRID45.TEX | the same grid, nothing drawn | BOXG45: the box | x 2..542, y 3..170 | pictures/GRID45.png | yes |
| BOXG22.TEX | GRID 22.0*16.0 (dots every 24 columns), BOX | BOXG45: grid | x 2..530, y 3..165 | pictures/BOXG22.png | yes |
| BOXG09.TEX | GRID 09.0*06.0 (every 60 columns), BOX | BOXG45: grid | x 2..542, y 3..165 | pictures/BOXG09.png | yes |
| BOXG91.TEX | GRID 91.0*65.0 (every 6 columns), BOX | BOXG45: grid | x 2..548, y 3..173 | pictures/BOXG91.png | yes |
| BOXMM.TEX | mm mode, GRID 13.9*9.80 (every 10 columns), BOX | BOXG45: units | x 2..542, y 3..174 | pictures/BOXMM.png | yes |
| EVERY.TEX | one of each: checked box, box, circle, ellipse, dashed line, triangle, arch, diamond, steps, the text "T-CAD-Y one of each", bricks | - | x 20..500, y 9..159 | pictures/EVERY.png | yes |
| MANY.TEX | 45 steps and a large area of bricks, several hundred strokes | - | x 25..540, y 6..169 | pictures/MANY.png | yes |

## .PEX, .POL, .MAT

| file | exactly what is in it | picture | opened again |
|---|---|---|---|
| PART16.PEX | from PARTS.TEX: 16 x 21 pixels, top left (100,39): one whole word per row | pictures/PART16-pex.png | yes |
| PART17.PEX | 17 x 21 from (100,39): one column more, so two words per row | pictures/PART17-pex.png | yes |
| PART32.PEX | 32 x 21 from (100,39): two full words, same size as PART17 | pictures/PART32-pex.png | yes |
| PARTBOX.PEX | 141 x 50 from (90,35): the whole box with a margin | pictures/PARTBOX-pex.png | yes |
| POLY2.POL | N=3; corners (101,49) (201,49) | pictures/POLY2-pol.png | yes |
| POLY3.POL | N=4; corners (101,49) (201,49) (201,99) | pictures/POLY3-pol.png | yes |
| POLY5.POL | N=6; corners (101,49) (251,30) (351,79) (301,139) (141,120) | pictures/POLY5-pol.png (runs off the sheet) | yes |
| POLYCLOS.POL | N=6; corners (101,49) (201,49) (201,99) (101,50) (401,149); one entry fewer than the others | pictures/POLYCLOS-pol.png | yes |
| MATCONC.MAT | CONCRETE, readymix, 0.5, 1 q.yd, 50, 50 | - | cannot be loaded |
| MATGLASS.MAT | GLASS, plain, 0, 76 s.ft, 00.68, 51.68 | - | cannot be loaded |
| MATBRICK.MAT | BRICK, common, Single, 28 off, 0.28, 7.84 | - | cannot be loaded |
| MATTIMB.MAT | TIMBER LENGTHS, soft, 4*2, 25 ft, 00.44, 11 | - | cannot be loaded |
| MATTWO.MAT | GLASS: plain 76 s.ft at 00.68 = 51.68; obscure 76 s.ft at 01.20 = 91.2 | - | cannot be loaded |

POL positions are Atari screen pixels: x = sheet column + 1, y = sheet row + 10.

## Things to know when testing a reader

- Same pixels in different files, on purpose: BOX = UNDO = MATCONC; MATGLASS = MATBRICK; FILLCHK = SFILLCHK.
  BOX.TEX still differs from UNDO.TEX in 6 bytes: the padding bits after column 549 hold rubbish.
- A `.TEX` stores no grid, unit, scale, layer or object. The grid dots are ordinary pixels.

## Not here, and why

- Colour: the program has none (only colours 0 and 3 are used).
- Sheets 1 to 5, overlay and ANIM: kept in memory only; what they save is an ordinary `.TEX`.
- Tur/Mag magnify: it sets single pixels (DOT covers one pixel). DISC FRE, measure, cr/wire: nothing is saved.
- HAR1/har2 (screen dump to a Panasonic printer) and PRINT to printer or serial: no file.
- MAT blocks, timber sheet, plastic sheet, plastic lengths, T&G, ROOF: the same kind of list as the five here.
- Accented letters: not typed (US keyboard). An empty text is not drawn, so there is none.
- Negative or very large numbers: there is nowhere to type a position.

The older set in `testdata/` (29 and 30 December) has a few more drawings, among them a brick wall with a door.
