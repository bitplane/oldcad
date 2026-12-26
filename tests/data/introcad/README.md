# IntroCAD test drawings

We drew all of these for this purpose in IntroCAD 2.0 (Amiga, 1988). There are no names in them.

| Ending | What it is |
|---|---|
| `.cad` | the drawing, as IntroCAD saved it |
| `.prt` | a part. The layout is the same |
| `.adraw` | the same drawing, exported by IntroCAD for Aegis Draw. The first line has the file name |
| `.hpgl` | plotted by IntroCAD to a file, 1:1, many pens. Zero is the drawing's lower left corner. Thick lines and colour 0 are missing |
| `.txt` | made from the `.cad` by the maker's own `icad_2_txt`, which is on the same disk. It has every point, but not the thickness |
| `.prn` | printed by IntroCAD to a file. `linetypes.prn` is for a 24-pin Epson LQ-1000, 180 dots an inch, 1:1, landscape. `colours-jx80.prn` is for a colour Epson JX-80, filling the page |
| `screen/` | every drawing opened again in the program, rulers off, fitted to the window by the program. 640x400. Shapes look flat, since the program's 200 lines are doubled |
| `printed/` | all drawings printed for the LQ-1000 and drawn from the print file, at a third of the size, so 60 dots an inch. The page is turned a quarter to the right. `colours-jx80.png` is the colour print, 60 by 72 dots an inch, with our choice of ribbon colours |

IntroCAD opened every `.cad` and `.prt` again.

`bedroom`, `text` and `birdhouse` hold some of the program's lettering, since it saves every letter as a line through its strokes. So do their exports.

Positions are x,y in inches, y up. The points were set on a grid with the mouse, and we checked the numbers in the files. An object is in colour 4 (black), thin, line type 0 (solid) and in no group, except where it says so. The order is the order of drawing.

| File | What is in it |
|---|---|
| lines | Lines 1,1 to 4,1. 1,1.5 to 1,4. 2,2 to 4,4. A zigzag 5,1 6,3 7,1 8,3. A closed triangle 5,4 8,4 6.5,6. A closed shape with six corners 1,5 1.5,6 2.5,6 3,5 2.5,4.5 1.5,4.5 |
| boxes | Two corners each, as clicked: 1,1 3,2. 4,4 6,1. 9,3 7,1. 1,6 1.5,3. 3,5 5,7. 3.5,5.5 4.5,6.5 |
| circles | Centre and the point clicked on it: 2,2 3,2. 2,2 2,2.5. 6,3 8,3. 6,3 7.5,4.5. 3,6 3.5,6. All have 37 points |
| arcs | Centre, start, and the point that gave the end: 2,2 3,2 2,3. 5,2 6,2 4,2. 8,2 9,2 8,1. 2,5 3,5 3,6, so 45 degrees. 5,5 5,6 4,5. 8,5 8,4 9,5 |
| arclong | Radius 2, start on the right. Centre 3,4 goes 270 degrees anticlockwise. Centre 7,4 goes about 310 degrees clockwise |
| freehand | Two lines drawn by hand with the snap on, so all points are on the half-inch grid |
| spiral2 | A spiral drawn by hand without the snap, 253 points, near the most that one object can have |
| colours | 16 upright lines. Colours 0 to 7 at x 1 to 8, from y 1 to 3. Colours 8 to 15 at x 1 to 8, from y 4 to 6. Colour 0 is invisible, and colour 15 changes all the time |
| linetypes | Lines x 1 to 4: types 0 to 6 at y 1, 1.5 ... 4, thin, and at y 4.5, 5 ... 7.5, thick. Boxes in types 0 to 3, 5,1 5.5,1.5 and then 1 to the right each. Boxes in types 4 to 6, 5,2 5.5,3 and then 1 to the right each. A thick circle in type 3, centre 7,6 radius 1 |
| groups | Boxes 1,1 2,2 and 3,1 4,2 in one group. Box 5,1 6,2 alone. Boxes 1,4 2,5, 3,4 4,5, 5,4 6,5 and a circle 3.5,4.5 radius 0.5, first grouped without the first box and then all together, which made one flat group. Box 7,4 8,5 alone |
| ungrouped | Boxes 1,1 2,2, 3,1 4,2 and 5,1 6,2, grouped and taken apart again. No flags are left |
| dumbbell.prt | Our own part. Box 1,1 2,2, line 2,1.5 to 2.5,1.5, circle 3,1.5 radius 0.5 |
| parts | The same three objects as a group, and the part placed with its lower right corner at 8,1 and at 8,4. The placed ones are off by 0.009 and 0.010 |
| edited | What the editing commands leave. Box 1,1 2,2 moved to 1,2.5. Box 3,1 4,2 and its clone at 3,2.5. Box 7,1 8,2 with a corner pulled to 9,3. Box 1,4 2,4.5 turned 90 degrees. Box 3,4 4,4.5 turned by hand. Box 5,4 6,4.5 stretched to 4.5,3 6,4.5. Box 7,4 8,4.5 made twice as big, 7,4 9,5. Box 5,1 6,2 was erased |
| grids | Drawn on the slanted grids. Projection 1: 1,1 3,2 3,4 1,3. Projection 2: 5,1 6,3 8,3 7,1. Both closed |
| far | Below zero. Line -3,-2 2,2 8,3. Box -3,1 -1,3 |
| snapped | Three boxes drawn off the grid. The lowest was put on it with Snap, No Distort, and is 1,1 2.6071,1.8958. The middle one with Snap, Naively, and is 1,3 3,4. The top one stayed, 1.2054,5.2188 2.7232,6.0729. A line 2.8661,6.1562 5.0089,5.0104 3,4, whose last end was snapped to the corner of the middle box |
| text | Capitals only. "DOOR" at 1,5.25 in the program's own size, 0.21 high and 0.15 from letter to letter. "TWO" and "LINES" on two lines at 1,4.5, the same size. "DESK" at 3,5.25 in a box of 0.25 by 0.5 for each letter. "TALL" at 1,2.75 in a box of 0.5 by 1. "WIDE" at 3.5,3 in a box of 1 by 0.5. "TURN" typed at 1,1 in a box of 0.25 by 0.5, grouped, and turned 90 degrees to the left. It's now 1.2762,0.7269 to 1.6318,1.6369. The other words start 0.001 to the left of these places and 0.004 above them. A letter fills 0.64 of its box across and 0.71 upwards |
| alphabet | 0.21 inch capitals, 0.15 apart: the capitals at 1,7. The small letters at 1,6.5. `0123456789 +-*/=.,;:!?` at 1,6. `"#$%&()<>@[]_` at 1,5.5. "two" and "lines" on two lines at 1,5. "Size 1" at 1,3 with letters in a box of 0.5 by 1. "Wide" at 1,2 in a box of 1 by 0.5. Text starts 0.009 to the right of these places and 0.010 above them |
| birdhouse | A practice drawing at half size. Front 1,1.5 to 4,4.5 with the gable at 2.5,6. Thick brown roof, colour 8. Hole 2.5,3.5 radius 0.5. Side 6,1.5 9,4.5, with a thick roof 5.5,4 9.5,6. Dashed floor at y 2, type 2. Centre line x 2.5, colour 6, type 4. Three dimensions in colour 12, each a group of a line and two arrowheads. The title and three figures |

## The bedroom

`bedroom` is the drawing from our film about IntroCAD, with 72 objects: the plan of a bedroom at one inch to two feet. `firsttry` is what the film saves before that, with the wardrobe in the way of the door, without sizes and words. `chair.prt` is the chair that the film saves as a part and uses again.

Everything is on a grid of a quarter of an inch, which is 6 inches of floor. The room is 11 by 8 feet inside, and the walls are 6 inches thick.

| What | Where |
|---|---|
| Walls | Thick, colour 4. One line 2,1 1.5,1 1.5,5.5 2,5.5 2,5.25 1.75,5.25 1.75,1.25 2,1.25 2,1. Another 3.25,1 7.5,1 7.5,5.5 3.5,5.5 3.5,5.25 7.25,5.25 7.25,1.25 3.25,1.25 3.25,1 |
| Window | Box 2,5.25 3.5,5.5 in colour 12 |
| Door | Colour 6. Line 2,1.25 to 2,2.5. Its swing is an arc in type 2, centre 2,1.25, from 3.25,1.25 to 2,2.5 |
| Bed | Colour 12, one group. Box 5.5,2 7.25,5.25, the pillow 5.75,4.5 7,5 and a line 5.5,4.25 to 7.25,4.25 |
| Desk | Colour 8. Box 1.75,4.25 3.75,5.25. The lamp is a circle, centre 3.25,4.75, radius 0.25 |
| Chair | Colour 8, one group. Box 2.25,3.5 3,4.25 and a line 2.25,3.75 to 3,3.75. `chair.prt` is the same, in the same place |
| Second chair | Only in `bedroom`. The part, snapped to the grid and turned around. Box 4,4.5 4.75,5.25 and a line 4,5 to 4.75,5 |
| Wardrobe | Colour 5, one group. A box, and a box in type 2 for the space that its doors need. In `firsttry` 1.75,2.25 2.75,4.25 and 2.75,2.25 3.75,4.25. In `bedroom` 3.5,1.25 5.5,2.25 and 3.5,2.25 5.5,3.25 |
| Sizes | Colour 6, each a group of three lines. 1,1.25 to 1,5.25, with ticks from x 0.75 to 1.25. 1.75,0.25 to 7.25,0.25, with ticks from y 0 to 0.5. The second is a copy of the first, turned and stretched |
| Words | Colour 4, in the program's own size. "BED" and "3.5 X 6.5" at 5.75,3.5. "DESK" and "4 X 2" at 2,4.75. "WARDROBE" and "4 X 2" at 3.75,1.75. "8 FT" at 0.25,3.25. "11 FT" at 4.25,0.5. "1 IN = 2 FT" at 4.25,5.75. The title "BEDROOM" at 1.5,5.75, in a box of 0.25 by 0.5 for each letter. The words start 0.001 to the left of these places and 0.002 below them |
