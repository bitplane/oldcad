# CAD/DRAW test drawings

We drew all of these for this purpose in CAD/DRAW 1.11a for Windows 3.1 (TommySoftware, 1993). There are no names in them, and nothing of the maker's. There's no lettering either, since the program saves every letter as the strokes of its own font. Numbers on dimensions are kept as text, so those are in.

`.mpg` is the program's drawing format, version 1. It has nothing to do with video. The program opened every file again after a restart, and all looked as they did when they were saved, except for what it doesn't keep: layer names, colours and hiding, the sheet, the units, the scale and the origin.

`screen/` has each one as the program showed it after opening it again, with the top ruler and the whole sheet, at 2.73 pixels to a millimetre. All lines look equally thin there, as the program normally shows them. `widths.png` is an exception: it was taken with real widths switched on. So are the two faucets, see the end.

Positions here, except for the two faucets, are x,y in millimetres from the top left corner of an A4 sheet, as they were typed, so y goes down below zero. In the files they're from the middle of the sheet: add -105 to x and 148.5 to y. An object is black, 0.25 mm wide, a full narrow line, an outline only, opaque, on layer 1 and in no group, except where it says so. The order is the order of drawing. Colours are red, green and blue in percent.

"The triangle" is 40,-40 90,-50 50,-75.

## Shapes

| File | What is in it |
|---|---|
| line | 20,-30 to 120,-70 |
| line_rev | The same line from the other end |
| polyline | 30,-40 80,-55 70,-90 40,-75 60,-60 |
| polyfill | The same, set to filled in 100,80,20. It still shows as a line |
| corners | Triangle 20,-20 60,-25 30,-50. Quadrangle 80,-20 125,-30 115,-55 75,-45. Rectangle 140,-20 190,-45. Trapezium, given as 20,-70 70,-75 60,-100 30,-97. Parallelogram, given as 90,-70 130,-75 140,-100 |
| polygon | Two with five corners. Centre 60,-60, radius to 85,-70, turned to 80,-90. Through 130,-40 155,-45 170,-60, turned to 175,-70 |
| circles | Centre 40,-40 radius 20. Through 90,-30 120,-45 95,-60. On the diameter 150,-30 180,-50. A ring, centre 50,-110, circles through 75,-110 and 50,-95 |
| arcs | Centre 40,-60 radius 20, from the direction of 70,-60 to that of 45,-30. An arc from 100,-60 to 140,-50 through 115,-35. A sector, centre 50,-130 radius 25, 80,-120 to 40,-100. Part of a ring, centre 140,-130, radius 25 and 15, 170,-120 to 130,-100 |
| ellipses | Centre 50,-40, corner of its frame 80,-55. Centre 140,-45, corner 170,-30, turned to 135,-55. Centre 60,-110 with slanting half axes to 90,-100 and 70,-85 |
| ellarcs | Arc, centre 50,-50, frame 85,-70, from 90,-50 to 40,-25. Sector, centre 140,-50, frame 175,-70, 180,-50 to 130,-25. Ring, centre 50,-120, frames 90,-140 and 70,-130. Part of a ring, centre 145,-120, frames 185,-140 and 165,-130, 180,-110 to 120,-110 |
| parabola | Top 50,-80, axis towards 60,-40, end 90,-60. From 110,-90 to 170,-80 through 135,-40 |
| zigzag | 30,-40 to 100,-65, 10 mm deep |
| bezier | A Bézier chain of five points, 30,-60 45,-20 90,-30 110,-70 150,-50: one curve, and a straight piece to the last point |
| spline | A spline through the same five points |
| arcchain | A chain of arcs through 30,-60 60,-40 90,-70 130,-60. The file has two separate arcs |
| free | A line drawn by hand with the grid on, 9 points, from 30,-40 to about 120,-60. The program saves it as a polyline |

## Outlines

| File | What is in it |
|---|---|
| outline | Four corners, 30,-40 100,-50 90,-100 40,-85 |
| bezout | One Bézier piece, closed by a straight line: 40,-60 60,-20 110,-25 130,-70. Filled, 90,70,0 |
| mixout | Corners and a Bézier piece: 40,-60 60,-30, curve by 80,-10 and 110,-25 to 130,-70, corner 90,-100 |
| tangeq, tangany | The points of `bezout` typed in the same order, but with the setting "Tangent, equal" or "Tangent, any", so they mean something else: start 40,-60, its control point 60,-20, end 110,-25, its control point 130,-70. The two files are the same |
| hole | 30,-30 120,-40 110,-100 40,-90 with a hole 60,-50 90,-55 70,-80, filled in 0,60,20 |
| holerev | The same, with the hole drawn the other way round. It's still a hole |
| nested | 20,-20 to 150,-120, in it 40,-35 to 130,-105, and in that a triangle 60,-50 100,-50 100,-90. The triangle is filled again |
| star | A star in one line, 80,-20 105,-100 35,-50 125,-50 55,-100. Its middle is empty |
| link | The two rings of `hole` drawn as two outlines and joined with Link |
| unlink | `hole`, taken apart with Separate. The small one now covers the big one |

## Lines, fills, order

| File | What is in it |
|---|---|
| styles | 11 lines, 0.5 mm wide, 20,-20 to 150,-23 and then 8 down each: hairline, full narrow, full wide, dashed narrow and wide, dash and dot narrow and wide, dash and two dots narrow and wide, dotted narrow and wide |
| widths | 9 lines, 20,-20 to 150,-23 and then 12 down each: 0.13, 0.18, 0.25, 0.35, 0.5, 0.7, 1, 2.5 and 10 mm |
| fills | 7 rectangles of 45 by 30, the first at 20,-20, 60 to the next, 45 down for each row of three. Line 0,0,100 and 0.5 mm wide, pattern 100,50,0, ground 100,100,60. Solid, horizontal, vertical, rising, falling, grid, slanting grid |
| modes | A bar 10,-40 200,-60, filled only, 0,60,80. On it, 1 mm wide, ground 100,20,0, pattern 0,0,40: 20,-30 50,-75 filled only, 60,-30 90,-75 outline only, 100,-30 130,-75 both, 140,-30 185,-75 both, transparent, with rising lines |
| order | Red 30,-30 90,-70, green 60,-50 120,-90, blue triangle 80,-20 140,-60 50,-85 |
| orderbk, orderfr | The same, but the blue one was sent to the back, or the red one brought to the front |

## Layers, groups, page

Pairs with `line` or with `base`.

| File | What is in it |
|---|---|
| layers | 20,-30 120,-40 on layer 1. 20 further down on layer 2, named Plate, and again on layer 3, named Bolts and shown in red. The names and the red aren't in the file |
| layhide | The first two lines, with layer 2 hidden. That isn't in the file either |
| scale2 | At 2:1. Typed 10,-15 to 60,-35, so it's the same on the paper as `line` |
| scale50 | At 1:50. Typed 1000,-1500 to 6000,-3500, again the same on the paper |
| a3land | `line` on an A3 sheet on its side. The sheet isn't in the file |
| inches | 1,-1 to 5,-3 inches. The unit isn't in the file |
| origin | The origin was put at 50,-100. Then `line`, typed from there |
| isogrid | `line`, drawn with the isometric grid on. The grid isn't in the file |
| details | `line`, with the title "Title words", the topic "Topic words" and the comment "Comment words" |
| base | The triangle |
| lock | The triangle, locked. That isn't in the file |
| group | The triangle and a line 20,-100 120,-130 in a group, and a circle, centre 150,-50 radius 15, alone |
| group2 | The same, then that group and the circle were grouped. All three have the same group |

## Editing

| File | What is in it |
|---|---|
| moved, copied | The triangle, moved or copied by 50,-40 |
| mix | Circle, centre 50,-50 radius 15. Rectangle 80,-30 120,-60. Arc, centre 150,-60 radius 20, 0 to 90 degrees. Ellipse, centre 50,-100, frame 70,-110. Line 90,-90 130,-110 |
| mixrot | `mix`, turned by 25 degrees round 100,-80 |
| mixrefl | `mix`, mirrored on the line 20,-130 180,-150 |
| mixscal | `mix`, scaled to 150 % across and 50 % up. The circle and the arc stay round |
| mixsheer | `mix`, sheared from 100,-80 to an angle of 70 degrees. Again they stay round |
| crotate | The triangle five times round 100,-100 |
| cdist | The triangle four times, evenly from 40,-40 to 100,-120 |
| divide | 20,-100 to 140,-130 in five parts: six marks |
| marks | Marks at 30,-40 80,-55 50,-90 |
| corner | Two lines that cross, 30,-90 120,-100 and 110,-120 100,-30 |
| round, chamfer, trim | `corner` with a corner rounded to 15 mm, with a slanting edge (20 mm, 30 degrees, on the far side), and with the first line cut off at the second |
| tangent | Circles, centre 50,-60 radius 20 and centre 130,-80 radius 40, with one outer tangent |
| circlein | Triangle 30,-30 130,-45 45,-110 with the circle that touches its sides |
| resolve | A rectangle 30,-30 90,-70 and an outline with a Bézier piece, 40,-110 60,-80 110,-85 130,-130, both taken apart |
| symins | The triangle, a line 60,-90 110,-100 and a circle, centre 150,-50 radius 15, all filled in 60,80,100. The first two were made a symbol, and placed again at 120,-160, half as big and turned by 30 degrees |

## Hatching and dimensions

| File | What is in it |
|---|---|
| hatch | The triangle, hatched with the standard setting, 2 mm and 45 degrees |
| hatch2 | The triangle, hatched twice, 5 mm at 30 degrees and 8 mm at 100 degrees |
| hatchuni, hatchint, hatchdif | A triangle 30,-30 130,-45 45,-110 and a circle, centre 100,-60 radius 35. Hatched are: both, only where they overlap, and the triangle without the circle |
| hatchhol | The same triangle with a circle, centre 65,-60 radius 15, left out |
| dimlines | A straight line with arrows, 30,-40 120,-60, and a curved one, centre 60,-110 radius 35, towards 90,-90 and 30,-95 |
| dimfont | The distance from 30,-60 to 120,-80, which is 92.2 |
| dimnoex | The same, without the first extension line |
| dimwide | The same, in blue. The line was set to 1 mm and dashed, but dimensions have settings of their own |
| dimtext | The same, with the texts "ab" before, "cd" after, and the tolerances +0.2 and -0.1 |
| dimscal | The same, scaled to 50 %. The number is now 46.1 |
| dimscale | The same at 1:50. **The file has 4609.77.** The picture shows 92.2, since the program forgets the scale and then works the number out again |
| dimrad, dimdia, dimang, dimarc | Radius 30, diameter 50, an angle of 38.66 degrees, and an arc 56.41 long |

## Whole drawings

| File | What is in it |
|---|---|
| kite | A kite at 1:10, 900 wide and 1400 high, in four colours, with two spars 0.7 mm wide, a Bézier tail and a dimension. The file has 900, the picture shows 90, as in `dimscale` |
| valve | A section through a valve seat: a body as an outline, mirrored, both hatched, with a black washer, water and a dimension |

## The faucet

`faucet` is an old-fashioned water tap cut down the middle, shut, with the parts that decide the size of its washer beside it. `faucet-open` is the same with the handle 6 mm higher and the water running. That one was made from the opened `faucet`. The sizes are our own, not those of a real tap. There are 37 objects in the first and 38 in the second.

The sheet is A3 on its side, the scale is 2:1, and the origin is in the middle of the seat. Positions here are the faucet's own millimetres from there, with y going up. In the file, x is twice that less 40, and y twice that less 27.5. Those two numbers, and the 2, are in the header.

**The program forgets the scale when it opens a drawing, and shows every size doubled**: 30 for the washer in place of 15. The numbers in the file are right. The program keeps the scale and the sheet in a second file, `.MPI`, which isn't here. The two pictures were taken after a restart with that file loaded too, and with real widths, so they show the right numbers on the A3 sheet, at 5.467 pixels to one of the faucet's millimetres.

Everything is filled and has an edge 0.7 mm wide, except where it says so. Brass is 90,75,30, rubber 20,20,20, packing 85,25,15 and water 60,80,100. B stands for a Bézier piece: two points that pull, then its end. All outlines are closed. The line widths are on the paper. Hatching has lines 0.25 mm wide, 1 mm of the faucet apart, at 45 degrees, and at 135 for the bonnet.

| Part | Where |
|---|---|
| Washer | -7.5,0 -7.5,4 7.5,4 7.5,0, hole -2,0 -2,4 2,4 2,0 |
| Cup, hatched | -10,1 -10,7 10,7 10,1 8,1 8,4 -8,4 -8,1, hole -2,4 -2,7 2,7 2,4 |
| Spindle | -6,7 6,7 6,24 4,25 4,56 -4,56 -4,25 -6,24 |
| Thread | 8 lines, 0.25 mm wide, the first from -6,8.5 to 6,9.5, the others 2 mm higher each |
| Screw | -3.5,-2.5 3.5,-2.5 3.5,0 2,0 2,7 -2,7 -2,0 -3.5,0 |
| Handle | -7,53 7,53 B 9,58 20,57 27,56 B 33,55 33,66 27,65 B 18,64 10,64 6,68 B 3,71 -3,71 -6,68 B -10,64 -18,64 -27,65 B -33,66 -33,55 -27,56 B -20,57 -9,58 -7,53 |
| Body, hatched, outside | -10,-44 10,-44 10,-22 22,-22 22,-19 B 17,-17 17,-12 17,-6, 17,23 -17,23 -17,15 B -42,19 -70,20 -70,-12, -54,-12 B -54,2 -38,-1 -17,-5, -17,-6 B -17,-12 -17,-17 -22,-19, -22,-22 -10,-22 |
| Body, inside | -5,-44 5,-44 5,0 6.5,0 6.5,-3 12,-3 12,23 -12,23 -12,11 B -40,15.5 -67,17 -67,-12, -57,-12 B -57,5.5 -40,3 -12,-1.5, -12,-3 -6.5,-3 -6.5,0 -5,0 |
| Bonnet, right half, hatched | 6,16 12,16 12,23 17,23 17,32 10.5,32 10.5,42 7.5,42 7.5,34 4,34 4,32 6,32 |
| Packing nut, right half, hatched | 4,49 12,49 14,47 14,36 10.5,36 10.5,45 7.5,45 7.5,40 4,40 |
| Packing | rectangles 4,34 to 7.5,40 and -4,34 to -7.5,40 |
| Piece of the seat, right half, hatched | 85,-12 94,-12 94,-7 86.5,-7 86.5,-4 85,-4 |
| Water in the pipe | rectangle -6,-44 to 6,0, no edge, at the very back. It goes 1 mm under the brass on each side |
| Water in `faucet-open` | 6,-4.5 14,-4.5 14,17 -14,17 -14,13 B -41,17 -68.5,18.5 -68.5,-12, -66,-12 -66,-40 -58,-40 -58,-12 -55.5,-12 B -55.5,4 -39,1 -14,-3.5, -14,-4.5 -6,-4.5 -6,0 6,0, no edge, at the very back |

The left halves of the bonnet, the nut and the seat are mirrored, the seat about x = 80. Two halves share one hatching. The washer is copied by 80,14 and the cup by 80,33. The spindle, thread, screw, handle, washer and cup, with the hatching of the cup, are one group. In `faucet-open` that group is 6 mm higher.

Dimensions, with 5 mm numbers: the hole in the seat 10, its rim 13, the cup inside 16, the washer 15 across, 4 thick, with a hole of 4.
