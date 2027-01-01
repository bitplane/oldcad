# MegaCAD test drawings

We drew all of these for this purpose, in MegaCAD Lt 1.5 PL for Windows 95, from 1997. There are no names in them. The letters in them are text, and not strokes, except in the `.PLT`.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

- `.PRT` is the drawing, all of the kind `MegaCad11`.
- `.MAC` is a symbol.
- `.DXF` was made from the same drawing by the converter that comes with the program. Dimensions are loose lines and a text there.
- `screen/` has each drawing as the program showed it. The small dots are its grid.
- `printed/` has the plots of the bush, drawn from the `.PLT` files.

**The texts and dimensions name the program's own letter file, `tfont1.vft`, and BLOCKS also names Arial.** Those files aren't here. The program needs them to show the letters.

Positions are x,y in mm, y up. Everything is on layer 0 and in group 0, in pen 1, width 1 and line style 1, except where it says so. Lines have colour 6, circles and arcs 2, texts and dimensions 3. Most positions were typed, so they're exact to the 4-byte floats of the file. Rectangles are four single lines.

## One kind of thing at a time

| File | What is in it |
|---|---|
| EMPTY | Nothing |
| LINES | A triangle: 20,20 to 60,20, to 60,50, and back |
| STYLES | 14 lines from x 20 to 120, at y 10, 20 ... 140, in line styles 1 to 14 |
| PENS | 8 lines from x 20 to 120, at y 10 to 80, in widths 1 to 8. 16 lines from x 140 to 200, at y 10 to 160, with pens 1 to 16 |
| COLOURS | 15 lines at y 10, 20 ... 150, in colours 1 to 15 |
| LAYERS | 5 lines from x 20 to 100. y 20: layer 0. y 30: layer 1. y 40: layer 2. y 50: layer 1, group 1. y 60: layer 2, group 5. Layer 1 is named "Outline", layer 2 "Centre lines", group 1 "Bracket", group 5 "Bolts" |
| LOFF | The same with layers 0 and 1 switched off |
| GOFF | The same with group 4, which is empty, switched off |
| CURVES | Point 20,20. Circles 50,30 and 90,20, radius 10. Arc 40,70 radius 20 from 0 to 90 degrees, arc 90,70 radius 10 from 0 to 180. Ellipse 140,30, half axes 20 and 10. Quarter ellipse 140,70. Ellipse 200,30, half axes 20 and 7.07, turned 45 degrees. Rectangle 180,60 to 230,80. Six-sided polygon round 200,110, radius 10 |
| OUTLINE | Three outlines, each one object. A closed D shape with a half circle, an open one with an arc through 110,30, and one with two arcs of radius 20: a quarter from 40,60 to 60,80 and three quarters on to 80,60 |
| SPLINES | Curves through four points with Epsilon 0, 0.1, 1 and 5, one with 0.01, and a closed one through five points. The file only has the points of the short pieces |
| TEXT | "Plain", "Angle 30", "Slant 75", "Height 7", "Width 1.5", "Gap 1", "Struck", "Under", "Boxed", "Down" with its letters below each other, and "Middle", placed by its middle. The words say what is changed |
| BLOCKS | "Arial", "Italic" and "Bold" in Arial. A block of three lines, and one of two with a line spacing of 2.5 in place of 1.6 |
| HATCH | Four rectangles of 40 by 30, left bottom at 20,20 70,20 120,20 170,20: pattern TYP1, TYP2, TYP2 at scale 2, TYP2 at 30 degrees. A circle 40,35 radius 8 in the first, which the hatch ignores. Rectangle 20,70 to 60,100 with TYP1 and circle 40,85 radius 8 as a hole. Rectangle 70,70 to 110,100 with TYP12, crossed lines |
| DIMS | Rectangle 20,20 to 80,60, its diagonal and a circle. Width 60, height 40, and 72.11 along the diagonal |
| DIMS2 | Angle 45 degrees. Diameter 30 with lines and with a pointer. Radius 15 with and without a pointer |
| DIMARROW | One dimension again and again: the number above, below and in the line, and each kind of arrow head |
| DIMTOL | 40 with +0.1 and -0.2, 40 H7, a chain of 20 and 30, two from one side with 20 and 50, R20, R10, diameter 20, and 45° on a cut corner |

## What follows what

| File | What is in it |
|---|---|
| BEFORE | Rectangle 20,20 to 60,50 with a hatch, a width dimension saying 40, and a line 60,60 to 90,60 |
| AFTER | The same with its right end stretched by 20. The dimension says 60 and the hatch is filled again |
| MOVED | AFTER, then the right side alone moved to x 90. Dimension and hatch didn't follow |
| TYPED1 | Rectangle 40 wide, whose dimension was typed over with "about 40" |
| TYPED2 | The same stretched. The typed words stay |
| SCALED2 | A rectangle, dimension and hatch made twice as large. **The dimension still says 40**, over 80 mm |
| SCALE10 | LAYERS with an own scale of 10 mm for each typed 1. A line and a dimension typed from 30 to 130 are 300 to 1300 in the file, and the number says 100 |
| CM | The same with cm as the unit. The line and dimension at y 110 were added in cm |

## Changed

| File | What is in it |
|---|---|
| EDITS | Rectangles of 20 by 10 at x 20, 50, 80 and 110, by copying. A corner 20,60 rounded with radius 8. A corner 70,60 cut off by 5. A rectangle mirrored and then halved, at 150,20. Six places for a circle of radius 4, on a circle of 20 round 180,100. The one at 60 degrees is there twice, by our mistake |
| TRIMS | Four places where lines cross, at x 20, 70, 120 and 170, trimmed with the three trimming commands. In the last one the piece from 180 to 200 is cut out |

## Symbols

| File | What is in it |
|---|---|
| BLOCK.MAC | Rectangle of 20 by 10 with a circle of radius 3, handle at 10,0, and two lines for parts lists, "NAZWA:Block" and "TYP:20x10" |
| M1 | BLOCK at 40,40, and at 100,40 turned 30 degrees at scale 2 |
| LIST2.TXT | The parts list that the program wrote of M1, in code page 852 |
| PEG.MAC | Circles of radius 5 and 10, handle in the centre, "NAZWA:Peg" and "TYP:10x60" |
| RAIL1 | Rectangle 30,60 to 190,90 with PEG at x 50, 80, 110, 140 and 170, and a dimension of 160 |
| RAIL2 | The same stretched by 30. The last peg is now at x 200, **but its symbol record still says 170** |

The symbol records hold the path of the symbol file on the emulator, `C:\D\BLOCK.MAC` or `C:\D\PEG.MAC`.

## One drawing in each format

SAMPLE has a rectangle 20,20 to 80,60 with a hatch round a circle 50,40 radius 8, a dimension of 60, a line at y 70 in style 2, pen 2, width 3 and colour 11, the text "Plate", a curve, and BLOCK at 100,60.

| File | What it is |
|---|---|
| SAMPLE.PRT, SAMPLE.DXF | the drawing, and its DXF |
| SMP25, SMP26, SMP9, SMP10, SMP11, SMP12 `.DWG` | from the DWG converter, for AutoCAD 2.5, 2.6, 9, 10, 11 and 12 |
| SAMPLE.PLT | HP-GL from the plot program. 40 units are 1 mm, and 0,0 is the middle of the sheet. "Plate" and "60" are strokes there |

## A real part

FLANGE is a cover flange, the practice piece. The front view has its centre at 70,90: circles of 100 and 50 mm, six holes of 9 mm on a circle of 78, and centre lines. The cut view is at the right, from x 150 to 166, with four hatches. It has four dimensions, 10, 50, 100 and 100, and the note "Cover flange, 6 holes 9 mm".

## The hinge bush

A bronze bush for a worn gate hinge, seen from the end and cut in half. It is there before and after a stretch, and with a copy made twice as large. Each has a `.PRT`, `.DXF`, `.DWG` and `.PLT`, a picture in `screen/` and the plot in `printed/`.

| File | What is in it |
|---|---|
| BUSH30 | The bush with a body of 30 mm. The dimensions say 30 and 35 |
| BUSH40 | The same with its end stretched by 10. The dimensions say 40 and 45, and the hatch is filled again |
| BUSHX2 | BUSH40, and below it a copy of the cut view at twice the size. **The copy's body is 80 mm long, and its dimension says 40** |
| B40V25, B40V26, B40V9, B40V10, B40V11 `.DWG` | BUSH40 for AutoCAD 2.5, 2.6, 9, 10 and 11. The other `.DWG` files are for 12. B40V11 is the same as BUSH40, byte for byte |

The part has layer 0, colour 14, width 2 and style 1, where nothing else is said. The end of the bush is at x E: 107 in BUSH30, 117 in BUSH40.

| What | Where |
|---|---|
| End view | Circles round 36,52 with radius 16 and 8, and 11 in style 2 |
| Cut view, upper half | 72,60 to 72,68 to 77,68 to 77,63 to E−1,63 to E,62 to E,60 and back to 72,60 |
| Cut view, lower half | The same mirrored about y 52 |
| Ends of the bore | From y 44 to 60 at x 72 and at x E |
| Hatch | One hatch with two areas, pattern TYP1, scale 1, colour 11, width 1 |
| Centre lines, style 4, colour 10, width 1 | 18,52 to 54,52. 36,34 to 36,70. 68,52 to E+4,52 |

The dimensions and texts are on layer 2, in colour 11 and width 1.

| Dimension | Points | Line at |
|---|---|---|
| 30, or 40 | 77,63 and E,62 | y 75 |
| 35, or 45 | 72,68 and E,62 | y 84 |
| Ø32 | 72,36 and 72,68 | x 61 |
| Ø22 with +0.035 and +0.022 | E−1,41 and E−1,63 | x E+25 |
| Ø16 with +0.205 and +0.095 | A pointer across the circle of radius 8, bent at 58,28 | |

The texts are "Hinge bush, bronze, make 1" at 16,16 and "End corner 1 x 45 deg." at 16,9, both 3 mm high.

In BUSHX2, the copy's flange runs from x 88 to 98 and its body on to 178, round y −42. Its centre line runs from 80 to 186, and its hatch has scale 2. The dimension has its points at 98,−20 and 178,−22 and its line at y 4. The copy took the colour, width, style and layer that were set at the time: 11, 1, 1 and 2. So its centre line is a plain line.

The tolerances are from the tables of ISO 286-2, as printed in the Indian standard IS 919 (Part 2):1993. The outside is 22 p6, for a hole of 22 H7. The bore is 16 C11, for a pin of 16 h11.

### What the other formats keep

We read the `.DXF` and `.DWG` files back with the program's own converters.

- **DXF:** the 40 over 80 mm stays 40. Each dimension is a block of loose lines and texts, and each tolerance is a text of its own. Colour 14 comes out as 2 and 11 as 4, and widths are lost.
- **DWG:** the letters "40" are in the file, but the converter measured again, and showed 80.00. `screen/bushx2-from-dwg.png` shows that. The tolerances and the Ø were gone too, and Ø16 came back as R16.00. The file for 2.5 came back without its dimensions, and once the converter hung on it.
- **Plot:** HP-GL on an A4 sheet, all with one pen. Wide lines are drawn as several strokes. A point X,Y of the drawing is at 40 X − 5705, 40 Y − 3773 in BUSH30 and BUSH40, and at 40 X − 5705, 40 Y − 489 in BUSHX2.
