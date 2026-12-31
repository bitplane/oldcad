# Finer test drawings: Model Universe (Arnor Ltd, 1986), Amstrad CPC 6128

Made in the program in Caprice32, saved to a data disk in drive B and taken off the disk image as they are there
(128-byte AMSDOS header, type &57, scrambled data; no extension). Format: `../../notes/format.md`, reader
`../../notes/tools/mu_read.py`. `../` holds the first set (LINEX, SQUARE, CUBE, CIRCLE8, SKEW and more), not repeated here.
The program has one kind of object, the straight line; circles and solids are made of lines. Positions were typed by
moving the cursor until its x, y, z read the numbers below. ENLARGE and VIEWPOINT results are as the program stored them.

Each was loaded again after a restart; the program's memory (line and vertex lists) was compared with the file, and the
panel's LINES and VERTS with it too. Pictures are the program's screen: left design mode (front view, z not seen), and, where the model has depth,
right display mode in D, turned about 30 degrees and tipped about 24.

**Not here, because the program has nothing of the kind or can't write it:** colours per line, line styles, layers, text,
dimensions, hatching, symbols, arcs, curves, surfaces, units. An empty model can't be saved. Colours and the display view
are not stored (BGCOL, DISPTURN). Tape saves (the emulator can't record) and EPSON screen prints are not here.

Pictures that are alike for a reason: ENL-20, ENL20M20 and ENLM20X2 (all half size); DISPTURN and BGCOL (nothing stored
differs from SKEW). ZERO's line has no length and is hidden under the origin cross.


| File | Contents | Pair of / differs in | Picture | Opened again |
|---|---|---|---|---|
| LINENY | one line (0,0,0)-(0,-40,0) | LINEY: y negative | pictures/LINENY.png | yes |
| LINENZ | one line (0,0,0)-(0,0,-40) | LINEZ: z negative | pictures/LINENZ.png | yes |
| LINEOFF | one line (10,20,30)-(50,20,30), no end at the origin |  | pictures/LINEOFF.png | yes |
| LINEREV | one line drawn from (40,0,0) to (0,0,0) | LINEX: direction only | pictures/LINEREV.png | yes |
| LINE2 | one line (0,0,0)-(2,0,0), a very short one | LINEX: length | pictures/LINE2.png | yes |
| LINEFAR | one line (-250,-250,-250)-(250,250,250): the cursor stops at 250 each way |  | pictures/LINEFAR.png | yes |
| TWOSEP | two lines (0,0,0)-(40,0,0), (0,20,0)-(40,20,0): 4 vertices | TWOORDER: order drawn | pictures/TWOSEP.png | yes |
| TWOORDER | the same two lines, the upper one drawn first | TWOSEP: order drawn | pictures/TWOORDER.png | yes |
| CHAIN | open polyline (0,0,0) (40,0,0) (40,20,0): 3 vertices, one shared | TWOSEP: shared end | pictures/CHAIN.png | yes |
| TRIANGLE | closed (0,0,0) (40,0,0) (40,20,0): 3 lines, the last ends on vertex 1 | CHAIN: one line more | pictures/TRIANGLE.png | yes |
| RETRACE | (0,0,0)-(40,0,0) drawn there and back: 2 lines, 2 vertices | LINEX: line twice | pictures/RETRACE.png | yes |
| ZERO | f8 then f7 without moving: one line from vertex 1 to vertex 1 |  | pictures/ZERO.png | yes |
| SQDEL1 | square (0,0,0) 40x40 drawn as 4 lines, then f9: 3 lines, 4 vertices | SQUARE (testdata/): last line deleted | pictures/SQDEL1.png | yes |
| SEPDEL | the two lines of TWOSEP, then f9: 1 line, 2 vertices (the deleted one's are gone) | LINEX: after a delete | pictures/SEPDEL.png | yes |
| CIRC3 | CIRCLE xy, radius 40, 3 sections, centre (0,0,0); first point (40,0,0) | sections | pictures/CIRC3.png | yes |
| CIRC4 | CIRCLE xy 40, 4 sections | sections | pictures/CIRC4.png | yes |
| CIRC24 | CIRCLE xy 40, 24 sections | sections | pictures/CIRC24.png | yes |
| CIRCXY6 | CIRCLE xy 40, 6 sections; first point (40,0,0) | CIRCXZ6: plane | pictures/CIRCXY6.png | yes |
| CIRCXZ6 | CIRCLE xz 40, 6 sections; first point (0,0,40), so turned 30 degrees against CIRCXY6 | CIRCXY6: plane | pictures/CIRCXZ6.png | yes |
| CIRCXZ8 | CIRCLE xz 40, 8; first point (0,0,40), then toward +x | CIRCLE8 (testdata/): plane | pictures/CIRCXZ8.png | yes |
| CIRCYZ8 | CIRCLE yz 40, 8; first point (0,0,40), then toward +y | CIRCLE8 (testdata/): plane | pictures/CIRCYZ8.png | yes |
| CIRCYX8 | CIRCLE typed as yx, 40, 8: the same points as xy | CIRCLE8 (testdata/): letters swapped | pictures/CIRCYX8.png | yes |
| CIRCR100 | CIRCLE xy, radius 100, 8 | CIRCLE8 (testdata/): radius | pictures/CIRCR100.png | yes |
| CIRCZ60 | CIRCLE xy 40 8 with the cursor at (30,10,60): centre there | CIRCLE8 (testdata/): centre | pictures/CIRCZ60.png | yes |
| CIRC2 | two circles xy, radius 40 and 20, 8 sections each, centre (30,10,60): 16 lines | CIRCZ60: second circle | pictures/CIRC2.png | yes |
| EXTN | 40x40 square, EXTEND 40, join n: 8 lines, 8 vertices | CUBE (testdata/): no joins | pictures/EXTN.png | yes |
| EXTNEG | square, EXTEND -40, join y: 12 lines, z 0 and -40 | CUBE (testdata/): direction | pictures/EXTNEG.png | yes |
| EXTLINE | one line (0,0,0)-(40,0,0), EXTEND 40 y: 4 lines, an upright rectangle | LINEX | pictures/EXTLINE.png | yes |
| EXTRESET | cube (EXTEND 40), EXT. FLAG RESET, EXTEND 40 again: 32 lines, 16 vertices | EXTSAME | pictures/EXTRESET.png | yes |
| EXTSAME | cube, EXT. FLAG SAME (no UPDATE before), EXTEND 20: the whole cube copied, 32 lines, z 0 20 40 60 | EXTRESET | pictures/EXTSAME.png | yes |
| EXTUPD | cube, EXT. FLAG UPDATE, one line (60,0,0)-(60,40,0), EXTEND 20: only the new line copied; 16 lines, 12 vertices | state bytes 18-21 | pictures/EXTUPD.png | yes |
| EXTSAME2 | EXTUPD, then EXT. FLAG SAME, EXTEND 20: what came after the UPDATE copied again; 24 lines, 16 vertices | EXTUPD | pictures/EXTSAME2.png | yes |
| UNDOEXT | square, EXTEND 40 y, then CTRL+C: the square again | SQUARE (testdata/): undone | pictures/UNDOEXT.png | yes |
| VIEW2 | SKEW after VIEWPOINT 2: (0,0,0)-(10,19,-40) | SKEW (testdata/) | pictures/VIEW2.png | yes |
| VIEW4 | SKEW after VIEWPOINT 4: (0,0,0)-(40,-10,19) | SKEW (testdata/) | pictures/VIEW4.png | yes |
| VIEW1X2 | SKEW after VIEWPOINT 1 twice: (0,0,0)-(-40,19,-10) | VIEW1 (testdata/) | pictures/VIEW1X2.png | yes |
| POSY-10 | SKEW after POSITION y-10 | SKEW; stored y -10 | pictures/POSY-10.png | yes |
| POSZ30 | SKEW after POSITION z30 | SKEW; stored z 30 | pictures/POSZ30.png | yes |
| POSX20X2 | SKEW after POSITION x20 twice: stored x 40 | POSX20 (testdata/) | pictures/POSX20X2.png | yes |
| ENL15 | SKEW after ENLARGE 15: (60,28.5,15) | SKEW | pictures/ENL15.png | yes |
| ENL99 | SKEW after ENLARGE 99: (396,188.1,99), past the cursor's 250 | SKEW | pictures/ENL99.png | yes |
| ENL-20 | SKEW after ENLARGE -20: (20,9.5,5) | SKEW | pictures/ENL-20.png | yes |
| ENL20X2 | SKEW after ENLARGE 20 twice: still (80,38,20), the factor is not compounded | BIG20 (testdata/) | pictures/ENL20X2.png | yes |
| ENL20M20 | SKEW after ENLARGE 20 then -20: (20,9.5,5), half the unenlarged size | ENL-20 | pictures/ENL20M20.png | yes |
| ENLM20X2 | SKEW after ENLARGE -20 twice: (20,9.5,5) | ENL-20 | pictures/ENLM20X2.png | yes |
| POSENL | SKEW, POSITION x20, then ENLARGE 20: (40,0,0)-(120,38,20), the position is enlarged too | ENLPOS | pictures/POSENL.png | yes |
| ENLPOS | SKEW, ENLARGE 20, then POSITION x20: (20,0,0)-(100,38,20) | POSENL | pictures/ENLPOS.png | yes |
| DISPTURN | SKEW saved after turning and moving it in display mode (D): data as SKEW | SKEW (testdata/): nothing | pictures/DISPTURN.png | yes |
| BGCOL | SKEW saved after BACKGROUND was stepped one colour: data as SKEW | SKEW (testdata/): nothing | pictures/BGCOL.png | yes |
| BIG | 24-sided circle of radius 100, EXTEND 40, RESET, EXTEND 60: 192 lines, 96 vertices | many objects | pictures/BIG.png | yes |
| MIXED | square, a sloping line (-80,-40,0)-(-20,-40,30), a 6-sided circle radius 20 at (-60,40,0), all EXTENDed -30: 34 lines, 24 vertices | a bit of everything | pictures/MIXED.png | yes |
