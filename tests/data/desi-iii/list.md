# Test drawings made in DESI-III 6.03

All drawn by us through the program, with typed positions. Nothing is copied. Each `.DIN` is the binary export and the `.ASC` of the same name is the text export.

**Take the layers from the `.DIN`.** Version 6.03 writes the number of the drawing in the text file where the layer belongs. Dates after 1999 come out as `******` there too.

Unless a line says otherwise: sheet A2, 594 x 420 mm, unit 1 mm, scale 1/1, grid 1 x 1, 0,0 at the bottom left, layer 1, width 3 (0.35 mm), pattern 1 (solid). `50,50` is x,y in mm.

| File | What's in it |
|---|---|
| LINE | a line 10,20 to 110,70 |
| COLOURS | ten lines from x 20 to 120, at y 20, 40 ... 200, with widths 1 to 10 in that order. In this program the width sets the colour |
| LAYERS | lines from x 20 to 120 at y 30, 40, 50, 70, 200, 340, on layers 1, 2, 3, 5, 18, 32. Layer 1 active, 3 invisible, 5 visible but not detectable, the rest detectable |
| PATTERNS | lines from x 20 to 220 at y 20, 40 ... 160, with patterns 1 to 8. Pattern 7 asked for a number and got 2 |
| SPECIAL | the same at y 200, 220 ... 300, with patterns 10 to 15. Pattern 10 asked for the number of wires and got 2 |
| DIMS | 14 dimensions, listed below |
| SHAPES | rectangle 50,50 60 x 40. Triangle, centre 150,70, first corner 170,70. Hexagon, centre 220,70, first corner 250,70. Circle 80,150 radius 20. Same radius: arc at 80,200 and sector at 80,250 from 0 to 90 degrees, segment at 80,300 from 0 clockwise to 90. Ellipse 200,150, half width 40, half height 20, and its arc, sector and segment at 200,200 200,250 200,300 with the same angles |
| CURVES | open 50,50 100,90 150,40 200,80 with 5 steps between points. Open 250,50 300,90 350,40 400,80 with 0 steps, so straight. Closed 50,150 100,200 150,150 100,120 with 10. Open, 12 points, x 200 to 365 in steps of 15, y 150 and 170 in turn, with 15 |
| HATCH | rectangles 70 x 50. Bottom row, y 50, x 30, 120, 210, 300, 390, 480: the six modes in the order of the menu, 45 degrees, width 1, distance 5. Second row, y 150: x 30, single, 0 degrees, width 2, distance 3; x 120, 90 degrees, width 3, distance 3, shift 1/2; x 210, "Full", 90 degrees, width 2. Triangle of three lines 30,250 100,250 65,300, hatched as an area, 45 degrees, width 1, distance 1 |
| TEXTS | 33 texts, listed below |
| PART | a symbol: rectangle of four lines 0,0 to 20,10, and a circle 5,5 radius 3 |
| PLACED | PART nine times: at 50,50; 100,50 twice the size; 200,50 turned 90 degrees; 250,50; 330,50; 430,50 at 2.5 and turned 30 degrees; 250,100 mirrored in X; 330,100 mirrored in Y; 410,100 in both. The `.DIN` holds PART as well |
| DIMS2 | a circle, two lines and six more dimensions, listed below |
| CHAIN | L of lines 50,50 100,50 and 110,60 110,110 with a fillet: arc, centre 100,60, radius 10, from -90 to 0 degrees. The L's 150,50 210,50 210,110 and 250,50 310,50 310,110. Lines 50,200 110,200 110,260 170,260, and an open chain of the same three. A closed chain 310,200 310,260 250,200, made "with deletion", so its three lines are only in the chain |
| TURN | a line 200,200 to 300,200 and a line 300,200 to 290,210. Ten copies of the first, turned by 30 degrees each round 200,200. The centre creeps by 0.001 with each copy, which is how the program does it |
| UNITS | sheet A3 upright, 297 x 420 mm. Unit 1 cm, scale 1/2, grid 5 x 2, origin at 50,25 mm. Typed in cm: 0,0 to 20,10 and -4,0 to 0,0 on layer 1, and 0,0 to 0,10 on layer 2, which is called "Walls" and is active. The file has millimetres on the paper: 50,25 to 150,75; 30,25 to 50,25; 50,25 to 50,75 |
| WHEEL2 | the practice piece, a cart wheel. Middle 300,210. Circles of radius 150, 135, 30 and 12 in width 6, the smallest filled "Full" in width 4. A spoke of two lines in width 4, 329.5,215 to 434.8,214 and 329.5,205 to 434.8,206, and eleven copies of it, turned by 30 degrees each. `CART WHEEL` at 300,20, size 3, zone 5. A dimension from 150,210 to 450,210, level +7, 300 |
| WINDOW | the round window. Sheet A2, unit 1 inch, scale 1/5, origin 198.12,208.28 mm. **These numbers are inches from the middle of the window.** Lines in width 10, layer 1. Closed curves with 10 steps between points: red pane 0,19 4.4,17 7,21.5 4.6,27 0,30 -4.6,27 -7,21.5 -4.4,17, "Full" in width 2, and yellow pane 0,9.6 2.4,11.4 3.3,13.8 0,16.4 -3.3,13.8 -2.4,11.4, "Full" in width 4. Seven copies of both, turned by 45 degrees each. Circle 10.4,25.2 radius 3.8, width 7, distance 0.5, and seven copies. Circle 0,0 radius 7.5, the same fill. Closed curves with 0 steps: green -4.2,35 4.2,35 3.8,31.8 -3.8,31.8, width 5, distance 0.5, and amber 5,34.9 13.1,32.7 11.9,29.7 4.6,31.7, "Full" in width 3. Eleven copies of both, 30 degrees each. Circles round 0,0 of radius 36 and 8.3, not filled. All copies were moved by 0.001 across each time, as the program needs. Layer 2: the red pane again, its top at 58,14. Dimensions 14 (51 to 65 at y 5.5), 13 (y 1 to 14 at x 65) and 72 (-36 to 36). Texts, zone 3, roman: `ROUND WINDOW` at 42,31 in size 7, and in size 6 at x 42, y -8, -13 ... -33: `1 MIDDLE, BLUE`, `8 ROUNDS, BLUE`, `8 PETALS, RED`, `8 DROPS, YELLOW`, `12 BORDER, GREEN`, `12 BORDER, AMBER` |
| OLD572 | from **version 5.72**, so `V07` and `V06`. Sheet A3, 420 x 297. Lines 50,50 to 110,50 and 110,50 to 110,90 |

There is no empty drawing. The program doesn't store one.

`plots/` has the program's own plots of some of them, as HPGL with 40 units to the millimetre. `PU` and `PD` give the places, and `SP` the pen. Wide lines are made of several strokes. The plot of UNITS is turned on its side, as the sheet is upright, and has only layer 2, which was the only one marked for plotting.

## DIMS

| Where | Kind | Setting |
|---|---|---|
| 50,50 to 110,50 | linear | level -1 |
| 50,100 to 110,130 | linear, upright | level -3, no extension lines, reads 30 |
| 50,160 to 110,160 | linear | level +2, "ABC" typed after the number |
| 50,200 to 110,200 and 170,200 | coordinate | two dimensions from one start |
| 250,50 to 290,50 to 340,50 | chained | two dimensions |
| 250,100 to 300,100 and 350,100 | referenced | two dimensions |
| 250,150 to 310,150 | linear+ | number outside, at 330,160 |
| 50,250 to 110,250 | linear | tick, number inside the line, size 3.5/2.5, gap 5 |
| 50,300 to 110,300 | linear | hollow arrow, number above the line, size 2.5/1.8, gap 15 |
| 50,350 to 110,350 | linear | open arrow, number above the line, size 2.5/1.8, gap 0 |
| 450,50 to 500,80 | arrow | open arrow, no text |

The others have filled arrows, the number above the line, size 2.5/1.8 and a gap of 20 mm.

## DIMS2

Text of size 3.5/2.5 and no gap, unless it says otherwise.

- A circle at 300,100, radius 30. Lines 400,50 to 460,50 and 400,50 to 440,90.
- 50,50 to 110,50: linear, points at the ends, number above the line, size 2.5/1.8.
- 50,150 to 110,150: linear, filled arrows, number inside the line.
- 50,250 to 110,250: linear, filled arrows, number above the line.
- The circle's radius, R30, and its diameter, φ60.
- The angle between the two lines, 45 degrees.

## TEXTS

- At x 50, each in the size that it names: `Roman 3` y 50, `Size 1` 70, `Size 2` 90, `Size 4` 110, `Size 5` 130, `Size 6` 150, `Size 7` 170, `Size 8` 195, `Size 9` 225, `Size 10` 260.
- `Oblique 5` at 50,300. `Way 90` at 300,50, `Way 180` at 450,60, `Way 270` at 330,150.
- `Z1` to `Z9`: the nine zones, 1 to 3 at y 180, 4 to 6 at 210, 7 to 9 at 240, at x 400, 460, 520. `Z11` to `Z14` and `Z16` to `Z19`: the same with a gap, at y 280, 310, 340.
- `Under_` at 50,350, which shows underlined. `A b C 1/2 + - ( ) .` at 50,370, where `( )` becomes one round sign.
