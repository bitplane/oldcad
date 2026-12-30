# Test drawings, ESCAD A.63 (by Andreas Wilcek, Elmstreet Soft), Atari ST
Millimetres, y down as stored. Colour 1, style Solid unless said. batches/ holds the batch file that drew each.
Every .MOD was opened again after a restart of the program (29 Dec 2026); pictures/NAME.png shows that.

**Nine of them hang the program if opened with LADEN (F3) as the first drawing**: those whose stored coordinates have no
width or no height (a single circle, point, text or axis-parallel line, or an ordinate dimension). The pointer stays
busy for ever (watched for 100 s) and only a restart helps. They open with HINZULADEN (add drawing) after
another drawing: their pictures show SQUARE.MOD (the square from (0,0) to (20,20)) plus the file, zoomed out.
- LADEN alone: CROSS, CORNER, FILLSQ, ARC, MIXED, PRUEFUNG, SQUARE, STYLES, WINK and the nine edits of MIXED below
- HINZULADEN onto SQUARE: CIRC20, CIRC30, DIMH, DIMV, LINE1, POINT, TEXT5, TEXTH, TEXTV (TEXTV is cut off at the
  top edge of the picture after "ESCA")

| file | holds |
|---|---|
| LINE1.MOD | line (0,0)-(40,0) |
| STYLES.MOD | four 40 mm lines at y 0,10,20,30 in styles 1 Solid, 2 Dashed, 3 Pointed, 4 Centerline |
| CIRC20.MOD / CIRC30.MOD | circle at (0,0), diameter 20 / 30 (pair) |
| ARC.MOD | circle d 20 broken at its top with BRAK: two arcs |
| POINT.MOD | one point at (10,5) |
| TEXTH.MOD / TEXTV.MOD | "ESCAD 123" at (0,0), size 2.5, horizontal / vertical (pair) |
| TEXT5.MOD | as TEXTH, size 5 (pair) |
| WINK.MOD | 30 degree help line through (0,0), 20 mm each way (type 1) |
| DIMH.MOD / DIMV.MOD | ordinate dimension x=30 ("30.000") / y=15 ("-15.000"): each a line plus a text |
| SQUARE.MOD | four lines, 20 mm square from (0,0), drawn as one chain |
| CROSS.MOD / CORNER.MOD | line (0,0)-(40,0) and line (30,-20)-(30,20) crossing it (batches/CROSS.BAT); CORNER: both cut with TRIM to a corner, (0,0)-(30,0) and (30,-20)-(30,0) (pair) |
| FILLSQ.MOD | SQUARE plus one FILL inside it: a type 8 element, seed (10.115,10.172) (pair with SQUARE) |
| MIXED.MOD | lines (0,0)-(40,0)-(40,30), circle centre (20,15) d 10, point (5,25), text "TEST 1" at (5,35) size 2.5 |
| SQUARE3.APT | APT export of SQUARE with 3 sides picked (top, right, left): 2 moves, ends with PART END line |
| SQUARE4.APT | same with all 4 picked: still only 2 moves, ends with G40G43G50 |
| PRUEFUNG.MOD + .DXF | the save test's six lines and the supplied converter's DXF (AC1006, 6 LINE) |

Edits of MIXED.MOD, each made with one editing command (no batch file; all reopened alone with LADEN):

| file | differs from MIXED.MOD by |
|---|---|
| MOVED.MOD | MOVE-PIC X 5, Y 3 (up): circle centre (20,15) -> (25,12) |
| ROTATED.MOD | ROTA-PIC 90 about (0.187,0): the line x=40 is now (0.19,-39.81)-(30.19,-39.81) |
| ROTTYPE1.MOD | ROTA-PIC 90 about (20.10,0) of the top line: now vertical, x=20.10, y 20.10..-19.90, **stored as type 1**, style 1 |
| MIRRORED.MOD | MIRR-PIC of the line x=40: now (40,0)-(40,-30) |
| SCALED.MOD | SCAL-PIC 2 about (0.189,0): circle centre (39.81,30) r 10; top line (-0.19,0)-(79.81,0) |
| HOTCOPY.MOD | MOVE-HOT-COPY X 20, Y 3 then DELE-HOT: circle now last in the file, centre (40,12) |
| CIRCDASH.MOD | CHDB-PIC-STY 02: circle dashed (one digit) |
| EDITED.MOD | BRAK of the top line at x=20.102; OFFS 4 of the line x=40 (help line x=36, y 3..27, style 3); a new 10 mm line at y=19.84 |
| TEXT2.MOD | CHTEX: text "TEST 2" (one character) |

The DXF converter supplied with ESCAD (DXF\DXF2MOD.PRG), both ways, scale factor 1:

| file | holds | differs / lost |
|---|---|---|
| ALLES.MOD | drawn in ESCAD: MIXED + ARC + STYLES + TEXTV put together with HINZULADEN (12 elements); pictures/ALLES.png | |
| ALLES.DXF | the converter's output from ALLES.MOD (AC1006, layer 0, colour 0): 6 LINE (CONTINUOUS, DASHED, DOT, CENTER), 3 ARC, 1 POINT, 2 TEXT (the converter's log says 3 TEXT, 13 elements: one too many) | y is stored upwards; the full circle is an ARC 0..360; the vertical text has angle 0 |
| PROBE.DXF | written by us for this test (R12): layers OUTLINE (colour 7) and NOTES (colour 3); LINE (0,0)-(40,0), CIRCLE centre (10,15) r 8, ARC centre (30,10) r 10 from 0 to 90, TEXT "DXF TEST" height 2.5 at (0,30) | |
| PROBE.MOD | the converter's output from PROBE.DXF, opened in ESCAD with LADEN; pictures/PROBE.png | y negated; all colour 1, style 1; layers gone |
| KONT.APT | SQUARE.MOD, its 4 sides picked in order (top, right, bottom, left), dat/KONT with "Anfahrbedingungen ?" = 2-Nein: the whole closed contour, four G1 moves |

From the film's rehearsal (29 Dec 2026):

| file | holds |
|---|---|
| KEYLINE.MOD | outline of a flat key: hole of 15 and an arc of the 25 mm ring round (0,0), open between (12,3.5) and (12,-3.5); 11 lines from there round the bit (50..66, 17 below the middle, slot 4 x 8) to the tip at x=70. Opened again with LADEN |
| KEYLINE.APT | its path for the wire, edges clicked in order with the ring last, approach Nein, exit Ja, file end Ja: 11 straight moves; **the ring's arc is missing** |
| pictures/KEYLINE.png | KEYLINE.MOD opened again; the view cuts the ring off, and small gaps show where the edges were clicked |
| KEY.MOD | the film's drawing, a flat key: KEYLINE's outline (ring arc 25 mm, hole 15, 11 lines) plus 8 ordinate dimensions from the ring's centre (x 50, 56, 60, 66, 70; y -17, -3.5, 3.5, Y upwards as the figures read), "PUMP HOUSE KEY" size 4 at x -12, 15.5 above, and "STEEL 3 MM" size 4 at x -12, 27 below (30 Dec 2026) |
| KEY.APT | its path for the wire: 11 straight moves from (12,-3.5) and the ring as G3 (anticlockwise) I-12 J-3.5 back to it; edges clicked in order, approach Nein, arc direction 2-CCW, exit Ja, file end Ja |
| KEY.DXF | KEY.MOD through DXF\DXF2MOD.PRG, factor 1 |
| pictures/KEY.png | KEY.MOD opened again after a restart, then ZOOM Out |
