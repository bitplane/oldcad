# CADKEY Light 7: our own drawings

We drew all of these in CADKEY Light 7.0.2 for DOS. Each `.PRT` was saved by the program and opened again in it, and `screen/NAME.png` shows how it looked then. (FOURVIEW's picture is from before.) The `.DXF` (R12) and `.DWG` of the same name are from FILES TRANSLAT, with its options as they came. `PLATE.PTN` is a pattern.

Unless it says otherwise, a part is in millimetres, on level 1, in colour 1 (green), solid, width 1, pen 1, in view 1 (from above), at depth 0. Angles are in degrees, anticlockwise. A place is x,y or x,y,z.

The numbers are what was typed. They were compared with the bytes of the parts.

## Flat

| File | What's in it |
|---|---|
| EMPTY | nothing. A part just begun and saved. No DXF or DWG |
| INCH | made with the program set to inches: a line 1,1 to 3,1 and its horizontal dimension, 2.000 |
| LINES | 4 line types, x 10 to 100: solid y 150, dashed 140, centre 130, phantom 120. 8 widths, 1 to 15 in odd numbers, x 10 to 100, y 100 down to 30. 8 pens, x 120 to 200, y 150 down to 80 |
| COLOURS | 16 lines, x 10 to 100. Colour n is at y = 160 - 10n. Colour 0 is black and doesn't show |
| CURVES | circles of radius 20 and 5.5 round 30,30. Arcs of radius 20: round 80,30 from 0 to 90, round 130,30 from 30 to 120, round 180,30 from 270 to 45. An arc through 10,80 20,90 30,80. An arc of 60 degrees from 60,80 to 90,80. Ellipses: 20 by 10 round 130,80; the same size round 180,80, turned 30, from 0 to 90; 15 by 5 round 180,120, turned 90, from 45 to 200 |
| SPLINES | 2D, open: 10,20 30,50 50,20 70,50. 3D, open: 90,20,0 110,50,10 130,20,20 150,50,30. 2D, closed: 20,80 40,100 60,80 40,65. 3D, closed: 100,80,0 120,100,10 140,80,20 120,65,10. The open ones have natural ends |
| SHAPES | points 10,10,0 20,10,5 30,10,-5. Polylines: 50,10,0 70,30,0 90,10,0 110,30,10; a 30 by 20 rectangle from 130,10; a hexagon round 180,20. Polygons: an outline 50,50 80,50 65,75; one filled in colour 4, 100,50 130,50 115,75; one filled in colour 200, 150,50,0 180,50,5 180,75,5 150,75,0. Made of single lines: a 30 by 20 rectangle from 10,100 and an octagon round 70,110 |
| CORNERS | a polyline with 25 corners, 10,40 17,71 24,42 and so on: corner n from 0 is at x = 10 + 7n, and y = 40 + n, or 70 + n if n is odd. No DXF or DWG |
| POLYGONS | a pentagon round 40,40, 20 to its corners |
| TEXTS | heights 8 and 5, two lines, the font BOLD, BOLD filled, turned 30, as wide as high (aspect 1), underlined, the 9 anchors each with a point at the place, line spacing 1.5, and the signs of the font. The note "Slant 15" isn't slanted, as the setting didn't take. See SLANT |
| SLANT | two notes slanted by 15, in BOX and in BOLD |
| DIMS | a line 20,20 to 100,60 with a horizontal dimension (80), a vertical one (40) and a parallel one (89.443). A circle of radius 15 round 160,40 with its radius, and one of radius 20 round 160,120 with its diameter. Two lines from 20,90 that make 45 degrees, with an angular dimension |
| TOLS | 8 lines from x 20 to 100 with horizontal dimensions, from the bottom: plain, plus and minus 0.01, limits, in inches, in centimetres, no decimals, filled arrows, slashes |
| ARROWDOT | a line 30,60 to 110,60 and its horizontal dimension with filled dots for arrows. That's arrow kind 3. In TOLS are 0 open, 1 filled and 2 slash |
| LABELS | a label; an arrow with one piece, one with two pieces; witness lines with one piece and with two |
| HATCH | a 50 by 40 rectangle hatched with iron, 45 degrees, 0.125 apart, so it looks solid. A circle of radius 20 and a ring of radius 25 and 10 hatched with brass, 30 degrees, 4 apart |
| LEVELS | lines on levels 1, 2, 5, 200 and 256, x 10 to 80, y 20 to 100. A group WHEEL of a circle of radius 20 round 150,60 and two lines across it. Level 256 wasn't shown on the screen after saving |
| PLATE.PTN | a pattern: a square 30,30 to 50,50 with a circle of radius 6 in it. Its base is 30,30 |
| PLACED | PLATE at 60,60, twice the size, turned 30, as the group PLATE |
| BEARING | the first practice piece. A round bearing cover from the front and as a section: circles of radius 45, 22 and 15, centre lines, 6 holes of radius 4 on a circle of radius 35, two hatched halves with a rounded corner of 3, 4 dimensions, a note |
| STAND | the sheet from our film: a bearing stand from the front, from above and as a section, in a 240 by 190 frame. See below |

## In space

| File | What's in it |
|---|---|
| VIEWS | lines of 60 along each axis from 0,0,0. In each of the 8 views n, in colour n, a circle of radius 10 and an arc of radius 15 from 0 to 90, both round 40,30,10n **as counted in that view** |
| PLANAR | in view 2 (colour 2) and in view 7 (colour 6), the same things with the same numbers, as counted in that view: an ellipse 15 by 8 round 20,20,5; a 2D spline 40,10,5 50,30,5 60,10,5; a 3D spline 70,10,5 80,30,10 90,10,15; a polyline 10,40,5 30,40,5 30,60,9; a polygon 40,40,5 60,40,5 60,60,5; a point 70,40,5; a line 80,40,5 100,60,8; a note at 10,70,5 |
| FRAME | a rectangle 20,20 to 100,70 with a circle of radius 15 round 60,45, copied 30 up and joined with lines |
| OWNVIEW | a sloping rectangle 0,0,0 60,0,0 60,40,30 0,40,30. View 9 is ours, set through three of its corners with VIEW NEW 3 PTS. In colour 2, as counted in view 9: a circle of radius 10 round 30,25,0 and an arc of radius 15 round 30,25,5 from 0 to 90 |
| BLOCK | the second practice piece. An 80 by 50 plate with a rounded corner of 10 and a hole of radius 12, pulled up 30, and a circle of radius 5 on its front |
| STAND3D | the bearing stand from the film as a wire body. See below. `stand3d-four.png` shows it in four windows |
| FOURVIEW | BLOCK, saved while the screen was split into four views. No DXF or DWG of it. It opens again with one view |

## The bearing stand

All sizes are in millimetres.

| Piece | Size |
|---|---|
| Foot | 120 by 60, 15 thick, corners of radius 10, two holes of diameter 12 that are 96 apart |
| Neck | 20 thick, 68 wide at the foot, its sides touch the boss |
| Boss | diameter 60, 50 long, its middle 55 above the underside of the foot |
| Bore | diameter 30, limits 30.00 and 30.05 |
| Holes in the boss | 6 of diameter 6 on a circle of 45, the first at 0 degrees |
| Oil hole | diameter 6, from the top down to the bore |

In STAND, the middle of the bore is at 80,149 from the front. From above, the middle is at 80,38. The section goes from x 158 to 218.

| Level | What's on it |
|---|---|
| 1 | outlines, colour 1 |
| 2 | hidden lines, type 2, colour 5. Centre lines, type 3, colour 4 |
| 3 | the rough casting, 3 outside the machined faces, type 4, colour 6 |
| 4 | three pieces of iron hatching, 3 apart, colour 2 |
| 5 | 10 dimensions, colour 3. A note of 6 lines, 5 high, colour 1 |

In STAND3D, the foot goes from 0,0,0 to 120,60,15 and the bore runs along y at x 60, z 55. The foot is colour 1, the boss 4, the neck 5, the holes 2. The oil hole is only its circle at the top, 60,30,85. Two lines along the boss, from 38.8,5,76.2 and from 81.2,5,33.8, mark where it looks widest in view 7.

The 8 views of a new part are 1 top, 2 front, 3 back, 4 bottom, 5 right, 6 left, 7 isometric, 8 axonometric. View 8 shows a part upside down. A part keeps their matrices. Place in space = matrix times place in the view.

The DXF is a good check for circles and arcs. Ellipses and splines are polylines of many points in it, and hatching, dimensions, labels and arrows are blocks.
