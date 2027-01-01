# freeCAD 1 test drawings

We made all of these for this purpose, in freeCAD 1 of September 2000, for Windows. It isn't today's FreeCAD. They have only the names that the program proposes, such as `Assembly1Part1`, and no paths, dates or names of people or computers.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

`.asm` is the only format that the program writes. `MOTOR.txt`, `GARAGE1.txt` and `GARAGE2.txt` are tables that its plot window exports.

`screen/` has the program's own picture of each, taken after the file was opened again in a new session. They show X to the right and Y up, and a metre is 80 dots. The assembly's origin is at 302, 204, counted from the top left. Those of the garage are larger, see there. The long thin lines from it are 1 m, the short ones in red, green and blue are markers. An unfinished sketch isn't shown until it's selected, so `RECTSK` looks empty.

Lengths are in metres, angles in degrees, masses in kg. "The block" is a rectangle from 0.5, 0.25 to 1.75, 1, drawn on the XY plane and extruded from 0 to 0.4. Unless it's mentioned, there is one part, at the origin and not turned, with a density of 0.

## Shapes

| File | What is in it |
|---|---|
| EMPTY | An assembly with nothing in it |
| PART0 | A part without a sketch |
| SKETCH0 | A part with an empty sketch |
| RECTSK | The block's rectangle, not extruded yet |
| RECT | The block |
| RECTROT | The block, its rectangle turned by 30 about its lower left corner |
| RECTZ | The block, extruded from -0.2 to 0.5 |
| CIRCLE | A circle, centre 1, 0.8, radius 0.6, extruded from 0 to 0.4 |
| ELLIPSE | An ellipse, centre 1, 0.8, radii 0.9 and 0.4, turned by 30, extruded from 0 to 0.4 |
| PLANEXZ | The block, drawn on the plane with X right and Z down |
| PLANEYZ | The block, drawn on the plane with Y up and Z left |
| RESKETCH | `RECT`, opened again, with a second rectangle from 0.75, 0.5 to 1.25, 0.75 drawn in the same sketch. The solid is gone. Extruding this fails |

## Place, mass, gravity

| File | What is in it |
|---|---|
| MOVED | The block, its part moved to 1, 2, 3 and turned by 10, 20 and 30 about x, y and z |
| DENSITY | The block with a density of 7850. Its mass is 2943.75 |
| USERMASS | `JBASE` with typed values: centre 1, 0.5, 0.1, mass 7.5, moments 2.5, 1.5, 3.5 |
| VELOCITY | The block with a starting speed of 1, 2, 3 and turning at 10, 20, 30 degrees a second |
| GRAVITY | The block, with a gravity of 1.5, -2.5, 3.5 |
| MARKERS | The block with a marker on the assembly at 0.25, 0.75, 0, turned by 30 about z, and one on the face at z 0.4, 1.125, 0.125 from its corner, turned by 90 about x |

## Joints, motors, forces

All start from `JBASE`: the block with a density of 10, a marker on the assembly at 0, 0, 0 and one on the part at 0.6, 0.35, 0.4. The joint, motor or force goes from the first to the second.

| File | What was added |
|---|---|
| JCYL, JFIX, JPLA, JREV, JSPH, JTRA, JUNI | One joint: cylindrical, fixed, planar, revolute, spherical, translational, universal |
| KINIJ | A "KinematicIJ", which only measures |
| MTRANS | The cylindrical joint, and a motor along z, 0.25 + 0.5 · time |
| FSPRING | A spring: set tension 12, set length 0.5, stiffness 30, damping 4 |
| TSPRING | A turning spring: set torque 12, set angle 45, stiffness 30 for a degree, damping 4 for a degree a second |
| FGENERAL | A force along z, 12.5 - 3 · time |
| TGENERAL | A torque about z, 12.5 - 3 · time |
| JREVG | The revolute joint, and gravity: 0, -9.81, 0 |
| CUTPART, CUTUNDO | `JBASE` with the part cut, then with Undo |
| CUTJOINT | `JREV` with the joint cut |

## With a saved motion

| File | From | Simulation | Times saved |
|---|---|---|---|
| SWING | JREVG | dynamic, 0 to 1, output 0.1 | 11 |
| SETTLED | JREVG | quasi-static, 0 to 1, output 0.5. The block hangs straight down | 2, though the list of times has 3 |
| SLIDE | MTRANS | dynamic, 0 to 1, output 0.25 | 5 |
| SPRINGY | FSPRING | dynamic, 0 to 1, output 0.1 | 11 |
| TWIST | TGENERAL | dynamic, 0 to 1, output 0.1 | 11 |
| MOTOR | the block with a density of 7850, a revolute joint and a motor of 90 a second | dynamic, 0 to 2, output 0.1 | 21 |

`MOTOR.txt` is the height of the block's centre of mass in `MOTOR` at each time. The same heights come out of the places in the `.asm`, to 14 decimals.

## A treadle

A practice drawing of a wheel that's driven by a foot board. It answers how far the board goes up and down.

`TREADLE1` has the parts apart, as they were drawn:

| Part | Shape | Density |
|---|---|---|
| 1, wheel | Circle, centre -0.2, 1.1, radius 0.5, from 0 to 0.05 | 7000 |
| 2, rod | Rectangle 1.35 by 0.1, corner at -1.2, 0, turned by -90, from 0.05 to 0.1 | 700 |
| 3, board | Rectangle 1.05 by 0.1, corner at 2.1, -1.15, turned by 185, from 0 to 0.05 | 700 |

There are four hinges, all at z 0.05: the assembly's 0, 0 to the middle of the wheel, a point 0.25 right of the wheel's middle to the top of the rod, the bottom of the rod to the board 0.65 from its end, and the assembly's 0.9, -1.2 to the board 0.05 from its end. The rod's two holes are 1.25 apart. A motor turns the wheel once a second.

| File | What |
|---|---|
| TREADLE2 | `TREADLE1` after a simulation, 0 to 1, output 0.05. 21 times. The parts have come together. The low corner of the board's free end moves between -1.58 and -0.80 |
| PLAYED | `TREADLE2`, played and stopped at the 7th picture before saving |

`screen/TREADLE2-7.png` and `-17.png` are the 7th and 17th picture of the animation.

## A garage door

The drawing from our film. A door in one piece hangs on two arms and swings out before it goes up. A car stands 1.3 in front of it. With the first arms the door hits the car, with the second it clears it. The question for a reader is how far the door comes out, and at which saved time.

X goes into the garage, Y up, Z towards you. 0, 0, 0 is the lower outer corner of the shut door, and also the door's own origin. Every part has one shape, a density of 500, and isn't turned as drawn.

| Part | Shape, corner and size in X and Y | Z |
|---|---|---|
| 1, door | Rectangle 0, 0, 0.05 by 2.13 | -2.44 to 0 |
| 2, lower arm | Rectangle -1, 0.4, 0.06 by 1.31 | 0 to 0.02 |
| 3, upper arm | Rectangle 0.6, 0.9, 0.06 by 1.175 | 0.04 to 0.06 |
| 4, side wall | Rectangle 0, 0, 2.4 by 2.44 | 0.1 to 0.2 |
| 5, board over the door | Rectangle 0, 2.18, 0.05 by 0.26 | -2.44 to 0 |
| 6, ground | Rectangle -5.6, -0.05, 8 by 0.05 | -2.6 to 0.2 |
| 7, car | Rectangle -5.5, 0.3, 4.2 by 0.6 | -2.1 to -0.4 |
| 8, top of the car | Rectangle -4.9, 0.9, 2.4 by 0.55 | -2.1 to -0.4 |
| 9, front wheel | Circle, centre -2.15, 0.3, radius 0.3 | -0.6 to -0.4 |
| 10, back wheel | Circle, centre -4.65, 0.3, radius 0.3 | -0.6 to -0.4 |

Markers, none of them turned, in the coordinates of their part. All have Z 0.

| Marker | X, Y | Used for |
|---|---|---|
| Part 1, 1 | 0, 0 | the corner that's plotted |
| Part 1, 2 | 0.025, 0.45 | joint 2 |
| Part 1, 3 | 0.025, 1.85 | joint 3 |
| Part 2, 1 | -0.97, 0.43 | joint 2 |
| Part 2, 2 | -0.97, 1.68. In `GARAGE2` -0.97, 1.23 | joint 1 |
| Part 3, 1 | 0.63, 0.93 | joint 4 |
| Part 3, 2 | 0.63, 2.045 | joint 3 |
| Assembly, 1 | 0.025, 1.7. In `GARAGE2` 0.025, 1.25 | joint 1 |
| Assembly, 2 | 0.85, 1.1 | joint 4 |

All four joints are revolute. The motor is on joint 1, 0 + 30 · time, in degrees. From hinge to hinge the upper arm is 1.115, the lower one 1.25 and in `GARAGE2` 0.8.

| File | What is in it |
|---|---|
| GARAGE0 | The parts apart, as they were drawn. No motion saved. The file has no gravity in it, and the program then takes -9.81 along y |
| GARAGE1 | First try. Gravity 0, dynamic, 0 to 3.5, output 0.0333. 106 times |
| GARAGE2 | Second try, with two markers moved. 0 to 6, output 0.0333. 181 times |

`GARAGE1.txt` and `GARAGE2.txt` hold the place of the door's corner at each time: `rOfO1` is X, `rOfO2` is Y. The program's numbers, rounded:

| Picture | Time | X | Y | Door's angle | |
|---|---|---|---|---|---|
| `GARAGE1`, 1 | 0 | 0 | 0 | 0 | shut |
| 53 | 1.7316 | -1.3044 | 0.6397 | | the first past the car's front, which is at -1.3 |
| 93 | 3.0636 | **-1.6722** | 1.6919 | -80.5 | farthest out |
| 106 | 3.4965 | -1.6329 | 2.0474 | -90.1 | the last |
| `GARAGE2`, 1 | 0 | 0 | 0 | 0 | shut |
| 18 | 0.5661 | -0.3123 | 0.0463 | | the top of the door is nearest to the board, 0.039 |
| 99 | 3.2634 | **-1.1583** | 1.1357 | -57.0 | farthest out |
| 181 | 5.9940 | -0.4276 | 2.0728 | -89.7 | the last |

We worked out the same path with circles. At no saved time is the corner more than 0.00002 away from ours. Farthest out is 1.6723 and 1.1583 there. The shut door in the files is off by about that much too, since the program puts the parts together to within a tolerance.

The pictures in `screen/` are named after the file and the number of the picture. In these a metre is 152.3 dots, and the origin is at 968, 463.
