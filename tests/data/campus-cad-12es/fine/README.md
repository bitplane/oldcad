# Campus CAD 1.2a test drawings: one of each

Made by us in Campus CAD 1.2a, the Spanish release of the Atari ST drafting program by digital workshop, Bochum (the release credits Domingo Querol), in the Hatari emulator (mono ST, 4 MB, EmuTOS 1.4). Nothing here is copied from the program's sample drawings.

**Unless the table says otherwise:** A5 landscape (210 x 148 mm), scale 1:1, layer 1, pen 3, solid line, millimetres from the lower left corner of the sheet. "Base" or LINE is one line (20,30)-(100,30). Numbers without "clicked" were typed; points clicked with the mouse are not round. A blank part of the sheet is not drawn in the picture, so the files for pen numbers look like LINE (the program does not show line widths by default).

**Files:** `NAME.CAD` is the drawing; `NAME.PLT` is the program's plot file of the same drawing (`Ficha > Plotdatei`): the records of the visible layers without layer headers, a second opinion on the numbers. The editor cannot open .PLT or .PLO files, so they have no picture.

**Pictures:** `pictures/NAME.png` is the program's drawing area with `NAME.CAD` loaded again, in an emulator started after all the files had been made (one session loads them one after another). The script read the drawing name in the program's `Blattinformationen` box for each one before accepting the picture.

The layer and drawing-format details are in `../../notes/format.md`; `../../notes/tools/read_cad.py` lists any of these files.

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| LINE.CAD .PLT | the base: one line (20,30)-(100,30) | - | png | yes |
| LINEDIAG.CAD .PLT | line (20,30)-(100,90) | LINE: end point | png | yes |
| LINEVERT.CAD .PLT | line (20,30)-(20,90) | LINE: end point | png | yes |
| TWOLINES.CAD .PLT | base plus line (20,50)-(100,50) | LINE: a second record | png | yes |
| NEGATIVE.CAD .PLT | line (-20,-10)-(50,40); starts outside the sheet | LINE: negative numbers | png | yes |
| BIG.CAD .PLT | line (20,30)-(5000,3000) | LINE: large numbers | png | yes |
| SMALL.CAD .PLT | line (20,30)-(20.01,30.01), 0.01 mm each way | LINE: tiny | png | yes |
| FRACTION.CAD .PLT | line (20.123,30.456)-(100.789,90.987) | LINE: fractions | png | yes |
| UNITCM.CAD .PLT | unit set to Centimetro, typed (2,3)-(10,3); stored 20,30 - 100,30: byte for byte LINE.CAD | LINE: unit of typing only (nothing differs) | png | yes |
| SCALE110.CAD .PLT | sheet scale 1:10, typed (20,30)-(100,30); stored (2,3)-(10,3), header scale 0.1 | LINE: scale; stored = typed x scale | png | yes |
| SCALE21.CAD .PLT | sheet scale 2:1, typed (20,30)-(100,30); stored (40,60)-(200,60), header scale 2 | LINE: scale | png | yes |
| A4.CAD .PLT | A4 landscape, 297 x 210, base line | LINE: sheet size | png | yes |
| A4PORT.CAD .PLT | A4 portrait, 210 x 297, base line | A4: orientation | png | yes |
| A0.CAD .PLT | A0 landscape, 1189 x 841, base line | LINE: sheet size | png | yes |
| LSMLARG.CAD .PLT | base with style M_larg (long dashes), style 2 | LINE: style | png | yes |
| LSMP.CAD .PLT | base with style M_P (dash-dot), style 4 | LINE: style | png | yes |
| LSS2P.CAD .PLT | base with style S_2_P (dash-dot-dot), style 6 | LINE: style | png | yes |
| LSMCORT.CAD .PLT | base with style M_cort (short dashes), style 5 | LINE: style | png | yes |
| LSPUNTO.CAD .PLT | base with style Punto (dotted), style 3 | LINE: style | png | yes |
| LPEN1.CAD .PLT | base with pen Lapiz 1 | LINE: pen | png | yes |
| LPEN2.CAD .PLT | base with pen Lapiz 2 | LINE: pen | png | yes |
| LPEN4.CAD .PLT | base with pen Lapiz 4 | LINE: pen | png | yes |
| LPEN5.CAD .PLT | base with pen Lapiz 5 | LINE: pen | png | yes |
| LPEN8.CAD .PLT | base with pen Lapiz 8 | LINE: pen | png | yes |
| RECT.CAD .PLT | rectangle tool: corner (20,30), 60 x 40; four lines | - | png | yes |
| TRIANGLE.CAD .PLT | triangle tool: side (40,30)-(90,30); three lines | - | png | yes |
| POLYOPEN.CAD .PLT | polyline tool, open: (20,30) (60,30) (60,70) (100,90); three lines | - | png | yes |
| POLYCLOS.CAD .PLT | polyline closed on its start: (20,30) (60,30) (60,70) (20,30) | POLYOPEN: last point | png | yes |
| CIRCLE.CAD .PLT | circle centre (80,70) r 20 (stored as an arc of 360 degrees) | - | png | yes |
| CIRCLE40.CAD .PLT | circle centre (80,70) r 40 | CIRCLE: radius | png | yes |
| CIRCSTY.CAD .PLT | CIRCLE in style M_P, pen 5 | CIRCLE: pen and style | png | yes |
| ARCCCW.CAD .PLT | counterclockwise arc, centre (80,70), start (110,70), sweep +90 | - | png | yes |
| ARCCW.CAD .PLT | clockwise arc tool, same three points: sweep -270 | ARCCCW: direction | png | yes |
| ARCZERO.CAD .PLT | counterclockwise arc across 0 degrees: centre (80,70), start (110,40), sweep +90 | - | png | yes |
| ARC3P.CAD .PLT | three-point arc (50,70) (80,100) (110,70): centre (80,70), sweep -180 | - | png | yes |
| ARCCHAIN.CAD .PLT | two chained three-point arcs, r 20, centres (40,70) and (80,70), sweeps -180, +180 | ARC3P: a second arc | png | yes |
| PERP.CAD .PLT | base plus perpendicular (60,50)-(60,70) | - | png | yes |
| PARALLEL.CAD .PLT | base plus parallel at distance 15: (40,45)-(120,45) | - | png | yes |
| CORNER.CAD .PLT | lines (20,30)-(100,30) and (20,30)-(20,100) | - | png | yes |
| FILLET.CAD .PLT | CORNER filleted, radius 10: shortened lines and a quarter arc | CORNER: fillet | png | yes |
| CHAMFER.CAD .PLT | CORNER chamfered 10 x 10: shortened lines and a third line | CORNER: chamfer | png | yes |
| CROSS.CAD .PLT | lines (20,60)-(120,60) and (70,20)-(70,100) | - | png | yes |
| TRIMMED.CAD .PLT | CROSS trimmed to a corner at (70,60) | CROSS: trim | png | yes |
| RADIAL.CAD .PLT | CIRCLE plus radial line (105,70)-(135,70) | CIRCLE | png | yes |
| TANGENT.CAD .PLT | CIRCLE plus horizontal tangent (60,50)-(110,50) | CIRCLE | png | yes |
| TANJOIN.CAD .PLT | two r 20 circles at (60,70), (150,70) and their common tangent y = 90 | - | png | yes |
| CONCENT.CAD .PLT | CIRCLE plus concentric circle 10 further out (r 30) | CIRCLE | png | yes |
| TEXT.CAD .PLT | HELLO at (30,70), height 5.0, Normal, left | - | png | yes |
| TEXT7.CAD .PLT | height 7.0 | TEXT: height | png | yes |
| TEXT18.CAD .PLT | height 1.8 | TEXT: height | png | yes |
| TEXTDEF.CAD .PLT | height not chosen: stored 2.0 | TEXT: height | png | yes |
| TEXT10.CAD .PLT | height X mm = 10 | TEXT: height | png | yes |
| TEXT30.CAD .PLT | angle 30 | TEXT: angle | png | yes |
| TEXT90.CAD .PLT | angle 90, at (30,40) | TEXT: angle and point | png | yes |
| TEXTITAL.CAD .PLT | Cursiva: slant word 75 instead of 90 | TEXT: italic | png | yes |
| TEXTUNDR.CAD .PLT | underlined | TEXT: underline word 1 | png | yes |
| TEXTCEN.CAD .PLT | centred on a typed (80,70): stored start point (67.5,70) | TEXT: justification moves the point | png | yes |
| TEXTRGT.CAD .PLT | right justified on (80,70): stored (55,70) | TEXTCEN: justification | png | yes |
| TEXTPEN5.CAD .PLT | TEXT with pen 5 | TEXT: pen | png | yes |
| TEXTMUL.CAD .PLT | "varias lineas": FIRST, SECOND, THIRD from (30,90), 9 mm apart; three text records | TEXT | png | yes |
| TEXTLONG.CAD .PLT | "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789" typed at (10,70); the entry field holds 40 characters and each further key overwrites the last, so ...LAZY9 | TEXT: length | png | yes |
| TEXTSIGN.CAD .PLT | AaBbZz !#$%&()*+,-./:;<=>?[]{}@ at (20,70) | TEXT: characters | png | yes |
| TEXTACC.CAD .PLT | é ñ ü ¿ typed with Alt+keypad 130, 164, 129, 168; bytes 82 a4 81 a8. The drawing font shows ü only; é, ñ, ¿ appear as a small triangle | TEXT: high characters | png | yes |
| TEXTEDIT.CAD .PLT | TEXT changed to WORLD with "Modi TEXT" | TEXT: string | png | yes |
| BOX.CAD .PLT | rectangle (30,40) 60 x 50, the outline used for the hatch files | - | png | yes |
| HATCHCON.CAD .PLT | BOX with its contour copied (Rayado > Copiarlo) but not hatched: hidden layer 0 | BOX: hidden layer 0 | png | yes |
| HATCH45.CAD .PLT | hatch 45Grad Izqda (135 degrees), spacing 10 | HATCHCON: hatch record and 8 strokes | png | yes |
| H45R.CAD .PLT | 45Grad Dcha (45 degrees) | HATCH45: pattern | png | yes |
| HCROSS.CAD .PLT | 45Grad Cruz (45 and 135) | HATCH45: pattern | png | yes |
| HVERT.CAD .PLT | Vertical | HATCH45: pattern | png | yes |
| HHOR.CAD .PLT | Horizontal | HATCH45: pattern | png | yes |
| HGRID.CAD .PLT | Modo Cruz (0 and 90) | HATCH45: pattern | png | yes |
| HVAR30.CAD .PLT | Variable, angle 30 | HATCH45: angle | png | yes |
| HDIST5.CAD .PLT | HATCH45 with Distanc 5 | HATCH45: spacing | png | yes |
| HHOLE.CAD .PLT | BOX with circle (60,65) r 15 inside, both copied as contour: strokes stop at the circle | HATCH45: hole | png | yes |
| DIMLINE.CAD .PLT | base with "length of a line" dimension: 80.0, dimension line at y 20.256 | LINE: dim record | png | yes |
| DIMMAN.CAD .PLT | Medidas > Manual, figure typed: ABC | DIMLINE: string | png | yes |
| DIMTOL.CAD .PLT | DIMLINE changed with Modi: figure 100, tolerances +1 and -2 | DIMLINE: figure, tolerances | png | yes |
| DIMDSIGN.CAD .PLT | diameter sign chosen: string starts with byte 1f | DIMLINE: sign | png | yes |
| DIMDOT.CAD .PLT | both ends dots (end bytes 02 02) | DIMLINE: ends | png | yes |
| DIMTICK.CAD .PLT | both ends ticks (03 03) | DIMLINE: ends | png | yes |
| DIMNONE.CAD .PLT | both ends nothing (00 00) | DIMLINE: ends | png | yes |
| DIMSC10.CAD .PLT | sheet scale 1:10, line typed (200,300)-(1000,300): figure 800.0, paper coordinates as DIMLINE | DIMLINE: scale | png | yes |
| DIMCM.CAD .PLT | unit Centimetro: figure 8.0 | DIMLINE: unit of the figure | png | yes |
| DIMLINE2.CAD .PLT | second "length of a line" tool (arrows from outside, figure between): two dimensions of 40.0 over (20,50)-(60,50) and (60,50)-(100,50) | DIMLINE: tool variant | png | yes |
| DIMLINE3.CAD .PLT | third tool (arrows from outside, figure to the right), same two lines | DIMLINE2: tool variant | png | yes |
| DIMARROW.CAD .PLT | base line and an arrow with NOTE: from (50,60) towards (80,80); its length follows the text | LINE | png | yes |
| DIMPT1.CAD .PLT | line (20,30)-(100,70) and dimension between its ends, first variant: 89.4, arrows inside | - | png | yes |
| DIMPT2.CAD .PLT | second variant (arrows outside, figure between) | DIMPT1: tool variant | png | yes |
| DIMPT3.CAD .PLT | third variant (arrows outside, figure beside) | DIMPT2: tool variant | png | yes |
| DIMANG.CAD .PLT | two lines from (20,30) and the angle between them: 45.0 (type 14) | - | png | yes |
| DIMANG2.CAD .PLT | the second angle tool (type 15, no extension data) | DIMANG: tool | png | yes |
| DIMCIN.CAD .PLT | CIRCLE with "inner circle" dimension 40.0 | CIRCLE | png | yes |
| DIMCOUT.CAD .PLT | "outer circle" | DIMCIN: tool | png | yes |
| DIMDIA.CAD .PLT | diameter dimension 40.0 | CIRCLE | png | yes |
| DIMRIN.CAD .PLT | inside radius R20.0 | CIRCLE | png | yes |
| DIMROUT.CAD .PLT | outside radius R20.0 | DIMRIN: tool | png | yes |
| LAYER2.CAD .PLT | base on layer 1, line (20,50)-(100,50) on layer 2 | TWOLINES: layer of second line | png | yes |
| LAYER5.CAD .PLT | base on layer 1, line (20,50)-(100,50) on layer 5 | LAYER2: layer number | png | yes |
| LAYHID.CAD .PLT | LAYER2 with layer 1 hidden (state 0); nothing shows | LAYER2: layer state | png | yes |
| LAYDEL.CAD .PLT | layer 2 got line (20,50)-(100,50), layer 1 made active, layer 2 deleted: no header or record of it is left; byte for byte LINE | LAYER2: layer deleted | png | yes |
| MOVED.CAD .PLT | base moved by (0,20) | LINE: moved | png | yes |
| COPIED.CAD .PLT | base and a copy moved by (0,20): byte for byte TWOLINES | TWOLINES: none | png | yes |
| MIRROR.CAD .PLT | line (20,30)-(60,50), axis line x = 90, mirrored copy | - | png | yes |
| ROTATED.CAD .PLT | line (100,50)-(140,50) and two copies turned 30 and 60 degrees about its start | - | png | yes |
| ORDER.CAD .PLT | lines at y 30, 50, 70, then the first moved up by 60: it is now last in the file | - | png | yes |
| ERASED.CAD .PLT | two lines, the upper erased: gone from the file, byte for byte LINE | TWOLINES: erased | png | yes |
| UNERASED.CAD .PLT | ERASED followed by UNDO: byte for byte TWOLINES | ERASED: undo | png | yes |
| PIECE.CAD .PLT | line (20,60)-(120,60) with the piece between two verticals (x 50, x 90) erased; cut points are near, not exactly on, 50 and 90 | - | png | yes |
| CIRCCUT.CAD .PLT | circle r 30 with a piece erased between two clicked points: one arc of 271.164 degrees | - | png | yes |
| MODLINE.CAD .PLT | two lines; "Modi line" gave the first style M_P, pen 6 | TWOLINES: attribute | png | yes |
| MERGE.CAD .PLT | LINE.CAD loaded, then RECT.CAD added with Ficha > Complem | LINE + RECT | png | yes |
| SYMNORM.CAD .PLT | normal symbol BOX (rectangle (20,30) 20 x 10, reference points (20,30) (40,30)) and one placing at (60,80) | - | png | yes |
| SYMSCALE.CAD .PLT | SYMNORM plus a placing at (120,40) with Vergrösserung 2 | SYMNORM: scaled copy | png | yes |
| SYMTURN.CAD .PLT | SYMSCALE plus a placing at (120,100), second point straight up: turned 90 | SYMSCALE: turned copy | png | yes |
| SYMMIR.CAD .PLT | BOX placed at (20,30), axis line x = 90, mirrored with the box mirror: a second symbol record | SYMNORM: mirrored | png | yes |
| SYMNEST.CAD .PLT | BOX placed at (60,80) and a line, both framed as fixed symbol PAIR: only the line went into PAIR (no nesting) | SYMNORM: second symbol kind | png | yes |
| MANY.CAD .PLT | 300 lines: (20,20)-(60,20) and 299 copies turned by 1.2 degrees about (100,70) | - | png | yes |
| ALL.CAD .PLT | line, rectangle, circle, arc, polyline, dash-dot line in pen 5, text, dimension; second line on layer 2 | - | png | yes |

## Other files

| File | What is in it |
|---|---|
| OURS2.SYM | symbol library made for the SYM files: normal symbol `BOX` (the rectangle 20 x 10, reference points (20,30), (40,30)) and fixed symbol `PAIR` (one line (60,95)-(80,95), reference points (60,80), (80,80)) |
| ALL.PLO, DIMLINE.PLO, TEXT.PLO | plain HP-GL written from the .PLT of the same name by the program's `HPGL Spooler` (all pens, 200 mm/s, offset 0): the drawing as strokes, 40 units per mm |

Earlier drawings of the same program, not repeated here, are in `../` (`testdata/`), among them fixed symbols placed twice and turned (`SYMB3.CAD`), erasing, rounding modes, grid snap and a larger drawing (`GUITARRA.CAD`).

## What the program has that is not here

- **An empty drawing:** `Grabar como` does nothing when the drawing has no elements, both for a new drawing and for one whose only line was erased.
- **Ellipse, spline, freehand, solid fill, polyline as one object, group, attribute, image, 3D:** the program has none of these. A rectangle, triangle or polyline is stored as separate lines.
- **Nested symbols:** a symbol framed inside a new fixed symbol is left out of it (SYMNEST).
- **Other formats:** no older file versions and no DXF. Printer output goes straight from a .PLT to the printer driver; the Graphtec plotter output was not tried.
- **Symbols:** uneven scaling does not exist (one factor); renaming and deleting library symbols were not tried.
- **Dimensions:** the `±`, square, `~` and degree signs and the arrow-direction entries were not tried; tolerances only in DIMTOL.

## Where to be careful

- Some pictures are identical for files that differ: LINE, ERASED, LAYDEL, UNITCM and LPEN1-8 (pen widths are not shown); TWOLINES, COPIED, UNERASED, LAYER2, LAYER5 (same geometry); TEXT and TEXTPEN5; MOVED and LAYHID (one line at y 50); BOX and HATCHCON (the contour is hidden); DIMANG and DIMANG2 (same look, different record types).
- Text of 2 mm and less (TEXT18, TEXTDEF) shows as a small bow tie on the whole-sheet view. The tolerances of DIMTOL are too small to read there.
- In TEXTLONG the entry field holds 40 characters; further keys overwrite the last one.
- TEXTACC: é, ñ and ¿ are stored correctly but the program's lettering draws a small triangle for them.
- DIMMAN and DIMTOL: the figure is stored text and need not match the geometry.
- The drawings MIRROR, ROTATED, PIECE, CIRCCUT and the dimension figures used mouse clicks for picking; see the note above on clicked points.
