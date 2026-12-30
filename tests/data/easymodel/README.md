# Easymodel 2.1 test scenes

Made by us in Easymodel 2.1 (beta, J. Thesing, 2000), under Wine. `NAME.png` is the scene opened again after a restart (Front, Top, Side and Survey view). Coordinates are Easymodel's own: screen pixels of the view plus 220; z of a front-view shape starts at 370. All are red (255,0,0) with Degree 15 unless said.

| Files | Contents | faces/objects |
|---|---|---|
| box (.emd .dxf .3ds .bmp .jpg, -vrml1.wrl, -vrml2.wrl) | one box, x 320-400, y 300-360, depth 28.28; not selected, smooth | 12/1 |
| box-selected.emd | as box, saved with all faces selected | 12/1 |
| box-unsmooth.emd | as box-selected, faces unsmoothed | 12/1 |
| box-blue (.emd .dxf .3ds -vrml2.wrl) | as box-selected but blue (0,0,255) | 12/1 |
| box-deep.emd | as box, depth 84.85 | 12/1 |
| box-reflection-none.emd | as box-selected, then Options > Reflection selected faces > None (face byte +88 = 3) | 12/1 |
| modeled-grid.emd | made in Edit > Modeling: Make matrix > Faces and points with Grid 50, two squares by two, flat (z 370), then Edit > Center; x 400-500, y 320-420 | 8/1 |
| modeled-grid.mdd | the modeller's own file of that grid: 9 points, 8 faces; saved before it was centred, in the modeller's coordinates (x 150-250, y 50-150, z 0) | 8/- |
| box-texture (.emd .3ds -vrml2.wrl) | box, all faces selected, material `C:\em\wood16t[1].jpg` (ships with the program, not copied here), Flat | 12/1 |
| two-objects (.emd .dxf .3ds -vrml2.wrl) | a box (x 280-380, y 280-380) and a sphere (x 470-570, y 310-410) | 562/2 |
| sphere-deg10, -deg15, -deg45.emd | the same sphere clicks at Degree 10, 15, 45; wider than high (radii from the x and y offsets) | deg10 1258, deg15 550, deg45 54 |
| cone.emd | the toolbox "Point" shape | 47/1 |
| tube.emd | "Tube": capped upright cylinder, 24 sides | 92/1 |
| cylinder.emd | "Circle" tool: disc with depth | 92/1 |
| ring.emd | "Ring" (torus) | 1152/1 |
| triangle.emd | one triangle | 1/1 |
| multi-surface.emd | flat square divided 15 x 15 | 450/1 |
| multi-tube.emd | tube along a line of 3 points | 96/1 |
| polygon-closed.emd / polygon-open.emd | the same three clicks, Closed or Open | 8/1, 4/1 |
| array-z.emd | "Array", z: a line turned round a point | 100/1 |
| array-line.emd | "Array", lin: two 2-point lines, giving one flat quad | 2/1 |

Added later:

| File | Contents | faces/objects |
|---|---|---|
| punched.emd | a sphere (centre near 360,320, z 330-410) punched in with a flat square at z 370 (sphere clicked first; Auto edge and Remove ticked): points drawn out into a tail, x 321-559, y 281-519; square removed | 550/1 |
| mirrored.emd | two L-shaped closed polygons, depth 42: left x 320-440 is the copy of the right one (x 520-640) after Mirror selected faces + Turn; left one saved selected | 36/2 |
| object-box.obq | a box saved with File > Save selection as object (x, y 80 units square, depth 40) | 12/- |

`punched.png` and `mirrored.png` show the .emd files reopened after a restart; `object-box.png` shows the .obq imported into an empty scene.

`reopened-*.png`: the DXF, VRML and 3DS exports loaded back with File > Load... into an empty scene. All held geometry (562 faces for two-objects; DXF and VRML come back as 1 object, 3DS as 2; 12 faces for box). They can land outside the Front, Top and Side views (Survey view shows them; Edit > Center brings them in).

Not made: exports of the single shapes other than the box; The .emd-only files box-selected and box-unsmooth have pictures too (selected faces carry an orange outline; unsmoothing shows no difference under flat shading).

## stacker: the ring-stacking toy drawn in the film
`stacker.emd` was drawn and saved in the program, by J. Thesing (2000). `stacker.dxf`, `stacker-v1.wrl`, `stacker-v2.wrl`, `stacker.3ds`,
`stacker.bmp` and `stacker.jpg` were written from it after a restart. 8 objects, 14500 triangles, in this order: base disc (cylinder
drawn in the Top view, 260 across, y 522-552, `wood16t[1].jpg` wrapped round it, unsmoothed, 140 faces), peg (tube, 45 across, red,
y 290-525), five rings about x 450, z 365, centers 40 apart, tube 40 thick, outer size about 240, 216, 192, 168, 144 (purple, blue,
lime, yellow, red; 2592 faces each, Degree 10), knob (sphere 60 by 70, same wood picture, stored color red). Textures are stored as
`C:\em\wood16t[1].jpg`, a picture that comes with the program. `stacker.png` is the file reopened after a restart (Front view);
`stacker-film.png` is the last view of the film (front window only, tilted, 175 %).
