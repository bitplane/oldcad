# Test drawings made in Metasequoia LE 2.1a (by O.Mizno, 1998-2003)

All drawn by us in the program (in Wine). `pictures/NAME.png`: the .mqo opened again after a restart, OpenGL view
(`pictures/all-reopened.png` is all of them). `check.bmp`: our own 64x64 checker (16 px squares, one blue) used as a texture.

| file (.mqo) | what is in it | saved: vertices / faces |
|---|---|---|
| blob_polygonised | blob_two after Polygonise: mesh in obj2. | 0 / 0, 150 / 296 |
| blob_two | Two sphere blobs, overlapping (obj1 itself is empty). | 0 / 0 |
| box | Primitive: box, defaults (-100..100). Base of most pairs. | 8 / 6 |
| box_angle30 | box with smoothing angle 30 (was 59.5). | 8 / 6 |
| box_delface | box with the top face deleted. | 8 / 5 |
| box_doubleside | box, double side face (all). | 8 / 12 |
| box_extrude | box, top face extruded by 10. | 12 / 10 |
| box_flatshade | box with Smoothing unticked. | 8 / 6 |
| box_hidden | box with Visible unticked (picture is empty: correct). | 8 / 6 |
| box_inverted | box, all faces inverted. | 8 / 6 |
| box_locked | box with Lock ticked. | 8 / 6 |
| box_meshsmooth | box after Object > Mesh smoothing. | 98 / 96 |
| box_name | box with the object renamed part_a. | 8 / 6 |
| box_spline1 | box + Patch Spline Type1. | 8 / 6 |
| box_spline2 | box + Patch Spline Type2. | 8 / 6 |
| box_triangulated | box, Triangulate selected faces (all). | 8 / 12 |
| cone | Primitive: cone U8 V1 R100 H200. | 10 / 16 |
| cylinder | Primitive: cylinder U8 V1 R100 H200. | 18 / 24 |
| flat | Primitive: flat, defaults (200 x 200 in XZ). | 4 / 1 |
| mat | box + material mat1 (white, defaults) on all faces. | 8 / 6 |
| mat_alpha | mat with alpha 0.5. | 8 / 6 |
| mat_red | mat with colour S=100, i.e. red. | 8 / 6 |
| mat_tex | mat with texture check.bmp. | 8 / 6 |
| mirror_frozen | offbox_mirror_join after Object > Freeze (Mirror). | 16 / 12 |
| offbox | Box made at X=150 (x 50..250). | 8 / 6 |
| offbox_mirror_join | offbox + Mirroring Joined, axis X. | 8 / 6 |
| offbox_mirror_sep | offbox + Mirroring Separated, axis X. | 8 / 6 |
| profile | One line drawn with Create > Line in the side view. | 2 / 1 |
| profile_lathe | profile + Lathe (Y, 12 segments). | 2 / 1 |
| roundbox | Primitive: rounded box, round 20, 4 segments. | 120 / 182 |
| roundcyl | Primitive: rounded cylinder, defaults. | 82 / 88 |
| sphere | Primitive: sphere U8 V8 R100. | 58 / 64 |
| torus | Primitive: torus U8 V8 in 80 out 100. | 64 / 64 |
| triangle | One triangle drawn with Create > Tri. | 3 / 1 |
| tube | Primitive: tube U8 V1 in 80 out 100 H200. | 32 / 32 |

## Exports
`exp.suf .atr .dxf .cob .x .sce .rds .pov`: `mat_tex.mqo` (textured box) written by SaveAs with each dialog's defaults.
`exp.suf`, `exp.dxf`, `exp.cob` were opened again (`pictures/exp_suf.png` etc.): SUF and COB give the box, without the
texture showing; DXF gives it inside out. The other types can't be opened by LE, so they have no pictures.
`.cob` names the program's texture folder `C:\mq\Texture\`.

## Second round (each reopened after a restart; picture pictures/NAME.png)
- `box_scale_x05.mqo`: box, all selected, Scale > Number, X 0.5, "Proportionally" off (pair: box).
- `box_rot_y45.mqo`: box, Rot > Number, Y axis, Angle 45 (pair: box).
- `box_bevel.mqo`: box, Bevel tool on the front upright edge, 30 (pair: box; 12 v, 7 f, small holes at the corners).
- `box_extrude_bevel.mqo`: box, Extrd tool in Bevel mode dragged on the top face (pair: box; box_extrude is the plain kind; 12 v, 10 f).
- `box_knife_straight.mqo`: box, Knife "Cut straight faces" across the top (pair: box; 12 v, 10 f).
- `box_knife_cut.mqo`: box, Knife "Cut with a knife", one level line across (13 v, 14 f, triangles and quads).
- `box_wire_split.mqo`: box, Wire tool 2 (split a rectangle) on the top (pair: box; 8 v, 7 f).
- `box_round.mqo`: box, all selected, Selected > Round, Length 10 (24 v, 26 f).
- `box_moveface.mqo`: box, top face selected, Selected > Move faces to a new object (two objects; pair: box).
- `box_spline2_frozen.mqo`: box_spline2 after Object > Freeze with Patch ticked (pair: box_spline2; 98 v, 96 f).
- `sphere_reduced.mqo`: sphere after Object > Reduce polygons, default 57 vertices (pair: sphere; 110 triangles).
- `mat_uv_u025.mqo`: mat_tex with all selected, UV tool, U 0.25 (pair: mat_tex; only UV values differ).
- `mat_map_cyl.mqo`: mat_tex with Map tool, cylinder, "Fit selected", OK (pair: mat_tex; only UV values differ).
- `cup.mqo`: the worked model in explored.md: square cup, blue material mat1, Mesh smoothing (226 v, 224 f).
- `lib.mqm`: Material panel > Misc > Save to file, one red material mat1 (from mat_red). Load from file brought it back into a new document; no picture.

- `owl.mqo` (picture `owl.png`, taken after a restart and File > Open): the owl from the film, a wooden barn owl to scare pigeons. Two objects. `obj1`: half a body (box 100 x 300 x 140 cut in four rows, inner faces on X=0 removed), mirrored Separated on X, patch Spline Type2, segment 8. `obj2`: eyes and pupils (scaled spheres), beak (sphere on X=0) and one foot (box), mirrored on X. Five materials: brown, cream, yellow, near-black, orange. Saved as MQO only.

## Written by oldcad

- `written/flat.mqo` is a sheet with a box, a circle, two areas and a text.
- `written/lawn.mqo` is `owl.mqo` with a green square and a line.
- `written/textures.mqo` is four boxes: `QUARTERS.BMP` on all sides, the same two times across and three times up, the same tinted red, and
  a box that can be seen through. It was opened and looked at in the GL view, and not saved. We made the picture.
- `written/moved.mqo` is `box_spline2.mqo` in another place with another name.
- `written/cages.mqo` has curved patches where three to six faces meet, lathes round each axis, and joined mirrors with
  and without a limit. `cages.dxf` is what Metasequoia exported from it, with a layer for each object.

Metasequoia LE opened all five. The `-kept` copies are what it saved again with **File > SaveAs**, which are the same
but for `ortho`, as it was in perspective.
