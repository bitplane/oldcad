# freeCAD 1 test drawings

We made all of these for this purpose, in freeCAD 1 of September 2000, for Windows. It isn't today's FreeCAD. They have only the names that the program proposes, such as `Assembly1Part1`, and no paths, dates or names of people or computers.

`.asm` is the only format that the program writes. `MOTOR.txt` is the table that its plot window exports.

`screen/` has the program's own picture of each, taken after the file was opened again in a new session. They show X to the right and Y up, and a metre is 80 dots. The assembly's origin is at 302, 204, counted from the top left. The long thin lines from it are 1 m, the short ones in red, green and blue are markers. An unfinished sketch isn't shown until it's selected, so `RECTSK` looks empty.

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
