# Isoptikon 2.0 test drawings

We made all of these for this purpose, in Isoptikon 2.0 of August 1999, for Windows. **The `.iso` files are drawings, not CD images.** They have no paths, dates or names of people or computers in them.

`.iso` is the program's own format. `.emf` has the same drawing exported as a picture, by way of a frame from -7.2, 5.6 to 7.4, -5.9 (in `SHEET`, the same part of the screen). What lies outside the frame is still in it, only hidden. `PIECE.bmp` and `PIECE.emf` are smaller frames.

After the title in an `.emf` there are a few characters of the program's leftover memory, such as `hell\printto`. They mean nothing.

`screen/` has the program's own picture of each `.iso`, taken after the file was opened again in a new session. 50 dots are 1 unit. 0, 0 is at 361, 283, counted from the top left, except in `SHEET`. Black squares mark an object that was active when it was saved. The small crosses in the middle of circles, arcs and polygons are only on the screen.

Places are x, y in the drawing's units. Unless it's mentioned, lines are navy and 2 dots wide, nothing is filled, and the sheet is 760 by 1000 dots with grey axes.

## Shapes and looks

| File | What is in it |
|---|---|
| EMPTY | Only the axes |
| SHAPES | Segment -7, 5 to -4, 4. Endless line through -3, 5 and -1, 4. Circle 1, 4, radius 1. Arc round 5, 3 from 7, 3 to 5, 5. Angle -4, 2, corner -7, 1, to -5, 3. Triangle -3, 1, -1, 1, -2, 3. Parallelogram 0, 0, 2, 0, 3, 2. Upright rectangle 4, 0 to 7, 2. Rhombus from -7, -3. Trapezium from -4, -3. Hexagon round 2, -3, a corner at 3, -3. Point 5, -2 |
| STYLES | Segments from x -7 to -1: at y 5, 4.5, 4, 3.5 and 3 with a width of 1, solid, dashed, dotted, dash dot, dash dot dot. At 2 red, width 4. At 1 green, width 6. Circle yellow, triangle lime, rectangle cyan without outline, arc set to red and angle set to yellow, neither of which shows, hexagon teal, circle magenta on top of it |
| TEXTS | Courier New 12: left, centred bold, right italic red, underlined, struck out, two lines of which the second is wrapped. One of size 18 |
| POINTS | The three marks at y 2: circle and cross at -3, cross at 0, circle at 3 |
| PARARECT | A turned rectangle, -3, -1 to 1, 0 and its other two corners |
| CIRC | A circle, middle 2, -1, through 4, 0 |
| CIRCRED, CIRCFILL, CIRCWID5 | The same in red, filled with yellow, 5 dots wide |
| ZBACK | Circles of radius 2 round -1, 0 and 1, 0, both red. The second was drawn last and then sent to the back |
| AXNONE, AXNOLAB | A circle, middle -3, 0, radius 2, without axes, and with axes without numbers |
| SHEET | A circle, middle -1, 0, radius 2, on a sheet of 900 by 600 dots, origin at 400, 300, 100 dots a unit across and 40 up, 4 marks a unit across and 1 up, red axes |

## Worked out by the program

| File | What is in it |
|---|---|
| CONSTRUCT | Circles -3, 0, radius 1.5, and 3, 1, radius 2, with their four common tangents. Segment -6, -4.5 to 6, -3.5 and one at right angles from it to 5, 5 |
| THREETAN | Two segments and a circle, and the four circles that touch all three. Two of these go far beyond the sheet |
| CROSSINGS | Two circles and a segment, and the two points where the circles cross |
| WHEEL | A circle through -4, 3, 0, 5 and 3, 4, a hub of radius 1, twelve spokes, a bore of 0.3 and a line of text |

## Curves

"The oval" is x = 3 cos t, y = 1.5 sin t, t from 0 to 2 pi, in 24 steps.

| File | What is in it |
|---|---|
| CURVE | The oval |
| CURVEN | The oval with 12 steps. The last point is missing |
| CURVEROT, CURVEHOM, CURVEREF | The oval, and a copy: turned by 30 degrees, 1.5 times as big, mirrored in the segment 4, -2 to 5, 4 |
| CURVES | The oval in 48 steps, moved by -3, 3. A rose of three leaves, whose number of leaves is a named whole number, and a copy turned by 30 degrees |
| GRAPHS | y = 2 sin(1.5 x) + 1 from -4 to 3. y = tan x from -4 to 4, cut into three pieces |
| CUBICS | All points that see the segments -3, 2 to -1, 2.5 and 1, -1 to 1.5, 1 at the same angle, or at angles that add up to 180 degrees. The same for two segments with a common corner |
| CUBICCONST | One of these from its constants, with a = -1, b = -3, c = 1. Two parts |

## From the locus script

The script itself isn't in these files, except as a text in `LTEXT`.

| File | What is in it |
|---|---|
| LOCUS | 20 points: the middle of a rod of 4 between a crank of 1 at -4, 0 and a rocker of 3 at 2, 0. The first and the last are the same |
| LINKAGE | The same points, and the whole construction drawn once |
| LPART | 10 points. The script asked for 20, but the lines of the others don't meet the circle |
| LTEXT | A script of four lines, as an ordinary text box |

## Pictures on the sheet

| File | What is in it |
|---|---|
| PICTURES | A circle, and two pictures of parts of it: a bitmap above, an EMF below |
| PIECE.bmp, PIECE.emf | Such pictures, exported |
| IMPORTED | `PIECE.bmp`, imported |
