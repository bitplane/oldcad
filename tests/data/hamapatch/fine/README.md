# hamaPatch 2.9: one-of-each test drawings

Program: hamaPatch 2.9 (Windows), a spline patch modeller, copyright
2000-2002. The About box names no author. All drawings are our own, made in
the program in Wine 11 with typed values where the program has a box for them.

Each `.hmp` was saved, the program was then restarted, and every file was
opened again and photographed (`pictures/NAME.png`). One unit is one grid
square; Y is up. Most pictures show the top (top left), perspective (top
right), front (bottom left) and side (bottom right) views and the side panel.
Black rectangles in a view are repainting faults of Wine.

Most files are a pair: "from" names the file that was opened, changed in one
step and saved under a new name, so object colour and name stay the same.

Base shapes (Model > Insert): **square** and **plane**: 4 points at
(±0.5, ±0.5, 0), one closed curve. **circle**: Circle(4). **cylinder**:
8 points, 5 curves, radius and height as the program inserts it (1 across).
A single closed curve has no surface, so exports of the square and circle
hold points but no faces; the cylinder exports have faces.

## Shapes and numbers

| File | From | Step and exact numbers |
|---|---|---|
| base-square | new | Insert Square |
| base-circle | new | Insert Circle(4) |
| base-cylinder | new | Insert Cylinder |
| move-xyz | base-square | Translate 1.25, -2.5, 3.75 |
| move-small | base-square | Translate 0.001, 0.002, -0.003 (picture shows the bounds box) |
| move-clamped | base-square | typed 100000, -50000, 20000; the boxes stop at ±10000, so the centre is 10000, -10000, 10000 (picture shows the bounds box) |
| plane-moved | new | Insert Plane, Translate 2, 1, 1 |
| plane-shiftmin | plane-moved | Shift Position, Move Min To 0: x 0..1, y 0..1, z 0 |
| scale-uneven | base-square | Scale 3, 0.5, 1 |
| rotate-z30 | base-square | Rotate 0, 0, 30 (anticlockwise seen from the front) |
| rotate-x60 | base-square | Rotate 60, 0, 0 |
| flip-x, flip-y, flip-z | move-xyz | Model > Flip X / Y / Z: that coordinate changes sign |
| point-typed | base-square | Model > Create Point 1.5, -2.25, 3: a fifth, lone point |
| cylinder-moved | base-cylinder | Translate 1.25, -2.5, 3.75 |
| text-hama | new | Model > Text `Hama 12`, font "@VL Gothic" (a Linux font): 95 points, 8 curves |
| array-rotate | base-circle | Copy, Array Count 5, Rotate Y 30: 6 circles, 24 points |
| array-many | base-circle | Copy, Array Count 50, Translate Z 0.1: 51 circles, 204 points |

## Curves and points

| File | From | Step |
|---|---|---|
| circle-peak | base-circle | left and top points selected, Peak: their vertex flag 1, weight 0.3 (was 0.386) |
| square-round | base-square | all points, Round: flag 1 becomes 0 on all four |
| circle-weight | base-circle | all points, Set Curve Weit, dragged up 77 pixels: weight 1.156 |
| edge-subdivided | base-square | top edge selected, Subdivide Select Curve 3: 6 points |
| point-deleted | base-square | top right point (0.5, 0.5) deleted: 3 points |
| point-hidden | base-square | top right point, Select > Hide Selection. **Byte for byte the same as base-square: hiding points is not saved** (it shows again on opening) |
| curve-deleted | base-cylinder | one curve selected, Delete Select Curve: 4 curves, 8 points |

## Objects

Flags are the object's seven u32 after its colour (see `../../notes/format.md`).

| File | From | Step |
|---|---|---|
| hidden | base-square | **show** unticked |
| export-off | base-square | **export** unticked |
| no-shadow | base-square | **no_shadow** ticked |
| disable-edit | base-square | **disable edit** ticked |
| name-long | base-square | renamed `ABCDEFGHIJ klmnopqrst 0123456789 _-end` |
| name-accents | base-square | renamed `Café übung` (stored as Windows-1252 here) |
| colour-123456 | base-square | object colour R 18, G 52, B 86 |
| two-objects | base-square | Object New, Insert Circle(4): `patch_obj_00` square, `patch_obj_01` circle |
| object-copied | base-square | Object Copy: second object `patch_obj_00(copy)`, new colour |
| object-new-empty | base-square | Object New: second object with no points |
| object-deleted | two-objects | Delete on `patch_obj_00`: only `patch_obj_01` (the circle) is left |
| objects-blended | two-objects | etc. > Blend All Objects: one object, 8 points, 2 curves |
| show-only-selected | two-objects | etc. > Show Only Select Object: show 0 on the other |
| export-only-selected | two-objects | etc. > Export Only Select Object: export 0 on the other |
| edit-only-selected | two-objects | etc. > Enable Edit Only Select Object: editable 0 on the other |

The side panel shows `patch_obj_00`, so the pictures of export-only-selected
and edit-only-selected look like two-objects; the changed flag is on
`patch_obj_01`.

## Lights, materials, camera

| File | From | Step |
|---|---|---|
| light-point | base-square | Light New: `light_00`, point, at 5, 5, 5, white |
| light-moved | light-point | position typed -1.5, 2, -3 |
| light-spot, light-cylinder, light-area | light-point | type changed |
| light-shadowless | light-point | Shadowless ticked |
| light-colour | light-point | colour R 10, G 200, B 30 |
| light-two | light-point | Light New again: `light_01` |
| mat-new | base-square | Material New: `material_00`, not used by any object |
| mat-colour | mat-new | Solid Color R 10, G 200, B 30, F 128, T 64 (of 255) |
| mat-checker, mat-hexagon, mat-brick, mat-colormap | mat-new | pigment type changed |
| mat-finish | mat-new | texture: Use Finish ticked |
| mat-assigned | mat-colour | object: Use this material, `material_00` |
| camera-typed | base-square | view B, View > Setting: location 3, 4, -12, look at 1, 2, 0.5, angle 55 |
| everything | two-objects | a point light, a new material, used by `patch_obj_00` |

## Exports (`exports/`)

- `everything.*` and `base-cylinder.*`: all twelve formats the program offers
  for patch objects: mdl (AnimationMaster, "Original"), x, dxf, py
  (Lightflow), mqo, pov (POV-Ray, and MegaPov as `-megapov.pov`), pyg, rib,
  spt, wrl, obj. Export All Objects where the box could be chosen.
  `everything.*` has no faces (no surfaces in it).
- `move-xyz` and `cylinder-moved` in obj, dxf, spt: a second opinion on the
  coordinates. `.obj` is **10 times** the `.hmp` values; `.dxf` and `.spt` are
  the same. In `move-xyz.dxf` the faces have no corners (no surface).
- `mat-assigned.pov`: material colour `rgbft<10/255,200/255,30/255,0.502,0.251>`.
- `light-moved.pov`: light at -1.5, 2, -3.
- `edge-subdivided.spt`, `circle-weight.spt`: curves with their weights.

## Reader

`../../notes/tools/hmp.py` reads all 59: objects, flags, points, curves,
lights, view B's camera, material names and first colour, and which object uses
which. A script compared its numbers with the ones above (56 checks, none
failed). It does not read the rest of the materials, the views, render
settings or curve handles.

## Not here

- Curve handles (Translate CP): dragging with the tool changed no byte.
- Noise (random), Align Points (answered "Please enter a number"), Knife,
  Free Hand, Lathe, Extrude, Clone, Import, Insert of a file: the last six are
  in `..`.
- Surfaces switched on in a view, and hidden points: not saved by the program.
- Background image, image map pigment, material layers 2-5, Mat. Axis
  placing, Polygon Objects, radiosity and MegaPov settings, camera memories.
