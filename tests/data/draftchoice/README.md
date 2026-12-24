# DraftChoice test drawings

These were all drawn for these tests in DraftChoice 2.15a (DOS, unregistered evaluation version, 1994), which ran in an emulator. The program saved every one of them. Only the names were changed, to small letters, and some were made longer.

- `*.dch`: the drawings, as the program saved them.
- `other/`: the same drawings from File, Xtract, as `.pic`, `.wpg` and `.prn` (VALUE), and two symbol libraries, `.sym`. All are formats that the program can also import.
- `printed/`: what it plots into a file. `.plt` is HPGL, from the HP7470 plotter, and `.ps` is PostScript.
- `screen/NAME.png`: what the program shows for each drawing, 607x405, cut down to its drawing area. The crosses are its own marks for the points that objects are held by.
- `house.pcx`: the picture that went into `picture.dch` and `testsheet.dch`.

Every `.dch`, `.pic`, `.wpg`, `.prn` and `.sym` file was opened in the program again. The program can't open its plots again, so they were drawn by other means to check that they're whole. There are no names of people, serial numbers or paths in the files.

Most drawings came out the same, byte for byte, when they were opened and saved once more. The others differ in a few bytes. The ones that matter are in `boxes.dch`, `none.dch` and `testsheet.dch`: a box with thickness None has 255 for its width and its kind, and the program turns these into 15 and 4.

In `screen/`, a sheet of 270 by 190 mm has X at 1 + 2.09 X pixels across and Y at 398 - 2.09 Y down. In `wagon.png` and `feet.png` it's 17.6 pixels to a foot, and in `shed.png` 104.4 to a metre. All are right to a pixel or two. The program mixes colours where some objects overlap.

## What's not here

- PIC and HPGL never finish when there's a box with a Thick or Fat outline, or a Fat circle or open polyline. A Thick circle of radius 15 mm went well, and one of 40 mm didn't. PostScript stopped too, on the wagon and on boxes that are Thick or have thickness None. So the wagon has no `.pic` and no plots, and neither do `boxes.dch`, `none.dch` and `widths.dch`.
- Xtract, PCX saved the wrong part of the screen, with noise from elsewhere in the screen's memory.

## Whole drawings

**`wagon.dch`**: an old covered wagon, from the side and from behind, drawn at a steady hand speed. The sheet is 11 by 8.5 inches at 3 feet to the inch, and 30 by 22.5 feet inside its frame. Positions are in feet. In the order that they're in the file:

- The symbol FLOWER, solid, on layer FLOWERS: five circles of radius .25 round 0,1.25, the first at 0,1.5, and a stalk from 0,0 to 0,1.
- The frame of the sheet, on SHEET.
- The wagon's box, on WOOD, hatch Horiz: 7.5,11.5 8,8.75 18,8.75 18.5,11.5, closed.
- The canvas, on CANVAS, solid, a closed spline: 7.5,11.5 6.25,16 9.5,15.75 13,15.5 16.5,15.75 19.75,16 18.5,11.5.
- Three seams, on BOWS: 9.5,11.5 to 9.25,15.5; 13,11.5 to 13,15.25; 16.5,11.5 to 16.75,15.5.
- The large wheel, on WHEELS: a Fat circle of radius 2.25 and a Thick one of radius .5 round 16,8.25, a Thick spoke from 16,8.75 to 16,10.5, and 11 more in a circular array.
- The small wheel: a copy of the large one, moved to 9.5,7.75 and scaled by .8.
- The pole, on WOOD, two solid tapes of width .25 that start at 9.5,7.75, to 1.25,7 and to 16,8.25.
- The barrel, on BARREL, solid: 12.25,8.75 12,9.75 12.25,10.75 13.5,10.75 13.75,9.75 13.5,8.75, closed. Its hoops, on WOOD, are Thick lines from 12 to 13.75 at 9.25 and 10.25.
- The ground, on GRASS, hatch Slash: 1,5 1,5.75 8,6 22,6 29,5.75 29,5, closed. Then a plain line along its top, 1,5.75 8,6 22,6 29,5.75.
- The parts of the first flower, loose, with the foot of the stalk at 20,6. Then FLOWER placed at 21.25,6 (scale .7), 12.75,6 (.5), 4,5.75 (.5) and 25,6 (.7).
- The grass: one tuft, 28.5,6.5 29,5.75 29,6.75 29.25,5.75 29.5,6.5, and 23 more in an array along the line on top of the ground.
- From behind, the box on WOOD, hatch Horiz: 23.25,8.75 26.75,8.75 27,11.5 23,11.5, closed. The axle, solid, is a box from 22.5,8 to 27.5,8.5.
- The canvas from behind, a closed solid spline: 23,11.5 22.5,13.5 23,15.75 25,16.75 27,15.75 27.5,13.5 27,11.5. Its opening, on BOWS, is an ellipse round 25,14, half axes .75 and 1, fill BW75%.
- Two wheels from behind, on WHEELS, solid: boxes from 22.25,6 to 22.5,10.5 and from 27.5,6 to 27.75,10.5.
- Three dimensions, on SIZES: 7.5,4 to 18.5,4, which reads 11'-0"; 22.25,4 to 27.75,4, which reads 5'-6"; 29.25,6 to 29.25,16.5, which reads 10'-6". Each has two short lines at its ends as objects of their own.
- A leader (Flexlead) from 17,15 to 20.25,18.75, on SIZES.
- Texts on TEXT, in font 1, height .6 and width .5: CANVAS at 20.5,18.6, FROM THE SIDE at 11,2.5, FROM BEHIND at 22.75,2.5 and 3 FEET TO THE INCH at 1,1. COVERED WAGON at 1,19.5 is in font 2, solid, height 1.6 and width 1.3.

Its layers are 1 SHEET (colour 7), 2 WOOD (6), 3 CANVAS (15), 4 BOWS (8), 5 WHEELS (12), 6 BARREL (14), 7 GRASS (10), 8 FLOWERS (13), 9 SIZES (11) and 10 TEXT (15).

From it:

- `behind.dch`: the view from behind, from Xtract, DCH, with 22.25,6 as its reference point. It has no sheet, and the reference point is its 0,0. `screen/behind.png` shows it imported on a new sheet. The colours differ as they belong to the layers.
- `other/wagon.wpg`: `screen/wagon-wpg.png` shows what the program makes of it on a new sheet. It leaves out the circles, though they're in the file, and the canvas and the fills.
- `other/wagon.prn`: lines and corners only, as numbers in metres. `screen/wagon-prn.png` shows it imported.
- `other/wagon.sym`: the symbol FLOWER.

**`shed.dch`**: a garden shed, front view and floor plan, 1:20 on an A4 sheet, with four dimensions, six texts and a leader. `shed-objects.txt` lists it. With `.pic`, `.wpg`, `.prn` and `.sym` in `other/`, and `.plt` and `.ps` in `printed/`.

**`testsheet.dch`**: one of everything on an A4 sheet: 185 things, counting the names under them. `testsheet-objects.jsonl` has what was typed for each, in mm. With `other/testsheet.wpg`.

**`testsheet-short.dch`**: the same without the Thick and Fat boxes, so that `other/testsheet-short.pic` and `printed/testsheet-short.plt` could be saved. For `printed/testsheet-short.ps` the box with thickness None was taken out too. The word in font 2 is missing from the plots, as the font wasn't loaded.

`shed-objects.txt` was read out of the saved file with a small script made for these tests, so it isn't independent of it. The other lists are what was typed.

## One thing at a time

All but `feet.dch` are on an A4 sheet lying on its side, at 1 mm to the unit. The program draws the sheet itself as the first object, a box 270 by 190 on layer 1. Positions are in mm (feet in `feet.dch`) from its lower left corner, in the order they were typed. Unless something else is said, everything is on layer 1, in colour 10, with a SOLID, Slim line and no fill.

**`empty.dch`**

- Nothing but the sheet frame

**`lines.dch`**

- Line 20,20 to 120,20
- Line 20,40 to 20,140
- Line 40,40 to 140,140
- Line 160.5,20.25 to 250.125,99.875
- Three joined lines, typed relative: 160,120 to 200,120 to 200,150 to 160,120
- A very short line, 220,140 to 220.1,140

**`shapes.dch`**

- Box 20,20 to 70,50
- Box, corners given the other way round: 110,60 then 80,20
- Circle, centre 150,40, radius 20
- Circle by diameter, 200,40 to 240,40 (centre 220,40, radius 20)
- Circle through 20,100 40,120 60,100 (centre 40,100, radius 20)
- Ellipse, centre 100,100, half axes 25 and 12
- Ellipse, centre 150,100, half axes 10 and 25
- Polygon of 6 sides, centre 200,100, corner 220,100
- Mark at 20,150

**`arcs.dch`**: The program draws an arc clockwise from the first point to the second.

- Arc, centre 40,40, from 70,40 to 40,70 (C,P1,P2)
- Arc, centre 120,40, from 120,70 to 90,40
- Arc, centre 200,40, from 230,40 to 200,10
- Arc by Calc, centre 60,130, radius 30, start 30, end 150 (the window says + is clockwise)
- Line 150,110 to 190,110
- Line 190,150 to 155,160
- Arc between those two lines (Tan), given 150,110 190,110 190,150 155,160

**`curves.dch`**

- Bezier, start 20,20, end 100,30, control 50,80
- Polyline: 120,20 180,20 190,45 150,70
- Polyline closed with C: 210,20 260,20 265,45 230,70
- Spline: 20,100 40,150 60,100 90,140
- Spline closed with C: 120,100 150,95 170,120 150,150 120,140

**`tapes.dch`**

- Tape of width 3: 20,20 120,20 120,80
- Tape of width 10: 150,20 250,60
- Tape of width 6, solid fill: 20,120 100,120 140,160 200,160

**`param.dch`**

- Parametric curve at 140,100: x=60*COS(2*t)*COS(t), y=60*COS(2*t)*SIN(t), 72 steps, t 0 to 360

**`styles.dch`**

- SOLID: line 20,190 to 250,190
- DASHED: line 20,178 to 250,178
- HIDDEN: line 20,166 to 250,166
- CENTER: line 20,154 to 250,154
- PHANTOM: line 20,142 to 250,142
- DOT: line 20,130 to 250,130
- DASHDOT: line 20,118 to 250,118
- BORDER: line 20,106 to 250,106
- DIVIDE: line 20,94 to 250,94
- CROSS: line 20,82 to 250,82
- DBL-SLASH: line 20,70 to 250,70
- SLASH: line 20,58 to 250,58
- FENCE: line 20,46 to 250,46
- FENCE2: line 20,34 to 250,34

**`widths.dch`**

- Slim: line 20,40 to 110,40
- Slim: circle, centre 150,40, radius 15
- Slim: open polyline: 190,30 220,55 250,30
- Thick: line 20,80 to 110,80
- Thick: circle, centre 150,80, radius 15
- Thick: open polyline: 190,70 220,95 250,70
- Fat: line 20,120 to 110,120
- Fat: circle, centre 150,120, radius 15
- Fat: open polyline: 190,110 220,135 250,110

**`boxes.dch`**

- Box 20,60 to 60,100, thickness None, fill BW50%
- Box 80,60 to 120,100, thickness Slim
- Box 140,60 to 180,100, thickness Thick
- Box 200,60 to 240,100, thickness Fat

**`none.dch`**

- Box 60,60 to 160,120, thickness None, fill BW50%. The file gives its outline the width 255

**`hatches.dch`**

- Horiz: box 20,120 to 50,170
- Vert: box 56,120 to 86,170
- Cross: box 92,120 to 122,170
- Slash: box 128,120 to 158,170
- SlashR: box 164,120 to 194,170
- Parq1: box 200,120 to 230,170
- Flemish: box 236,120 to 266,170
- Plus: box 20,40 to 50,90
- Diam: box 56,40 to 86,90
- Box: box 92,40 to 122,90
- BRICK: box 128,40 to 158,90
- DblSlash: box 164,40 to 194,90
- Grid: box 200,40 to 230,90

**`fills.dch`**

- SOLID, opaque: box 20,120 to 50,170
- BRICK, opaque: box 56,120 to 86,170
- BW25%, opaque: box 92,120 to 122,170
- CHECK, opaque: box 128,120 to 158,170
- WAVES, opaque: box 164,120 to 194,170
- DIAMOND, opaque: box 200,120 to 230,170
- HNYCB, opaque: box 236,120 to 266,170
- Line 20,30 to 120,90
- BW25%, see-through, over that line: box 40,40 to 100,80
- SOLID: circle, centre 160,60, radius 20

**`text1.dch`**

- "Left" at 140,180, height 8, width 6, left
- "Centred" at 140,160, height 8, width 6, centred
- "Right" at 140,140, height 8, width 6, right
- "Fitted" between 20,110 and 120,110
- "Turned" at 150,90, 30 degrees
- "Turned" at 200,90, 90 degrees
- Two lines, "First line" and "Second line", from 20,70, height 4, width 3, space 1.2
- "ABC abc 0123456789 .,:;!?()+-*/=%&#" at 20,30

**`symbols.dch`**

- The parts, loose: box 20,20 to 60,70, lines 40,20 to 40,70 and 20,45 to 60,45
- Symbol PANE made from them, reference 20,20
- Loose circle, centre 100,40, radius 10
- Symbol RING made from it, reference 100,40
- PANE placed at 140,20, scale 1, angle 0
- PANE placed at 220,20, scale 0.5, angle 0
- PANE placed at 130,110, scale 1.2, angle 30

**`dims.dch`**

- Notch ends, Parallel: 20,180 to 110,180
- Delta ends, Parallel: 20,162 to 110,162
- Wire ends, Parallel: 20,144 to 110,144
- Half ends, Parallel: 20,126 to 110,126
- Slash ends, Parallel: 20,108 to 110,108
- Msg ends, Parallel: 20,90 to 110,90
- Notch, Parallel, slanted: 130,90 to 200,140
- Notch, Ordinate: 220,90 to 220,180
- Notch, Horizontal: 250,90 to 250,180

**`measures.dch`**

- Circle, centre 60,60, radius 30
- Radius, Parallel: 60,60 to 81.213,81.213
- Circle, centre 160,60, radius 30
- Diameter, Parallel: 130,60 to 190,60
- Box 40,130 to 100,165
- Boundary round that box: two dimensions
- Coordinate label at 150,140

**`leaders.dch`**

- Line: tip 20,120, end 55,155
- Slant: tip 70,120, end 105,155
- Horizontal: tip 120,120, end 155,155
- Vertical: tip 170,120, end 205,155
- Flexlead: tip 220,120, end 255,155
- Arrow, Notch, length 8, width 4: tip 20,60, tail 65,60
- Arrow, Delta, length 8, width 4: tip 80,60, tail 125,60
- Arrow, Wire, length 8, width 4: tip 140,60, tail 185,60
- Arrow, Half, length 8, width 4: tip 200,60, tail 245,60

**`balloon.dch`**

- Line 20,20 to 120,20
- Balloon of radius 15, tip 60,60, centre 120,110. The program shows it, but does not save it, so the file holds only the line

**`arrays.dch`**

- Box 20,20 to 30,26
- Line 200,130 to 200,160
- Array, Circular, 7 more round 200,120

**`edited.dch`**

- Box 20,20 to 60,40
- Copy of it, from 20,20 to 100,20
- The copy rotated by 30 round 100,20
- Line 20,100 to 120,100
- Line 20,120 to 120,120
- The first of those two lines erased

**`picture.dch`**

- Import, SPCX of our own two-colour picture of 64 x 48 dots, as it comes in

**`layers.dch`**

- Layer 1 WALLS, colour 7: line 20,180 to 200,180
- Layer 2 DOORS, colour 4: line 20,160 to 200,160
- Layer 3 BLACK, colour 0: line 20,140 to 200,140
- Layer 4 WHITE, colour 15: line 20,120 to 200,120
- Layer 5 HIDDEN, colour 10: line 20,100 to 200,100
- Layer 6 LOCKED, colour 12: line 20,80 to 200,80
- Layer 20 YELLOW, colour 14: line 20,60 to 200,60
- Layer 5 is then made invisible and layer 6 protected; layer 1 is current

**`feet.dch`**: The sheet is 11 by 8.5 inches at 3 feet to the inch, in feet and inches.

- Box 2,2 to 13,7 feet
- Circle, centre 20,8, radius 2.25 feet
- Dimension 2,9 to 13,9, which reads 11'-0"
- Dimension 17.75,4 to 22.25,4, which reads 4'-6"

**`font2.dch`**: The program shows this text only after its second font has been loaded. The titles in `wagon.dch` and `shed.dch` are the same.

- "Font two" in font 2 (NFONT.FOT), at 20,140, height 12, width 9, no fill
- "Solid" in font 2, solid fill, at 20,100
- "Font one" in font 1, at 20,60, for comparison

**`angle.dch`**

- Line 60,60 to 60,140
- Line 60,60 to 160,60
- Measure, Angle: centre 60,60, through 60,140 and 160,60, which reads 90.00
- The program added two lines of its own after the angle: a broken one, with tiny random numbers next to 0,0, and a good one from 60,60 to 148,60

**`angle-far.dch`**: `screen/angle-far.png` was made after Image, Window from 0,0 to 270,190. When the drawing is opened, the screen is empty.

- Measure, Angle: centre 209,9, through 209,21 and 221,9, which reads 90.00
- Measure, Angle: centre 60,60, through 90,90 and 90,60, which reads 45.00
- The broken line after the second angle has no length, and is at Y 998,000 metres
