# PrintCADD 3-D: one of each

Small drawings that we made for testing readers, in PrintCADD 3-D 1.09 (July 1992, shareware, Birdseye Enterprises Ltd.) in DOSBox-X. They add to the set one folder up, which has drawings with many things in each. There are no names or paths in them.

Each drawing has `.GVF` (the drawing), `.LYR` (its layers), `.HPG` (plotted by the program to a file, as HP-GL) and `pictures/NAME.png` (the program's screen after a restart, with the file opened again). `-turned` is the same file seen with turns 298.3, 333.054, 13.712, and `-filled` is `Rdrw`, `Quickhide`, `Truesort` (turned too, for the 3D ones). The program has no other formats for a drawing. The print format, `.PFL`, is in the older set.

**Every file opened again.** The reader, `gvf.py`, gives the numbers below for all of them (compared by script, `notes/data-scripts/check.py`).

Unless a row says otherwise: new drawing in inches with 3 decimals, longest side 20, grid 1, plan view, one window, layer 1 `No name`, line colour 14 (yellow), solid, fill colour 4 (red), pattern 0. Positions are x,y,z, x to the right, y up the screen, z towards you, in inches. Every file ends with a surface of code 32 (not ended), empty except where the row says that the lines are in it. Codes: 30 closed, 31 open, 32 not ended, 61 deleted open.

Where pictures of two files are the same, the difference doesn't show in that view: the fills and patterns show in `-filled`, heights in `-turned`, and LAYOFF and LINEDEL are both empty screens on purpose.

## One line

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| LINE | Line -6,-4,0 to 6,4,0, ended as open (31) |  | yes |
| LINERED | The same, line colour 4 | LINE: colour | yes |
| LINEDASH | The same, line style B (F0F0). The plot is solid | LINE: style | yes |
| LINEZ | The second point at 6,4,5 | LINE: one height | yes |
| LINELOOS | The same line, not ended: it is in the 32 | LINE: not ended | yes |
| LINELAY2 | On a second layer, `Second`, which is current and shown | LINE: layer | yes |
| LAYOFF | On layer `Second`, then layer 1 made current and `Second` turned off. Nothing shows, and the plot is empty | LINELAY2: `-` in the `.LYR` (and the current layer) | yes |
| LAYNAME | Layer 1 renamed `Walls` | LINE: layer name | yes |
| LINEDEL | The line deleted with `Grup`, `Delete`. It is still in the file, code 61 | LINE: deleted | yes |

## One rectangle

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| RECT | Rectangle -6,-4 to 6,4 (30, five points, the first twice) |  | yes |
| RECTFILL | Fill colour 1 (blue) | RECT: fill | yes |
| RECTPAT | Pattern C (2) | RECT: pattern | yes |
| RECTBG | Pattern C (2) and second fill colour C (2) | RECTPAT: second colour | yes |
| RECTZ | At height 3 | RECT: height | yes |
| RECTOPEN | `Grup`, `Opensurf`: 31. It is not filled | RECT: closed or open | yes |
| RECTMOVE | `Grup`, `Move` from 0,0,0 to 2,1,0 | RECT: moved | yes |
| RECTTURN | `Grup`, `Rotate` 30 degrees, axis 0,0,0 to 0,0,1. Counter-clockwise from above | RECT: turned | yes |
| RECTTIP | `Grup`, `Rotate` 60 degrees, axis 0,0,0 to 1,0,0, so it stands up out of the plan | RECT: tipped | yes |
| RECTBIG | `Grup`, `Scale` 1.5 about 0,0,0 (the program has only one factor) | RECT: scaled | yes |
| RECTCOPY | `Grup`, `coPy` from 0,0,0 to 1,2,3. Two rectangles | RECT: copied | yes |
| RECTCOL | Drawn yellow, then `Grup`, `cHangecolr` with line colour 4 | RECT: colour, changed afterwards | yes |

## Order

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| ORDER1 | Red -6,-4 to 2,2, then blue -2,-2 to 6,4, both at height 0. `-filled` has red on top |  | yes |
| ORDER2 | The blue one first, then the red one. `-filled` has blue on top | ORDER1: order in the file | yes |

## Shapes and curves

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| TRI | Triangle -6,-4 6,-4 0,5 (30). Centre stored -1.5,-1.75 |  | yes |
| CIRCLE | `ptRadcirc`, centre 0,0, edge 5,0, 24 sides, start 0, end 360 (30, 25 points) |  | yes |
| CIRCLE8 | 8 sides | CIRCLE: sides | yes |
| ARC90 | Same centre and edge, 6 sides, start 0, end 90. Arcs are left not ended: in the 32 |  | yes |
| ARCCROSS | 8 sides, start 300, end 420: from 300 over 0 to 60 |  | yes |
| ARCWRAP | 8 sides, start 300, end 60. It does **not** go over 0 to 60: it runs 240 degrees counter-clockwise from 300, to 180 | ARCCROSS: end 60 for 420 | yes |
| ARCBACK | 6 sides, start 90, end typed as 0, which the program showed and used as 360. 270 degrees from 90 |  | yes |
| ARCREV | 6 sides, start 90, end 30. It runs 60 degrees counter-clockwise from 90, to 150 |  | yes |
| ELLIPSE | `2PtEllipse`, centre 0,0, corner 7,3, 24 sides |  | yes |
| SPLINE | `PtSpline`, 4 points, 6 chords: -8,-3 -3,3 2,-3 7,3. 19 points in the 32, every 6th a typed one |  | yes |

## Solids (3D)

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| BOX | Rectangle -4,-3 to 4,3, `Thickness` 3. Six separate closed surfaces |  | yes |
| BOXTURN | The same, view turned to 298.3, 333.054, 13.712 and saved | BOX: view (header only) | yes |
| BOXPERSP | The same turns, perspective: vanishing point 0,0, viewing distance 40, clipping distance 5 | BOXTURN: projection (header only) | yes |
| PRISM | Triangle -6,-4 0,-4 -3,2, `Extrude` from 0,0,0 to 2,1,4. Five closed surfaces |  | yes |
| FRUSTUM | Circles of 8 sides, radius 5 at height 0 and 2 at height 4, `Join`. 10 closed surfaces |  | yes |
| BALL | Half circle radius 5, 270 to 90, 8 sides, `Revolve` 12 steps of 360 degrees round the y axis. 96 closed faces and 13 open outlines |  | yes |
| TORUS | Circle centre 7,0, radius 2, 24 sides, `Revolve` 24 steps round the y axis. 601 closed surfaces: 576 faces and 25 rings (the outline keeps its kind) |  | yes |

## Text and dimensions (all saved as lines)

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| TEXT1 | `LeftJustfy` "Ab1" at -6,-2, font STANDARD, scale 2 x 2 |  | yes |
| TEXTBIG | Scale 4 x 4 | TEXT1: size | yes |
| TEXTBOLD | Font BOLD | TEXT1: font | yes |
| TEXTFAST | Font FAST | TEXT1: font | yes |
| TEXTSLNT | `bEtween` -6,-4 and 6,5, "Ab1", scale 2 x 2 | TEXT1: slant and spacing | yes |
| TEXTLONG | `Centered` at 0,0, "The quick brown fox jumps over the lazy dog 0123456789", scale .4 |  | yes |
| TEXTSYM | "#&@%?!=+/" at -10,0, scale 1.5 |  | yes |
| DIMH | `Horizontal`: line location 0,5, then points -6,-2 and 6,2. Reads 12". Letters and arrows 1. Three open surfaces |  | yes |
| DIMARROW | Arrow type H (a diamond) | DIMH: arrow type | yes |
| DIMA | `Aligned`: points -6,-2 and 6,2, then place 0,5 (it asks in this order). Reads 12.649". The dimension line ends up from -12,1 to 0,5, with slanting side lines |  | yes |

## Parts

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| PART1 | `Surf part`, BRACKET.SRF (an L, one folder up), `Box` -6,-4 2,-4 2,3. Open surface of 6 points |  | yes |
| PARTMIRR | `Box` 2,-4 -6,-4 -6,3: the corners the other way round, which mirrors it | PART1: mirrored | yes |
| PARTSLNT | `bEtween` -6,-4 and 6,5, X and Y scale 1: fitted to the 15 between the points, 1 high | PART1: turned | yes |
| PARTUNEV | `bEtween` -6,0 and 6,0, Y scale 3: 12 wide, 3 high | PART1: scaled unevenly | yes |

## Numbers and units

| File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|
| NUMBERS | Open line -7.125,-0.001,0 / 3.333,2.5,-4.75 / 0.0625,-6,12.345. The centre field is 0,-6,12 |  | yes |
| HUGE | Longest side 100000, grid 1000. Rectangle -40000,-30000 to 40000,30000 |  | yes |
| TINY | Very small: longest side .1, grid .001, rectangle -.03,-.02 to .03,.02 inches. Units code 16, whose mark is `'` with a fraction of 1: feet without decimals (we had meant to pick .0001"). A bare typed number was stored as inches. The title line reads `Winsiz=0 x 0` |  | yes |
| CMUNITS | Units cm .0001. Rectangle -15,-10 to 15,10 cm, stored in inches (5.9055, 3.937). Units code 30 |  | yes |
| MUNITS | Units m .0001. Typed -6,-4 to 6,4: **a bare number is centimetres here**, so stored 2.3622, 1.5748. Units code 35 |  | yes |

## What the program has that isn't here

- Accented letters: we had no way to type them in the emulator, and didn't try the fonts for them.
- There is no point, freehand line, hatch (patterns are the fill), line width, group, named view, light or material in the program.
- Already in the set one folder up: a face with a hole, outlines in pieces, all 15 colours, styles and patterns, a user pattern, cut at a plane, radArray, pointer and dual dimensions, stacked and boxed text, macros, printing, purge and several windows.
- `Surf`, `Cutatplane` and `radArray`, `3PtArc`, `AnchrSplin`, `3PtCirc`, `2ptCirc` have no single drawing here (they're in SURF and CURVES).
