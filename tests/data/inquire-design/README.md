# Test drawings from Inquire Design 2.05 (Inquire Software Technologies AG, Munich, 1997-99)

`projects/NAME.ipf` with its folder `projects/.NAME/` (keep both). `pictures/NAME.png`: opened again after a restart, isometric unless noted.
Units metres (display only). "coarse"/"fine" = the two ends of the "Surface Triangulation" slider, "default" = as first shown.

| name | contents |
|---|---|
| cube1, cube1_coarse, cube1_fine | one Cube1 (1 x 1 x 1 from the origin): default, coarse (48 triangles), fine |
| cube_moved | coarse Cube1 moved X +2 |
| cube_scaledx2 | coarse Cube1 scaled X 2 about (0.5,0.5,0.5) |
| cube_rotz45 | coarse Cube1 rotated Z 45 degrees about its centre |
| cube_red | coarse Cube1 with Diffuse Color red (`cube_red_surfaces.png` shows it shaded) |
| cone1, trunccone1 | Cone1, Trunc_Cone1, default |
| cylinder_coarse, ellipsoid_coarse, sphere_coarse, torus_coarse, tube_coarse | Cylinder1, Ellipsoid1, Sphere1, Torus1, Tube1, coarse |
| inventorcube_coarse | InventorCube, coarse |
| two_shapes, two_grouped | coarse Cube1 and Sphere1; the second selected all and grouped |
| boxline | default Cube1 and one freehand line extruded into a thin wall |

`exports/`: the default Cube1 in every export type that wrote data, default options. `cube.idi` equals `cube.iv`. (The `.bmp` export is only a picture of the view; one is kept, `cube_red_moved.bmp`.)
Not there: IGES (refused:
"Export to igs not supported in this version!") and RenderMan .rib (empty), neither of which holds anything. `pictures/import_*.png`: each export
imported into a new project (`wrl1`/`wrl2` = VRML 1/2, `tds` = 3ds).

## Extrusion, mirroring, feature line (second pass)

Drawing plane: 0.1 m grid cells, origin in the middle. Lengths below are metres.

| name | contents |
|---|---|
| extrude_loops | translational extrusion of straight segments: an L (legs 1.0 x 1.0, arms 0.4 wide) and a 0.2 x 0.2 square inside it, depth 0.365 (z -0.101..0.265). One object, 34 points, 36 triangles, **walls only, no end caps**; the program joined the two loops with a diagonal wall (no hole) |
| mirrored | extrude_loops mirrored in the plane across its depth: same coordinates, points in another order, new object id. Picture: after a restart, **front** view, upper part of the shape |
| mirrored_x | then mirrored left-right (x' = -0.005 - x). Picture: after a restart, **front** view, upper part; compare with `mirrored` (left and right swapped) |
| revolve_nurbs | rotational extrusion, default 90 degrees, of a 4-point NURBS curve about the axis at the plane's right edge; 32 triangles, box 0.600 x 0.805 x 0.600 |
| feature_line | Cube1 (432 triangles) with one closed feature line named `belt`, picked along mesh edges on one face |

`exports/lshape.dxf`, `.obj`, `.stl`: extrude_loops, to check axes and scale (unchanged).

## A coloured, moved cube

`projects/cube_red_moved.ipf` (+ folder): a Cube1 (slider at coarse, 48 triangles), moved by X 2, Y 1, Z 0.5 with typed values, Diffuse Color red.
So x 2..3, y 1..2, z 0.5..1.5. `pictures/cube_red_moved.png`: opened again, isometric.

`exports/cube_red_moved.*`: the same object in every type that wrote data, default options (`_vrml1`, `_vrml2`; `.inc` typed with its
extension is the same bytes as `.pov`; `.bmp` is a picture of the view). Vertices checked against the typed values in iv, dxf, obj, stl,
raw, txt, nff, 3ds, pov (header comment), VRML 1 and 2. **COB is different**: centred on the origin and scaled so the longest side is 6
(`cube.cob` likewise). `pictures/import_moved_*.png`: each imported into a new project (all 13 importable ones); the saved meshes have
x 2..3, y 1..2, z 0.5..1.5 except the COB one; red survives in all but raw, stl and obj.

## Gatepost knob (the drawing made in the film)

`projects/Knob.ipf` with `projects/.Knob/`; `pictures/gate_knob.png`: opened again after a restart, then Views > Front and Isometric.
Entered with the unit set to INCHES; the files hold metres (1 in = 0.0254). Seven named objects, one above another along Y
(sizes in inches, X x Y x Z; centre Y):

| name | shape | size | centre Y | colour |
|---|---|---|---|---|
| Button | Sphere1 | 1.2 x 1.2 x 1.2 | 5.3 | yellow |
| Point | Cone1, rotated Z 90 | 2.4 x 3 x 2.4 | 4 | green |
| Ball | Sphere1 | 5.5 x 6 x 5.5 | 0 | green |
| Bead | Torus1, rotated X 90 | 4.4 x 1 x 4.4 | -3.1 | yellow |
| Neck | Cylinder1, rotated Z 90 | 3 x 1.8 x 3 | -3.6 | white |
| Cap | Cube1 | 7.25 x 1.5 x 7.25 | -5.25 | white |
| Post | Cube1 | 5.5 x 3.5 x 5.5 | -7.75 | silver |

`exports/gate_knob.*`: all seven selected, default options. IGES (refused), RenderMan .rib and the .inc beside the second POV
choice came out empty and are left out.
Right after Save As, and again on reopening, the 3D view can show the pieces in one another's colours; the files hold the colours
above, and changing the view (Front, then Isometric) draws them right.
