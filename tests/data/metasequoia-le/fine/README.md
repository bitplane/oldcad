# Finer test drawings: Metasequoia LE 2.1a (by O.Mizno, (c)1998-2003), run in Wine

94 drawings, one kind of thing each. Every `NAME.mqo` was made in the program (File > New or a base drawing opened,
one step, File > SaveAs), positions typed into the Create, Primitive, Move, Scale and Rot panels. Each was opened again
after a restart of the program and photographed: `pictures/NAME.png` (OpenGL view; the title bar names the file).
Blobs are placed by clicking, so their positions are what the program chose.

Beside each `.mqo` are the program's exports of the same drawing, made from the reopened file with each dialog's defaults:
`.suf` (with `.atr` when there are materials), `.dxf`, `.cob`, `.x`, `.sce`, `.rds`, `.pov`. None of these except SUF, DXF
and COB can be opened by LE; the exports have no pictures. `check.bmp` is our own 64x64 checker used as the texture.

Axes: Y is up in the `.mqo`. DXF has (-x, y, z); SUF (z, x, y) in whole numbers; RDS (z, x, y)/10; X (x, y, -z)/100;
POV (x, y, -z). Lines are not written to DXF, SUF, POV or X (RDS keeps them). Hidden objects are exported.
Mirroring, lathe and spline patches are written out as the generated mesh in the exports; the `.mqo` keeps only the setting.
A smoothed patch need not pass through the typed corners (spline1; the object `patch` of mixed).
SCE, COB and ATR were written but not compared with the numbers.
Names are stored in the ANSI code page of the machine that saved (see name-accent and name-japanese).

| file (.mqo) | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| empty | nothing: File > New, saved (one object obj1 with no vertices) |  | pictures/empty.png | yes |
| line | one line (0,0,0)-(100,0,0) | empty | pictures/line.png | yes |
| line-xyz | one line (10,20,30)-(40,50,60) | line | pictures/line-xyz.png | yes |
| line-reversed | one line typed (100,0,0)-(0,0,0) | line | pictures/line-reversed.png | yes |
| polyline-open | polyline (0,0,0) (100,0,0) (100,100,0) | line | pictures/polyline-open.png | yes |
| polyline-closed | polyline (0,0,0) (100,0,0) (100,100,0) (0,0,0), last point typed again | polyline-open | pictures/polyline-closed.png | yes |
| lines-two | two separate lines (0,0,0)-(100,0,0) and (0,50,0)-(100,50,0) | line | pictures/lines-two.png | yes |
| triangle | triangle (0,0,0) (100,0,0) (0,100,0), typed in that order | empty | pictures/triangle.png | yes |
| quad | square (0,0,0) (100,0,0) (100,100,0) (0,100,0), typed in that order, Create side Front: face V(3 2 1 0). Base of most pairs | empty | pictures/quad.png | yes |
| quad-clockwise | the same corners typed the other way round (0,0,0) (0,100,0) (100,100,0) (100,0,0), Front: face V(0 1 2 3). Same picture as quad | quad | pictures/quad-clockwise.png | yes |
| quad-back | quad with the Create panel set to Back: face V(0 1 2 3), so the picture shows only its outline | quad | pictures/quad-back.png | yes |
| quad-both | quad with the Create panel set to Both: two faces, V(0 1 2 3) and V(3 2 1 0). Same picture as quad | quad | pictures/quad-both.png | yes |
| quad-negative | square with corners (0,0,0) (-100,0,0) (-100,-100,0) (0,-100,0) | quad | pictures/quad-negative.png | yes |
| quad-fraction | corners (0.12,0.34,0.56) (100.78,0,0) (100.5,99.25,0) (-0.01,100.99,0). The SUF export rounds to whole numbers | quad | pictures/quad-fraction.png | yes |
| quad-large | square of side 10000 (100000 was typed; the fields stop at 10000). Saved as a back face V(0 1 2 3) although the side was Front, so the picture shows only the grid and axes | quad | pictures/quad-large.png | yes |
| quad-small | square of side 0.05 (a dot in the picture) | quad | pictures/quad-small.png | yes |
| quad-warped | quad with the third corner at z=50 | quad | pictures/quad-warped.png | yes |
| quad-two | two quads typed separately, sharing the edge x=100 | quad | pictures/quad-two.png | yes |
| quad-moved | quad moved by (10,20,30) with the Move panel | quad | pictures/quad-moved.png | yes |
| quad-scaled | quad scaled 2 x proportionally about 0,0,0 | quad | pictures/quad-scaled.png | yes |
| quad-scaled-uneven | quad scaled X 2, Y 0.5, Z 1 about 0,0,0 | quad | pictures/quad-scaled-uneven.png | yes |
| quad-rot-x90 | quad turned 90 degrees with the Rot panel, X axis, centre 0: (100,100,0) becomes (100,0,-100) | quad | pictures/quad-rot-x90.png | yes |
| quad-rot-y45 | quad turned 45 degrees about Y: (100,0,0) becomes (70.7107,0,70.7107) | quad | pictures/quad-rot-y45.png | yes |
| quad-rot-z30 | quad turned 30 degrees about Z: (100,0,0) becomes (86.6025,-50,0), (0,100,0) becomes (50,86.6025,0) | quad | pictures/quad-rot-z30.png | yes |
| quad-deleted | quad, all selected, Selected > Delete: nothing is left in the file, the object stays, empty | quad | pictures/quad-deleted.png | yes |
| quad-inverted | quad after Selected > Invert: face V(3 0 1 2); picture shows the outline only | quad | pictures/quad-inverted.png | yes |
| quad-doubleside | quad after Selected > double side face: faces V(3 2 1 0) and V(0 1 2 3). Same picture as quad | quad | pictures/quad-doubleside.png | yes |
| quad-mirrored-yz | quad after Selected > Mirror, YZ | quad | pictures/quad-mirrored-yz.png | yes |
| quad-triangulated | quad after Selected > Triangulate selected faces: V(2 1 0) and V(2 0 3) | quad | pictures/quad-triangulated.png | yes |
| quad-extruded | quad extruded by 25 (Selected > Extrude faces, sides on) | quad | pictures/quad-extruded.png | yes |
| name | quad with the object renamed part_a | quad | pictures/name.png | yes |
| name-accent | object renamed étude (typed É, the field got é). One byte E9: code page 1252, saved under a Western locale | name | pictures/name-accent.png | yes |
| name-japanese | object renamed 部品テスト, saved under a Japanese locale: cp932 bytes | name | pictures/name-japanese.png | yes |
| name-long | object renamed with the letter a many times; 63 are in the file | name | pictures/name-long.png | yes |
| name-spaces | object renamed "two words (1) {x}" | name | pictures/name-spaces.png | yes |
| hidden | quad, Visible unticked: `visible 0`; the picture is empty. The exports still hold the quad | quad | pictures/hidden.png | yes |
| locked | quad, Lock ticked | quad | pictures/locked.png | yes |
| object-color | object line colour set to H 120, S 100, V 100 (green) | quad | pictures/object-color.png | yes |
| smooth-off | quad, Smoothing unticked: `shading 0`. One flat face, so the same picture as quad | quad | pictures/smooth-off.png | yes |
| smooth-angle | quad, smoothing angle 90: `facet 90.0`. Same picture as quad | quad | pictures/smooth-angle.png | yes |
| spline1 | quad, Patch Spline Type1: `patch 1`. The smooth surface is smaller than the control quad; exports hold the surface | quad | pictures/spline1.png | yes |
| spline2 | quad, Patch Spline Type2: `patch 2`, segment 4. A single flat face: same picture as quad; exports hold the subdivided surface | quad | pictures/spline2.png | yes |
| spline2-seg8 | quad, Spline Type2, segment 8. Differs from spline2 in the file and exports, not in the picture | spline2 | pictures/spline2-seg8.png | yes |
| mirror-sep-x | quad, Mirroring Separated (axis X) | quad | pictures/mirror-sep-x.png | yes |
| mirror-join-x | quad, Mirroring Joined (axis X). Same picture as mirror-sep-x: the quad touches the mirror plane | mirror-sep-x | pictures/mirror-join-x.png | yes |
| mirror-y | quad, Mirroring Separated, axis Y only | mirror-sep-x | pictures/mirror-y.png | yes |
| mirror-z | quad, Mirroring Separated, axis Z only. The quad lies in Z=0, so the copy falls on it: same picture as quad | mirror-sep-x | pictures/mirror-z.png | yes |
| mirror-xyz | quad, Mirroring Separated, axes X, Y and Z | mirror-sep-x | pictures/mirror-xyz.png | yes |
| mirror-distance | quad, Mirroring Joined, Restrict distance 25 | mirror-join-x | pictures/mirror-distance.png | yes |
| profile | one line (50,0,0)-(100,100,0), base of the lathes | line | pictures/profile.png | yes |
| lathe-y | profile with Lathe ticked (Y, 12) | profile | pictures/lathe-y.png | yes |
| lathe-x | profile, Lathe about X | lathe-y | pictures/lathe-x.png | yes |
| lathe-z | profile, Lathe about Z | lathe-y | pictures/lathe-z.png | yes |
| lathe-seg24 | profile, Lathe Y, 24 segments | lathe-y | pictures/lathe-seg24.png | yes |
| objects-two | quad in obj1 and a second quad at z=100 in obj2 | quad | pictures/objects-two.png | yes |
| objects-two-hidden | objects-two with obj1 hidden | objects-two | pictures/objects-two-hidden.png | yes |
| objects-two-deleted | objects-two with obj1 removed (Object panel > Delete): only obj2 is left, and keeps its name | objects-two | pictures/objects-two-deleted.png | yes |
| object-clone | quad, Object panel > Clone, Number 1, offset 0: obj1 and obj2 in the same place | quad | pictures/object-clone.png | yes |
| object-clone-moved | quad cloned 3 times with offset (10,20,30): 4 objects, each (10,20,30) further than the one before | object-clone | pictures/object-clone-moved.png | yes |
| object-empty | quad plus an empty second object | quad | pictures/object-empty.png | yes |
| mat | quad with a new material, attached with Object > Attach current material | quad | pictures/mat.png | yes |
| mat-unused | quad with a material that no face uses | mat | pictures/mat-unused.png | yes |
| mat-name | material renamed oak wood | mat | pictures/mat-name.png | yes |
| mat-name-japanese | material renamed 木材, saved under a Japanese locale: cp932 bytes | mat | pictures/mat-name-japanese.png | yes |
| mat-alpha | alpha 0.50 | mat | pictures/mat-alpha.png | yes |
| mat-diffuse | diffuse 0.30 | mat | pictures/mat-diffuse.png | yes |
| mat-emission | emission 0.80 | mat | pictures/mat-emission.png | yes |
| mat-specular | specular 0.60 | mat | pictures/mat-specular.png | yes |
| mat-power | power 40.00 | mat | pictures/mat-power.png | yes |
| mat-ambient | ambient 0.90 | mat | pictures/mat-ambient.png | yes |
| mat-red | colour H 0 S 100 V 100 | mat | pictures/mat-red.png | yes |
| mat-blue-dark | colour H 240 S 100 V 50 | mat | pictures/mat-blue-dark.png | yes |
| mat-two | two quads: mat1 (red) on the first, mat2 (green) on the second, typed after mat2 was made | mat | pictures/mat-two.png | yes |
| flat | Primitive > flat at 0,0,0 with defaults (has UV) | quad | pictures/flat.png | yes |
| flat-mat | flat with a material | flat | pictures/flat-mat.png | yes |
| tex | texture check.bmp | flat-mat | pictures/tex.png | yes |
| tex-alpha | alpha map check.bmp | flat-mat | pictures/tex-alpha.png | yes |
| tex-bump | bump map check.bmp (`bump(...)`). The GL view does not draw bump maps: plain white in the picture | flat-mat | pictures/tex-bump.png | yes |
| tex-all | texture, alpha map and bump map, all check.bmp | tex | pictures/tex-all.png | yes |
| cube-placed | Primitive > cube at X 100 Y 200 Z 300 | empty | pictures/cube-placed.png | yes |
| many-faces | sphere with U 32, V 32, radius 100 (1024 faces) | empty | pictures/many-faces.png | yes |
| many-objects | object-clone's method with Number 30, offset (0,0,5): 31 objects at Z 0, 5, ... 150 | object-clone | pictures/many-objects.png | yes |
| mixed | three objects: red quad and a line; a triangle with Spline Type2; a lathed profile | quad | pictures/mixed.png | yes |
| view-top | quad saved while the top view (F2) was showing: byte for byte the same file as quad (the view in use is not stored) | quad | pictures/view-top.png | yes |
| view-set | quad saved after View > Set View: Head 45, Pich 15, Bank 10, Zoom 1: `head 0.7854`, `pich 0.2618`, `zoom2 10`, pos z 1499.9998; Bank is not stored | quad | pictures/view-set.png | yes |
| blob-sphere | one blob element `sphere` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | empty | pictures/blob-sphere.png | yes |
| blob-cylinder | one blob element `cylinder` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-cylinder.png | yes |
| blob-cube | one blob element `box` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-cube.png | yes |
| blob-torus | one blob element `torus` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1, weight 0.25. The object itself is empty | blob-sphere | pictures/blob-torus.png | yes |
| blob-cone | one blob element `cone` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-cone.png | yes |
| blob-pyramid | one blob element `pyramid` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-pyramid.png | yes |
| blob-shape7 | one blob element `tube` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1, weight 0.25. The object itself is empty | blob-sphere | pictures/blob-shape7.png | yes |
| blob-shape8 | one blob element `roundcube` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-shape8.png | yes |
| blob-shape9 | one blob element `roundcylinder` (Blob tool, clicked at the same screen point): pos -62.5488 -12.7355 44.6034, scale 100 100 100, angle 0, power 1. The object itself is empty | blob-sphere | pictures/blob-shape9.png | yes |

"pair of" names the drawing it differs from in one step.

## Not here

- Exports that the program did not write: none.
- Text, dimensions, hatches, layers, groups, symbols, splines as curves: LE has none.
- Made with the mouse only, so without typed numbers (they are in `../`, the first set): bevel, knife, wire, round,
  extrude by dragging, UV and Map edits, polygon reduction, Freeze, mesh smoothing, material library `.mqm`.
- Not tried in either set: vertex colour and weights, background image, plug-ins; lights and cameras are not objects in LE.
