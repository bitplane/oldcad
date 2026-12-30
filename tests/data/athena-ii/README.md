# Athena II 1.80 test drawings

Our own drawings, made in Athena II 1.80 (Iliad Software, Utah, 1986-87), units INCH, origin mid screen, Y up.
Every `NAME.png` is the screen after `NAME.AII` was opened again with LOAD, after a restart of the program (no file name is shown on screen).
Exceptions: SCALE2.png was loaded in the session that saved it; BOXPART.png is the part placed with INSERT PART, same session.
`BOXLINE.PI3` is the BOXLINE screen written by SAVE TO DEGAS. Pairs that differ in one thing: LINE1/LINE2 (style),
PAIR1/PAIR2 (one more line), PAIR1/LAYER1 (layer), TXT1/TXT2 (text position), FILL1/FILL2 (fill pattern), SCALE1/SCALE2 (scaled by 2).

| file | contents | picture |
|---|---|---|
| LINE1.AII | one solid line (first agent) | LINE1.png |
| LINE2.AII | the same line, dashed | LINE2.png |
| BOX1.AII | rectangle tool: 4 lines | BOX1.png |
| BOXLINE.AII | two slanted lines and a box (save test) | BOXLINE.png (also BOXLINE-reopened.png) |
| CIRC1.AII | circle, centre (-0.5,0), radius 2 | CIRC1.png |
| CURVE2.AII | CIRC1 + arc | CURVE2.png |
| CURVE3.AII | CURVE2 + ellipse | CURVE3.png |
| CURVE4.AII | CURVE3 + point | CURVE4.png |
| TEXT1.AII | CURVE4 + text SAMPLE 123 | TEXT1.png |
| PAIR1.AII | one line (-4,0)-(0,2) on layer AA | PAIR1.png |
| PAIR2.AII | PAIR1 + one more line (1,-1)-(3,-1) | PAIR2.png |
| XFORM1.AII | a line (-6,0)-(-1,0) cut in two by BREAK ITEM; an ellipse (centre (2,-2), semi-axes 2 and 1) with centre lines, broken once (elliptical arc with a 10 degree gap); four lines of zero length at (1,1), left by a rectangle whose second corner was not taken | XFORM1.png |
| LAYER1.AII | PAIR1 on the layer of row C, column B | LAYER1.png |
| TXT1.AII | text AB, height 0.25, placed at (-2,1) | TXT1.png |
| TXT2.AII | text AB placed at (1,-2) | TXT2.png |
| XCOPY.AII | line (-3.5,0)-(-2,0) copied 2 up, plus one long slanted line | XCOPY.png |
| XMIR.AII | XCOPY drawing, then MIRROR COPY of the line at y=0 about the line x=0 | XMIR.png |
| DIMA.AII | rectangles, lines, circle, arc with dimensions: horizontal, vertical, aligned, angle, diameter, radius, two from a base line | DIMA.png |
| DIMB.AII | three rectangles; base-line dimensions made twice and a leader with NOTE | DIMB.png |
| FILL1.AII | rectangle (-4,-1)-(-1,2) with a fill on its 4 corners, pattern 21 (Fill Menu row 3, 3rd) | FILL1.png |
| FILL2.AII | the same, pattern 1 (row 1, 1st) | FILL2.png |
| SPLINE1.AII | one B-spline, control points (-4,-2) (-2,2) (0,-2) (2,2) (4,-2) | SPLINE1.png |
| SCALE1.AII | rectangle (-2,-1)-(0,1) | SCALE1.png |
| SCALE2.AII | SCALE1 after SCALE by 2 about (-2,-1): (-2,-1)-(2,3) | SCALE2.png |
| BOXPART.PRT | part made with CREATE PART from SCALE1's rectangle, origin at its lower left corner: (0,0)-(2,2) | BOXPART.png |
| SCALE1-PRINT.PRN | PRINT of SCALE1 (horizontal, drawing, best fit, 1 page) through the disk's FX80 GDOS driver: printer bytes, not rendered or checked | none |
| TROUT.AII | the drawing of the film, a fish-shaped weather vane: 8 B-splines (half made by MIRROR COPY), a two-piece dash-dot middle line (style 4), circle, arc, line, fill pattern 20 (fish scales) on 8 corners, two dimensions (4.000, 6.000; saved as lines and text), two lines and the letters W and E (height 0.5) at width 3; 36 entities | TROUT.png |
| TROUT.PI3 | TROUT reloaded after a restart and written by SAVE TO DEGAS: the drawing without icons or grid dots | none |

## Listing (`python3 -I ../notes/tools/aii.py *.AII`)
```
BOX1.AII: 594 bytes, 4 entities, end word at 288, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-5.5,2)-(-5.5,-3)
  type 1 line style=1 width=1 layer=row A col A (0.5,2)-(-5.5,2)
  type 1 line style=1 width=1 layer=row A col A (0.5,-3)-(0.5,2)
  type 1 line style=1 width=1 layer=row A col A (-5.5,-3)-(0.5,-3)
BOXLINE.AII: 738 bytes, 6 entities, end word at 432, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-2.88136,-1.33333)-(-2.88136,-0.2)
  type 1 line style=1 width=1 layer=row A col A (-5.48023,-1.33333)-(-2.88136,-1.33333)
  type 1 line style=1 width=1 layer=row A col A (-5.48023,-0.2)-(-5.48023,-1.33333)
  type 1 line style=1 width=1 layer=row A col A (-2.88136,-0.2)-(-5.48023,-0.2)
  type 1 line style=1 width=1 layer=row A col A (-4.74576,3)-(-5.39548,3.56667)
  type 1 line style=1 width=1 layer=row A col A (-6.44068,-4.13333)-(-7.0904,-2.43333)
CIRC1.AII: 378 bytes, 1 entities, end word at 72, 304 bytes of settings
  type 2 circle style=1 width=1 layer=row A col A centre (-0.5,0) radii 2,2 angles 0..360
CURVE2.AII: 450 bytes, 2 entities, end word at 144, 304 bytes of settings
  type 6 arc style=1 width=1 layer=row A col A centre (-3.5,2) radii 1,1 angles 0..90
  type 2 circle style=1 width=1 layer=row A col A centre (-0.5,0) radii 2,2 angles 0..360
CURVE3.AII: 522 bytes, 3 entities, end word at 216, 304 bytes of settings
  type 8 ellipse style=1 width=1 layer=row A col A centre (4.5,-2.5) radii 2,1.5 angles 0..360
  type 6 arc style=1 width=1 layer=row A col A centre (-3.5,2) radii 1,1 angles 0..90
  type 2 circle style=1 width=1 layer=row A col A centre (-0.5,0) radii 2,2 angles 0..360
CURVE4.AII: 594 bytes, 4 entities, end word at 288, 304 bytes of settings
  type 4 point style=1 width=1 layer=row A col A (4.5,4)
  type 8 ellipse style=1 width=1 layer=row A col A centre (4.5,-2.5) radii 2,1.5 angles 0..360
  type 6 arc style=1 width=1 layer=row A col A centre (-3.5,2) radii 1,1 angles 0..90
  type 2 circle style=1 width=1 layer=row A col A centre (-0.5,0) radii 2,2 angles 0..360
DIMA.AII: 5761 bytes, 75 entities, end word at 5455, 304 bytes of settings
  type 7 text style=1 width=1 layer=row A col A '6.500' at (-2,-3.375) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (2,-3.25)-(1.75,-3.33333)
  type 1 line style=1 width=1 layer=row A col A (2,-3.25)-(1.75,-3.16667)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-3.25)-(-4.25,-3.16667)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-3.25)-(-4.25,-3.33333)
  type 1 line style=1 width=1 layer=row A col A (-0.375,-3.25)-(2,-3.25)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-3.25)-(-2.125,-3.25)
  type 1 line style=1 width=1 layer=row A col A (2,-2.125)-(2,-3.375)
  type 7 text style=1 width=1 layer=row A col A '4.500' at (-3,-2.625) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (0,-2.5)-(-0.25,-2.58333)
  type 1 line style=1 width=1 layer=row A col A (0,-2.5)-(-0.25,-2.41667)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-2.5)-(-4.25,-2.41667)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-2.5)-(-4.25,-2.58333)
  type 1 line style=1 width=1 layer=row A col A (-1.375,-2.5)-(0,-2.5)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-2.5)-(-3.125,-2.5)
  type 1 line style=1 width=1 layer=row A col A (0,1.875)-(0,-2.625)
  type 1 line style=1 width=1 layer=row A col A (-4.5,-0.125)-(-4.5,-3.375)
  type 7 text style=1 width=1 layer=row A col A '29.745' at (-2.77722,-0.821037) height 0.25 angle 0
  type 6 arc style=1 width=1 layer=row A col A centre (0.75,0) radii 2.71875,2.71875 angles 198.964..209.745
  type 6 arc style=1 width=1 layer=row A col A centre (0.75,0) radii 2.71875,2.71875 angles 180..190.781
  type 1 line style=1 width=1 layer=row A col A (-1.61054,-1.34888)-(-1.80691,-1.17316)
  type 1 line style=1 width=1 layer=row A col A (-1.61054,-1.34888)-(-1.66221,-1.09048)
  type 1 line style=1 width=1 layer=row A col A (-1.96875,1.81105e-14)-(-1.88542,-0.25)
  type 1 line style=1 width=1 layer=row A col A (-1.96875,1.81105e-14)-(-2.05208,-0.25)
  type 7 text style=1 width=1 layer=row A col A '1.000 R' at (5.5,-0.125) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (4.44721,-1.10557)-(4.48448,-0.844703)
  type 1 line style=1 width=1 layer=row A col A (4.44721,-1.10557)-(4.63355,-0.919238)
  type 1 line style=1 width=1 layer=row A col A (5,0)-(5.25,0)
  type 1 line style=1 width=1 layer=row A col A (5,0)-(4.44721,-1.10557)
  type 7 text style=1 width=1 layer=row A col A '2.000 DIA' at (4.5,2.375) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (3.18377,0.0513167)-(3.18377,-0.212187)
  type 1 line style=1 width=1 layer=row A col A (3.18377,0.0513167)-(3.02567,-0.159483)
  type 1 line style=1 width=1 layer=row A col A (3.81623,1.94868)-(3.81623,2.21219)
  type 1 line style=1 width=1 layer=row A col A (3.81623,1.94868)-(3.97433,2.15948)
  type 1 line style=1 width=1 layer=row A col A (3,-0.5)-(3.18377,0.0513167)
  type 1 line style=1 width=1 layer=row A col A (3.81623,1.94868)-(4,2.5)
  type 1 line style=1 width=1 layer=row A col A (4,2.5)-(4.25,2.5)
  type 7 text style=1 width=1 layer=row A col A '4.031' at (-3.99231,-1.26346) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (-1.49231,-0.138462)-(-1.66802,-0.334837)
  type 1 line style=1 width=1 layer=row A col A (-1.49231,-0.138462)-(-1.75071,-0.190133)
  type 1 line style=1 width=1 layer=row A col A (-4.99231,-2.13846)-(-4.81659,-1.94209)
  type 1 line style=1 width=1 layer=row A col A (-4.99231,-2.13846)-(-4.73391,-2.08679)
  type 1 line style=1 width=1 layer=row A col A (-2.80481,-0.888462)-(-1.49231,-0.138462)
  type 1 line style=1 width=1 layer=row A col A (-4.99231,-2.13846)-(-3.67981,-1.38846)
  type 1 line style=1 width=1 layer=row A col A (-1.06202,-0.89147)-(-1.55433,-0.0299311)
  type 1 line style=1 width=1 layer=row A col A (-4.56202,-2.89147)-(-5.05433,-2.02993)
  type 7 text style=1 width=1 layer=row A col A '2.000' at (-6.25,0.875) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (-5.5,2)-(-5.41667,1.75)
  type 1 line style=1 width=1 layer=row A col A (-5.5,2)-(-5.58333,1.75)
  type 1 line style=1 width=1 layer=row A col A (-5.5,0)-(-5.58333,0.25)
  type 1 line style=1 width=1 layer=row A col A (-5.5,0)-(-5.41667,0.25)
  type 1 line style=1 width=1 layer=row A col A (-5.5,1.25)-(-5.5,2)
  type 1 line style=1 width=1 layer=row A col A (-5.5,0)-(-5.5,0.75)
  type 1 line style=1 width=1 layer=row A col A (-4.625,2)-(-5.625,2)
  type 1 line style=1 width=1 layer=row A col A (-4.625,0)-(-5.625,0)
  type 1 line style=1 width=1 layer=row A col A (1,-2)-(1,-3)
  type 1 line style=1 width=1 layer=row A col A (2,-2)-(1,-2)
  type 1 line style=1 width=1 layer=row A col A (2,-3)-(2,-2)
  type 1 line style=1 width=1 layer=row A col A (1,-3)-(2,-3)
  type 6 arc style=1 width=1 layer=row A col A centre (4,-2) radii 1,1 angles 0..90
  type 7 text style=1 width=1 layer=row A col A '4.500' at (-3,2.875) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (0,3)-(-0.25,2.91667)
  type 1 line style=1 width=1 layer=row A col A (0,3)-(-0.25,3.08333)
  type 1 line style=1 width=1 layer=row A col A (-4.5,3)-(-4.25,3.08333)
  type 1 line style=1 width=1 layer=row A col A (-4.5,3)-(-4.25,2.91667)
  type 1 line style=1 width=1 layer=row A col A (-1.375,3)-(0,3)
  type 1 line style=1 width=1 layer=row A col A (-4.5,3)-(-3.125,3)
  type 1 line style=1 width=1 layer=row A col A (0,2.125)-(0,3.125)
  type 1 line style=1 width=1 layer=row A col A (-4.5,2.125)-(-4.5,3.125)
  type 2 circle style=1 width=1 layer=row A col A centre (3.5,1) radii 1,1 angles 0..360
  type 1 line style=1 width=1 layer=row A col A (-4.5,-3)-(-1,-1)
  type 1 line style=1 width=1 layer=row A col A (-4.5,2)-(-4.5,0)
  type 1 line style=1 width=1 layer=row A col A (0,2)-(-4.5,2)
  type 1 line style=1 width=1 layer=row A col A (0,0)-(0,2)
  type 1 line style=1 width=1 layer=row A col A (-4.5,0)-(0,0)
DIMB.AII: 3863 bytes, 49 entities, end word at 3557, 304 bytes of settings
  type 7 text style=1 width=1 layer=row A col A 'NOTE' at (-0.5,-1.125) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (-1,-1)-(-0.75,-1)
  type 1 line style=1 width=1 layer=row A col A (-2,1)-(-1,-1)
  type 7 text style=1 width=1 layer=row A col A '4.000' at (-2.75,-1.875) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (0,-1.75)-(-0.25,-1.83333)
  type 1 line style=1 width=1 layer=row A col A (0,-1.75)-(-0.25,-1.66667)
  type 1 line style=1 width=1 layer=row A col A (-4,-1.75)-(-3.75,-1.66667)
  type 1 line style=1 width=1 layer=row A col A (-4,-1.75)-(-3.75,-1.83333)
  type 1 line style=1 width=1 layer=row A col A (-1.125,-1.75)-(0,-1.75)
  type 1 line style=1 width=1 layer=row A col A (-4,-1.75)-(-2.875,-1.75)
  type 1 line style=1 width=1 layer=row A col A (0,0.875)-(0,-1.875)
  type 7 text style=1 width=1 layer=row A col A '2.000' at (-3.75,-1.125) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (-2,-1)-(-2.25,-1.08333)
  type 1 line style=1 width=1 layer=row A col A (-2,-1)-(-2.25,-0.916667)
  type 1 line style=1 width=1 layer=row A col A (-4,-1)-(-3.75,-0.916667)
  type 1 line style=1 width=1 layer=row A col A (-4,-1)-(-3.75,-1.08333)
  type 1 line style=1 width=1 layer=row A col A (-2.125,-1)-(-2,-1)
  type 1 line style=1 width=1 layer=row A col A (-4,-1)-(-3.875,-1)
  type 1 line style=1 width=1 layer=row A col A (-2,1.75)-(-2,-1.125)
  type 1 line style=1 width=1 layer=row A col A (-4,0.875)-(-4,-1.875)
  type 7 text style=1 width=1 layer=row A col A '4.000' at (-2.75,-0.875) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (0,-0.75)-(-0.25,-0.833333)
  type 1 line style=1 width=1 layer=row A col A (0,-0.75)-(-0.25,-0.666667)
  type 1 line style=1 width=1 layer=row A col A (-4,-0.75)-(-3.75,-0.666667)
  type 1 line style=1 width=1 layer=row A col A (-4,-0.75)-(-3.75,-0.833333)
  type 1 line style=1 width=1 layer=row A col A (-1.125,-0.75)-(0,-0.75)
  type 1 line style=1 width=1 layer=row A col A (-4,-0.75)-(-2.875,-0.75)
  type 1 line style=1 width=1 layer=row A col A (0,0.875)-(0,-0.875)
  type 7 text style=1 width=1 layer=row A col A '2.000' at (-3.75,-0.125) height 0.25 angle 0
  type 1 line style=1 width=1 layer=row A col A (-2,0)-(-2.25,-0.0833333)
  type 1 line style=1 width=1 layer=row A col A (-2,0)-(-2.25,0.0833333)
  type 1 line style=1 width=1 layer=row A col A (-4,0)-(-3.75,0.0833333)
  type 1 line style=1 width=1 layer=row A col A (-4,0)-(-3.75,-0.0833333)
  type 1 line style=1 width=1 layer=row A col A (-2.125,0)-(-2,0)
  type 1 line style=1 width=1 layer=row A col A (-4,0)-(-3.875,0)
  type 1 line style=1 width=1 layer=row A col A (-2,1.875)-(-2,-0.125)
  type 1 line style=1 width=1 layer=row A col A (-4,0.875)-(-4,-0.875)
  type 1 line style=1 width=1 layer=row A col A (3,-1)-(3,-3)
  type 1 line style=1 width=1 layer=row A col A (4,-1)-(3,-1)
  type 1 line style=1 width=1 layer=row A col A (4,-3)-(4,-1)
  type 1 line style=1 width=1 layer=row A col A (3,-3)-(4,-3)
  type 1 line style=1 width=1 layer=row A col A (0,2)-(0,1)
  type 1 line style=1 width=1 layer=row A col A (3,2)-(0,2)
  type 1 line style=1 width=1 layer=row A col A (3,1)-(3,2)
  type 1 line style=1 width=1 layer=row A col A (0,1)-(3,1)
  type 1 line style=1 width=1 layer=row A col A (-4,2)-(-4,1)
  type 1 line style=1 width=1 layer=row A col A (-2,2)-(-4,2)
  type 1 line style=1 width=1 layer=row A col A (-2,1)-(-2,2)
  type 1 line style=1 width=1 layer=row A col A (-4,1)-(-2,1)
FILL1.AII: 730 bytes, 5 entities, end word at 424, 304 bytes of settings
  type 3 fill style=1 width=1 layer=row A col A pattern 21 (-4,-1) (-1,-1) (-1,2) (-4,2)
  type 1 line style=1 width=1 layer=row A col A (-4,2)-(-4,-1)
  type 1 line style=1 width=1 layer=row A col A (-1,2)-(-4,2)
  type 1 line style=1 width=1 layer=row A col A (-1,-1)-(-1,2)
  type 1 line style=1 width=1 layer=row A col A (-4,-1)-(-1,-1)
FILL2.AII: 730 bytes, 5 entities, end word at 424, 304 bytes of settings
  type 3 fill style=1 width=1 layer=row A col A pattern 1 (-4,-1) (-1,-1) (-1,2) (-4,2)
  type 1 line style=1 width=1 layer=row A col A (-4,2)-(-4,-1)
  type 1 line style=1 width=1 layer=row A col A (-1,2)-(-4,2)
  type 1 line style=1 width=1 layer=row A col A (-1,-1)-(-1,2)
  type 1 line style=1 width=1 layer=row A col A (-4,-1)-(-1,-1)
LAYER1.AII: 378 bytes, 1 entities, end word at 72, 304 bytes of settings
  type 1 line style=1 width=1 layer=row C col B (-4,0)-(0,2)
LINE1.AII: 378 bytes, 1 entities, end word at 72, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
LINE2.AII: 378 bytes, 1 entities, end word at 72, 304 bytes of settings
  type 1 line style=2 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
PAIR1.AII: 378 bytes, 1 entities, end word at 72, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-4,0)-(0,2)
PAIR2.AII: 450 bytes, 2 entities, end word at 144, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (1,-1)-(3,-1)
  type 1 line style=1 width=1 layer=row A col A (-4,0)-(0,2)
SCALE1.AII: 594 bytes, 4 entities, end word at 288, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-2,1)-(-2,-1)
  type 1 line style=1 width=1 layer=row A col A (0,1)-(-2,1)
  type 1 line style=1 width=1 layer=row A col A (0,-1)-(0,1)
  type 1 line style=1 width=1 layer=row A col A (-2,-1)-(0,-1)
SCALE2.AII: 594 bytes, 4 entities, end word at 288, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-2,3)-(-2,-1)
  type 1 line style=1 width=1 layer=row A col A (2,3)-(-2,3)
  type 1 line style=1 width=1 layer=row A col A (2,-1)-(2,3)
  type 1 line style=1 width=1 layer=row A col A (-2,-1)-(2,-1)
SPLINE1.AII: 458 bytes, 1 entities, end word at 152, 304 bytes of settings
  type 10 spline style=1 width=1 layer=row A col A (-4,-2) (-2,2) (0,-2) (2,2) (4,-2)
TEXT1.AII: 677 bytes, 5 entities, end word at 371, 304 bytes of settings
  type 7 text style=1 width=1 layer=row A col A 'SAMPLE 123' at (0,2.5) height 0.25 angle 0
  type 4 point style=1 width=1 layer=row A col A (4.5,4)
  type 8 ellipse style=1 width=1 layer=row A col A centre (4.5,-2.5) radii 2,1.5 angles 0..360
  type 6 arc style=1 width=1 layer=row A col A centre (-3.5,2) radii 1,1 angles 0..90
  type 2 circle style=1 width=1 layer=row A col A centre (-0.5,0) radii 2,2 angles 0..360
TXT1.AII: 381 bytes, 1 entities, end word at 75, 304 bytes of settings
  type 7 text style=1 width=1 layer=row A col A 'AB' at (-2,1) height 0.25 angle 0
TXT2.AII: 381 bytes, 1 entities, end word at 75, 304 bytes of settings
  type 7 text style=1 width=1 layer=row A col A 'AB' at (1,-2) height 0.25 angle 0
XCOPY.AII: 522 bytes, 3 entities, end word at 216, 304 bytes of settings
  type 1 line style=2 width=1 layer=row A col A (-3.5,2)-(-2,2)
  type 1 line style=2 width=1 layer=row A col A (-3.5,0)-(-2,0)
  type 1 line style=2 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
XFORM1.AII: 810 bytes, 7 entities, end word at 504, 304 bytes of settings
  type 1 line style=1 width=1 layer=row A col A (-3.05556,0)-(-1,0)
  type 1 line style=1 width=1 layer=row A col A (-6,0)-(-3.05556,0)
  type 9 elliptical arc style=1 width=1 layer=row A col A centre (2,-2) radii 2,1 angles 88.4089..78.4089
  type 1 line style=1 width=1 layer=row A col A (1,1)-(1,1)
  type 1 line style=1 width=1 layer=row A col A (1,1)-(1,1)
  type 1 line style=1 width=1 layer=row A col A (1,1)-(1,1)
  type 1 line style=1 width=1 layer=row A col A (1,1)-(1,1)
XMIR.AII: 594 bytes, 4 entities, end word at 288, 304 bytes of settings
  type 1 line style=2 width=1 layer=row A col A (3.5,-2.88658e-15)-(2,-2.22045e-15)
  type 1 line style=2 width=1 layer=row A col A (-3.5,2)-(-2,2)
  type 1 line style=2 width=1 layer=row A col A (-3.5,0)-(-2,0)
  type 1 line style=2 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
```
