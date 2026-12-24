# Parts from the SURFCAM 6.1 demo

All made for these tests. oldcad doesn't read them yet.

- `*.dem`: drawn in the program and saved by it. **Everything after the first 94 bytes is scrambled**, as the demo does with all its files. They are here so that a reader can recognise them.
- `*.igs`: written by a script of ours.
- `*.dsn`: the same parts, turned into SURFCAM's own open format by the converter in the same package. These can be read. All but `ptsmm` were opened in the program again.
- `screen/*.png`: each part on the program's screen, from the same corner unless a top view is named. `ptsmm`, `trimbase` and `walls` have none.

Numbers are x, y, z. The unit is inches, except in `mm.dem` and `ptsmm`. The files don't hold it.

## Parts that can be read

| File | What is in it |
|---|---|
| `ptsin` | Points at 0,0,0, at 1,2,3, at -4,5,-6 and at 10,0,0, each on its own layer, 0 to 3. A line from 0,0,0 to 10,0,0 on layer 4 |
| `ptsmm` | The same numbers, marked as millimetres in the IGES file. The two `.dsn` files hold the same numbers |
| `arcs` | A circle of radius 2 at 0,0,0. A quarter circle of radius 3 at 5,0,1. A standing half circle of radius 2 at 0,0,0. A standing quarter circle of radius 1 at 7,0,0, facing along x |
| `curves` | NURBS curves: a corner through 0,0,0, 1,1,0 and 2,0,0 (degree 1), a cubic with 4 control points, a quarter circle of radius 2 (degree 2, with a weight of 0.7071), a full circle of radius 1 at 8,1,0. A cubic piece from 10,0,0 to 14,1,0 |
| `surfs` | Five surfaces on layers 1 to 5: a flat one of 4 x 3, a quarter of a cylinder of radius 2, a ruled one, a quarter turn of a sloping line round an upright one, and a bowl of 4 x 4 control points |
| `tin` | A flat surface of 10 x 8 of which only a circle of radius 3 at 5,4 is kept |
| `tincw` | The same with the circle drawn the other way round. It must look the same |
| `tout` | The same surface with that circle cut out |
| `tboth` | Kept inside a rectangle from 1,1 to 9,7, with a hole of radius 2 at 5,4 |
| `ttwo` | Two holes of radius 1.5, at 3,4 and 7,4 |

Every trimmed one has the uncut surface in it too, marked as hidden, when an outer edge was given.

## Parts from the demo

| File | What is in it |
|---|---|
| `p1` | Points at 1,2,3 and 4,2,1. Top view |
| `splines` | Two curves with the same four points, 1,1, 2,3, 4,3 and 5,1: green goes through them, red only uses them as control points. Top view |
| `ellipse` | 4 wide and 2 high, centre 3,2. Top view |
| `helix` | Radius 1, four turns, 1 high, centre 2,2,0 |
| `planes` | Circles of radius 1 at 2,2,0 lying flat (green), facing the front (red) and facing the side (yellow). One of radius 1.5 in the plane of the isometric view (cyan) |
| `layers` | Layer 10 PROFILE with a line from 1,1 to 4,1. Layer 20 SURFACE with a circle of radius 1 at 5,3. Top view |
| `dims` | The same with a dimension of 3.0000 above the line. Top view |
| `mm` | In millimetres: lines from 0,0 to 100,0 and from 100,50 to 0,0, and a dimension of 100.000. Top view |
| `transform` | Two lines from 1,1, copied by a quarter turn round 3,3, and all of that mirrored at x = 5. Top view |
| `ruled` | A surface between two straight lines: 1,1,0 to 4,1,0 and 1,3,0 to 4,3,2 |
| `offset` | The same with a copy 0.5 away |
| `grid` | A surface through four curved edges, over a square from 1,1 to 4,4 |
| `blend` | A surface between two curves: 1,1,0, 2,1.5,0, 4,1,0 and 1,4,1, 2,3.5,1, 4,4,1 |
| `ctrlsurf` | 4 x 4 control points from 1,1 to 4,4. The middle four are at height 2, the others at 0 |
| `revolve` | A curve through 1,0,0, 1.5,0,1, 0.8,0,2.5 and 1.2,0,4, turned round the z axis |
| `sweep` | A circle of radius 0.4 pulled along a curve through 1,1,0, 3,2,0 and 6,1.5,0 |
| `prims` | The seven ready-made shapes at the program's own sizes, which weren't noted: cylinder at 0,0,0, sphere at 3,0,1, torus at 6,0,0.25, cuboid at 0,3,0, cone at 3,3,0, wedge at 6,3,0, flat piece at 0,6,0 |
| `trimbase` | A flat piece of 6 x 4 from 1,1, with a circle of radius 1 at 4,3 projected onto it |
| `trimin`, `trimout` | The same, trimmed: only the circle kept, and only the outside kept |
| `capped` | A flat surface made between a rectangle from 1,1 to 6,4 and a circle of radius 1 at 3,2.5 |
| `walls` | A floor of 6 x 4 from 1,1, crossed by a wall at y = 2.5 from z = -1 to 1 |
| `fillet` | The same with a rounding of radius 0.5 between them |
| `composite` | The same with floor and wall cut back to the rounding |
| `scoopbody` | The bowl of a scoop, through three arcs facing the side: radius 0.5 at 1,0,1 and 1.3 at 3,0,1.3, both half circles, and 1.6 at 6,0,1.8 from 190 to 350 degrees |
| `handle` | Its handle, along a curve through 1,0,1, -1,0,1.4 and -4,0,1.2, with circles of radius 0.35, 0.5 and 0.3 |
| `scoop` | Both together |
