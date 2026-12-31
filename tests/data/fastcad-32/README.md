# FastCAD 32 test drawings

We drew all of these for this purpose in the demo of FastCAD 32 5.16 for Windows 95 (Evolution Computing, 1998). There are no names in them, and nothing of the maker's. They started from an empty drawing from which we'd removed the maker's line styles and fills. What's left of the program in every file are the names of its first layers, styles and font: STANDARD, MERGE, Solid, Hollow, Standard and Arial.

`.fcw` is the program's own format, uncompressed. The program opened every one again after a restart.

`screen/` has each one as the program showed it then. It's 98.3 pixels to an inch, with 0,0 near the bottom left, except for `farmm` and `viewset2`, which show a smaller part, and the three of `school-orchard`, where a foot is 7.68 pixels and 0,0 is at pixel 93,614. Five have no picture, as nothing shows there: `far` is far outside the view, `symdef` has no placed symbol, and the program never shows lines from its 3D menu, `line3`, `path3` and `poly3`.

Positions are x,y in inches from 0,0, y going up, unless it says so. Angles are in degrees, counterclockwise from the right. An object is green, colour 1, on layer STANDARD, with no width, no fill and a solid line, except where it says so. The order is the order of drawing.

"The five points" are 1,1 3,2 2.5,4 6,3.5 8,5. "The four corners" are 1,1 7,2 6,5 2,4, closed.

## Shapes

| File | What is in it |
|---|---|
| line | 1,2 to 7,3 |
| point | 2,3 |
| path, poly | The five points, open and closed |
| pathshut | A path 1,1 3,2 2.5,4 6,3.5 and back to 1,1. It's open, and has the first point twice |
| pathclosed | `path`, with "Closed" ticked in its edit window. It ends at 5, like `poly` |
| polybreak | `poly`, broken from 2.75,3 past 4.25,3.75 to about 7,4.25. It's open now, and the points start behind the gap |
| fromdxf | The four corners as a polygon, a path 1,5 3,6 5,5.5 and an `SPOLY` 7,4 8,4.5 9,6 7,6, saved as `fromdxf.dxf` for release 12, read back from it, and brought into the empty drawing as a part. It's a group now. The two closed paths have 4 and 36 points, and end at 3 and 35 instead of 4 and 36. The curve came back with its frame. The gaps don't show |
| spline, spoly | A cubic B-spline by the five points, open and closed. It passes near them |
| pspline, pspoly | A curve through the five points, open and closed |
| bezier | One Bézier piece: start 1,1, control points 6,6 and 8,2, end 2,5 |
| circle | Centre 4,3, radius 1.5 |
| donut | Two circles, 1 and 2.5 across, centre 4,3 |
| arc3 | From 1,2 through 3,4 to 6,1 |
| arcs | Centre 4,3, from 6,4, end in the direction 200 |
| ellipse | Centre 4,3, half axes 3.1623 and 1.1068, the long one towards 7,4. The file has the long one and 0.35 |
| ellarc2 | A part of that ellipse, from the direction of 6,4 to 200 |
| trimpath | `path`, shortened to about 4.25,3.75 |
| trimspl | `spline`, shortened near 5,3.6. It keeps all five points, and ends at 2.7375 of 4 |
| breakspoly | `spoly`, broken open between 3,3.5 and 5,3.6. It's open now, with 9 points |
| offsetsp | `spline`, and a copy 0.4 beside it. The copy is a straight path of 33 points |
| arrows | A line 1,1 4,2 with an arrow at its start, a path 1,3 3,4 6,3.5 with an arrow at its start, a line 5,1 8,2 with two |
| back | A red box 1,1 5,4 and a yellow one 3,2 7,5, both solid. The yellow one was sent to the back, so it's first in the file |

## Fills, line styles, widths, colours

| File | What is in it |
|---|---|
| fillsolid | A solid box, 1,1 6,4 |
| fhole | A solid shape of a box 1,1 7,5 and a circle at 3,3, radius 1, which is a hole |
| fdots | The four corners, with 8 by 8 dots of our own |
| fhatch | The four corners, hatched at 30, 0.5 apart, moved by 0.1,0.2 |
| fhatch2 | The same, and across it at 100, 1 apart |
| hatch000, hatch030, hatch060, hatch090, hatch100, hatch110, hatch120, hatch125, hatch130, hatch133, hatch135, hatch150, hatch170 | A closed shape 1.3,2 4.1,1.2 6.5,3.1 3,4.8, hatched at the angle in the name, 1 apart, X and Y 0. One line goes through a corner of the box 1.3,1.2 6.5,4.8 around it: the lower left one up to 90, the upper left one up to 133, the lower right one from 135 |
| hatch200, hatch250, hatch290, hatch340 | The same with 200, 250, 290 and 340 in the file. They're drawn as 160, 110, 70 and 20 |
| tall100, tall125, tall135, tall150 | The same on a shape that's higher than wide, 1.3,2 2.9,1.2 3.67,4.1 2,5.43 |
| hatchrot | `fhatch` turned by 40 round 4,3. The hatch lines keep their angle |
| fpictile | The four corners, filled with a picture. The file has only its path, `C:\FCWORK\OURPIC.BMP`. `OURPIC.BMP` is that picture, and we made it |
| fsym | The four corners, filled with our symbol TICK, 0.8 apart across and 0.5 up, scaled 1 by 1.5, turned by 20 |
| fsymno | The same, without an outline |
| lstyle1 | A line 1,2 7,3 and a box 1,4 4,6 in a line style of 1.5: 0.6 drawn, 0.1 gap, 0.2 drawn, 0.1 gap, as parts of the whole. It begins drawn, fits the ends, and has its size on paper |
| lsnodraw, lsnofit, lsnopaper | The same, each with one of the three switched off |
| lswide | `lstyle1`, with a line, a circle and two paths 0.2 wide |
| dashsym | A line 0,0 2.5,0 as a symbol DASH, placed at 0.5,5 at scale 1 and at 0.5,3 at scale 3, and the plain line 0.5,1 3,1. The line style is 1 long: 0.6 drawn, 0.1 gap, 0.2 drawn, 0.1 gap. It begins drawn, doesn't fit the ends, and isn't in paper size. The dashes are as long at scale 3 as at scale 1. There are just more of them |
| dashsympaper | The same with paper size on. A pattern is 117 pixels long here, at scale 1 and 3, and it was 117 in another zoom too |
| lwidth | A line 1,1 7,2 and a path 1,3 4,5 7,3, 0.3 wide, and a circle at 8,5, radius 1, 0.1 wide. Without a fill, they show as outlines |
| widthfill | The same and an arc round 8,2 from 9,2 to 90, all with a solid fill |
| pal | All 256 colours, as solid boxes of 0.5 by 0.4, 16 in a row from 0.5,0.5. 0 is at the bottom left |
| bkgnd | A line 1,1 5,2 on yellow, colour 4 |

## Layers, groups, symbols

| File | What is in it |
|---|---|
| layers | A line 1,1 7,1.5 on STANDARD, a box 1,2 5,4 on WALLS, a circle at 7,3, radius 1, on PIPES, which is hidden, and a line 1,5 6,6 on Side notes, which is frozen |
| group | A line 1,2 7,3 and a circle at 3,4, radius 1, as a group |
| group2 | That group and a line 5,5 8,6 in a group, and a box 1,1 2,1.5 outside it |
| ungroup | `group`, taken apart again. The two keep the number of the group |
| symdef | A symbol FLAG, not placed: a path 0,0 0,3 2,2.5 0,2 and a circle at 0.5,0.25, radius 0.25 |
| sym1 | FLAG at 3,2 |
| symrot | FLAG at 3,2, turned by 30 |
| symall | FLAG at 3,2, 1.5 as wide and 0.5 as high, turned by 30 |
| symmir | `sym1`, mirrored in the line 4,1 4.5,5 |
| symshear | `symrot`, then scaled 1.5 across and 0.5 up from 0,0, so it's slanted |
| symnest | FLAG at half size, turned by 20, at 1,1 on a box 0,0 2,1, as a symbol GATE. GATE at 2,1, and at 6,2, 1.5 as high, turned by 15 |
| symcol | The path of FLAG has colour 31 and its circle is yellow. Placed in red at 3,2 and in light blue at 6,3, only the path changes |
| symexpl | `symall`, taken apart. The circle became an ellipse |
| symhatch | A symbol PLATE: a triangle 0,0 2,0 1.5,1.5 hatched as in `fhatch`, the text Tag at 0.1,1.6, 0.2 high, and a line 2.2,0 2.2,1.5, 0.1 wide. What it was made of is still there at 0,0. Placed at 0.5,0.5, at 3,0.5 twice as big, at 0.5,5.5 upside down, and at 6,4.5, 1.5 by 0.75, turned by 40. The hatch stays as it is |
| attrib | A path 1,1 1,3 3,3 and an attribute at 1.2,1.4: tag SIZE, question "Which size?", value M6 |
| attsym | A symbol TAGBOX, a box 2 by 1 with that attribute, placed at 3,2 with the value M12 |
| partins | A line 1,1 1,4, and `dimp` brought in as a part at 4,2, at half size, turned by 30 |

## Text

| File | What is in it |
|---|---|
| text | Abc at 2,3, in the size set at the start |
| textang | At 2,3, 0.4 high, at 30 |
| textstr | At 2,3, 0.4 high, 1.75 as wide |
| textstyle | Bold, underlined, struck out, and with one letter below another |
| textital | Italic at 2,4 in italics, and Plain at 2,3 without, 0.4 high |
| textjust | Four points at 5,1 to 5,4. A text on each: low left, middle, top right, and above |
| textfont | In Courier New |
| textlines | Three lines, 0.4 high, at 2,4. The point is on the last one |
| textlinesa | Three lines, 0.3 high, ending at 4,3, at 25. The point is at half the height |

## Dimensions

| File | What is in it |
|---|---|
| dimh, dimv, dimp | The line of `line`, with its size across, up, and along it |
| dima | Lines 1,1 7,1 and 1,1 6,5, and the angle between them |
| dimr, dimd | The circle of `circle`, with its radius, and its diameter |
| dimo | A box 1,1.25 6.5,4, with the heights 0, 1.75 and 2.75 |
| dimb | A line 1,1 8,1, with 3, 5 and 7 from its left end |
| dimset | `dimp`, with `about~` before and `~off` after the number, one decimal, a tolerance of +0.2 -0.1, text 0.35 high and along the line |
| dimpre, dimsuf | `dimp`, with "about " before the number, and with " off" after it |
| dimdec, dimtxt | `dimp`, with one decimal, and with text 0.35 high |
| dimalign | `dimp`, with its text along the line |
| dimtol | `dimp`, with the tolerance shown, which is 0 |
| dimplus, dimminus | `dimp`, with 0.2 typed for plus, and with 0.1 typed for minus. Typing one shows the tolerance too. A plus is copied to the minus, but not the other way |
| dimfix | `dimp`, with the number fixed at 12.5 |
| dimstretch, dimfixstr | `dimp` and `dimfix`, with their right ends moved from 7,3 to 8,5. The first now says 7.616, and the other still 12.500 |
| dimscale | `dimp`, 1.2 times as big, from 1,2. Its letters keep their size |

## Other things a drawing can hold

| File | What is in it |
|---|---|
| line3 | A line in 3D, 1,1,0 to 4,2,3 and one to 5,5,1. The program doesn't show it |
| path3, poly3 | 1,1,0 4,2,3 5,5,1 7,2,2, open and closed. Not shown either |
| action | A line 1,1 1,1.5, and a box 2,2 5,4 that runs the command `ZEXT;` when clicked. The program showed the box while we drew it, but not after opening the file again |
| note | A line 1,1 5,2, and a note named Bolts of two lines, which isn't in the picture |
| viewset2 | A line 1,1 3,3, and two sets of views, Whole sheet and Close up |
| viewname | A line 1,1 5,2, and a view named Left part |
| unitmm | A line 1,1 5,2, in millimetres |
| farmm | In millimetres: a line 412345.67,98765.4 to 412385.67,98790.9 and a circle at 412365,98780, radius 7.3 |
| far | A line 123456.78,1000000.1 to 123460.78,1000003.35 and a point at 123458.25,1000001.5. The file has them rounded, 1000000.125 for instance |

## Whole drawings

| File | What is in it |
|---|---|
| all | A bit of most things, once each |
| all2 | `all`, with `symnest` and `fhole` brought in as parts |
| gasket | A gasket from circles and tangents, in loose pieces: middle 4.5,3.7, radius 1.6, ears at 2,3.7 and 7,3.7, radius 0.6, bore 1.05, bolt holes 0.25 |
| gasket2 | The same as one solid yellow shape with three holes, and the distance of the bolts |
| orchard | A symbol TREE with an attribute KIND, planted six times on a plot of 8.8 by 5.8. The second row is 1.4 times as big. The kinds are Bramley, Cox, Russet, Bramley, and Cox, Bramley |
| school-orchard | The drawing from our film, in feet. A plot 114 by 72 from 0,0, a creek, a fence, a gate, 15 apple trees and their count. See below |
| school-orchard-before | The same plot before it was stretched, 96 wide, with the first 12 trees and three sizes |
| school-orchard-after | The same, just after. Compare the two to see what `STRETCH` moves |

## The school orchard

Feet from the southwest corner of the fence. The points of the creek, the crown and the gate's arc were clicked, so the file has them to the nearest pixel.

| Part | What it is |
|---|---|
| Grass | A solid box 0,0 96,72, colour 82 |
| Creek | One solid shape, colour 75: an `SPLINE` through clicks near 45,79 35,72 24,66 23,55 13,51 8,44 -10,42, an `OFFSET` of it by 5, and two lines that close the ends |
| Fence | A path 0,18 0,0 96,0 96,72 0,72 0,30, colour 40, 0.7 wide, in our line style Rail, 8 long with a small gap |
| Gate | A line 0,30 12,30, 0.5 wide, and an arc round 0,30, radius 12, colour 45 |
| Symbol APPLE | A disk of 5.9 in colour 31, a crown of 18 points with seven holes of 1 in colour 100, and an attribute KIND at 0,-9.6, 2.6 high, in colour 31, with the question "Which kind?" and the value none |
| Golden, colour 135 | 12,12 48,12 48,36 84,36 84,60 and then 102,12 |
| Red, colour 170 | 30,12 84,12 66,36 48,60 and then 102,60 |
| Winesap, colour 218 | 66,12 30,36 66,60 and then 102,36 |
| Sizes | 0 to 96, 0 to 12 and 12 to 30 below, and then 0 to 12 and 12 to 36 on the right |
| Count and title | A disk of 1.2 at 4,67.5 4,63.5 and 4,59.5 with a text beside each, and the title at 114,76 |

The stretch took a window over the right end, and moved it by 18 to the right. Three objects had been picked for it. The grass has 114 now for 96, so has the fence, and the long size says 114. "And then" stands for what came after it.

## DXF, DWG and EMF

The program wrote these too. They're here to compare with.

| File | What is in it |
|---|---|
| all2-r12, all2-r14 | `all2`, as `.dxf` and `.dwg` for AutoCAD releases 12 and 14 |
| all2-dim.dxf | `all2` for release 12, with the dimension kept as a DIMENSION |
| all2.emf | `all2` as a Windows picture |
| school-orchard-r12, school-orchard-r14 | `school-orchard`, as `.dxf` and `.dwg` for releases 12 and 14 |
| school-orchard.emf | The same as a Windows picture |
| pal.dxf | `pal`. Shows which AutoCAD colour the program takes for each of its own |
| bezier.dxf, pspline.dxf, spoly.dxf, trimspl.dxf, breakspoly.dxf | The curves, with points that the program worked out |

What gets lost on the way: hatches, dots, pictures and symbols used as a fill, widths, units, groups, and the fill of a shape with a hole. The ellipse is only in release 14.

Colours above 40 keep their number, and AutoCAD's colour with that number is another one. So Golden is blue-green, Red is dark blue and Winesap is dark red in the DXF and DWG of `school-orchard`. The program shows them like that too when it opens them again.
