# Finer test drawings from Inquire Design 2.05 (Inquire Software Technologies AG, Munich, 1997-99)

Made in the program (under Wine 11, 1 Jan 2027) by scripted mouse and keys. Units are metres; Y is up.
`projects/NAME.ipf` goes with its folder `projects/.NAME/` (hidden; keep both). `pictures/NAME.png`: opened again after a restart, Isometric, 1 m grid on.
`exports/NAME.dxf` and `NAME_vrml1.wrl`: the same objects, default export options. `mixed` also has every other type that writes data
(IGES is refused and .rib comes out empty). Projects with nothing in them have no export (nothing can be selected).

All projects opened again. The numbers in the table are read from the saved files by `../../notes/tools/readproj.py`;
`check_fine.py` there compares the typed values with them and `check_dxf.py` compares every DXF with its project (all agree).

## Base

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| base | One Cube1, coarse (26 points, 48 triangles), default material: ambient 0.5, diffuse 0.371, specular 0.4, emissive 0, shininess 0.5, transparency 0 | 48 tri; x 0..1 y 0..1 z 0..1 |  |

## Properties (Edit > Properties on the base cube)

After OK in this dialog the stored specular is 0.398, not 0.4, whatever was changed. A palette colour is stored as 0.996 (255/256), not 1.

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| colour-diffuse-blue | Diffuse = blue swatch | 48 tri; x 0..1 y 0..1 z 0..1 | base: diffuseColor 0 0 0.996 |
| colour-diffuse-green | Diffuse = lime swatch | 48 tri; x 0..1 y 0..1 z 0..1 | base: diffuseColor 0 0.996 0 |
| colour-ambient-red | Ambient = red swatch | 48 tri; x 0..1 y 0..1 z 0..1 | base: ambientColor 0.996 0 0 |
| colour-specular-yellow | Specular = yellow swatch. Looks like base in this view | 48 tri; x 0..1 y 0..1 z 0..1 | base: specularColor 0.996 0.996 0 |
| colour-emissive-magenta | Emmisive = magenta swatch | 48 tri; x 0..1 y 0..1 z 0..1 | base: emissiveColor 0.996 0 0.996 |
| shininess-max | Shininess slider at its right end | 48 tri; x 0..1 y 0..1 z 0..1 | base: shininess 1 |
| shininess-zero | Shininess slider at its left end | 48 tri; x 0..1 y 0..1 z 0..1 | base: shininess 0 |
| transparency-half | Transparency slider 50 steps from the left | 48 tri; x 0..1 y 0..1 z 0..1 | base: transparency 0.5 |
| transparency-max | Transparency slider at its right end: the picture shows no cube | 48 tri; x 0..1 y 0..1 z 0..1 | base: transparency 1 |
| fitness-max | Fitness slider at its right end | 48 tri; x 0..1 y 0..1 z 0..1 | base: .proj line `12 1.000000` |
| fitness-zero | Fitness slider at its left end | 48 tri; x 0..1 y 0..1 z 0..1 | base: .proj line `12 0.000000` (the default writes no line) |
| name-plain | Name = `Box 7` | 48 tri; x 0..1 y 0..1 z 0..1 | base: .proj line `11 Box 7` |
| name-accents | Name = `Würfel été ça` | 48 tri; x 0..1 y 0..1 z 0..1 | base: cp1252 in .proj; exports turn the accents and spaces into `_` |
| name-long | Name = `abcdefghij` 30 times (300 characters). **Exporting it closed the program**: VRML 1 left an empty file (not kept); DXF was written, with the layer name cut to 127 characters, and then an error box came | 48 tri; x 0..1 y 0..1 z 0..1 | base: long string |
| name-empty | Name box emptied | 48 tri; x 0..1 y 0..1 z 0..1 | base: .proj line `11 ` with nothing after the space; DXF layer is `unnamed0` |
| type-wall | Type box: typed `Wall` | 48 tri; x 0..1 y 0..1 z 0..1 | base: .proj `10 6`; .name/types gets `6 Wall` |

## Move, Rotate, Scale (typed values)

Scale is about the centre (0.5 0.5 0.5), rotation too. The values are written into the mesh points. Each picture is fitted to the window: the 1 m grid shows where the cube is.

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| move-negative | Move X -3, Y -2, Z -1 | 48 tri; x -3..-2 y -2..-1 z -1..0 | base: points |
| move-large | Move X 100000 | 48 tri; x 100000..100001 y 0..1 z 0..1 | base: points |
| move-fraction | Move X 0.125, Y -0.25, Z 0.375 | 48 tri; x 0.125..1.125 y -0.25..0.75 z 0.375..1.375 | base: points |
| move-tiny | Move X 0.001, Y 0.002, Z 0.003 | 48 tri; x 0.001..1.001 y 0.002..1.002 z 0.003..1.003 | base: points |
| scale-uneven | Scale X 2, Y 0.5, Z 3 | 48 tri; x -0.5..1.5 y 0.25..0.75 z -1..2 | base: points |
| scale-small | Scale 0.01 on all three | 48 tri; x 0.495..0.505 y 0.495..0.505 z 0.495..0.505 | base: points |
| scale-large | Scale 1000 on all three | 48 tri; x -499.5..500.5 y -499.5..500.5 z -499.5..500.5 | base: points |
| scale-x-minus1 | Scale X typed as -1: **the program used 0.001**, so the cube is a 1 mm slab | 48 tri; x 0.4995..0.5005 y 0..1 z 0..1 | base: points |
| rotate-x30 | Rotate X 30 degrees | 48 tri; x 0..1 y -0.183..1.183 z -0.183..1.183 | base: points |
| rotate-y30 | Rotate Y 30 degrees | 48 tri; x -0.183..1.183 y 0..1 z -0.183..1.183 | base: points |
| rotate-z-minus30 | Rotate Z -30 degrees | 48 tri; x -0.183..1.183 y -0.183..1.183 z 0..1 | base: points |
| units-mm-move | Preferences unit MILLIMETERS, then Move X 1000 (unit put back to METERS afterwards) | 48 tri; x 1.0001..2 y 0..1.0001 z 0..1.0001 | base: stored in metres: x 1..2; the unit is not in the file |
| smooth | Smooth, range moved about ten steps from "rough", green button, accept | 48 tri; x -0.0292..1.0292 y -0.0292..1.0292 z -0.0319..1.0319 | base: points moved outwards, same triangles |
| view-front-wireframe | Display > Wireframe and View > Front before saving. Opened again it shows the usual view | 48 tri; x 0..1 y 0..1 z 0..1 | base: nothing but the date: the view is not stored |

## Simple shapes (Tools > Insert Simple Shape, coarsest triangulation)

Only shapes not in `../projects` already. Name in the file = name in the list (Ellipsoid3_2, Trunc_Cone3).

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| shape-inventorcone | One inventorcone | 6 tri; x -0.866..0.866 y -1..1 z -1..0.5 |  |
| shape-cone2 | One cone2 | 24 tri; x 0..3 y -0.5..0.5 z -0.5..0.5 |  |
| shape-cone3 | One cone3 | 24 tri; x 0..0.5 y -0.5..0.5 z -0.5..0.5 |  |
| shape-trunccone3 | One trunccone3 | 32 tri; x 0..3 y -0.5..0.5 z -0.5..0.5 |  |
| shape-cube2 | One cube2 | 48 tri; x 0..1 y 0..1 z 0..2 |  |
| shape-cube3 | One cube3 | 48 tri; x 0..1 y 0..1 z 0..10 |  |
| shape-inventorcylinder | One inventorcylinder | 12 tri; x -0.866..0.866 y -1..1 z -1..0.5 |  |
| shape-cylinder3 | One cylinder3 | 32 tri; x 0..0.25 y -0.5..0.5 z -0.5..0.5 |  |
| shape-ellipsoid2 | One ellipsoid2 | 48 tri; x -0.5..0.5 y -0.3..0.3 z -0.1..0.1 |  |
| shape-ellipsoid3-2 | One ellipsoid3-2 | 24 tri; x -0.5..0 y -0.25..0.25 z -0.35..0.35 |  |
| shape-inventorsphere | One inventorsphere | 8 tri; x -1..1 y -1..1 z -1..1 |  |
| shape-sphere2 | One sphere2 | 24 tri; x -1..1 y -1..1 z -1..0 |  |
| shape-torus2 | One torus2 | 128 tri; x -0.75..0.75 y -0.75..0.75 z -0.25..0.25 |  |
| shape-torus3-2 | One torus3-2 | 64 tri; x -0.9..0 y -0.9..0.9 z -0.4..0.4 |  |
| shape-tube3 | One tube3 | 128 tri; x 0..0.25 y -0.5..0.5 z -0.5..0.5 |  |
| shape-tube6 | One tube6 | 128 tri; x 0..0.25 y -0.5..0.5 z -0.5..0.5 |  |

## Objects, groups, models, history

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| empty | New project saved with nothing in it (looks like all-deleted and delete-saved, rightly) | no mesh |  |
| all-deleted | Cube inserted, Select All, Delete, then first save: nothing of the cube is in the files | no mesh | empty: nothing |
| delete-saved | Cube saved, then Delete, Save again: the cube is still there in Projects/1.proj and Graphics/5.iv (milestone 1); milestone 6 is empty | no mesh | all-deleted: history keeps the object |
| duplicate | Edit > Duplicate: two cubes, the copy shifted +0.1, -0.1, +0.1 | 96 tri; x 0..1.1 y -0.1..1 z 0..1.1 | base: second object |
| duplicate-deleted | Duplicate, then Delete (removes the copy) | 48 tri; x 0..1 y 0..1 z 0..1 | base: same as base apart from counters and date |
| copy-paste | Copy, Paste: two cubes in exactly the same place (looks like base) | 96 tri; x 0..1 y 0..1 z 0..1 | duplicate: position of the copy |
| two-one-blue | Cube1 coloured blue, then Sphere1 inserted | 96 tri; x -0.5..1 y -0.5..1 z -0.5..1 | base: two items, two materials |
| glue-two | Cube1 and Sphere1, Select All, Manipulation > Glue: one object with no name, 49 points, 96 triangles | 96 tri; x -0.5..1 y -0.5..1 z -0.5..1 | ../projects/two_shapes: one item |
| group-regrouped | Cube1 + Sphere1 grouped, Tube1 inserted, Select All, Group again. The result is **not nested**: one group (id 6) with three items, and the first group (id 5) left behind empty | 224 tri; x -0.5..1 y -0.5..1 z -0.5..1 | group-ungrouped: groups |
| group-ungrouped | Cube1 + Sphere1 grouped, then ungrouped: two plain items again, ids and order changed (Sphere1 5, Cube1 6) | 96 tri; x -0.5..1 y -0.5..1 z -0.5..1 | ../projects/two_shapes: ids |
| model-added | Cube1 and (after New > Model) Sphere1. The sphere still went into the first model: the second model is empty | 96 tri; x -0.5..1 y -0.5..1 z -0.5..1 | modelset-added: model / model set |
| modelset-added | The same with New > Model Set: an empty second model set | 96 tri; x -0.5..1 y -0.5..1 z -0.5..1 | model-added: model / model set |
| many-16 | Duplicate of everything, four times: 16 cubes, many in the same places (steps of 0.1) | 768 tri; x 0..1.4 y -0.4..1 z 0..1.4 | base: object count |
| many-256 | The same eight times: 256 cubes, 12288 triangles | 12288 tri; x 0..1.8 y -0.8..1 z 0..1.8 | many-16: object count |
| milestones-3 | Save; Move X 2, Save; Move Y 2, Save. Projects 1, 6, 10 and meshes 5, 9, 13 are all kept; current = 10 | 48 tri; x 2..3 y 2..3 z 0..1 | base: history |
| mixed | Cube1 named `Base`, blue, moved X 2; Sphere1 added; both moved Y 2; Torus2 added at the origin. Exported in every type that writes data | 224 tri; x -0.75..3 y -0.75..3 z -0.5..1 |  |

## Extrusion (Tools > Extrusion, drawing plane facing the front, z is the depth)

Points are placed with the mouse, so they are within 1 cm of the values given. Walls only, no end caps. The objects have no name. Depth as the program gave it.

| name | what was done | read from the file | pair of: differs in |
|---|---|---|---|
| extrude-square | Four segments: square (0,0) (0.5,0) (0.5,0.5) (0,0.5) | 80 tri; x -0.0046..0.4973 y 0.0046..0.5064 z -0.0502..0 |  |
| extrude-triangle | Three segments: (-0.5,-0.5) (0.5,-0.5) (0,0.5) | 64 tri; x -0.5064..0.4973 y -0.4973..0.5064 z -0.1004..0 | extrude-square: outline |
| extrude-nurbs | NURBS curve, control points (-0.6,0) (-0.3,0.6) (0.3,-0.6) (0.6,0) | 24 tri; x -0.6067..0.5976 y -0.1648..0.1739 z -0.1204..0 | extrude-square: curve |
| revolve-segment | One segment x = 0.5, y -0.4..0.4, rotational sweep (90 degrees) about the axis at the plane's right edge (x = 1) | 8 tri; x 0.4973..1 y -0.3969..0.406 z 0..0.5027 | extrude-square: rotation |

## Not here, and why

* Already in `../`: default and fine cube, red cube, Cube1 moved/scaled/turned, one of each main shape, two shapes and a group, mirroring, a feature line, three extrusions, the seven-part knob.
* The program has no points, lines, text, dimensions, hatches, layers, symbols, lights or views in its files.
* A second feature line or an open one, Combine, Interchange, Substitute, Exchange, Snap, Stretch, Deform and Polymesh edits: these need picking in the 3D view and were not made.
* Milestones switched off, and import of outside files: not made.

## Traps seen while making these

* Opened again, a project with several colours can be drawn all in one of them (`two-one-blue` and `mixed` showed a grey cube). Views > Front, then Isometric, draws it right; the file was right all along.
* Program settings that are not in the project and carry over from one project to the next: display mode, grid, unit, selection mode (Model/Group/Item).
* The trial reminder box appears every minute or two and swallows keys; every file here was checked against what was typed.
