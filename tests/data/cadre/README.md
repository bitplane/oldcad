# Frames from CADRE 1.02 for Windows 3.1

All made for these tests, by typing the numbers into the program. They are made up to show what the program does. None of them is a design, so don't build anything from them.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

- `*.FEM`: the models, as the program saved them. All of them were opened in it again.
- `*.DTA`: what the program calculated for each: how far the joints move, or how the frame vibrates.
- `*.SIC`: a file that the program makes for itself before it works out a vibration.
- `*.TXT`: reports, printed to a file.
- `screen/*.png`: the frames on the program's screen. `NAME.png` is the plain frame and `NAME-bent.png` the bent one, at the program's own setting of 10. That is a size in the picture and not a multiple: `GANTRY1` moves 14 times as far as `GANTRY2` and looks the same. `NAME-turned.png` is the plain frame turned a little to the side, for models with depth. For the fan arm, `NAME-bent.png` is the slowest swing and `NAME-bent2.png` the next one, with the number on the panel.

Lengths are in mm, forces in N and masses in tonnes, unless the table says otherwise. X runs to the right on the screen and Y up. Nothing in the file says so: it's what the program shows first, and what our loads assume. A frame has nodes (joints) and beams between two of them. A third node, often far away, shows which way a beam is turned: the beam's own y axis points to its side. These third nodes are at the end of the list and are marked with a 1.

The "steel bar" is 40 mm wide and 60 mm high. AE is 5.04E8, EIy 6.72E10, EIz 1.512E11 and JG 6.096E10. EIz is for bending in the plane of the third node.

The movements in the table are the program's. A separate frame program written for this gave the same ones, to about one part in ten million.

| File | What is in it | What comes out |
|---|---|---|
| `CANTI` | The bar lying along X, 1200 long, in 4 beams. Fixed at node 1, 100 N down at node 5. Third node 99 at 0, 1000 | node 5 goes down 0.380952, the same as by the formula PL³ / 3EI |
| `SIMPLE` | The bar on two supports, 2000 long, with 500 N down in the middle | the middle goes down 0.551146, the same as PL³ / 48EI |
| `UNIFORM` | The bar on two supports, 2000 long, in 8 beams, with 1 N per mm shared out over the nodes: 250 N each and 125 at the ends | the middle goes down 1.36064. The formula for an even load gives 1.37787 |
| `TRIANGLE` | Three pinned rods: node 1 at 0, 0, node 2 at 4000, 0, node 3 at 1000, 2000. Node 1 is held, node 2 can slide in X. 3000 N to the right and 10000 down at node 3 | node 2 slides 0.228571 to the right |
| `BRIDGE` | A truss with pinned joints and a lopsided top. Bottom nodes 1 to 6, every 2000 from 0 to 10000. Top nodes 7 at 2000, 1500, 8 at 4000, 2200, 9 at 6000, 2000 and 10 at 8000, 1200. Loads of 10000, 10000, 15000 and 20000 down at nodes 2 to 5 | node 4 goes down 2.10836 |
| `SPACE` | A table in three dimensions with four unequal legs. Below | node 7 goes 7.95621 in Z |
| `TURNED` | Four equal bars along X, 1000 long, at Z 0, 500, 1000 and 1500, with 300 N down at the free end. They differ only in the third node. Below | 0.6614, 1.4881, 0.8681 and 0.8681 down |
| `PINS` | Five bars along X, 1000 long, at Z 0 to 2000, each with a pin somewhere else. Below | |
| `HALFPIN` | Four bars with joints that are partly stiff. Below | |
| `TAPER` | One tapered beam, 1000 long, fixed at the thick end. AE 8E8, EIy 4E11, EIz 2E11 and JG 1E11 there, and a quarter of each at the other end. 1000 N along X, -500 along Y, 300 along Z and a twist of 20000 about X at the end | the end goes down 1.0690 |
| `SETTLE` | The bar on three supports at 0, 1000 and 2000, with a free end at 2600. No load. The first support is turned by 0.002 radians, the second sinks by 5 | the free end goes up 5.31429 |
| `LOADS6` | A bar that runs 800 along X, then 600 up, then 400 along Z, fixed at the start. All six kinds of load at the end: 110, -220, 330 and turning by -44000, 55000, 66000. The third node of the last beam is node 1, a joint of the frame itself | the end moves 1.24683, -2.31846, 2.37919 |
| `INCHES` | An aluminum bar of 1 x 0.5 in, in pounds and inches: 20 in along X with a strut from 10, 0 down to 0, -12. 25 lb down at the end | the end goes down 0.0285398 in |
| `IDENTS` | An arch with node numbers 1, 1.5, 7, 12.25 and 20, typed out of order. The third node is number 0.5. 900 N down at node 7 | the program sorts the nodes by number |
| `ONEMASS` | The bar, 1200 long, fixed at one end, with 0.05 t on the other that can only move in Y | 11.5319 cycles per second, the same as by the formula |
| `VIBRATE` | The bar, 1000 long, in 10 beams and fixed at one end, with its own mass shared out over the nodes. They can move in Y and Z | 33.268 sideways and 49.902 up and down. The formula for an even bar gives 50.13 for the second |
| `VIBFREE.DTA` | Results only: `VIBRATE` without its support, floating freely | 233.628 and 350.443 |
| `OFFSETM` | The bar, 800 along X and then 600 along Z, fixed at the start. 0.08 t at node 3, with its centre at 950, -120, 680 instead of the node's 800, 0, 600, and moments of inertia of 300, 500 and 900. 0.02 t at node 2 | 5.42688 and 5.74087 |
| `GANTRY1` | A gantry for lifting an engine: a beam of 2400 at a height of 2200, on two pairs of legs that stand 1200 apart. All of it in square steel tube, 40 x 40 x 3. 3500 N in the middle. The feet at one end can slide in X | the middle goes down 48.2532: too weak |
| `GANTRY2` | The same with a beam of 50 x 100 x 4 | the middle goes down 3.43472 |
| `EDITED` | `GANTRY2` changed in the program's screen editor: the beam split at a new node 100, which was then pulled down to 595.3307, 1570.545, a new beam from node 1 to 6, a loose node 101, and another EIz for the beam | the largest movement is 6.52334 |
| `ROOF1` | A roof of 6000 wide and 2000 high: two rafters of 50 x 125 and a tie of 50 x 100, in softwood. 2700 N down at nodes 2, 3 and 4 | the tie goes down 14.9207, the middle of the rafters 10.9874 |
| `ROOF2` | The same with four webs of 50 x 75, pinned at their ends | the largest movement is 1.41445 |
| `FANSAG` | A steel arm that sticks 500 out from a wall, with 294 N down at its end. Below | the end goes down 0.218204, the same as by PL³ / 3EI |
| `FANARM` | The same arm with a fan of 0.03 t on its end, free to swing. Below | 24.38345 sideways, 33.72884 up and down |
| `BRACE1` | The same with one brace straight below | 25.46672 sideways, 153.0085 up and down |
| `BRACE2` | The same with two braces, one to each side | 154.7842 sideways, 175.8305 up and down |

## `SPACE`

| Node | X | Y | Z | |
|---|---|---|---|---|
| 1, 2, 4 | 0, 3000, 0 | 0 | 0, 0, 1500 | feet, fixed |
| 3 | 3500 | 0 | 2000 | foot, a hinge |
| 5 | 0 | 2500 | 0 | top of leg 1 |
| 6 | 3000 | 2000 | 0 | top of leg 2, with 500 along X and -2000 along Y |
| 7 | 3500 | 1800 | 2000 | top of leg 3, with -1000 along Y and 700 along Z |
| 8 | 0 | 2200 | 1500 | top of leg 4 |
| 90, 91 | 10000, 0 | 0, 10000 | 0 | third nodes |

The third node of leg 3 is node 1. No two legs are alike, so a mirrored or turned picture shows.

## `TURNED`

The third nodes, as seen from the bar they belong to: 91 straight up in Y, 92 along Z, 93 up but leaning 30 degrees towards +Z, 94 up but leaning 30 degrees towards -Z. The ends of the last two also move sideways, by +0.3580 and -0.3580 in Z. The title has a line break in front.

## `PINS`

All have 1000 N down and 500 along Z at the end that can move. That end can't turn, but it can move in Y and Z. They share one third node, 99 at 0, 1000, 0. So the bar at Z = 0 stands upright, and each of the others leans further, up to 63 degrees for the last. That's why none of the numbers repeat.

| Bar | Pin | Down | Along Z |
|---|---|---|---|
| nodes 1 and 2 | turns about z at the first node | 2.20459 | 0.620040 |
| 3 and 4 | turns about z at the second node | 2.20459 | 1.10229 |
| 5 and 6 | turns about y at the first node | 1.65344 | -0.826720 |
| 7 and 8 | 0.5, half stiff, about z at the first node | 1.16589 | 0.508750 |
| 9 and 10 | none, but typed as a pinned beam | 0.964506 | 0.0688933 |

## `HALFPIN`

1000 N down at the end that can move, which can't turn. The numbers are how stiff the joint is about z, from 0 to 1.

| Bar | First node | Second node | Down |
|---|---|---|---|
| nodes 1 and 2 | 0.25 | 1 | 1.54321 |
| 3 and 4 | 0.75 | 1 | 0.787352 |
| 5 and 6 | 0.25 | 0.25 | 5.51144 |
| 7 and 8 | 0.1 | 0.6 | 3.62180 |

## The fan arm: `FANSAG`, `FANARM`, `BRACE1` and `BRACE2`

From our film about CADRE. The arm of a workshop fan shakes, because it swings by itself almost as often as the motor turns: 1450 a minute, or 24.2 a second. One brace below cures the swing up and down, but not the one sideways. Two braces cure both.

The numbers are made up to show a program. This is no design for a real arm. It holds the arm perfectly stiff at the wall and leaves out what the steel weighs, and both make it swing faster than a real one.

| Node | X | Y | Z | |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | the wall, fixed |
| 2, 3 | 200, 350 | 0 | 0 | along the arm |
| 4 | 500 | 0 | 0 | the end of the arm, with the load or the mass |
| 10 | 570 | 0 | 0 | the middle of the fan |
| 11 to 18 | 570 | | | the fan's ring, every 45 degrees with a radius of 200, from 11 at Z = 200 by way of 13 at Y = 200 |
| 5 | 0 | -400 | 0 | in `BRACE1`: the foot of the brace, fixed |
| 5, 6 | 0 | -400 | 300, -300 | in `BRACE2`: the feet of the braces, fixed |
| 99 | 0 | 1000 | 0 | the third node of every beam |

`FANSAG` has only nodes 1 to 4 and 99. The braces run from their feet to node 4.

| Section | AE | EIy | EIz | JG |
|---|---|---|---|---|
| Arm 40x60x3, standing on edge | 1.156E8 | 2.934E10 | 5.614E10 | 2.243E10 |
| Brace 25x25x3 | 5.412E7 | 4.447E9 | 4.447E9 | 2.524E9 |
| Fan ring | 2E7 | 1E9 | 1E9 | 1E9 |

They are for steel, with E = 205000 and G = 79000. The numbers of the ring are only there to hold the picture together. It weighs nothing and carries nothing.

The mass is 0.03 t at node 4, free in X, Y and Z. So there are three swings. The third is along the arm: 441.8282, 494.3922 and 521.1977. By hand, the arm alone gives 24.384 and 33.729, from the square root of 3EI / L³M, divided by 2π. The program's panel shows three decimals, and there the two that end in a 5 come out as 153.008 and 175.830.

`BRACE1` was made from `FANARM`, and `BRACE2` from `BRACE1`. The `[SIC]` line inside still names the file of the one before: `fanarm.sic` and `brace1.sic`.
