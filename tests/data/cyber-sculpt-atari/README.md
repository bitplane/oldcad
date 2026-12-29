# Test files made in Cyber Sculpt 1.0 (by Tom Hudson, Antic Publishing, 1988)

All made by us in the program. Sizes are the numbers typed in or shown by the program (the reader shows them divided by 100).
Vertex and face counts are from Object > Status. Pictures: `pictures/NAME.png`, the 3D editor's front view at zoom 4 after quitting and
starting again and loading the file EXTR, EXTRTW, SPUN, SPUN90 and TWO are at zoom 1. DISC is seen edge-on; BOXBAR.png is the Top view from the save test.

## Primitives (Tools > Primitives, every value as offered, one object named as the dialog offers)

| File | Object | Values | Vertices | Faces |
|---|---|---|---|---|
| SPHERE.3D2 | Sphere | diameter 1000, 10 sides | 42 | 80 |
| HEMI.3D2 | Hemi | diameter 1000, 12 sides | 38 | 72 |
| TUBE.3D2 | Tube | 10 sides, inside 900, outside 1000, height 1000, 1 vertical segment, no caps | 40 | 40 |
| CONE.3D2 | Cone | 10 sides, diameter 1000, height 1000 | 12 | 20 |
| PRISM.3D2 | Prism | 10 sides, diameter 1000, height 1000, 1 segment, no caps | 20 | 20 |
| CUBE.3D2 | Cube | edge 1000 | 8 | 12 |
| DISC.3D2 | Disc | diameter 1000, 10 sides | 11 | 20 |
| TOROID.3D2 | Toroid | 20 sides, diameter 1000, thickness 500, 20 section segments | 400 | 800 |

## Pairs made in the 3D editor (Select All, then the operation)

| File | From | Change |
|---|---|---|
| CUBEMOVE.3D2 | CUBE | Drag: +320 in x and +320 in z |
| CUBEWIDE.3D2 | CUBEMOVE | Hscale: stretched along x from 1000 to 1600 wide |
| CUBECOL.3D2 | CUBE | Color: all 12 faces shade 15 -> 5 |
| CUBEROT.3D2 | CUBECOL | Rotate by mouse, turned in the front view (about y) |

## Vertex operations on one side of CUBE (selected with Control + box: the four vertices with x = 500)

| File | Operation (mouse movement in screen pixels; 1 pixel = 8 units) | Result, raw units | Vertices |
|---|---|---|---|
| HDRAG.3D2 | Hdrag, +40 right, 40 down | those four x 500 -> 820 | 8 |
| VDRAG.3D2 | Vdrag, +40 right, 40 down | those four z moved down 216 (500 -> 284, -500 -> -716) | 8 |
| VSCALE.3D2 | Vscale, 40 right, 40 up | those four z +-500 -> +-600 | 8 |
| SCALE.3D2 | Scale, 40 right | those four x 500 -> 700, z +-500 -> +-700 | 8 |
| HSKEW.3D2 | Hskew, 40 right | top pair x 500 -> 900, bottom pair 500 -> 100 | 8 |
| MIRROR.3D2 | Mirror, click at x = 824 | a mirrored copy of the selected side added at x = 1148 | 12 |

## Spin and Extrude, from TRIANGLE.TMP (points (2016,2560) (2976,640) (1696,-1600))

| File | Object | Settings | Vertices | Faces |
|---|---|---|---|---|
| EXTR.3D2 | EXTR | extrude length 1000, 1 segment, both caps, twist off | 6 | 8 |
| EXTRTW.3D2 | EXTR | the same with 4 segments and linear twist 90 degrees clockwise | 15 | 26 |
| SPUN.3D2 | SPUN | full spin, 20 segments | 60 | 120 |
| SPUN90.3D2 | SPUN | partial spin, 0 turns 90 degrees, 20 segments, both caps | 63 | 122 |

## Several objects

- TWO.3D2: SPUN (as SPUN.3D2), then CUBE.3D2 merged into it (File > Merge 3D File): 2 objects.
- BOXBAR.3D2: "Cube" (edge 1000) and "BAR" (a three-sided prism, 3000 long, 6 points, 8 faces), from the save test.

## Templates (.TMP) and cross-section

- BOXLINE.TMP: a square of side 2560 (5 points, first repeated) and a separate line, clicked in the Extrude editor.
- TRIANGLE.TMP: three points clicked in the Spin editor, closed with the right button.
- PENTA.TMP: the Poly 5 button, radius 4608. PENTAMV.TMP: PENTA moved by +1280, +1280. Both reopened after a restart in the Spin template editor (pictures).
- ONE.CS1: cross-section definition with two sections without outlines, at positions 0 and 100; length 1000; saved, not reopened.
- TWOSEC.CS1: two sections, A at 0 (Poly 4, radius 4608) and B at 100 (Poly 8, radius 4608); length 1000, both caps. Saved, the program restarted, loaded again (`pictures/TWOSEC.png` shows section A in its editor).
- SECT.3D2: the object "SECTION" made with Create from those two sections: 12 vertices, 20 faces. Loaded again after a restart (`pictures/SECT.png`, front view, zoom 1).
- BOXLINE.TMP was reopened after a restart too (picture `pictures/BOXLINE.png`).

## Made by the third explore agent (Top view in the editor: screen right = x, up = y; 8 units = 1 pixel)

COL.3D2 is a Prism with 4 sides, diameter 500, height 2000, 8 vertical segments, both caps (36 vertices, 68 faces). "All" = every
vertex selected. Mouse movements are screen pixels.

| File | From | Operation | Result |
|---|---|---|---|
| COL.3D2 | new | the prism above | baseline for BEND and MAGNET |
| BEND.3D2 | COL | All, Bend, drag 40 right | the x = -250 vertices stay, each ring turned about 20 degrees round them |
| MAGNET.3D2 | COL | All, Magnet (99), drag from 300,140 by 40 right | every vertex pulled towards the magnet, nearer ones more |
| CENTER.3D2 | CUBEMOVE | All, Center | moved by -320 in x and z (middle at 0) |
| VSKEW.3D2 | CUBE | All, Vskew, drag 40 right 40 down | x = +500 side -118 in y, x = -500 side +118 |
| SCALE3.3D2 | CUBE | All, Scale3, drag 40 right | enlarged in all three directions |
| DELETE.3D2 | CUBE | right-side vertices selected, Delete | 4 vertices, 2 faces |
| DELFC.3D2 | CUBE | right-side vertices selected, Del-Fc | 8 vertices, 10 faces |
| FLIP.3D2 | CUBE | All, Flip, Toward Viewer | two faces have their winding reversed, nothing else |
| 2WAY.3D2 | CUBE | All, 2-Way | 24 faces (12 added with the opposite winding) |
| EXPATH.3D2 | ZIG.PTH | Extrude along the path, 8 segments, both caps, Variable Twist on with a flat graph | 2 objects: the cube left in memory by DELFC (10 faces), and PATHEX (36 vertices, 68 faces) |
| ZIG.PTH | new | 3D Path Editor: four clicks in the Top view (a zigzag), Spline clicked, Save | 42 bytes; loaded again after a restart, the same four points (`pictures/ZIG.png`) |

The extrude template for EXPATH is the one COL left (a four-sided polygon, diameter 500).

Pictures of these files, loaded again after quitting and restarting the emulator (Top view, zoom 4): 2WAY BEND CENTER COL DELETE DELFC FLIP MAGNET SCALE3 VSKEW.
Later reopened after a restart: EXPATH (`pictures/EXPATH.png`, Top view, zoom 1; the second object is the cube that was in memory), ZIG.PTH, SECT and TWOSEC.CS1.
The other files in the table above that are not in this list have no reopened picture of their own.

## The teal decoy (drawn in the film)
Made by `../film/tools/film.py model` (TEAL.CS1 by `extra.py save`, from the same clicks; TEALC.TMP by `extra.py tmp`). 100 units to the inch.

| File | What is in it |
|---|---|
| TEAL.3D2 | two objects. BODY: 48 vertices, 92 faces, made from six 8-point sections, length 1000; dragged down, and its tail end then pulled up with Magnet 29. HEAD: a sphere, diameter 200, 12 sides (62 vertices, 120 faces), moved forward, three front corners pulled out for a bill, narrowed with Hscale, given a dark colour |
| TEAL.CS1 | the cross-section definition of BODY before the magnet: sections A to F at 0, 18, 45, 71, 92 and 100, length 1000, both caps, 8 points each |
| TEALC.TMP | section C on its own, saved from its template editor: one polygon, 8 points (50 bytes). Reopened after a restart in the Spin template editor, `pictures/TEALC.png` |

Section points as (across, up), right side from the bottom; the left side mirrors it: A (32,-16)(64,0)(64,16)(32,32); B (64,-80)(144,-16)(144,64)(64,112); C (112,-144)(224,-48)(224,64)(96,144); D (96,-144)(208,-64)(208,64)(96,144); E (64,-112)(144,-48)(144,48)(64,96); F (32,-64)(80,-32)(80,16)(32,48).

All were reopened after a restart: `pictures/TEAL-reopened.png` (TEAL.3D2 in Cyber Sculpt, right view), `pictures/TEAL-CS1.png` (TEAL.CS1 and its section C), `pictures/TEAL.png` (TEAL.3D2 filled in by CAD-3D 2.02). The Name field reads SECTION after loading TEAL.CS1, although BODY had been typed before saving.
