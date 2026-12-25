# Jw_cad test drawings

We drew all of these for this purpose, in Jw_cad 2.22B for DOS, from 1998. There are no names in them. The letters in them are text, and not strokes.

- `.jwc` is the program's own drawing.
- `.jwk` is a figure, its kind of symbol file.
- `.dxf` was exported by the program from the same drawing. Its sizes are the real ones, by the scale of group 0.
- `.plt` is HP-GL, plotted to a file with the A1 plotter settings that come with the program.
- `screen/` has each drawing as the program showed it after a restart, at 640x480, except `big-screen`. Small texts show as frames there. Some small helper dots are its grid.

**The numbers in a `.jwc` aren't millimetres.** They count dots of the program's drawing area, with the sheet's width as 518 dots, or 678 in `big-screen`. On an A3 sheet at 518, one is 420/518 = 0.810811 mm. In a `.jwk` they're real millimetres.

All on an A3 sheet, seen at 640x480, on group 0 and layer 0 in pen 2 (white) and line type 1 (solid), except where it says so. Positions are x,y in **mm on the paper**, from the bottom left, y up. Most were clicked on a 10 mm grid with snapping, so they're exact to the 4-byte floats of the file. Boxes are four single lines.

| File | Scale | What is in it |
|---|---|---|
| empty | 1:100 | Nothing |
| lines | 1:1 | Lines from x 20 to 200 in line types 1 to 9, at y 40, 60 ... 200. Lines from x 220 to 400 in pens 1 to 6, at y 40, 60 ... 140. A line 220,160 to 400,240. The first memo line says "test lines" |
| xlines | 1:1 | Lines from x 20 to 180 in the extra types 11 to 18, at y 20, 40 ... 160. No DXF, since the program writes rubbish for these types |
| arcs | 1:1 | Circles 50,50 radius 30 and 130,50 radius 20. Ellipse 200,50 with radii 40 and 20. Ellipse 300,50 with radii 30 and 10, turned 30 degrees. Arcs: 50,150 radius 30 from 0 to 90 degrees. 130,150 radius 25 from 0 to 135. Through 200,150 260,150 230,170. Half circle 300,150 to 340,150. Half ellipse 30,230 to 90,230, 20 high. Circle 150,230 radius 20, type 2, pen 3. Half circle 230,230 radius 20, type 5, pen 4 |
| curves | 1:1 | Sine on the line 20,60 to 200,60, 60 long and 20 high. Parabola with its lowest point 310,40, up to 250,90 and 370,90, over the line 220,40 to 400,40. Spline through 20,150 60,180 100,140 140,190 180,150. Bézier with the points 220,150 260,200 300,110 360,180. A freehand curve from 240,240. Three arcs in a row through 20,230 50,230 and on. A bent line from 140,220 with a rounded corner, radius 7.24 |
| text | 1:1 | "Size 1" to "Size 10" in sizes 1 to 10, from 150,40 up to 150,220. "Shed" 50,50. "Base" with another base point, 50,95. "Upward" at 260,50, 90 degrees. "Slope" at 300,50, 30 degrees. 小屋, 平面図 A and ﾄﾞｱ 2.0m at 300,235 and below in size 5, and at 390,237 in size 3. "Area 12 m^u2" and "CO^d2" with a raised and a lowered 2. "$f", which prints as the file name. 小屋 at 337,150 in vertical writing |
| dims | 1:1 | Box 60,60 to 160,120. Its width 100 below with dots and above with arrows, its height 60 at the left, and the angle 90 degrees at 60,60. Circle 250,100 radius 30 with its radius. Line 300,40 to 380,60 with an arrow and its length 82.5. All dimension parts are in pen 1 |
| hatch | 1:1 | Five boxes of 50 by 50 with their left bottom at 20,40 90,40 160,40 230,40 300,40: single lines at 45 degrees, 10 mm apart. Double lines, 2 mm gap. Triple lines at 135 degrees, 1 mm gap. Bricks 20 by 10. Squares of 4 mm every 10. Circle 60,180 radius 30, lines 5 mm apart. Box 130,150 to 190,210 with a hole, circle 160,180 radius 20 |
| marks | 1:100 | Six rows at y 50, 80 ... 200, each a line 20 to 100, a circle at x 150 radius 10, a real point at x 200, and "Row 0" to "Row 5" at x 250. Rows 1 to 4 were marked as hatch, figure, dimension, and door or window, with "change attributes". Rows 0 and 5 weren't. Two real points at 30,20 and 40,20. A helper point was at 20,20 too, but it isn't saved |
| layers | group 0 1:100, group 1 1:10 | Box 20,20 to 60,60 on layer 3, "Walls". Box 80,20 to 120,60 on layer 4, "Doors". Layer 5 of group 0, layer 8 of group 1, and group 2 are hidden. Layer 6 of group 0 and group 4 are for looking only |
| scales | 1:100, 1:10, 1:1, 1:2.5 | Five boxes of 40 by 40 mm on paper: 20,20 on layer 3 "Walls" and 80,20 on layer 4 "Doors" of group 0. 150,20 in group 1 "Details". 220,20 in group 2 "Real size". 290,20 in group 3 "Site". Pens 2 to 6. Their real sizes are 4000, 4000, 400, 40 and 100 mm |
| figure | 1:100 | Box 50,50 to 100,80 with a circle 70,60 radius 10 and the text "Part", drawn by hand. The same as a figure at 300,50 and 200,150, both turned 30 degrees |
| part1.jwk | | That figure, saved from it, with its base point at 50,50 |
| solid | 1:100 | Box 100,100 to 200,160 with "6,0" at its corners (6 m high), and a circle 150,130 radius 10 with "9,6" (from 6 to 9 m) |
| levels | 1:100 | Box 100,100 to 200,160, 3 m high, on layer 0 "Ground". Box 120,110 to 180,150, 2.5 m high, on layer 1 "#lv3.0", which lifts it 3 m. Box 210,100 to 230,120, 1 m high, in group 1, which a "4" at 0,0 lifts 4 m |
| shadow | group 0 1:200 | Box 180,180 to 230,220 with "9.000" at its corners (9 m high). A line 300,200 to 300,250 as north, on layer 1. Its shadows at 8, 9 ... 16 o'clock on layer 2, drawn by the program |
| fills | 1:1 | Three outlines that are filled only when plotted, because of their layer names. Box 20,20 to 60,60 on "#p11a-45", box 80,20 to 120,60 on "#h110310", circle 160,40 radius 20 on "#p2" |
| plan | 1:50 | A garden shed of 6.5 by 4 m with two rooms, the practice piece. Centre lines 110,110 to 240,190 and at x 180. Walls 150 mm thick. A door, three windows, three dimensions (3,500 3,000 4,000) and three texts, on five named layers |
| big-screen | 1:50 | Lines 20,20 to 100,20 to 100,60. Saved at 800x600, so the numbers in the file are larger |
| shedplan | 1:100 | A garden shed tried in two places by a vegetable bed, with its shadows. See below |

## shedplan

On an A4 sheet, 297 mm wide, so one unit in the `.jwc` is 297/518 = 0.573359 mm. 10 mm on paper is 1 m. North is up. All of it is in group 0, and the pens are 1 cyan, 2 white, 3 green, 4 yellow and 5 magenta. It has 1225 lines, 33 circles, 1 arc and 47 texts.

| Layer | Pen | What is on it |
|---|---|---|
| 0 Yard | 2 | Fence 100,65 to 200,175, with a gap for a gate at x 145 to 155 at the bottom. Lines from the gate up to y 80. North line 90,70 to 90,85, with "真北" (true north) and "0.00000" |
| 1 Bed | 3 | Box 120,150 to 180,170. 33 circles, radius 2, at x 125, 130 ... 175 and y 155, 160, 165 |
| 2 Shed 1, hidden | 4 | Boxes 135,120 to 165,130 and 135,130 to 165,140. "2.200" at the four outer corners, and "3.000" at the ends of the ridge, y 130. Those are heights in m |
| 3 Shade 1, hidden | 5 | Its shadows at 8, 9 ... 16 o'clock at midwinter, 36 degrees north, by the program |
| 4 Hours 1, hidden | 1 | Lines round the places with 2 and with 3 hours of shade on that day, by the program |
| 5 Shed 2 | 4 | The same shed turned by 90 degrees. Boxes 140,80 to 150,110 and 150,80 to 160,110, with the ridge at x 150 |
| 6 Shade 2, hidden | 5 | Its shadows at midwinter |
| 7 Hours 2, looking only | 1 | Its line for 2 hours |
| 8 Spring, hidden | 5 | Its shadows on the first day of spring or fall |
| 9 Sizes | 1, 2 | Upright dimension 4,000 at x 170, from y 110 to 150. The door in pen 2, an arc round 155,80 from 145,80 to 155,70. "Shed and bed" at 165,75 and "1:100" at 165,70 |

- `shedplan.jwc` and `shedplan.dxf` were saved one after the other, with nothing changed between them. Both have both places. The DXF doesn't say which layers are hidden.
- `shedplan.plt` was plotted with the layers as they are in the drawing, so it has only the second place.
- `shedplan-both.plt` has layers 2 and 4 shown as well, so both places and their hour lines.
- `shedplan-both.jwk` is those same layers as a figure, with its base point at 100,65, the fence's left bottom corner. It has 1088 lines, 34 circles and arcs, and 20 texts.
- `screen/shedplan.png` is the drawing after a restart, zoomed to 70,60 to 232,200. In `screen/shedplan-all.png` every layer is shown.
- The program read the DXF back with the same number of lines, circles and texts, and placed the figure on an empty sheet.

The shadows by our own sums, in solar time and with no bending of light in the air. A point 3 m high throws its shadow this far east and north, in m, at midwinter at 36 degrees north. With the sun due south at 12, the afternoon is the mirror image:

| Time | East | North |
|---|---|---|
| 8 | -17.374 | 12.936 |
| 9 | -6.690 | 7.252 |
| 10 | -3.366 | 5.789 |
| 11 | -1.475 | 5.235 |
| 12 | 0 | 5.083 |

The program's own noon shadow of the ridge measures 5.082 m.

Hours of shade on the bed on that day, from 8 to 16 o'clock, one minute at a time:

| | x 120 | 135 | 150 | 165 | 180 |
|---|---|---|---|---|---|
| First place, y 170 | 2.83 | 3.20 | 3.47 | 3.20 | 2.83 |
| y 160 | 2.67 | 4.00 | 5.03 | 4.00 | 2.67 |
| y 150 | 2.27 | 4.00 | 8.00 | 4.00 | 2.27 |
| Second place, y 170 | 0 | 0 | 0 | 0 | 0 |
| y 160 | 0.77 | 0.27 | 0.10 | 0.27 | 0.77 |
| y 150 | 1.50 | 1.53 | 1.50 | 1.53 | 1.50 |

In the first place the whole bed gets more than 2 hours and 84% of it 3 or more. In the second the most is 1.57 hours, and there's none on the first day of spring. By the same sums, the program's points on the lines for 2 hours come to 2.00 on average, and the worst is 0.27 off.
