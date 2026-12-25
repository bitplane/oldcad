# PrintCADD 3-D test drawings

We drew all of these for this purpose, in PrintCADD 3-D 1.09 for DOS (July 1992), the shareware version. There are no names in them.

| Ending | What it is |
|---|---|
| `.GVF` | drawing, the only format the program saves drawings in |
| `.LYR` | the layers of the drawing with the same name. Without `LAYERS.LYR` the program shows the hidden layer of LAYERS too. OVEN and OVENLOW have three layers, all shown. The others are all the same: one layer, `No name`, shown |
| `BRACKET.SRF` | a part, for PARTS |
| `PLATE.MAC` | a macro: every key that was pressed to draw the rectangle -8,-6 to -3,-2 |
| `.HPG` | plotted by the program to a file, as HP-GL, 0.001 inch to a step |
| `.PFL` | printed by the program to a file, for an 8-pin printer. `OVENLOW.PFL` is for 24 pins |
| `screen/` | what the program shows for each drawing. `-turned` is another view of the same file, `-hidden` is `Rdrw`, `Hiddenline` and `-filled` is `Rdrw`, `Quickhide`, both with `Truesort`. SURF and SOLIDS were turned to 298.3, 333.054, 13.712 for these, which isn't saved in the files. The other endings are explained at OVEN |
| `printed/` | the plots, drawn from the `.HPG` with pen 1 to 8 as black, blue, green, cyan, red, magenta, brown and grey, and the page of the `.PFL` |

The program opened every drawing again, and its picture in `screen/` matches the file. It has no command to read a plot or a print file.

In a plot, nothing is hidden: lines behind a face are there too. All line styles come out solid, and colours above 8 use pen 8. Layers that are off are left out. VIEWS gives its first window only, and OVEN its last one, which was the active one when it was saved.

Positions are x,y,z. **x goes right, y goes up in the plan and z comes towards you**, so z is the height. They are in inches, and so is everything in the files, also in METRIC. Units are inches with 3 decimals, limits -10 to 10, grid 1, plan view, one window, line colour 14, solid, fill colour 4, pattern 0, layer 1, except where it says so.

A closed surface has a fill, an open one has only lines. "Centre" is the point that a surface is filled from.

| File | What is in it |
|---|---|
| EMPTY | nothing |
| LINES | Closed: triangle -12,-8 -8,-8 -12,-5. Rectangles -6,-8,0 to -1,-6,0 and 1,-8,0 to 6,-6,3. Slanted 8,-8,0 12,-8,0 13,-5,2. Pentagon 1,1 6,1 6,5 3,7 1,5, whose centre is its first corner, so the program doesn't fill it. **Face with a hole:** rectangle 8,1 to 13,7, hole 10,3 to 11.5,5, centre 9,2. Open: -12,1,0 -7,1,0 -7,4,2 and -11,2,0 -9,3,5, centre -10,2,1. Not ended: -12,8,0 to -5,8,0 |
| CURVES | Circle, centre -10,-6, edge -7,-6, 24 sides. Arc, centre -2,-6, edge 1,-6, 30 to 120 degrees, 16 sides. Two-point circle 3,-6,0 to 7,-6,2, 12 sides. Three-point circle 9,-6,0 13,-6,0 11,-3,1, 12 sides. Three-point arc -13,1 -10,4 -7,1, 10 sides. Ellipse, centre -1,2, corner 3,4, 20 sides. Smooth curve through 6,0,0 8,4,1 10,1,2 13,5,3, 6 chords each. Anchored curves -12,6,0 -6,6,2 -9,9,1 and, with `Altspline`, -2,6,0 1,9,2 4,6,0 |
| PIECES | **Outlines in pieces.** Fill 8. A reader has to join their ends before it fills. 1: the line -12,0 -12,-6 -4,-6 -4,0 and the arc round -8,0 from -4,0 to -12,0, 16 sides, centre -8,-3. 2: the rectangle 1,-7 to 13,7 with a doorway as its hole, which is the line 10,-1 10,-6 4,-6 4,-1 and the arc round 7,-1 from 10,-1 to 4,-1, 16 sides, centre 2,5. 3: the lines -12,4 -5,4 and -12,4 -9,8 -5,4, which start at the same end, so one has to be turned round, centre -9,6 |
| BLOCK | The L 0,0 5,0 5,2 2,2 2,3 0,3, centre 1,1, 2 thick. A peg 4,0.5,2 to 4.5,1.5,2, 3 thick. View turned 303.69, 334.341, 16.102 |
| SURF | Rectangle -13,-9 to -11,-7 pushed along 2,1,3. Rectangle -6,-9 to -4,-8 cut by the plane -6,-9,2 -4,-9,4 -6,-8,2. Circles of 8 sides round 1,-7, radius 2 at z 0 and 1 at z 3, joined. The line 6,-5 8,-5 7,-3 6,-3 turned round x 6 in 12 steps. Triangle -8,3,0 -6,3,0 -6,4,1, 6 times round the upright axis at -10,3 |
| SOLIDS | Plate -10,-6,0 to -2,-1,0, 1 thick, fill 2. Block -8,-5,1 to -4,-2,1, 3 thick, fill 4. **Plate with a hole all the way through:** 0,-6 to 8,-2, 2 thick, fill 1, hole 2,-5 to 6,-3. Its lower and upper face have two rows of points each, and the 8 side faces one |
| PENS | 15 squares of 3, corners at x -12 + 5 times (i mod 5), y -6 + 5 times (i div 5). Line colour i, fill colour 14 - i |
| PATTERNS | The same squares, line 2, fill 14 on 1, pattern i. A strip -12,-9.5 to 12,-7 with user pattern 15, which was `01 01 01 FF 10 10 10 FF` in the program's settings and isn't in the file |
| STYLES | 15 lines -10,y to 12,y+0.5, y = -7 + i, style i, colour 2 |
| LAYERS | Layer 1 "Base": -10,-6,0 to -4,-2,0. Layer 2 "Second layer": -8,-4,2 to 2,1,2. Layer 3 "Hidden", turned off: 4,4,0 9,4,0 4,8,3 |
| TEXT | Font STANDARD, 1.5 by 2: "Door 7" left at -12,6. "Gate" right at 13,6. "Pump 3" centred at 0,2,1. 1 by 1: "Shelf" from -12,-2 to -7,1. "Rail" in the box 3,-3,0 9,-3,0 10,0,2. "Left" stacked -12,-4 -12,-9 -10,-9. Font PICA: "Bolt 12" left at -3,-8 |
| DIMS | Letters and arrows .6. Rectangle -10,-6 to -5,-2 with 5" below and 4" at its right. Line 2,-6 to 8,-3 with 6" level and 6.708" along it. Pointer -6,1 -8,4 -10,4 with "Oak". Lines 3,2 to 9,2 and 3,2 to 6,7, with a pointer 6,2 6,1 that gives 59.04 Degrees |
| DUAL | Rectangle -10,-2 to -5,2 with the dimension 5" (12.7cm) at y 5 |
| VIEWS | The L of BLOCK, 2 thick, in four windows. A plan, zoom 2 round 2,1,1. B front. C right. D turned 303.69, 334.341, 16.102, in perspective: vanishing point 2,1,1, viewing distance 15, clipping distance 3 |
| AXES | Box -6,-3,0 to 4,3,0, 5 thick, turned 298.3, 333.054, 13.712. The user's axes are on its front face. A circle of 16 sides on that face, centre -1,-3,2.5, radius 2 |
| GROUP | Rectangle -12,-8 to -9,-6. Triangle -6,-8,0 -3,-8,0 -6,-5,2. Open 0,-8,0 3,-8,0 3,-6,1. Copies 4 up: the rectangle moved 1,1,2, the triangle turned 90 round z at -6,-4, the lines scaled by 2 from 0,-4 |
| DELETED | The first three of GROUP, with the rectangle and the lines deleted. They're still in the file, marked. Rectangle 6,-8 to 9,-6, changed to colour 2. Rectangle 6,-4 to 9,-2, changed to open |
| PURGED | DELETED after `File`, `Purge`. 188 old bytes are left after the end |
| MODIFY | Rectangles -12,-8 to -9,-6 with one corner moved to -8,-5,2, -6,-8 to -3,-6 with its centre moved to -3.5,-7, and 0,-8 to 3,-6 with its right side stretched by 5,1. Open -12,0 -9,0 -9,3. Not ended: 5,2 8,2 5,5, whose last line was deleted. 50 old bytes at the end |
| PARTS | The part of `BRACKET.SRF`, placed in the box -12,-8,0 -8,-8,0 -8,-5,2. Stacked -5,-8 -1,-8 -1,-5. Between 2,-8 and 6,-8. Then 3 by 2: left at -10,2, right at 10,2, centred at 0,2,1. Parts come in as open surfaces, with no link to the part's file |
| FEET | Units feet and 1/16 inch, limits -20 to 20. Rectangle -10,-6 to 5,3, in inches |
| METRIC | Units cm with one decimal, limits -10 to 10 cm. Rectangle -8,-6 to 4,3 cm |
| STILE | A practice piece: a fence with a step stile, in perspective from 200. 11 boards, 66 faces, see below |
| POST | A practice piece: the line 0,0,0 6,0,0 6,0,2 4,0,3 3.5,0,14 5,0,15 5,0,17 0,0,18.5 turned round z in 16 steps. Zoom 1.2, turned 298.3, 333.054, 13.712 |
| SOLIDS3D.HPG | SOLIDS plotted while it was turned |
| SOLIDS.PFL | SOLIDS printed in the plan. 86 bytes with a copy of the printer's settings come first |
| OVEN | A finished piece: a round brick oven with a door 13 high, in four windows. See below |
| OVENLOW | The same oven with its first door, 10 high, in one window |

In a thickened, joined or turned shape every face is a surface of its own. Turning also leaves the line at each step, as an open surface.

The letters in TEXT, DIMS and DUAL are saved as lines, so those three files hold the program's strokes for a few short words. The files don't hold the words, the font or the measured numbers.

## The boards of STILE

Each is a rectangle on the plan that was made thicker upwards. Limits -50 to 50, zoom 1.1.

| Board | From | To | Up by | Fill |
|---|---|---|---|---|
| Posts | -38,-2,0 | -34,2,0 | 48 | 6 |
| | 34,-2,0 | 38,2,0 | 48 | 6 |
| Rails, at z 16, 28 and 40 | -34,-1 | 34,1 | 5 | 14 |
| Lower step | -12,-26,12 | -2,14,12 | 2 | 2 |
| Upper step | 2,-14,24 | 12,26,24 | 2 | 2 |
| Legs of the lower step | -11,-25,0 | -3,-22,0 | 12 | 7 |
| | -11,10,0 | -3,13,0 | 12 | 7 |
| Legs of the upper step | 3,-13,0 | 11,-10,0 | 24 | 7 |
| | 3,22,0 | 11,25,0 | 24 | 7 |

## How BRACKET.SRF is stored

The same header as a drawing. At 898 are the room for each letter in words of 2 bytes, 200, and the number of letters, 2. The letters start at 902 and 1302.

- The first is the space: a closed square, -.5,-.5 to .5,.5.
- The second is the part, the L -.5,-.5 .5,-.5 .5,-.25 -.25,-.25 -.25,.5 -.5,.5. It's a closed surface, code 30, with six points: the first isn't repeated at the end, so the copies in PARTS lack their last line.

Each letter ends like a drawing, with an empty unfinished surface and a 0. In the parts that came with the program the shape itself is the unfinished surface, code 32. So a reader shouldn't leave those out.

## OVEN and OVENLOW

A round oven on a block. OVENLOW's door is 10 high, which is half of the dome's 20 inside. In OVEN the top of the doorway was moved up by 3 with `Stretch`, and the size at the door was measured again.

Limits 130, grid 1, line colour 14. x goes right, y goes to the back and z goes up. The middle of the dome's floor is 0,0,40. Both files have 168 closed surfaces, 24 open ones and the empty unfinished one, and 17 of them differ: 12 of the front and 5 of the sizes. `Stretch` moved everything in its box, through the whole depth, so in OVEN the digits of the 20" size and one end of its line are 3 higher as well. Its inch mark stayed, and lies on the 0.

| Part | Where | Fill | Layer |
|---|---|---|---|
| Base | rectangle -30,-36,0 to 30,28,0, made 40 thick | 8 | 1 |
| Front | at y -20, made 10 thick to y -30. In x,z: the line -8,42 -8,40 -18,40 -18,56 -10,66 10,66 18,56 18,40 8,40 8,42 and the arc round 0,42 from 8,42 to -8,42 in 8 steps. In OVEN the two 42s of the line are 45 and the arc is round 0,45, so its top is at 53 | 4 | 1 |
| Chimney | -7,-30 to 7,-20 with the hole -4,-27 to 4,-23, from z 66, 16 thick | 4 | 1 |
| Cap | -9,-32 to 9,-18 with the same hole, from z 82, 3 thick | 4 | 1 |
| Dome | quarter circles round 0,0,40, radius 24 and 20, in 4 steps, starting at the back. Turned round the upright line through 0,0 in 7 steps of 22.5 degrees each way | 6 | 2 and 3 |
| Top of the dome, over the door | in y,z: 0,64 -9.184,62.173 -16.971,56.971 -14.142,54.142 -7.654,58.478 0,60. Turned by one step of 22.5 degrees each way | 6 | 2 and 3 |
| Cut | one face at x 0. In y,z: 24,40 22.173,49.184 16.971,56.971 9.184,62.173 0,64 -9.184,62.173 -16.971,56.971 -14.142,54.142 -7.654,58.478 0,60 7.654,58.478 14.142,54.142 18.478,47.654 20,40 24,40 | 4 | 2 |
| Size 20" | from 0,0,40 to 0,0,60, its line at y 3 | open | 1 |
| Size of the door | from 8,-30,40 to 8,-30,50, in OVEN to 8,-30,53, its line at x 28 | open | 1 |

Layer 1 is `No name`, 2 is `Far half` (x below 0) and 3 is `Near half` (x above 0). The letters of the sizes are 3 by 3 and the arrows 1.5. They're lines, like in DIMS. The flue isn't drawn through the front.

The windows of OVEN:

| Window | View | Zoom | Projection |
|---|---|---|---|
| A, top left | plan | 1.1 | parallel |
| B, top right | front, 270 0 0 | 1.1 | parallel |
| C, bottom right | right side, 270 270 0 | 1.1 | parallel |
| D, bottom left, active | 298.3, 333.054, 13.712 | 1 | perspective: vanishing point 0,0,42, viewing distance 250, clipping distance 10 |

OVENLOW has window A only, turned like D, in parallel, with zoom 1.1.

The pictures in `screen/`: `OVEN` and `OVENLOW` are the files as they load. `OVEN-windows` is the same after `Quickhide` in window D. For the others we made one window of the whole screen, zoom 1.1 round 0,0,42, and didn't save that. `-plan`, `-front`, `-side` and `-turned` are wires. `-filled` is `Quickhide` and `-hidden` is `Hiddenline`, with `Truesort`. `-inside` is `Quickhide` from the right with layer 3 off, so the cut shows.

The prints were made with `Linehide`, `Truesort` and `Continuous`. OVEN.PFL is for the driver IB08D120, 120 dots an inch across and 72 down. OVENLOW.PFL is for IB24D180, 180 across and 216 down. **They aren't good references for hidden lines.** The program prints the drawing in parts and hides the lines for each part anew, so some lines are missing (the base in OVEN) and some are there that should be hidden (the chimney in OVENLOW). The last row of pins in OVEN.PFL came out empty, so the lowest corner of the base is missing too. The row for the last pins comes after a form feed.

There's no `.SRF` and no `.MAC` of the oven. The first is for a part, the second for keys, and neither holds a drawing.
