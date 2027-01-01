# freeCAD 1 test drawings, second set

Made in freeCAD 1 of September 2000 for Windows, by Aik-Siong Koh. **It isn't today's FreeCAD.** Each drawing was made by a script that
works the program's menus and types the numbers, and each was then opened again in a new session and photographed (`pictures/`).
They add to the first set (`RECT`, `JBASE`, `SWING` and so on), and many are a pair of one of those.

`.asm` is the only format that the program saves. The `.txt` files are tables exported from its plot window. There is no DXF, plot file or picture export.

Lengths are in metres, angles in degrees (the file has radians), masses in kg. "The block" is a rectangle from 0.5, 0.25 to 1.75, 1 on the XY plane,
extruded from 0 to 0.4. Names are the ones that the program proposes unless given. `RECT`, `CIRCLE`, `ELLIPSE`, `JBASE`, `JREV` and so on, without a
link, are files of the first set.

The pictures show X to the right and Y up. A metre is 80 dots and the origin is at 310, 253 from the top left, except in `BIG`, `TINY` and `MIXED`,
which are zoomed. Density, mass, gravity and starting speed aren't drawn, so many pictures look like `RECT`. In `MIXED` the wheel has fallen
4.9 m, it's the small circle low in the picture.

## Shapes and numbers

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| RECTNEG | The block moved into negative numbers: corner -2.5, -1.5 | RECT: corner | yes |
| RECTFRAC | Corner 0.123456789, 0.000123, size 1.000001 by 0.333333333333, height 0 to 0.142857142857 | RECT: all numbers not whole | yes |
| ZDOWN | The block extruded from 0 to -0.4. Its volume is stored as -0.375 | RECT: end height | yes |
| ZDOWNDENS | `ZDOWN` with a density of 1000 | ZDOWN: density | yes |
| ZREV | The block extruded from 0.4 to 0. Volume -0.375 | RECT: start and end swapped | yes |
| BIG | Rectangle 300 by 150, corner -150, -75, extruded from 0 to 100. The picture is zoomed out 6 times | RECT: size | yes |
| TINY | Rectangle 0.001 by 0.002, corner 0, 0, extruded from 0 to 0.0005. The picture is zoomed in on it | RECT: size | yes |
| RECTMIRR | Width typed as -1.25 at corner 0.5, 0.25. Volume -0.375 | RECT: sign of the width | yes |
| RECTTURN | The block with its rectangle turned by -150 about its corner | RECT: turn (RECTROT of the first set has 30) | yes |
| RECTDRAG | The block drawn by dragging only, without the dialog. The same numbers come out | RECT: how it was made | yes |
| CIRCLE0 | Circle, centre 0, 0, radius 0.6, 0 to 0.4 | CIRCLE: centre | yes |
| CIRCLER | Circle, centre 1, 0.8, radius 0.3, 0 to 0.4 | CIRCLE: radius | yes |
| ELLIPSE0 | Ellipse, centre 1, 0.8, radii 0.9 and 0.4, not turned, 0 to 0.4 | ELLIPSE: turn | yes |
| CIRCLEXZ | Circle, 1, 0.8, radius 0.6, on the plane X right Z down | CIRCLE: plane | yes |
| ELLIPSEYZ | Ellipse, 1, 0.8, radii 0.9 and 0.4, turned by 30, on the plane Y up Z left | ELLIPSE: plane | yes |

## Places and starting speeds

All are `RECT` of the first set, opened, with one change to its part.

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| MOVEX | Part at 1, 0, 0 | RECT: x | yes |
| MOVENEG | Part at -1.5, -0.75, -2 | MOVEX: place | yes |
| ROTX | Part turned by 30 about x | RECT | yes |
| ROTY | Turned by 30 about y | ROTX: axis | yes |
| ROTZ | Turned by 30 about z | ROTX: axis | yes |
| ROTBIG | Typed 180, -90, 270. The file has the matrix, which reads back as -90, -90, 0 | ROTZ: angles | yes |
| DIRPOS | Typed by direction: origin 1, 0.5, 0.25, z axis along 1, 1, 0, a vector in the xz plane 0, 0, 1 | MOVEX: the other dialog | yes |
| VELLIN | Starting speed 1, 2, 3, not turning | VELOCITY of the first set has both | yes |
| VELANG | Turning at 10, 20, 30 degrees a second, not moving | VELLIN | yes |
| VELNEG | Speed -1.25, 0, 0, turning at -720 about z | VELLIN: signs and size | yes |

## Names and several parts

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| ACCENT | Assembly `Grue à flèche €`, part `Bärenarm öse ß`, the block | RECT: names | yes |
| LONGNAME | Assembly name of 127 letters (`L`, then `ongname` 18 times), part name of 121 (`P`, then `art` 40 times) | ACCENT: length | yes |
| NAMES | Everything named: assembly `Crane`, part `Boom`, markers `Pivot` (assembly, 0, 0, 0) and `Lug` (part, on the corner 0.5, 0.25, 0.4), revolute joint `Hinge`, motor `Winch` 0 + 90 · time | RECT, then names | yes |
| TWOPARTS | The block, and a circle at -1, 0.5, radius 0.4, 0 to 0.2, as a second part | RECT: one more part | yes |
| SAMETWICE | Two blocks in exactly the same place. The picture looks like `RECT`, as it should | TWOPARTS | yes |
| PLANES3 | One part on each plane: the block; rectangle -1.75, 0.25, 0.75 by 0.5, 0 to 0.2, on X right Z down; circle -1, -1, radius 0.4, 0 to 0.3, on Y up Z left | PLANEXZ, PLANEYZ | yes |
| MANY | 20 parts in 5 columns (i = 0 to 4) and 4 rows (j = 0 to 3): at x = -3 + 0.75 i, y = -1.5 + 0.5 j, a rectangle 0.5 by 0.3 turned by 3 (i + j), or where i + j is 4 or 9 a circle of radius 0.15 at x + 0.2, y + 0.15. All from 0 to 0.1 + 0.05 i | a large file | yes |

## Markers

Marker places are in the coordinates of what they sit on.

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| MARKPOS | A marker on the assembly at 0.25, 0.75, 0, beside the block | RECT: one marker | yes |
| MARKX | The same, turned by 90 about x | MARKPOS: turn | yes |
| MARKY | The same, turned by 45 about y | MARKPOS: turn | yes |
| MARKNEG | At -1, -0.5, 0.25, turned by -135 about z | MARKPOS: place and turn | yes |
| MARKSIDE | A marker on the block's side face y = 1. It lands on the corner 0.5, 1, 0, turned with the face | MARKPOS: on a part | yes |
| MARKCIRC | A marker on the top face of `CIRCLE`. It lands in the middle, 1, 0.8, 0.4 | MARKSIDE: round face | yes |
| MARKMANY | Six markers on the assembly at x = -1, -0.5 … 1.5, y = -1, turned by 0, 15 … 75 about z | MARKPOS: number | yes |
| MARKCUT | `JBASE` with the part's marker cut | JBASE: one marker less | yes |

## Joints, motors, forces

The first group starts from `JBASE` of the first set, like its joints.

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| JREVREV | Revolute joint dragged from the part's marker to the assembly's | JREV: the order of the two markers | yes |
| TWOMARK | The block and a second part, rectangle -1.5, 0.25, 1 by 0.5, 0 to 0.4, with one marker on each, at 0.625, 0.625, 0.4 and -0.625, 0.5, 0.4 | base for the next two | yes |
| J2PARTS | `TWOMARK` with a revolute joint between the two parts | TWOMARK: joint | yes |
| SPRING2P | `TWOMARK` with a spring between the parts: force 0, length 1, stiffness 100, damping 0 | TWOMARK: spring | yes |
| CHAIN | Two bars 1 by 0.25 by 0.1, corners 0.25, -0.125 and 1.75, -0.125, density 100. Marker on the assembly at 0, 0, 0, two on bar 1 (0.375 and 1.125, 0, 0.1), one on bar 2 (1.875, 0, 0.1), two revolute joints | a double pendulum | yes |
| MROT30 | `JREV` with a turning motor: constant 30, slope 0 | JREV: motor | yes |
| MROTSL | Constant 30, slope 90 | MROT30: slope | yes |
| MROTNEG | Constant 0, slope -90 | MROTSL: signs | yes |
| MTRA | `JTRA` with a sliding motor: 0.1 + 0.2 · time | JTRA: motor | yes |
| FSPRING60 | Spring: set tension 12, set length 0.5, stiffness 60, damping 4 | FSPRING: stiffness | yes |
| FSPRREV | The spring of `FSPRING`, dragged the other way round | FSPRING: order of the markers | yes |
| TSPRNEG | Turning spring: torque -12, angle -45, stiffness 30, damping 4 | TSPRING: signs | yes |
| FGENC | Force along z, -7, slope 0 | FGENERAL: values | yes |

## Mass and gravity

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| CIRCDENS | `CIRCLE` with a density of 1000 | CIRCLE: density | yes |
| ELLDENS | `ELLIPSE` with a density of 1000. The same mass, since the radii have the same product | CIRCDENS: shape | yes |
| DENS15 | The block with a density of 1.5 | DENSITY of the first set: value | yes |
| MASSROT | Typed mass: centre 1, 0.5, 0.2, z axis along 1, 1, 0, vector 0, 0, 1, mass 3, moments 1, 2, 3 | USERMASS: turned axes | yes |
| GRAVZERO | The block with gravity typed as 0, 0, 0 | RECT: gravity object | yes |
| GRAVDEF | The block with the gravity dialog closed by OK: 0, -9.81, 0 | GRAVZERO: value | yes |

## With a saved motion

Dynamic unless said. Each `.txt` of the same name is the plot window's export: time, then X, Y, Z of one point.

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| FREEFALL | The block, density 10, starting speed 2, 3, 0, turning at 90, 0 to 1, output 0.1. `.txt`: centre of mass | nothing holds it: a thrown body | yes |
| DOUBLE | `CHAIN`, 0 to 1, output 0.05. `.txt`: bar 1, centre of mass | CHAIN: run | yes |
| SWING25 | `JREVG`, 0 to 1, output 0.25. `.txt`: centre of mass | SWING: output step | yes |
| SWINGLATE | `JREVG`, 0.5 to 1.5, output 0.25 | SWING25: start time | yes |
| SWINGTOL | `JREVG`, 0 to 1, output 0.25, tolerance 0.001 | SWING25: tolerance | yes |
| SWINGCUR | `SWING`, run again from its current state, 0 to 0.5, output 0.25 | SWING: a second run | yes |
| SPRQUASI | `FSPRING`, quasi-static, 0 to 1, output 0.5 | SPRINGY: kind of run | yes |
| MOTSIM | `MROTSL`, 0 to 1, output 0.25. `.txt`: centre of mass | MROTSL: run | yes |
| MTRASIM | `MTRA`, 0 to 1, output 0.25. `.txt`: centre of mass | MTRA: run | yes |
| ANIM | `SWING` with the animation set to pictures 3 to 8, speed 5, backward, and stepped twice | SWING: animation settings | yes |
| MIXED | Assembly `Mixed`: bar `Arm` (density 100) on a revolute joint with a motor of 90 a second, a spring (length 0.5, stiffness 200, damping 10) from its end to the oval `Bob` (centre 1, -1, radii 0.5 and 0.25, -0.1 to 0.1, density 200), and a circle `Wheel` (2, 0.5, radius 0.3, 0 to 0.2, density 50) that only falls. 0 to 1, output 0.1 | a bit of everything | yes |

## What isn't here

- Points, lines, arcs, polylines, splines, text, dimensions, hatches, colours, line styles, layers, symbols, groups, materials, lights and views: the program has none of them. A part is a straight block, cylinder or oval.
- Holes and cuts: the menus have no way to make one (`isCut` is always false).
- Two shapes in one part: extruding them fails. `RESKETCH` of the first set shows such a sketch without a solid.
- An extrusion of no height (from 0.2 to 0.2): System Error, "Inappropriate to normalize zero vector".
- A rectangle of 1000 by 500: System Error, "a primitive has failed", when it's drawn at the first zoom. `BIG` is 300 by 150.
- Kinematic > Motion > General: System Error.
- Empty names, and names of several lines: not tried.
- `.prt` files for single parts: no menu writes them.

## Checks

The reader (`../../notes/freecad1.py`) reads every file to the last byte. Its numbers agree with the typed ones in 285 comparisons. The five `.txt`
tables agree with the places worked out from their `.asm` to 5e-14, and `FREEFALL` follows the formula for a thrown body to 2e-10 m.
The scripts that made the drawings are in `../../notes/draw/`.
