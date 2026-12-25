# TurboCAD 4 test drawings

We drew all of these for this purpose in the trial edition of TurboCAD v4 for Windows 95, version 4.0 build 35.1 (IMSI, 1997). There are no names in them, no paths except a scrap in the two DWG files, and nothing of the maker's: they started from the program's factory settings, with its hatch patterns replaced by ours. What's left of the program in every file are its line styles, its settings, and the names of its first layer, tools and font (Times New Roman or Arial, by name only).

`.tcw` is the program's own format, an OLE2 file with layout 0x0290 in it. The program opened every one again after a restart. The title inside a file is the name it was first saved under.

`screen/` has each one as the program showed it then. Except in the pictures of the bench around the tree, the page is 11 by 8.5 inches, at 53.7 pixels to an inch, with 0,0 at pixel 11,462. In the metric ones the page is 279.4 by 215.9 mm, times the scale, and an inch of paper has the same 53.7 pixels.

Positions are x,y from 0,0 at the lower left, y going up, in inches unless it says so. Angles are in degrees, counterclockwise from the right. An object is black, on layer 0, with no width, no fill and a solid line, except where it says so. The order is the order of drawing.

"The wedge" is the closed shape 1,1 2,1 2,1.25 1,1.75. "The four points" are 1,1 2,4 4,2 6,5.

## Shapes

| File | What is in it |
|---|---|
| empty | Nothing |
| line | 1,1 to 4,3 |
| circle | Centre 3,3, radius 2. Centre 7,4, radius 1.4142 |
| arcs | Centre 3,3, radius 2, from 30 to 180. Centre 7,4, radius 1, from 180 to 30. An arc from 4,6.5 through 2,7 to 1,6 |
| ellipses | In the box 1,1 4,3. Centre 6,3, half axes 2.236 and 1.118, turned by 26.565. The first quarter of one in the box 2,4 5,6. A part of centre 7,6, half axes and turn as the second |
| points | A dot at 1,1, a star at 2,1, a square at 3,1, a cross at 4,1, a circle at 5,1. Size 0.25 |
| polygons | A pentagon, centre 2,2, one corner 3,2.5. A box 4,1 6,2.5. A turned box from 7,1 along 9,2, of which a part is below the page. An open path 1,5 3,6 4,4.5 6,5. A closed one 7,4 9,4.5 8.5,6 7.5,5.5 |
| constr | Construction lines: through 1,1 and 4,3, level through 2,5, upright through 6,2, and a circle, centre 8,3, radius 1 |
| double | Double lines 0.25 apart: 1,1 4,2. A box 6,1 9,3. An open path 1,4 3,6 5,4.5 6,7 |
| spline | A spline by the four points and 6.718,2.842. It passes near them, and starts and ends on the first and last |
| splineclosed | A closed spline by the four points |
| bezier, bezierclosed | A curve through the four points, open and closed. The file has the control points between them too |
| sketch | A path of 20 points, drawn by hand |
| bench | In mm, at 1 to 10. A bench of six boards round a tree. The tree is a circle, centre 1400,1080, radius 250. The first board is 1169.1,680 1630.9,680 1861.9,280 938.1,280, and the other five are copies of it, each turned by 60 more round the tree. Two dimensions, 923.80 and 461.80 |
| fillet | Two lines 1,1 5,1 and 5,1 5,5, with the corner rounded by 1 |
| radial | A box 5,6 5.4,7.5, and five copies round 5,4, every 60. The copies turn |

## Pens, fills, order

| File | What is in it |
|---|---|
| pens | Six lines 1,Y to 9,Y+0.5. Y is 1: red. 2: 4080FF blue, 1 wide. 3 and 4: two dashed ones, the second with a dash scale of 2. 5: another style. 6: solid |
| brushes | 13 boxes with every fill there was: none, solid, our five hatches, and Windows' own six |
| fills | Boxes and a circle: solid green. Our slanted hatch in blue, scale 2, turned by one radian. A solid red circle, with the fill colour taken from the pen. Our dashed hatch, crossed. Solid. Our wall pattern, with the winding rule |
| star | A star 1,1 3,7 5,1 0.5,5 5.5,5, closed, and a box 7,1 10,4 |
| brushset | The same star. The box has our slanted hatch, scale 0.5, turned by 20, crossed, starting from the box with offsets 0.1 and 0.2, and an outline 0.1 wide, dashed at scale 3 |
| starwinding, staralternate | `brushset` with the star solid. Winding fills the middle, alternate leaves it open. That's the one difference |
| hatch-world | A box 7.13,1.07 10,4 with our slanted hatch, 0.5 apart at 30 |
| hatch-entity | The same, but starting from the box |
| hatch-entx, hatch-enty | The same as `hatch-entity`, with an offset of 0.1 across, or 0.1 up |
| hatch-ent20 | The same as `hatch-entity`, at scale 0.5 and turned by 20 |
| hatchhole | A box 1,1 6,5, a circle, centre 3,3, radius 1, and the solid hatch made from both. The circle is a hole in it, of 120 short lines |
| hatchpath | Three lines 1,1 6,1.5 5,5, and a solid hatch over the points clicked on them |
| orderbase, orderfront | Three solid boxes: red 1,1 4,4, green 3,3 6,5, blue 2,2 3.5,6. In the second, the red one was brought to the front, so it's last in the file |
| widthspace | Scale 1 to 4. Two lines, 4,4 36,8 with its width counted in the world, but 0, and 4,14 36,18 with a width of 0.4 inches on paper |

## Layers and colours

| File | What is in it |
|---|---|
| layers | Four lines 1,Y to 4,Y+2, Y from 1 to 4, on the layers 0, WALLS, PIPES (hidden) and LOCKED (read only). There's a fifth layer, FROZEN |
| bylayer | Layers WALLS (sienna, dash-dot), PIPES (wheat) and NOTES (yellow, hidden). Two lines on WALLS, with the colour by layer and the line style by block: 1,1 6,2, and 1,3 6,4.5 with a width of 0.05 |
| byblock | The wedge, with its colour by block |
| info | A line 1,1 4,3 that carries the text "oak post" |

## Text

| File | What is in it |
|---|---|
| textstyles | Height 0.4. Plain, italic, bold, both, struck out, capitals, centred, right, in Arial, and red |
| textmodes | "Gate" seven times, height 0.5. On the left, from the top: standard, scalable, flexible, and flexible with a slant of 20. On the right: underlined, in a box, struck out |
| textmodes2 | The same, with the four on the left stretched to twice the width. Standard text only moves. The others get wider |
| textmodes3 | The same, all turned by 30 round their middle. Some are off the page |

## Dimensions

The base of all but `dimentity`, `dim-follow` and `dim-set` is a line 1,1 6,1, a line 1,1 5,4 and a circle, centre 8,5, radius 1.5.

| File | What is in it |
|---|---|
| dimentity | A line 1,1 4,3 with a level, an upright and a parallel dimension that belong to it: 3.00, 2.00 and 3.61 |
| dim-follow | `dimentity`, with only the line stretched to 0.25,1 4.75,3. The dimensions went along: 4.50, 2.00 and 4.92 |
| dim-set | `dimentity`, with every number in the first dimension's window changed. It shows 9.00 in, +0.4 and -0.2 |
| dim-chain | Three in a row below the line, 2.00, 1.50 and 1.50. Above it 2.00 again, then baseline ones from 3,1: 1.50 and 3.00, each of them twice. A leader with the text "0weld here" (the 0 is a slip of ours) |
| dim-ang | An angle, 216.87. It's the one beyond the middle, not the one between the lines |
| dim-rad | `dim-ang`, and a radius, R1.50 |
| dim-more | A rotated one, 2.85, a diameter, a level one of 0.00 on the line, and the height of the point 5,4 |

## Groups and blocks

A placed block has four points in the file: its place, the ends of its two sides, and one with three numbers. A block is held by the middle of its frame.

| File | What is in it |
|---|---|
| group, groupnested | A line 1,1 4,3 and a circle, centre 3,1, radius 0.5, as a group "gate". The second has that group and a text in a group "fence" |
| block | The same two as a block LATCH, placed at 7,5. They're also there loose |
| nested | The block WEDGE twice and a circle, in a block PAIR. PAIR is placed at 3,3, and at 7,5 turned by 30 |
| blockshear | The wedge, WEDGE at 4,5 mirrored, and WEDGE at 5,2, turned by 30 and then stretched to 3 times the width, so its sides aren't square to each other any more |
| rotate | A line, a text and an ellipse, all turned by 30 round 1,1 |
| mirror | A line 1,1 2,2, a text and an arc, mirrored at x = 5. The text still reads from left to right. The arc runs the other way |
| insertfile | `blockshear`, put into an empty drawing with Insert > File |
| symbols | `block`, dragged in from a library of ours. It's loose, and moved by 2.247,0.629 |

## Walls

| File | What is in it |
|---|---|
| walls | Two double lines, 1,1 8,2 and 5,7 4,3 |
| wallsmeet | The same, after T-Meet. The second one ends on the first, which has a gap there |
| workshop | A plan in mm at 1 to 20: outer walls 800,700 4400,3500 and two inner ones, 100 thick, joined. Two doors as a block, three names, three dimensions, and a view CORNER, 2550,1750 2850,2050, in a frame 4650,1500 5500,2350 |

## Views and frames

A frame shows a named view. The file has the frame's box and the view's name, and no scale. The scale is whatever makes the whole view fit in the frame, starting from its lower left.

| File | What is in it |
|---|---|
| view1 | A yard 1,1 9,1 9,4 5,7 1,7, a line 2,2 8,3, a circle, centre 3,5, radius 1, a text, and a view LEFT |
| viewport1 | The same, with a frame 6,4.5 10,8 that shows LEFT |
| viewport2 | The yard with two views, WIDE, about 1,2 9,4, and TALL, about 2,1 4,7. WIDE is in a frame 0.5,5 3.5,8.25, and TALL in 6,4.5 10,8. They show each other too, one level deep |
| fromdxf | `viewport2`, read back from its DXF. The frames are gone, and everything is where the frame of TALL showed it, 0.5834 times as big |

## Units

| File | What is in it |
|---|---|
| unit-inch | A line 1,2 5,3 in inches |
| unit-metric | A line 100,50 200,80 in mm |
| unit-metric50 | A line 100,50 2000,1800 in mm, at 1 to 50 |
| unit-paper | The same settings, with positions typed in paper units: 100,50 200,80. The file has 5000,2500 10000,4000 |
| unit-far | A line 1234567.125,7654321.25 1234667.125,7654351.25 in mm. The points are exact, but the frame around it is rounded |

## The bench around the tree

`tree-bench` is the drawing from our film, saved right after the take. The other three were drawn again with the same clicks, and saved on the way. The scale is 1 inch to 1 foot, so a page is 132 by 102 inches. The tree stands at 45,60.

In these pictures, 0,0 is at pixel 18,770, and an inch in the drawing has 7.46 pixels.

| File | What is in it |
|---|---|
| tree-bench-guess | The trunk, a solid circle, radius 9.5493, dark red. Its distance around was typed: 60. Three closed solid paths, tan, outline 0.03 wide: 36.051,44.5 32.876,39 57.124,39 53.949,44.5, then 32.587,38.5 29.412,33 60.588,33 57.413,38.5, then 29.123,32.5 25.947,27 64.053,27 60.877,32.5. A level dimension on each long edge: 38 1/8, 31 3/16 and 24 1/4. The guides were cleared |
| tree-bench-moved | The same, after a thicker trunk and two stretches. The radius is 11.4592, 1.2 times as much. The paths are 34.896,42.5 31.721,37 58.279,37 55.104,42.5, then 31.432,36.5 28.257,31 61.743,31 58.568,36.5, then 27.968,30.5 24.793,25 65.207,25 62.032,30.5. The dimensions went along: 40 7/16, 33 1/2 and 26 9/16. The objects and their numbers are the same as in the first, so only sizes and places changed |
| tree-bench-copies | The three boards six times, turned by 60 round the tree. Dashed (dash scale 0.4), without a fill, a bearer 65.25,58.25 84.25,61.75, two posts, 65.25,58.25 68.75,61.75 and 80.75,58.25 84.25,61.75, and a tie 43.25,26 46.75,41.5, and these four six times too |
| tree-bench | All of it. Grass, a circle, radius 41, sent to the back, so it's first in the file. Rings: 10 (solid), 7, 4, 1.5 and 16.6. A solid hatch from the ring of 16.6 and the trunk, which is its hole. An angle, 60. A view CORNER, 48.23544,80.3618 to 68.2122,99.40005, in a frame 90,57 130,95. That makes its scale 1.996. A box 3,1 99,6.5 with four slanted lines, a leg set from the end (eight boxes and an upright dimension, 18), and ten texts, 2.5 and 3.5 high |

`tree-bench` in the other formats. The pictures show what the program makes of them when it reads them back:

| File | What came back |
|---|---|
| tree-bench.dxf, .dwg | Everything is twice as large, which is the frame's scale, although the file has the right positions. The frame is gone. The dirt has no hole and covers the tree |
| tree-bench-noframe.dxf | The same without the frame, which was deleted before saving. The size is right. The dirt covers the tree here too |
| tree-bench.dwf | The frame is empty, the dirt is gone, and the text is outlines |
| tree-bench.wmf | It has the size of the paper. The frame is right. Most texts have lost their first letters |

The DWG has a scrap of the folder it was saved to in it, `K\tree-bench.dwg`. `workshop.dwg` has one like it.

## Other formats

The program wrote these from the drawings of the same name:

- `workshop` as `.dxf` and `.dwg` (both for AutoCAD 11 and 12), `.wmf`, `.dwf`, `.plt` (HP-GL/2) and `.tcx`, the same list of numbers as text. The program couldn't read its own `.tcx`.
- `viewport2` as `.dxf`, with its frames, and as `.tct`, a template, which is like `.tcw`.
- `spline`, `splineclosed`, `bezier`, `hatch-*`, `blockshear` and `dim-chain` as `.dxf`. The curves and hatches are short lines there, which shows the exact formulas.
