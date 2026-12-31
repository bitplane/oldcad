# ARCADE 1.2 test drawings, one of each

ARCADE 1.2 (M. Kemmer & F. Walter, 22.05.92; rights note: IDL Software GmbH, Darmstadt), Atari ST, in Hatari with
EmuTOS 1.3. All drawings were made in the program, by script (mouse clicks on the screen grid, typed names and
texts; `notes/tools/draw_data.py`), saved, and opened again from a freshly started program; `pictures/NAME.png` is
that reopened file. Every file was checked to have been really opened (Hatari's log of file calls).

The program writes three formats and has no export: `.BID` one layer, `.ZNG` a drawing (the names of its layer and
symbol files and a few settings, no shapes), `.SMD` a symbol file. To open a `.ZNG`, its `.BID` files must be in
`C:\ARCADE\T\`. Sheet: A3 landscape unless said. Positions below are in cm from the top left corner, x right, y down;
the files store 500 units per cm. Some second points of lines, circles and triangles came out 0.1 to 0.2 cm short of
the intended click; the numbers here are those in the files, and the pictures agree.

`notes/tools/read_arcade.py` reads all 80 files, and what it finds agrees with this table.

| File | What is in it (cm) | Picture |
|---|---|---|
| EMPTY.BID | a layer with nothing on it (24 bytes, header only) | pictures/EMPTY.png |
| LBASE.BID | line (2,4)-(9.8,4), line tool | pictures/LBASE.png |
| LDASH.BID | as LBASE in the second line style (dashed) | pictures/LDASH.png |
| LTOOL1.BID | line (2,4)-(10,7), first line tool | pictures/LTOOL1.png |
| LTOOL2.BID | the same line with the second line tool | pictures/LTOOL2.png |
| LCHAIN.BID | three points clicked in one go (2,4), (8,4), (10,7): two separate line records | pictures/LCHAIN.png |
| TRI3.BID | triangle (2,4) (8,4) (8,7), first polygon tool | pictures/TRI3.png |
| TRI4.BID | the same with the second polygon tool | pictures/TRI4.png |
| TRI.BID | triangle (2,4) (8,4) (8,7.9): the base of the next three | pictures/TRI.png |
| TRIROT.BID | TRI turned once (*.. drehen*, 90° counter-clockwise, top left stays) | pictures/TRIROT.png |
| TRIMIRH.BID | TRI mirrored *horizontal* (top and bottom swap) | pictures/TRIMIRH.png |
| TRIMIRV.BID | TRI mirrored *vertikal* (left and right swap) | pictures/TRIMIRV.png |
| RBASE.BID | rectangle (2,4)-(8,8), outline solid, width 1, pattern 0 (white), fill and outline on, mode Normal | pictures/RBASE.png |
| RBASE2.BID | the same drawn and saved again (only header bytes 14-17 differ) | pictures/RBASE2.png |
| RPAT02.BID | the pair of RBASE; brick fill pattern (stored 9) | pictures/RPAT02.png |
| RPAT09.BID | the pair of RBASE; solid black pattern (stored 8) | pictures/RPAT09.png |
| RPAT36.BID | the pair of RBASE; last pattern, horizontal lines (stored 35) | pictures/RPAT36.png |
| RLINE3.BID | the pair of RBASE; third line style (dotted) | pictures/RLINE3.png |
| RLINE6.BID | the pair of RBASE; sixth line style (dash-dot) | pictures/RLINE6.png |
| RWIDTH2.BID | the pair of RBASE; second line width (3 pixels) | pictures/RWIDTH2.png |
| RWIDTH5.BID | the pair of RBASE; fifth line width (9 pixels) | pictures/RWIDTH5.png |
| RTRANS.BID | the pair of RBASE; mode Transparent | pictures/RTRANS.png |
| RXOR.BID | the pair of RBASE; mode XOR | pictures/RXOR.png |
| RREVERS.BID | the pair of RBASE; mode Revers (looks black) | pictures/RREVERS.png |
| RNOFILL.BID | the pair of RBASE; *Füllen* switched off (stored 2) | pictures/RNOFILL.png |
| RBRNOOUT.BID | RPAT02 with *Umrandung* (outline) off (stored 1) | pictures/RBRNOOUT.png |
| RBRNOFIL.BID | RPAT02 with *Füllen* off: the pattern is kept in the record but not drawn | pictures/RBRNOFIL.png |
| TINY.BID | rectangle (2,4)-(2.1,4.1). A rectangle one screen pixel wide was not created at all | pictures/TINY.png |
| BIG.BID | rectangle (0.1,0.1)-(28,16) | pictures/BIG.png |
| HATCH.BID | rectangle (2,4)-(8,8), horizontal-line pattern 35 (as RPAT36) | pictures/HATCH.png |
| HATCHROT.BID | HATCH turned once: the lines are vertical, stored as 75 = 35 + 40 | pictures/HATCHROT.png |
| CFULL.BID | circle centre (10,8) radius 2 | pictures/CFULL.png |
| CARCA.BID | circle sector, centre (10,8) r 2, from 135° to 0° (counter-clockwise, 0° = right) | pictures/CARCA.png |
| CARCB.BID | circle sector from 210° to 75°: across 0° | pictures/CARCB.png |
| CFILL.BID | circle centre (10,8) r 1.8 with the horizontal-line pattern | pictures/CFILL.png |
| EFULL.BID | ellipse centre (10,8), radii 4 and 1 | pictures/EFULL.png |
| EARCA.BID | ellipse sector, the same ellipse, 135° to 285° | pictures/EARCA.png |
| QTR1.BID | quarter ellipse from the third tool of the curves, centre (8,8), radii 6 and 4, 90° to 180° | pictures/QTR1.png |
| QTR2.BID | the same two points clicked in the other order: centre (2,4), 270° to 360° | pictures/QTR2.png |
| PFILL.BID | triangle (2,4) (7.9,4) (7.9,8) with the brick pattern | pictures/PFILL.png |
| TBASE.BID | text `AB1` at (4,5), height 5 mm | pictures/TBASE.png |
| THEIGHT.BID | as TBASE, height 6 mm | pictures/THEIGHT.png |
| TSLANT.BID | as TBASE, *Neigung* (slant) 5° | pictures/TSLANT.png |
| TANGLE.BID | as TBASE, *Winkel* (angle) 5° | pictures/TANGLE.png |
| TTHICK.BID | as TBASE, *Stärke* (thickness) 2 | pictures/TTHICK.png |
| T90.BID | text `TURN` at (4,5), height 2 mm, angle 90° | pictures/T90.png |
| TSTRING.BID | text `XY9 Ende` at (3,5), height 2 mm | pictures/TSTRING.png |
| TLONG.BID | 54 characters, `The quick brown fox jumps over the lazy dog 1234567890`, at (2,5), 5 mm | pictures/TLONG.png |
| UMLAUT.BID | typed with a German EmuTOS: bytes `84 94 81 2D 20 8E 99 9A` (ä ö ü - space Ä Ö Ü in the Atari character set), at (4,5), 5 mm. The program's font draws only the `-` | pictures/UMLAUT.png |
| PAIR.BID | rectangles (2,4)-(8,8) and (12,4)-(18,6) | pictures/PAIR.png |
| GROUP.BID | rectangles (2,4)-(8,8) and (13,4)-(19,6) joined (*.. verbinden*): a group record and two members | pictures/GROUP.png |
| UNGROUP.BID | GROUP broken up again: no trace of the group | pictures/UNGROUP.png |
| DELETED.BID | the same two rectangles, the second one deleted: it is gone from the file | pictures/DELETED.png |
| OVER.BID | brick rectangle (2,4)-(8,8), then a lined one (5,6)-(11,10) over it | pictures/OVER.png |
| OVERBACK.BID | OVER with the lined one sent to the back: the records change places | pictures/OVERBACK.png |
| MOVED.BID | RBASE moved by (10,4) to (12,8)-(18,12) | pictures/MOVED.png |
| COPIED.BID | RBASE copied once: the copy is 1 cm right and down | pictures/COPIED.png |
| COPY3.BID | RBASE copied with *Objekte kopieren* set to 03 | pictures/COPY3.png |
| MANY.BID | 320 rectangles: ten of 1.5 x 1 cm, 2.2 cm apart from (1,2), then select all + copy five times (many lie exactly on top of each other) | pictures/MANY.png |
| ALL.BID | brick rectangle (2,2)-(8,6); then in dashed, 3 px: circle (14,5) r 1.8, ellipse (21,5), quarter ellipse, three lines, a triangle; text `ARCADE 1.2` at (2,15), 5 mm | pictures/ALL.png |
| SYM1.BID | the lamp of the program's HAUS.SMD placed once at about (7.6,5.6): a group of two lines | pictures/SYM1.png |
| SYM2.BID | the lamp twice, 6 cm apart | pictures/SYM2.png |
| SYMTURN.BID | the *Ausschalter* (switch) of HAUS.SMD twice, the second turned 90° | pictures/SYMTURN.png |
| SYMMIR.BID | the switch mirrored *vertikal* | pictures/SYMMIR.png |
| OWN2.BID | our own symbol `WEDGE` from MINE.SMD placed twice, the second mirrored | pictures/OWN2.png |
| L1.BID | layer B1 of LAY2: rectangle (2,4)-(8,8) | pictures/L1.png |
| L2.BID | layer B2 of LAY2: circle (16,6) r 1.8 | pictures/L2.png |
| L61.BID | layer B1 of LAY6: the rectangle | pictures/L61.png |
| L66.BID | layer B6 of LAY6: the circle (a layer file does not say which button it was on) | pictures/L66.png |
| PAGE1.BID | rectangle layer of PAGE and PAGEA4 | pictures/PAGE1.png |
| PAGE2.BID | rectangle layer of PAGEINCH | pictures/PAGE2.png |
| PAGE3.BID | rectangle layer of PAGECOPY | pictures/PAGE3.png |
| LAY2.ZNG | drawing: B1 = L1, B2 = L2, both shown, B2 active | pictures/LAY2.png |
| LAYHID.ZNG | LAY2 saved again after hiding B2: the file name stays, B2 is not in the list of shown layers | pictures/LAYHID.png |
| LAY6.ZNG | drawing: B1 = L61, B6 = L66 | pictures/LAY6.png |
| PAGE.ZNG | drawing with one layer, the default sheet (A3 landscape), cm | pictures/PAGE.png |
| PAGEA4.ZNG | as PAGE with sheet A4 portrait | pictures/PAGEA4.png |
| PAGEINCH.ZNG | as PAGE with the rulers in *ZOLL* (inch) | pictures/PAGEINCH.png |
| PAGECOPY.ZNG | as PAGE after setting *Objekte kopieren* to 03: nothing of it is stored | pictures/PAGECOPY.png |
| MINE.SMD | our symbol file: one symbol `WEDGE`, a triangle 6 x 4 cm (0,0) (6,0) (6,4) | pictures/MINE.png |

## Same picture, different file
- LTOOL1/LTOOL2 and TRI3/TRI4 (two tools, same records). GROUP/UNGROUP (a group does not show).
- PAGE/PAGECOPY. RPAT36/HATCH. L2/L66. RPAT09/RREVERS (both all black).
- A plain rectangle: RBASE, RBASE2, RNOFILL, RTRANS, RBRNOFIL, DELETED, L1, L61, PAGE1-3.

The symbols in SYM1, SYM2, SYMTURN and SYMMIR are the program's own (HAUS.SMD); the files hold their lines, not a
reference. HAUS.SMD is not copied here.

## Not here, and why
- Point, spline, freehand, dimensions, attributes, colour, 3D: the program has none of them.
- A closed or open polyline as one object: the line tools store every segment on its own.
- Text with several lines, or empty text: a text is one line and `Return` ends it.
- Negative coordinates: everything is placed by clicking on the sheet, and none was made.
- A text's umlauts seen on screen: the program's font has none (UMLAUT).
- Locked or renamed layers: the program has none. Symbols scaled unevenly: no such command. Nested symbols: not tried.
- Printer output (`d`): needs a printer driver; a picture of the drawing, not its numbers. Not repeated here.
