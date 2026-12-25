# MegaCAD test drawings

We drew all of these for this purpose, in MegaCAD Lt 1.5 PL for Windows 95, from 1997. There are no names in them. The letters in them are text, and not strokes, except in the `.PLT`.

- `.PRT` is the drawing, all of the kind `MegaCad11`.
- `.MAC` is a symbol.
- `.DXF` was made from the same drawing by the converter that comes with the program. Dimensions are loose lines and a text there.
- `screen/` has each drawing as the program showed it. The small dots are its grid.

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
