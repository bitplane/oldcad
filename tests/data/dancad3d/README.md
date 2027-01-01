# DANCAD3D test drawings

We drew all of these for this purpose, in DANCAD3D 2.5G for DOS (its start screen says "for release February 1991"). There are no names in them. The binary files have some leftovers of the program's memory in their first 128 bytes, such as parts of their own file name.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

| Ending | What it is |
|---|---|
| `.3d` | 3D-Quick, the program's usual format |
| `-real.3d` | Real-3D, the format of its older versions. The program gives it the same ending, `.3d` |
| `NAME001.3de` ... `NAMEset.3de` | an element set: one 3D-Quick file for each element, and the centres in `set` |
| `.asc` | text |
| `.2d` | 2D-Real, flattened. In 1/240 inch, so 240 times our numbers, except `lines-1` and `views-1`, which were saved at scale 1 |
| `.mac` | our macro, which makes the drawing and saves it. `swing.mac` makes the moving gate |
| `.dxf`, `.hpg`, `.ps`, `.bas`, `.pas`, `.dnp` | plotted by the program to a file: DXF, HP-GL, PostScript, BASIC, Pascal and DANPLOT. Seen from the front, 1 unit to the inch |
| `.pcl` | printed by the program for a LaserJet Plus, 150 dots an inch |
| `swing.1` ... `swing.10` | four of the ten animation frames that `swing.mac` saved: 640 by 350, one bit for each dot, no head |
| `colour-lost.6` | a frame of `views` that was saved from a picture in colour. The green and red lines are missing |
| `screen/` | the drawings opened again in the program's drawing editor, seen from the front. `-oblique` and the other endings are its other views. `-colour` is its preview |
| `printed/` | the `.pcl` pages, made smaller |

| `gshut`, `guphi`, `gdown` | the gate from our film, see the end. Here `.2d` is the front and `-side.2d` the side, both at scale 1. `-side.dxf` is the side at scale 60 |
| `open.mac`, `gates.mac` | `open.mac` is the macro typed in the film, which opens the gate. `gates.mac` made the three positions. They read the set `gshut` under its first name, `3D\GATE.3DE` |
| `open.1`, `open.10`, `open.19` | three of the 19 animation frames from `open.mac`: 0, 45 and 90 degrees open |

The program opened every `.3d`, `.asc`, `.2d` and `.3de` again and had the same numbers. It has no command to read the plotter files.

Positions are x,y,z in inches. **x goes right, y goes down and z comes towards you.** The macros say exactly the same as the table. Lines are colour 1, width 1 and solid, except where it says so.

| File | What is in it |
|---|---|
| empty | Nothing |
| lines | One element. 0,0,0 to 2,0,0. 0,0,0 to 0,1,0. 0,0,0 to 0,0,0.5. Two joined: -2.5,-1.25,0.25 -1.5,-0.5,1 -1.25,0.75,-0.375. A line of no length at 1,0.5,0 |
| curves | Five elements. 24 sides, radius 0.75, centre -1.5,-0.5,0, colour 4. 5 of 24 sides, so 75 degrees, radius 1, centre 0.5,-0.25,0.5, colour 4. 5 sides, radius 0.5, centre 1.75,0.75,0, colour 2. A rough line -2,1,0 -1.5,0.7,0 -1,1.2,0 -0.25,0.8,0.4, and the smooth one that the program made from it, 12 lines |
| styles | 11 lines from -2,y,0, with y from -1.25 to 1.25 in steps of 0.25. They end at x 1, 1.1 ... 2 and z 0, 0.1 ... 1. Colour, width, end shape, style: 1 1 0 0. 2 1 0 0. 3 4 16 25. 4 5 1 58. 5 2 18 251. -6 9 3 9. 0 1 20 18. 127 2 0 11. -127 0 16 129. 4 20 16 0. 4 20 0 0. Colour 0 isn't drawn |
| pens | Five lines from -2,y,0 with y -1.25, -0.75 ... 0.75, to x 1, 1.25 ... 2, y 0.25 further down, z 0.25. Colour, width, end shape, style: 1 1 0 0. 2 2 0 0. 3 1 0 58. 4 3 0 59. 5 1 0 57. The program plots dashes and thick lines as many short ones |
| elems | Three elements. A triangle -2,-1,0 -1,-1,0 -1.5,-0.25,0 in colour 4, with its centre at -2,-1,0. Two lines 0,-1,0 1,-1,0 1,-0.5,0.25 in colour 2, centre 0.125,-0.5,0.25. A line 0,0.5,0 to 0.25,1.25,0.75, centre 0,0,0 |
| text | "Gate 7" from -2,-1,0, letters 0.25 high and 0.25 long. "Post B" from -2,0,0, 0.25 and 0.5, turned 30 degrees about z. "Rail" from 0.5,-1,0, 0.5 and 0.25, turned 60 degrees about y, slanted 0.25. "Slot 4" with its middle at 0.5,1,0.5, 0.125 and 0.125, spaced evenly. Every letter is short lines |
| solids | Four elements. A closed shape -2,-1 -1.25,-1 -1.25,-0.5 -1.625,-0.25 -2,-0.5, thickened to z 0.4. The profile 0.2,-0.5 0.5,-0.5 0.3,0 0.6,0.4 0.2,0.4 turned about the y axis in 12 steps, and moved 0.5 up. The first three points of it turned through 4 steps of 12, and moved 1.5 to the right. An angle -2,0.5 -1,0.5 -1,1, sloped so that x is less by half of y. The program repeats some of the lines |
| copies | Seven elements. An L, 0,0 1,0 1,0.25 0.25,0.25 0.25,0.75 0,0.75, and six copies: moved 1.25 to the right. Turned 30 degrees about z, moved to -2,0,0. Turned 40 about y, moved to 0,-1.25,0. Turned 25 about x, moved to -2,-1.25,0. Stretched 1.5 by 0.5, moved to 1,-1.25,0. Flipped left to right, moved to 1.25,1.25,0.5 |
| views | Three elements. A box -1.5,-0.5,0 to 0.5,0.5,0.75. A gable -1.5,-0.5,0.75 -1.5,-1.25,0.375 -1.5,-0.5,0 in colour 4. A line 0.5,0.5,0.75 to 1,0.5,0.75 in colour 2 |
| vx30, vy30, vz30 | `views`, turned 30 degrees about one axis |
| vall | `views`, turned 20 about x, -35 about y and 10 about z |
| vpern4, vperp4 | `views` from the front, in perspective with a distance of -4 and of 4. They're the same |
| vpers | `views`, turned like `vall`, distance -4, shifted by 0.5,0.25 |
| turned | `views` plotted and printed, turned like `vall`, distance -4 |
| dimen | Drawn by hand. Lines -1.5,-0.5 0.25,-0.5 0.25,0.75. A dimension from -1.5,-1 to 0.25,-1, which says 1.750 |
| gate1 | A practice drawing, in feet. Two posts, -0.75,-5.5,-0.25 to -0.25,0,0.25 and 10.25,-5.5,-0.25 to 10.75,0,0.25. The ground 0,0 high at z 0 and 1.5 higher at z -11, from x -2 to 13. A gate from 0,-4.5 to 10,-0.5 with three rails, at y -3.5, -2.5 and -1.5, and a brace 0,-0.5 to 10,-4.5. Its centre is the hinge, 0,0,0. `swing` opens it by 10 degrees for each frame, and it runs into the bank |

## The gate from the film

`gshut`, `guphi` and `gdown` are one drawing with the gate in three positions. The numbers are **feet**, not inches. All lines have width 1 and are solid. It was drawn with the keyboard while filming, and the program saved it.

| Element | What it is | Colour | Centre |
|---|---|---|---|
| 1 | The ground: -4,1.5,11 14,1.5,11 14,-1.5,-11 -4,-1.5,-11 and back, then a line -4,0,0 to 14,0,0. So it rises 1.5 in 11 | 10 | 0,0,0 |
| 2 | The hinge post, a box -0.75,-5.5,-0.25 to -0.25,2.5,0.25. It's 8 long | 14 | -0.25,2.5,0.25 |
| 3 | The other post, a copy of it 11 to the right: 10.25,-5.5,-0.25 to 10.75,2.5,0.25 | 14 | 10.75,2.5,0.25 |
| 4 | The gate, 8 lines. Shut: 0,-4.5 to 10,-0.5, rails at y -3.5, -2.5 and -1.5, and a brace 0,-0.5 to 10,-4.5, all at z 0.25 | 15 | the hinge, see below |
| 5 | The fence on the left, from x -0.75 to -4, z 0, at y -4.5, -3 and -1.5 | 14 | -0.75,0,0 |
| 6 | The fence on the right, a copy, from x 10.75 to 14 | 14 | 14,0,0 |
| 7 | Two hinge pins, from x -0.25 to 0, z 0.25, at y -4.25 and -0.75 | 12 | -0.25,0,0.25 |
| 8 | A dimension from -0.25,-6.5,0 to 10.25,-6.5,0. It says 10.5, in letters 0.9 high, with 0.6 from one to the next. 36 lines | 11 | 5,-6.5,0 |

| Files | The gate | Hinge | Lines | Elements |
|---|---|---|---|---|
| gshut | shut | 0,0,0.25 | 81 | 8 |
| guphi | turned 90 degrees about y, so x is 0 and z goes from 0 to -10. Its far bottom corner, 0,-0.5,-10, is 0.864 under the ground, which is at y -1.364 there | 0,0,0 | 43 | 6, without the pins and the dimension |
| gdown | turned -90 degrees, so x is 0 and z goes from 0.25 to 10.25. Its far bottom corner, 0,-0.5,10.25, is 1.898 above the ground, which is at y 1.398 there | 0,0,0.25 | 81 | 8 |

With the hinge at 0,0,0, the gate meets the ground when it's 21.51 degrees open.

In the DXFs, the DXF's x is 960 - 60z and its y is 960 - 60y, in whole numbers.
