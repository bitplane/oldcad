# Aegis DRAW 2000 V1.00: one of each

Made on 1 January 2027 in DRAW 2000 V1.00 (Aegis Development, 1988; the About box credits William Volk) on an
emulated Amiga (FS-UAE, Kickstart 3.1, started from the Shell). All geometry is our own. Native drawings have no
extension. `NAME.hpgl` is the same drawing plotted by the program (HP 7475A, fit to page, grid off).
`pictures/NAME.png` is the drawing after a restart, opened again and shown with Full Display; all 76 opened.

Coordinates are drawing units, on the default sheet (0,0) to (168,120), scale 1, unless the row says otherwise.
Unless said: colour 3, layer A0, line pattern 0, weight 0, not filled. Positions were typed at the program's ENTER
strip; text anchors, part insertion points and editing picks were clicked with grid snap 5 on.
Read them with `python3 -B -I ../../notes/tools/check-fine.py` (reader: `notes/tools/read-draw-2000.py`).

| File | What is in it | Pair of, and what differs |
| --- | --- | --- |
| line-base | line (20,30)-(100,30) |  |
| line-color4 | the line in colour 4 (green) | line-base: colour; plot pen SP 5 instead of SP 4 |
| line-color11 | the line in colour 11 (yellow) | line-base: colour |
| line-pattern1 | the line in pattern 1 (long dashes) | line-base: pattern |
| line-weight3 | the line in weight 3 (fourth menu sample) | line-base: weight; plot repeats the stroke beside itself |
| line-layer-b0 | the line on layer B0 | line-base: layer 1 |
| line-layer-p0 | the line on layer P0, the last one this copy lets you pick | line-base: layer 15 |
| colors-all | 16 lines x 20-100 at y 10, 16, ... 100, colours 0 to 15 upward |  |
| patterns-all | 9 lines x 20-120 at y 15, 25, ... 95, patterns 0 to 8 |  |
| weights-all | 4 lines x 20-120 at y 30, 45, 60, 75, weights 0 to 3 |  |
| layers-two | line-base on A0 and circle (60,70) r25 on B0 |  |
| layers-b0-hidden | the same with B0 switched off in Layers Shown | layers-two: nothing in the file body differs; the plot leaves the circle out. Reopened, the circle shows |
| rect | rectangle (20,20), 60 x 40 |  |
| polygon-open | polygon (20,20) (60,80) (100,20), not closed |  |
| polygon-closed | the same with (20,20) typed again | polygon-open: one more point |
| circle | circle (60,60) r30 |  |
| arc-0-90 | arc centre (60,40) r40, 0 to 90 degrees |  |
| arc-90-0 | the same typed 90 to 0: the 270 degree arc | arc-0-90: angles swapped |
| arc-300-60 | arc (60,60) r40, 300 to 60 degrees, across zero |  |
| arc-rotated-30 | arc-0-90 turned 30 degrees by Edit > Numeric (box (50,30)-(110,90)) | arc-0-90: centre moved, angles now 30 and 120 |
| ellipse-wide | ellipse (80,60) typed 80 wide, 40 high: radii 40, 20 |  |
| ellipse-tall | ellipse (80,60) typed 40 wide, 80 high | ellipse-wide: radii swapped |
| ellipse-rotated-30 | ellipse-wide turned 30 degrees by Edit > Numeric | ellipse-wide: angle field 0.523599, centre moved |
| freehand | freehand path dragged through (20,20) (30,50) (45,70) (60,55) (75,30) (90,45) (105,80) (120,60), as near as the mouse goes | flags field 8 |
| dim-horizontal | dimension (20,30) length 80 angle 0 |  |
| dim-vertical | dimension (40,20) length 80 angle 90 |  |
| dim-diagonal | dimension (20,20) length 100 angle 30; the label reads 100.0004 |  |
| dim-font-height20 | dim-horizontal with Font Size 5 x 20 | dim-horizontal: last two numbers |
| dim-english-30.5 | dimension (20,30) length 30.5, Units English; the text was shrunk to 2.17857 to fit |  |
| dim-decimal-30.5 | the same with Units Decimal | dim-english-30.5: nothing differs, plot included |
| dim-feet-80 | Units Feet, typed 20',30',80'0",0 | dim-horizontal: same numbers in the file; the plotted label differs (feet) |
| dim-feet-80ft6in | Units Feet, typed 20',30',80'6",0 | dim-feet-80: length 80.5 |
| text-base | "ABC abc 123" at (20,60), Font Size 5 x 10 |  |
| text-height20 | Font Size 5 x 20 | text-base: height |
| text-width10 | Font Size 10 x 10 | text-base: width |
| text-color6 | colour 6 | text-base: colour |
| text-rotated-30 | text at (40,60) turned 30 degrees by Edit > Numeric | text-base: third number 0.523599 |
| text-long | 61 characters, Font Size 2 x 5 |  |
| text-quote | `say "hi" \ back`: quotes and backslash, escaped with a backslash in the file |  |
| text-two | two texts, "first line" at (20,80), "second line" at (20,60) |  |
| text-highbyte | one byte 0xA8 (diaeresis: Alt+K, Space). The stroke font draws nothing and the bounds stay at +/-1e18 |  |
| text-empty | line-base, then the Text tool with Return and nothing typed: no text is stored | line-base: nothing |
| rect-fill-0 | rectangle (20,20), 80 x 60, Filled, fill pattern 0 (solid) | each other: pattern field; flags 1 |
| rect-fill-1 | rectangle (20,20), 80 x 60, Filled, fill pattern 1 (horizontal) | each other: pattern field; flags 1 |
| rect-fill-2 | rectangle (20,20), 80 x 60, Filled, fill pattern 2 (vertical) | each other: pattern field; flags 1 |
| rect-fill-3 | rectangle (20,20), 80 x 60, Filled, fill pattern 3 (fine grid) | each other: pattern field; flags 1 |
| rect-fill-4 | rectangle (20,20), 80 x 60, Filled, fill pattern 4 (diagonal falling) | each other: pattern field; flags 1 |
| rect-fill-5 | rectangle (20,20), 80 x 60, Filled, fill pattern 5 (diagonal rising) | each other: pattern field; flags 1 |
| rect-fill-6 | rectangle (20,20), 80 x 60, Filled, fill pattern 6 (crossed diagonals) | each other: pattern field; flags 1 |
| rect-fill-7 | rectangle (20,20), 80 x 60, Filled, fill pattern 7 (grid) | each other: pattern field; flags 1 |
| rect-fill-color6 | rect-fill-0 in colour 6 | rect-fill-0: colour |
| circle-filled | circle (60,60) r30, solid | circle: flags 1 |
| polygon-filled | polygon-closed, solid | polygon-closed: flags 1 |
| overlap | solid rectangle (20,20) 60 x 50 colour 5, then (50,40) 60 x 50 colour 11 |  |
| overlap-back | the same, then Back on the yellow one | overlap: order of the two records |
| rect-base | rectangle (40,30), 60 x 40 |  |
| rect-rotated-30 | rect-base turned 30 degrees by Edit > Numeric (box (30,20)-(110,80)) | rect-base: corners |
| rect-mirrored | rectangle (20,30) 40 x 30 and line (20,30) length 40 angle 45, mirrored to the right by Edit > Mirror (box (10,20)-(70,70)) | copies are stored as ordinary paths |
| two-lines | line-base and a line (20,60)-(100,60) |  |
| two-lines-erased | the second line removed with Eraser | two-lines: the record is gone from the file |
| line-moved | line-base dragged up to y 60 with Drag it | line-base: y |
| line-cloned | line-base and its Clone at y 60 | two-lines: none in substance |
| scale-48 | line-base with Format scale 48 | line-base: scale in the header |
| sheet-336x240 | line-base on a sheet 336 x 240 | line-base: sheet size |
| origin-negative | sheet from (-100,-50), 200 x 150; line (-80,-40) length 100; circle (-40,30) r20 |  |
| numbers-large | sheet 900000 x 800000; line (1000,2000) length 900000; circle (500000,400000) r250000 |  |
| numbers-small | sheet 1 x 0.75; line (0.125,0.25) length 0.5; circle (0.5,0.5) r0.001; rectangle (0.25,0.375) 0.0625 x 0.03125 |  |
| numbers-fraction | line (20.125,33.3333) length 77.7777 angle 12.5; circle (84.1234,60.5678) r22.2222 |  |
| many-objects-300 | 300 rectangles 4 x 3, at (5+8i, 5+7j), i 0-19, j 0-14, made with Edit > Array |  |
| part-one | rectangle (20,20) 40 x 30 and circle (40,35) r10, made into part BOX with Edit > Group (box (10,10)-(70,60)); the insertion point is the box's second corner (70,60) |  |
| part-twice | part-one and a second BOX placed at (100,50) | part-one: one more reference |
| part-rotated-30 | part-twice, second reference turned 30 degrees | part-twice: angle 0.523597 |
| part-width-doubled | part-twice, second reference made twice as wide. The circle inside stays round | part-twice: x scale 2 |
| part-mirrored | part-twice, second reference mirrored to the right (it makes a third) | part-twice: third reference with y scale -1, angle 3.14159 |
| part-nested | BOX and a line (20,60) length 40 grouped into OUTER. OUTER holds copies of BOX's objects, not a reference; the unused BOX stays with header value 65535 |  |
| part-from-file | new drawing, Open > Parts on BOX.part, placed at (100,60) | part-one: path points come out in the other order |

Also `BOX.part`, the library file that Save As > Part wrote from part-one (the Amiga name was `BOX`), and
`BOX.LST`, its Part List.

## What is not here

- Layers Q0 and beyond: the Active Layer grid here takes only A0 to P0.
- Text justification, font, slant: the program has none. Accented letters typed with dead keys were not stored.
- IFF bitmaps, palette and settings files: one of each kind is in `../` already. There is no DXF.
- Spline: Smoothing on a path, in `../SMOOTH`. Part explode: `../BREAKOUT`.
- Nothing 3D: the program is 2D.
