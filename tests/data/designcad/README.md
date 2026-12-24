# DesignCAD test drawings

These were all drawn for these tests in DesignCAD 3D MAX 12.0.024 (Windows, 2003), which ran in Wine. The program saved every one of them, and opened every `.dcd` again except `plan` and `goblet`. Most were drawn by a macro of drawing commands, so their coordinates are exact. `walls`, `plan`, `goblet`, `light-tower` and `light-tower-plan` were drawn by hand. There are no names of people or serial numbers in them. The two light tower drawings are from the film. `symbols` keeps the path `c:\d\symbol-part.dcd`.

## Files

`NAME.dcd` is the program's own format. `NAME-97.dc`, `NAME-2000.dc` and `NAME-3000.dc` are Save As for older versions; the last two are only here for some drawings. `.dc3` and `.dc2` are its text formats, in 3D and 2D. `.dxf` and `.dwg` are exports for AutoCAD 2000 (AC1015). `.igs` is there when it's small. `mixed`, `flat`, `plan` and `goblet` also have `.wmf`, `.rib` (RenderMan) and `.wrl` (VRML). `screen/NAME.png` is what the program shows for each one.

| `mixed-v0` to `-v7` | v0 | v1 | v2 | v3 | v4 | v5 | v6 | v7 |
|---|---|---|---|---|---|---|---|---|
| Name in the program | 2.5 | 2.6 | 9 | 10 | 11 and 12 | 13 | 14 | 2000 |
| Mark in the file | AC1002 | AC1003 | AC1004 | AC1006 | AC1009 | AC1012 | AC1014 | AC1015 |

In the screen pictures that are 904x617, X is at 15 + 8 X pixels across and Y at 603 - 8 Y down. In `double-lines.png` it's 8 X - 19 and 582 - 8 Y. The 3D ones show the whole window: front, top and side at the left, and the main view.

## Units and defaults

Coordinates below are drawing units, x then y (then z, towards the viewer). The program's own files hold them times 8. DXF holds them as they are. Lines are on layer 1, plain, of width 0 and scale 16, unless it says otherwise. Colours are red, green, blue: black 0,0,0; red 255,0,0; green 0,128,0; blue 0,0,255. Objects are in the order of the file.

## 2D

**empty**: nothing. The program doesn't export an empty drawing, so it has only its own formats.

**lines**
1. 5,5 to 25,5. Then 30,5 40,12 50,5 60,12. Then a closed box 65,5 to 80,12.
2. Thirteen lines from x 5 to 45, at y 18, 22, 26 ... 66, one in each line type from 0 to 12: plain, dashed, hidden, centre, phantom, dotted, dashdot, border, divide, custom 1 to 4.
3. Four lines x 55 to 75 to 85, first point at y 20, 26, 32, 38, the last 4 higher, of width .1, .5, 1 and 2.
4. Blue, x 55 to 85: y 50 dashed at scale 8; y 55 dashed at scale 32; y 60 dashdot at scale 16 and width 1.

**colours**: ten upright lines from y 10 to 60 at x 10, 18 ... 82: red, 0,255,0, blue, yellow, cyan, magenta, 128,128,128, 18,52,86, white, black.

**circles**
1. Circles, centre and radius: 15,15 r 10; 45,15 r 8, red; 70,15 r 10 (from its two ends); 90,15 r 10 (from three points); 15,45 r 7.5.
2. Ellipses: centre 40,45, half axes 15 across and 8 up. Blue: centre 75,45, axes to 85,55 and to 70,50.
3. Green: a circle at 15,65 r 5 made as lines, one at 30,65 r 5 made as a flat face, and an ellipse at 50,65, half axes 10 and 5, made as a flat face.

**arcs**: circles' arcs, from each command.
1. Centre 15,10 r 10, from 0 to 90 degrees. Centre 45,10 r 10, from 90 to 290.
2. From 70,10 to 90,10 with radius 12: the short way below, centre 80,16.63.
3. Red: through 10,35 20,45 30,35 and through 60,35 50,45 40,35; both are the upper half.
4. Green: centre 80,35, from 90,35 to 80,45. Blue: from 10,60 to 30,60 through 20,55's circle, centre 20,55.
5. A quarter circle from 40,60 to 50,70, and a half circle, centre 67.5,60, below.

**elliptical**: parts of ellipses, all anticlockwise.
1. Centre 20,15, half axes 15 across and 8 up, from its right end to its top.
2. Red: centre 65,15, axes to 65,23 and 50,15, from the top to the left end.
3. Green: centre 20,45, 15 and 8, from the right end to the top.
4. Blue: centre 60,45, 15 and 8, from the top round the left to the bottom.
5. Centre 85,45, axes to 90,55 and 80,47.5, from 90,55 round to 85,36.16.

**curves**
1. Through 5,10 15,25 25,10 35,25 45,10. Red, closed: 60,10 75,25 90,10 75,5 60,10.
2. Blue Bezier curves: 5,40 15,60 35,60 45,40, and 55,40 60,55 70,55 75,40 80,25 90,25 (points and control points in turn).
3. Green: a curve through 5,65 25,72 45,65, made as lines.

**curves-as-lines**: each red curve is made as lines, and lies on a black one through the same points that is a true curve.
1. Through 5,10 10,25 40,20 45,5 47,15. Closed: 60,10 75,25 90,10 75,5 60,10. Closed: 5,40 20,60 30,40 5,40.
2. A blue Bezier curve: 60,40 65,60 85,55 95,45 (the second and third are its control points).

In the file the three black ones come first, then the Bezier curve, then the red ones.

**text**: Arial, 3 high, black, bottom left at the place given, unless noted.
1. "Plain" 5,5, 2 high. "Bold red" 5,10, bold, red. "Italic" 5,16. "Bold italic Times" 5,22, Times New Roman, blue. "Vector font" 5,28, came out as Times New Roman.
2. "Turned into lines" 5,34, drawn as lines around the letters.
3. "Left", "Centre" and "Right" at x 60, y 5, 11, 17, lined up that way on x 60, each with a red line at x 60.
4. "Angle 30" at 60,25 and "Angle 90" at 85,25, turned by that much.
5. "Two points" from 5,42 towards 30,42. "Slope" from 40,42 towards 55,52.
6. A block from 5,62, 2.5 high: "First line", an empty line, "Third line".
7. An attribute, "Attribute", at 40,65, 2 high, green. The program shows it only if attributes are switched on.

**text-vector**: the same with the program's vector font `Simplex_Win` chosen. **text-arc** and **text-arc-vector**: "Text on an arc", blue, from 65,60 through 80,50 to 95,60, and a red line through the same points, in Arial and in the vector font.

**hatches**: 48 patterns, scale 1, angle 0, in boxes 11 by 10 with no outline. The first is at 3,3, the next is 13 to the right, and after eight the next row is 12 higher. In order: ANGLE, ANSI31, ANSI32, ANSI33, ANSI34, ANSI35, ANSI36, ANSI37, ANSI38, BLOCKS, BRASS, BRICK, BRICK2, CLAY, CONCRET, CORK, CROSS, DASH, DECKING, DOLOMITE, DOTS, EARTH, FLEX, GLASS, GRASS, GRATE, HBONE, HEATRANS, HEX, HONEY, INSULATE, LINES, MUD, NET, NET3, NONSKID, PARKET, PLASTIC, PLASTIC1, SHINGLES, SQUARES, STARS, STEEL, TILE, TRIANGLE, WEAVE, ZIGZAG, XGRATE.

**hatch-ways**
1. Box 5,5 to 30,25 with ANSI31, red. Circle 50,15 r 10 with ANSI31 at scale 2, blue. Box 70,5 to 100,25 with a circle 85,15 r 5 cut out, ANSI31 turned by 45, green.
2. No outline: triangle 5,40 30,40 17,65 with BRICK, scale 2, turned by 30, blue. Square 40,40 to 65,65 with a hole 47,47 to 58,58, ANSI31.

**marks**
1. Twelve arrows from x 5 to 20, at y 5, 10 ... 60, with heads 1 to 12, size 1. A red one through 30,5 40,15 50,5, size 2.
2. Point marks 1 to 4, size 2, at y 30, x 30, 40, 50, 60. A blue one at 40,40, size 5.
3. Tick marks as red lines: on a line 30,55 to 80,55, and round a circle 80,20 r 10.

**dimensions**: Arial, 2 high, arrow head 1. Green is the thing measured.
1. Line 5,10 30,10 30,20 with 25.000 below, 10.000 at the right and 26.926 along the slope.
2. Angle at 5,30 between 25,30 and 20,45: 45.0 degrees.
3. Circle 60,15 r 10, diameter 20.00. Circle 85,15 r 8, radius 8.00.
4. Arc, centre 50,35 r 12, 0 to 90 degrees: length 18.850. Line 72,40 75,40 80,35 80,32: chamfer 5.00.
5. Coordinate of 25,55 from 5,50: 20.00. Distance only, 85,35 to 100,35: 15.00.

**dimensions-2**: baseline from 5,5 to 15,5 and 30,5 (10.00, 25.00); extended from 45,5 to 55,5 and 70,5 (10.00, 15.00); progressive from 5,35 to 15,35 and 30,35 (10.00, 25.00); progressive radius from 60,40 (8.00, 15.00). A pullout with "Pullout" and a balloon with "7", blue. A 25.00 dimension from 70,60 to 95,60, drawn as separate lines and text.

**dimension-styles**: twelve dimensions, from the bottom, y 5, 16 ... 60.
- Left, 35.5 long, x 5 to 40.5: no decimals; 1/2 fractions; feet and decimal inches; feet and fractional inches; tolerance of .05 both ways; tolerance of +0.05 and -0.02.
- Right, 35 long, x 60 to 95: text across the line; text level; text above; round arrow heads; prefix "Custom1"; suffix "Custom1".

**planes**: polygon 5,5 30,5 35,20 10,25, red. Boxes 45,5 to 65,20 and 75,5 to 95,20, blue. Box on the slope 45,30 60,35, up to 56,47. Six sides, first side 5,35 to 15,35. Green, five sides round 35,45, made as a flat face, and eight sides round 80,45, r 10 to the middle of a side.

**layers**: lines from x 10 to 60 at y 10, 20 ... 60 on layers 1 to 6, black, red, green, blue, magenta and 0,160,160. Circle 85,40 r 10 on layer 999. Layer 1 is called "Outline", 2 "Hidden from view" (and is hidden), 3 "Locked" (and is), 4 "Red dashes".

**groups**: a box 10,10 to 30,25 and a red circle 20,17 r 5, in one group. Two blue lines 50,10 to 70,10 and 50,20 to 70,20, in none.

**symbol-part**: triangle 0,0 6,0 3,5, red, and a circle 3,2 r 1, blue. **symbols**: a line 5,5 to 60,5, and `symbol-part` put in at 10,10 and 30,10.

**mixed**: box 5,5 to 45,30; circle 25,17 r 8, red, on layer 2; arc, centre 60,10 r 15, 0 to 90 degrees, green; ellipse 90,15, half axes 10 and 5, blue; curve through 5,40 15,50 25,40 35,50, blue; ANSI31 in 50,40 to 70,55; "Mixed" at 80,45; dimension 40.00 under the box. **preview**: the same, with a preview picture in the `.dcd`.

**double-lines**: lines drawn in Double Line Mode, 2 wide. "Closed" means that the ends are joined, and "auto" that AutoTrim was on.
1. Black, from x 5 to 35. At y 65: to the left of its points, closed, auto. At 59: in the centre. At 53: to the right.
2. More of them, all to the left. At y 47, 41 and 35: open, closed at the start only, closed at the end only, all auto. At 29: closed, not auto. At 23: closed, not auto, filled.
3. Red, to the left, closed, not auto: 45,65 65,65 65,50 45,50 45,58. Blue, the same: circle 85,57 r 8; arc from 45,30 to 55,40; curve through 72,30 80,40 90,30 98,40. Blue ones were saved as kinds 95, 95 and 92.
4. Green, to the left, closed, auto: 45,15 to 95,15, crossed by 60,5 to 60,25 and met by 80,5 to 80,15. The program leaves out the parts inside the crossings, but the file has the whole lines.
5. Green, on layer 2, centre lines (type 3), 1.5 wide, closed: 5,8 to 35,8.

**walls**: a double line of width .5 round 10,10 to 70,50, with a door and a window put in it at about 30,10 and 50,50, each marked "2-6". Its coordinates are those of mouse clicks, so they're off by a little.

**plan**: a small workshop, drawn with the mouse and a snap grid of 1. Outside walls 10,10 to 100,65, a wall at x 60 from 10 to 65, and one at y 40 from x 10 to 60: double lines 1.5 wide, in the centre, closed, auto. Windows 12 wide, marked "W1", at 32,65, 32,10 and 100,45. Doors 10 wide, marked "D1", at 60,26, 48,40 and 80,10. Each door and window is a group and has cut the wall into pieces. "STORE", "BENCH" and "WORKSHOP" in Arial, 3 high, at 25,51, 25,24 and 67,51. Dimensions of 90.000 and 55.000 between the corners of the walls.

## 3D

Drawings here that were made after `layers` in the same sitting (`solids`, `solid-operations`, `sweep` and `surfaces`) also carry its layer names, as the program keeps them for the next new drawing.

**solids**: ten solids round z -5, in 12 sides where it applies.
1. Box 5,5,0 to 15,15,-10. Rounded box 25,5,0 to 37,17,-10, radius 2, red. Sphere 52,11 r 7, green. Half sphere on 72,5 r 7, blue. Cylinder on 92,5 r 6, 12 high.
2. Cone on 10,28 r 6, 14 high. Cut-off cone on 31,28, r 7 to 3, 12 high, red. Ring at 52,34, r 6 and 2, green. Tube on 72,28, r 6 and 3, 12 high, blue. Pyramid on 92,28, r 7, 12 high, 4 sides.

**solid-operations**: three times a black box X,5,0 to X+16,17,-12 and a red box X+8,10,4 to X+24,24,-6, added (X 5), the red one taken away (X 40), and only what they share (X 75).

**extrude**: an L-shaped outline, a red bent line, a green circle and a blue square, each pulled along z by 10, 15, 20 and, for the square, 10 and then 10 more while moving 10 to the right.

**sweep**: the line 20,5 28,5 22,8 22,16 30,26 turned right round the upright line at x 20 in 16 steps.

**surfaces**: a red mesh between a line and a curve, and a blue patch between four curves.

**lines-3d**: the bent line 5,5,0 30,5,-10 30,25,-20 5,25,5; circle 50,15,-5 r 10, red; curve through 70,5,0 75,10,-10 80,15,0 85,20,10 90,25,0, blue; flat face 5,40,0 25,40,0 25,40,-20 5,40,-20, green; a wall from 40,35,0 to 60,50,-15; "Depth 5" at 70,40,-5, 4 high.

**flat**: box 5,5,0 to 25,20,-15 and a red cylinder on 45,5,-8, r 8, 20 high. **flat-2d** is what the main view shows, saved flat, and **flat-hidden** the same without the hidden lines.

**goblet**: a line 0,0 14,0 14,2 3,5 3,20 13,28 16,44 15,44 12,29 0,22, with its points typed in, and the same line turned right round the upright line at x 0 in 20 steps. The turned one has the material Brick.

## Light tower

The drawings from the film, both drawn by hand with the mouse and keyboard, and saved by the program. A small stone light tower for a harbour wall, in feet (one unit is a foot). Both also have `-r12.dxf`, an export for AutoCAD 11 and 12 (AC1009).

The program opened or imported every one of these files again. There's no `light-tower.dc2`, as that only holds the view as flat lines. In `screen/light-tower-plan.png`, X is at 84.3 + 24.21 X pixels across and Y at 678.1 - 24.21 Y down.

**light-tower-plan**: the floor plan, flat.
1. Double lines, closed, AutoTrim on. The round wall is an arc, centre 14,10, r 5, 2 wide, from 18,13 the long way round to 18,7, so it's 12 across outside. The entry room's walls are one line 17,13 26,13 26,7 17,7, 1 wide. The window and the door have cut it into three pieces, and each end lies inside the round wall.
2. A window 2' 6" wide at 22,7, marked "2-6", and a door 3 wide at 26,10, marked "3-0", that opens inwards from 26,11.5. Each is a group.
3. Stairs: a circle 14,10 r 1, and eight lines, from 14,6-14,9 clockwise round 14,10 in steps of 180/7 degrees, to 14,14-14,11. The first was drawn, and the rest came from Circular Array with 8 over -180 degrees.
4. The base 6,2 to 28,18. Steps in front: 28,13 31,13 31,7 28,7, and lines at x 29 and 30.
5. On layer 2, called SIZES and blue: dimensions of 22' 0", 16' 0" and 12' 0", and text in Arial, 1 high: "LIGHT TOWER" at 23,21, "TOWER WALL 2 FT" at 23,19, "HEIGHT 27 FT" at 17,3. The height is from the top of the base to the walkway of the solid one.

**light-tower**: the tower as a solid. X goes along the plan's x, y is up, and z is the plan's y the other way round, with 0 at the middle of the tower. The plan's 14,10 is x 14, z 0 here. In the order of the file:

| Part | How it was made | Points and sizes | Colour | Material |
|---|---|---|---|---|
| outline | line, clicked on the snap grid in the flat view | 14,2 20,2 18,27 20,28 20,29 14,29, all at z 0. It's still in the drawing | black | General |
| tower with its walkway | Sweep of the outline round the upright line x 14, z 0, 20 steps, 360 degrees | foot at y 2 with r 6, r 4 at y 27, walkway r 6 from y 28 to 29 | black | General |
| base | Box | 6,0,-8 to 28,2,8 | 177,177,152 | Concrete |
| entry room | Box | 18,2,-3.5 to 26.5,10,3.5. It goes into the tower | black | General |
| steps | three Boxes | x 28 to 29, 29 to 30 and 30 to 31, z -3 to 3, from y 0 up to 1.5, 1 and 0.5 | black | General |
| lamp room | Cylinder | from 14,29,0 to 14,34,0, r 3 | 219,219,0 | General |
| window | Box, 0.2 proud of the wall | 20.75,4.5,3.4 to 23.25,8,3.7 | 219,219,0 | General |
| roof | Cone | from 14,34,0 to 14,38,0, r 4 | 148,115,0 | Roof |
| ball | Sphere | 14,38.3,0, r 0.7 | red | General |
| end of the entry's roof | line, points typed | 27,10,-4 27,13,0 27,10,4 27,10,-4. It's still in the drawing | black | General |
| entry's roof | Extrude of that line | from x 27 to x 17 | 148,115,0 | Roof |
| door | Box, 0.2 proud of the wall | 26.3,2,-1.5 to 26.7,8.5,1.5 | 255,182,74 | Oak |
| rail posts | a Cylinder, then Circular Array: 12 over 360 degrees round x 14, z 0 | the first from 19.5,29,0 to 19.5,32,0, r 0.2; twelve in all, 30 degrees apart | red | General |
| rail | Torus | middle 14,32,0, ring r 5.5, tube r 0.3 | red | General |

The cylinders, cone, ball and rail have 36 sides, which is the program's own number. Nothing was joined or cut, so the solids overlap. `screen/light-tower.png` shows it as lines and `screen/light-tower-shaded.png` with Phong shading.

## Things to know

- **The old DXF and DWG versions are wrong.** `mixed-v0`, `-v1` and `-v2` have the circle and the arc at minus their x, and nothing in the file says so. The program shows them on the wrong side too when it imports `mixed-v0.dxf`.
- Double lines (kinds 92 and 95) are only in `.dcd` and DesignCAD 3000 `.dc`. The other formats have their outlines as plain lines.
- Curves are natural cubic splines through their points, by the length of the straight lines between them. `curves-as-lines` has the same curves as the program works them out.
- Turned text, text on an arc and hatches came from the program's own macro commands. Hatch Fill didn't work here, so it isn't covered.
