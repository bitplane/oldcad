# ProtoCAD 3D test drawings

These were all drawn for these tests, in ProtoCAD 3D 2.0 (DOS, 1994, the unregistered shareware version) in an emulator. The program saved every drawing itself, and wrote the exports itself. Only the file names were changed, from capitals to small letters.

- `*.pcf`: the drawings, in the program's own format.
- `*.dxf`, `*.pov`: the same drawings, from File, Xtract, DXF and File, Xtract, POV.
- `shapes.plt`, `text.plt`, `surfaces.plt`: HPGL plots of the front view, for the three drawings with text or curves that the DXF leaves out.
- `triangle.obj`: the Wavefront file that `triangle.pcf` was read from. We wrote it by hand.
- `screen/NAME.png`: the front view on the screen, cut down to the drawing area. Pixels are square. Each was scaled to fit. `empty` has no picture.
- `screen/NAME-iso.png`: the same from an angle, with the Iso button, for the drawings that aren't flat.
- `screen/chess-view.png`, `chess-hidden.png` and `chess-shaded.png`: see below.

Every `.pcf` was opened in the program again and saved once more. All of them came out the same, byte for byte, apart from two things:

- The number of the current layer goes back to 1 when a file is opened. It's the byte at offset 1204.
- `surfaces.pcf` comes out 17 bytes shorter. See there.

`chess.dxf` was read back into the program too, and all the pieces came back. There are no names of people, serial numbers or paths in the files.

Numbers are in the units that the program shows, millimeters with one decimal unless it says otherwise. X goes right, Y up, and Z away from the viewer in the front view. The `.pcf` files hold them times 1000. The `.dxf`, `.pov` and `.obj` files hold a tenth of them, so 100 is written as 10.

## What the exports leave out or change

- Text, Bezier curves and splines aren't in the DXF. `text.dxf` has no objects in it at all, like `empty.dxf`.
- Lines are 3DLINE and most other things are POLYLINE, all on layer 0, with the layer's number as the color number. Layer names and real colors are lost.
- Outlines with holes become 3DFACE triangles without a layer or a color, in `holes.dxf` and `surfaces.dxf`.
- `chess.dxf` lacks its seven outlines with holes, the flat rings on the rook's top and at the collars of the others. They're in `chess.pov`. We don't know what decides this. In `holes` and `surfaces` such faces stand upright, facing the viewer, and in `chess` they lie flat.
- Objects on hidden layers are in the exports as well.
- The POV files have no lines and no text, and positions with two decimals. The program adds a camera, a light, a floor and a sky.
- `wheel.pcf` and `wheelf.pcf` have no exports. The program stops while it writes them, in both formats.

## Notes on the format

Things that these files show, and that are easy to get wrong:

- Type 4 is a quadratic Bezier curve: the end, the pulling point, the other end.
- Type 17 is a quadratic B-spline with even steps, with its end points used twice.
- Type 24 is a mesh, and its first two numbers are the rows and columns. The walls that Revolve, Xtrude and Sweep make are meshes, and so is a skin. Their flat ends are outlines, type 14 or 25.
- Type 25 is an outline with holes. Its count is the number of outlines that follow, the outer one first.
- Type 26 is a patch, with its edges after it. It usually has four, as in `patch.pcf`, but the program also saves patches with three, when a side is missing.
- Type 23 is a group, with a count of what follows. Groups can be inside groups.

## The whole drawing

**`chess.pcf`**: five chess pieces on six squares of a board, drawn by mouse and with typed positions, in millimeters with one decimal. The mouse moved in steps of 1. Four layers have names and two have changed colors: 1 RED (175,0,0), 2 WHITE (255,255,255), 3 DARK (110,61,30), 4 LIGHT (225,190,131). The colors were set with sliders.

Each piece is half an outline, turned round an upright line with Revolve: Divide 35, Total 360, which gives 36 sides. Positions here are the distance from the middle, then the height.

| Piece | Layer | Middle (X, Z) | Outline |
|---|---|---|---|
| Rook | 2 | 75, 25 | 16,0 16,4 13,6 10,12 8,34 12,38 12,47 8,47 8,44 0,44 |
| Pawn | 1 | 125, 25 | 14,0 14,4 11,6 7,12 5,28 9,30 9,32 6,32, then a clockwise arc round 0,40 from 0,50 to 6,32 |
| Bishop | 1 | 125, 75 | 15,0 15,4 12,6 8,13 5,40 10,43 10,45 6,45 10,51 9,57 6,62 3,66, then a clockwise arc round 0,70 from 0,75 to 3,66 |
| Second pawn | 2 | 25, 25 | a copy of the first, 100 to the left |
| King | 2 | 25, 75 | 19,0 19,5 15,8 10,16 7,56 13,60 13,62 9,62 9,65 14,80 12,82 0,86 |

The rest:

- Six blocks on top of the rook: a box from 83,47,22 to 87,47,28, taken up 6 with Xtrude, then five copies in a circle round 75,25, 60 degrees apart.
- The king's cross: an outline 24,85 26,85 26,91 29,91 29,94 26,94 26,98 24,98 24,94 21,94 21,91 24,91 24,85 at Z 74, pulled 2 deep.
- The board: squares of 50 by 50 from Y 0 down to -6. Dark ones start at X,Z 0,0, at 100,0 and at 50,50. Light ones start at 50,0, at 0,50 and at 100,50.

The flat outlines that were turned or pulled aren't in the file, as the program takes them away.

The last three pictures use the Persp button, with Y 25 and R 20 typed in the panel (V 45 and D 2.0 were there already) and Image, All:

- `screen/chess-view.png`: the wire model.
- `screen/chess-hidden.png`: without the hidden lines. Facets Black, Edge White, and Shade Drawing in mode E.
- `screen/chess-shaded.png`: shaded, the whole 800x600 screen. Facets Uni-Side, and Shade Drawing in mode A.

## One thing at a time

Positions were typed, unless it says otherwise. Colors are the program's own. In all but `empty`, `lines` and the wheels, layers 1 to 6 have the names LINES, CLOSED, ROUND, REGULAR, CURVES and WORDS, which were left from `shapes`.

| File | What |
|---|---|
| `empty` | no objects, only the settings |
| `lines` | five lines on layer 1: 10,10,0 to 110,10,0; 10,20,0 to 10,120,0; 30,20,0 to 30,20,100; 50,20,0 to 110,120,0; -12.5,-30.25,-40 to 62.5,-7.5,12.4 |
| `layers` | ten lines from X 10 to 110 at Y 20, 40 and so on to 200, on layers 1 to 10. Layer 8 is hidden, layer 9 protected, layer 10 is named TWELVELETTER |
| `shapes` | outlines, a circle, an arc, polygons, curves and text |
| `text` | sizes, angles and the characters |
| `holes` | an outline with two holes, groups in groups, joined lines, an outline taken apart |
| `triangle` | a pyramid: a square from 0,0,0 to 500,500,0 and four triangles up to 250,250,400 |
| `solids` | the ready-made solids |
| `surfaces` | Revolve, Xtrude, Sweep and Skin |
| `patch` | a patch between four lines |
| `settings` | one line, with every setting changed |
| `wheel` | a wheel in a group of 290 objects |
| `wheelf` | the same wheel, after Fragment |

**`shapes.pcf`**, all at Z 0 unless it says otherwise:

- Layer 1: lines 20,20 100,20 100,60,40 20,60,40, and 20,90 50,120 80,90 110,120. Both are open.
- Layer 2: a box from 140,20 to 220,70, and a closed line 140,90 220,90 200,130,20 160,130,20.
- Layer 3: a circle round 280,45 with radius 25, and an arc round 360,45 with radius 25, clockwise from 0 to 135 degrees. The arc was drawn by mouse.
- Layer 4: polygons with 3, 5, 6 and 9 sides and radius 22, at Y 110 and X 280, 340, 400 and 460.
- Layer 5: a Bezier curve from 20,170 to 120,170, pulled by 70,250. A spline over 150,170,0 190,230,30 230,170,0 270,230,-30 310,170,0.
- Layer 6: "Practice 123" at 20,280, height 24, width 16. "Tilted" at 340,170, height 20, width 15, at 30 degrees.

**`text.pcf`**: Layer 1: "Small 10 by 8" at 10,10 (height 10, width 8), "Normal 20 by 15" at 10,40, "Tall 40" at 10,80 (height 40, width 20), "At 45" at 300,20, "At 90" at 420,20 and "At 180" at 480,160, at those angles, and "Z is 50" at 10,150,50. Layer 2, height 14 and width 9: capitals at Y 200, small letters at Y 230, digits and signs at Y 260 and 290.

**`holes.pcf`**:

- Layer 1: a box from 20,20 to 120,100 with a square hole from 30,30 to 60,60 and a round one round 90,60 with radius 15, put together with Bind.
- Layer 2: a group with a box from 160,90 to 200,110 and another group, which has a box from 160,20 to 200,60 and a line from 160,70 to 200,70.
- Layer 3: four lines made into one outline with Join: 240,20,0 300,20,0 300,80,30 240,80,30.
- Layer 4: a hexagon round 360,50 with radius 30, taken apart into six lines with Explode.

**`solids.pcf`**:

- Layer 1: a sphere round 50,50 with radius 30.
- Layer 2: half spheres round 130,50 and 210,50 with radius 30. The first is open, the second closed.
- Layer 3, 60 long, radius 25: a closed cone at 290,50, a closed one with taper 0.5 at 360,50 and an open cylinder at 430,50.
- Layer 4, 50 long: an open prism at 50,140 and a closed one at 130,140, both with radius 25, and a tube at 210,140 with radius 30 and walls of 8.
- Layer 5: a block from 270,115,0 to 330,165,40.
- Layer 6: a mesh of 6 by 4 over 360,115,0 460,115,20 460,165,0 360,165,30.
- Layers 7 to 10: solids with 4, 8, 20 and 12 faces, radius 35, at Y 260 and X 60, 170, 280 and 390.

**`surfaces.pcf`**:

- Layer 1: an outline turned round X 60 with Revolve, 24 sides.
- Layer 2: a box from 150,40 to 230,110 with round holes at 175,75 (radius 15) and 212,75 (radius 10), pulled 30 deep.
- Layer 3: a square round 300,75 with radius 30, pulled 120 deep, with a twist of 90 degrees in 12 steps. This group says that it has six objects, and one of them is an outline with a single point, 300,75,120. That's what the program wrote. When it opens the file it drops that outline, and saves a group of five.
- Layer 4: a spline 60,200,0 60,200,60 120,260,90 180,260,30, and a circle with radius 12 swept along it in 12 steps.
- Layer 5: Skin over two splines and a joined line.
- Layer 6: a group with a box from 380,90 to 410,120 and another group, which has a box from 380,40 to 410,70 and a circle round 440,55 with radius 15.

**`patch.pcf`**: layer 6, between 370,200,0 420,220,40 470,200,0; 470,200,0 490,250,40 470,300,0; 470,300,0 420,280,-30 370,300,0; and 370,300,0 350,250,0 370,200,0.

**`settings.pcf`**: a line from 10,20,30 to 110,120,130. Unit inch with 2 decimals. Grid 20 25 30, steps 2 3 4, with grid, snap and attach on. Light at 400 600 -800. In the view panel Y 60, R 20, T 5, V 30, D 3.

**`wheel.pcf` and `wheelf.pcf`**: the same model before and after Edit, Fragment. Layer 1, WHEEL: a disc round 200,220 with radius 120, with a hole of radius 20 in the middle and six of radius 25 round it, 70 out, pulled 25 deep. Layer 5, HUB: a tube round 200,220 with 24 sides, radius 34 and walls of 12, from Z -20 to 45. Layer 4, KNOB: an outline turned round X 410.

In `wheel.pcf` the whole disc is one group of 290 objects, and the program stops when it shades it. Fragment took that group apart, which leaves the same shapes without the group and in another order, and `wheelf.pcf` shades well. Both are here to test big groups, and to check that a reader finds the same shapes in both.
