# hamaPatch 2.9 test drawings (our own, made in the program)

Program: hamaPatch 2.9, (C) 2000-2002, author not named. Each `.hmp` was
saved, the program restarted, the file opened and photographed
(`pictures/NAME.png`). Colours of objects are random unless said. One unit = one grid
square; Y is up; shapes are centred on the origin unless said.

| File | Contents |
|---|---|
| empty.hmp | new document, one empty object |
| sphere, cylinder `cyl`, cone, box, plane, square, star | one built-in shape each (Model > Insert), 1 unit across, star larger |
| circle4.hmp, circle8.hmp | circle of 4 and of 8 points (pair) |
| cyl_moved_x2.hmp | `cyl` translated X +2 (pair) |
| cyl_scaled_y3.hmp | `cyl` scaled Y x3 (pair) |
| cyl_named.hmp | `cyl` with the object renamed `tube` (pair) |
| two_objects.hmp | cylinder at origin, and second object: sphere at X +2 |
| text_AB.hmp | Model > Text "AB", default font |
| vase_profile_b.hmp | open curve of 4 points (1,0) (1.5,1) (0.6,2.2) (1,3), approximately |
| vase.hmp | that profile lathed: 32 points, 12 curves |
| cyl.dxf, cyl.obj, cyl_moved_x2.dxf, cyl_moved_x2.obj | exports of the moved pair |
| freehand.hmp | one open Free Hand curve, a wave left of the Y axis: 9 points, some lying on each other |
| knife_peak.hmp | `freehand` with one point added by Knife and one point made sharp with Peak (pair) |
| extrude.hmp | Circle(4), Extrude dragged about 2 up: 8 points, 2 rings and 4 straight curves |
| clone.hmp | `extrude` tube plus a Clone of it dragged about 3 to +X (pair) |
| array.hmp | `clone` with the copy arrayed: Count 3, Translate Y 2 (pair): 5 tubes, 40 points |
| material.hmp | `array` with a point light at 5,5,5, `material_00` (solid colour R100 G255 B255) used by the object, object colour red |
| exports/material_povray.pov | POV-Ray scene of `material`, as written |
| pictures/material_render.png | that scene in POV-Ray 3.7, radiosity block removed and light moved to Z -5 |
| sphere_red.hmp, sphere_blue.hmp | sphere with object colour 255,0,0 and 0,0,255 (pair) |
| sphere_light.hmp, sphere_light_moved.hmp | `sphere_blue` with a point light at 5,5,5, then at -5,5,5 (pair) |
| sphere_camera.hmp | `sphere_light_moved` with view B turned by a right drag (pair) |
| sphere_material.hmp | `sphere_blue` with a new, unchanged white material used (pair) |
| imported.hmp | exports/vase.spt imported (object `vase[Layer1]`), then sphere_red.hmp inserted (`patch_obj_00_01`); 3 objects, the first empty |
| exports/vase.* | vase.hmp in: mdl, x, dxf, py, mqo, obj, pyg, rib, spt, wrl |
| exports/vase_megapov.pov, vase_povray.pov | MegaPov and POV-Ray scenes |

`.obj` coordinates are 10 times the `.hmp` ones.

## mortar.hmp (from the film)

A trade sign drawn for the film, three objects: `patch_obj_00` a lathed mortar (gold, 224,170,45; peaked lip and foot), `patch_obj_01` a pestle (red, 172,40,34; two extrusions of Circle(8) and a Sphere, turned -35 about Z), `patch_obj_02` a Box scaled 5.4 x 0.4 x 4.4 at Y -0.2 (green, 36,96,64). Picture, reopened after a restart: `pictures/mortar.png`. Not exported to the other formats.
