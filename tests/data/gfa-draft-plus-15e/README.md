# GFA-DRAFT plus 1.5E test drawings

Drawn in the program (GFA-DRAFT plus 1.5E, Kress & Nagengast, 1987) on an Atari ST in Hatari. Millimetres at input scale 1:1; solid 0.30 mm lines unless said. Each `.000` has its `.INF` settings file. Pictures in `screenshots/` show each file opened again in a later run.

| File | Contents |
| --- | --- |
| BLANK.000 | empty drawing (header record only) |
| LINE.000 | line (20,20) to (80,40) |
| ENDUP.000 | as LINE, end moved to (80,60) |
| THICK.000 | as LINE, thickness 0.60 |
| DASH.000 | as LINE, second line style (short dashes) |
| RECT.000 | closed rectangle (20,20) to (80,50), typed commands |
| CIRCLE.000 | `CI 50,40,20`: centre mark and 36 chords in a group |
| ARC3.000 | 3-point arc from (20,20) through (50,60) to (80,20), 106 chords |
| SEGMENT.000 | circle segment, centre (50,40), radius 20: 270 degrees, from the top clockwise to the left |
| TEXT.000 | `CP cad 15E` at (20,20), character set 1, size 1.75 |
| TEXTBIG.000 | the same at size 5.00 |
| TYPED.000 | `cad 15E` typed in EDIT mode near (20,20); the space has no record |
| DIM.000 | line (20,20) to (80,20) and a dimension made by picking that one line twice, so the figure reads "0" and both arrowheads sit at x = 28. Compare DIMR |
| BOXLINE.000 | a line and a rectangle drawn with the mouse |
| BOXLINE.HPG | HP 7475 plot of BOXLINE, captured from the serial port (HPGL with printer-control escapes) |
| RECT.SYM | symbol stored from a window round a 60 x 30 mm rectangle |
| PLACED.000 | RECT.SYM loaded into an empty drawing: the rectangle from (4,11) to (64,41) as a group named RECT.SYM, plus one stray character near (54,87) |
| OVAL.000 | ellipse drawn with the mouse: centre (51,49), half-axes 30 mm across and 15 mm down; straight chords and a centre mark |
| HATCHED.000 | rectangle (20,20) to (80,50), cross-hatched (Double, 45 and -45 degrees, spacing 3 mm) |
| DIMR.000 | the same rectangle without hatching, with a dimension "60" between its left and right sides: dimension line at y = 37, figure at (51,14) |
| ELSEG.000 | ellipse segment: centre (51,39), half-axes 30 mm across and 15 mm down, 270 degrees with the gap in the upper right quarter; centre mark and chords, no group |
| TOOLS.000 | line (20,20) to (80,20); perpendicular (30,20) to (30,40); line at 30 degrees (21,20) to (56,40) made with Angle to a line; construction line (70,20) to (70,10), a width-0 record pair `0001` / `0003` |
| ENTRY.000 | five Entries labels, each its own group: P1, P2, P3 (increment) at (30,49), (50,49), (70,49); two constant "P" at (30,29), (50,29) |
| LEV.000 + LEV.001 | one drawing on two levels. Level 1 (LEV.000): lines (20,20)-(80,20)-(80,60)-(20,60) and (30,70)-(70,70). Level 2 (LEV.001): circle `CI 50,40,15`. LEV.INF names both; choose Image > Show levels after opening LEV.000 |
| THREE.PLT | File > Plot with output to Disc: three lines (20,20)-(80,20)-(80,50)-(20,50). HP-GL, 40 units per mm |
| THREE.PRN | the same three lines from File > Print (Epson bit image, 60 x 72 dpi, landscape, so turned a quarter). Its picture is drawn from the bytes, not a reopening |

The film's drawing, a wheelbarrow with hatching, dimensions and text (.000, .INF, .PLT, .PRN), is in `wheelbarrow/`, with its own README.
