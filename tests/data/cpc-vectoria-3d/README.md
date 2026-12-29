# Test drawings made in Vectoria 3D 1.2 (by Marc Merzoug, 1987)

Each object is two files, NAME.DT1 (edges) and NAME.DT2 (points). Units are the program's own.

| files | what is in it | picture |
|---|---|---|
| RECT1 | One rectangle in the x/z plane at Y=-30, corners X -20..40, Z 25..-35 (points 4-7). 8 points, 4 edges: points 0-3 (X -16..44, same Y and Z) are left from an earlier rectangle removed with `annul`, and have no edges. | RECT1-reopened.png: loaded again after a restart |
| BOX1 | A box, X -36..34, Y -30..30, Z -35..25: a rectangle in the face view extruded along Y from -30 to 30 with `eleva`. 8 points, 12 edges. Pairs with RECT1 for the extrusion (its corners differ a little). | BOX1-reopened.png: loaded after a restart. BOX1-before-save.png: the screen before saving |
| ELL1 | One ellipse in the x/z plane at Y=-30, centre X 0, Z -5, radii 50 (X) and 40 (Z). 25 points, 25 edges. | ELL1-reopened.png: a byte-identical second save (ELL2, not kept) loaded after a restart. ELL1-full-screen.png: `affic` > `G.ecr` |

| BOXMV | BOX1 moved 30 along X with `trans` > `ax ox` (two steps of 15): X -6..64, everything else as BOX1. Pair with BOX1. | BOXMV-reopened.png |
| BOXRT | BOX1 turned 10 degrees about the Z axis with `rotat` > `ax oz`. Coordinates are no longer whole numbers. Pair with BOX1. | BOXRT-reopened.png |
| BOXEL | BOX1 stretched along X by 1.44 with `elast` > `ax ox` (two steps of 1.2): X -51.84..48.96. A different size; pair with BOX1. | BOXEL-reopened.png |
| CUBE | A cube, X, Y and Z -30..30, made as in the guide's first drawing. 8 points, 12 edges. | CUBE-reopened.png |
| BIRDBATH | The drawing of the film, 111 points, 174 edges. A birdbath: a six-point profile (X, Z: 60,80; 50,60; 20,50; 10,30; 10,-30; 30,-60) turned about Z with `revol`, 12 steps, 360 degrees (78 points: the 13th profile lies on the first); the water, an `ellip` in the top view with radii 50 and 50 at Z 70 (25 points); a slab, a `recta` X and Y -40..40 at Z -60 raised to Z -80 with `eleva` (8 points). Saved with the observer's vertical angle at 65. | BIRDBATH-reopened.png: loaded after a restart. BIRDBATH-full-screen.png: `G.ecr` after two zoom steps, as at the end of the film |

All five new pictures were taken after loading the file in a freshly started program.

The exact coordinates are what `notes/tools/read_vectoria.py NAME` prints.
