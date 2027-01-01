# Imagine 4.0 (Amiga): test objects, one change each

Imagine 4.0, Impulse Inc., 1995, written by Zack Knutson and Scott Kirvan. NTSC version with 68882, on an emulated A1200.
Made in the Detail Editor. `.iob` is an Imagine object (IFF `FORM TDDD`); Imagine units, Z up. The first, plainer set is in
the folder above; nothing here repeats it. Reader: `../../notes/tools/tddd.py`, format: `../../notes/format.md`.

**How they were made.** Each drawing starts with an empty editor, loads its base (the "pair of" column), makes one change
through the menus and requesters, then saves. Numbers in the table were typed, except where a mouse click or drag is named.
So a pair differs in the change named, plus one thing that loading and saving does by itself: a whole-number coordinate may
move by 1/65536 (the y of the base plane).

**Reopened.** After a restart of the emulated Amiga every file was opened again into an empty editor (DXF with Load DXF and
the options as offered), pictured, and saved once more. All 50 `.iob` came back with the same values as the originals (the
reader compared them, allowing 1/65536). The four views are wireframe, so colour, surface, name and texture do not show
there: for those files `NAME-attributes.png` is the Attributes Requester of the reopened file (`-attributes` of a texture file is
its Texture Info). Files that differ only in such things therefore have identical view pictures. The picture itself does not
name the file; that the right one was open is shown by the re-saved values.

| File | What is in it | Pair of | What differs | Pictures (in `pictures/`) |
|---|---|---|---|---|
| plane.iob | The base of most pairs: Add > Primitive > Plane, Width 100, Height 100, 1 x 1 sections. Upright in the X-Z plane, corners at (±50, 0, ±50): 4 points, 5 edges, 2 faces, name PLANE, white |  |  | `plane.png` |
| plane-move-frac.iob | Translate 12.5, -7.25, 0.125 | plane.iob | position and points | `plane-move-frac.png` |
| plane-move-big.iob | Translate -20000, 0, 30000 | plane.iob | position and points, near the ±32768 limit of 16.16 | `plane-move-big.png` |
| plane-rot-x90.iob | Rotate X 90: lies flat | plane.iob | axis vectors and points | `plane-rot-x90.png` |
| plane-rot-y-neg45.iob | Rotate Y -45 | plane.iob | axis vectors and points | `plane-rot-y-neg45.png` |
| plane-scale.iob | Scale 2, 1, 0.5 | plane.iob | SIZE and points | `plane-scale.png` |
| plane-mirror-x.iob | Scale -1, 1, 1 (mirrored) | plane.iob | X of every point changes sign; axis, SIZE, edges and faces stay | `plane-mirror-x.png` |
| plane-scale-tiny.iob | Scale 0.001, 0.001, 0.001 | plane.iob | very small numbers | `plane-scale-tiny.png` |
| plane-axes-rot-z30.iob | Rotate Z 30 with Transform Axes Only | plane.iob | axis vectors only; points do not move | `plane-axes-rot-z30.png` |
| plane-color.iob | Attributes: Color 12, 34, 56 | plane.iob | COLR and CLST | `plane-color.png` `plane-color-attributes.png` |
| plane-reflect.iob | Reflect 10, 20, 30 | plane.iob | REFL and RLST | `plane-reflect.png` `plane-reflect-attributes.png` |
| plane-filter.iob | Filter 40, 50, 60 | plane.iob | TRAN and TLST | `plane-filter.png` `plane-filter-attributes.png` |
| plane-specular.iob | Specular 70, 80, 90 | plane.iob | SPC1 | `plane-specular.png` `plane-specular-attributes.png` |
| plane-hardness.iob | Hardness 111 | plane.iob | PRP2 byte 1 | `plane-hardness.png` `plane-hardness-attributes.png` |
| plane-roughness.iob | Roughness 122 | plane.iob | PRP2 byte 2 | `plane-roughness.png` `plane-roughness-attributes.png` |
| plane-shininess.iob | Shininess 133 | plane.iob | PRP2 byte 3 | `plane-shininess.png` `plane-shininess-attributes.png` |
| plane-brightness.iob | Brightness 144 | plane.iob | PRP2 byte 0 | `plane-brightness.png` `plane-brightness-attributes.png` |
| plane-refr-fog.iob | Refr.Index 1.52 and Fog Length 25.5 (two changes) | plane.iob | PRP2 byte 4 = 52; a FOGL chunk appears | `plane-refr-fog.png` `plane-refr-fog-attributes.png` |
| plane-phong-off.iob | Phong unticked | plane.iob | PRP2 byte 6 | `plane-phong-off.png` `plane-phong-off-attributes.png` |
| plane-light.iob | Light ticked | plane.iob | second half of SHP2; an INT1 chunk appears | `plane-light.png` `plane-light-attributes.png` |
| plane-quickedges.iob | Quick Edges ticked | plane.iob | PRP2 byte 5 = 2 | `plane-quickedges.png` `plane-quickedges-attributes.png` |
| plane-boundingbox.iob | Bounding Box ticked | plane.iob | PRP2 byte 5 = 1 | `plane-boundingbox.png` `plane-boundingbox-attributes.png` |
| plane-name.iob | Obj Name ZETA | plane.iob | NAME | `plane-name.png` `plane-name-attributes.png` |
| plane-name-long.iob | Obj Name typed as ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789; the box keeps 17 characters | plane.iob | NAME | `plane-name-long.png` `plane-name-long-attributes.png` |
| plane-name-empty.iob | Obj Name emptied | plane.iob | NAME all zero | `plane-name-empty.png` `plane-name-empty-attributes.png` |
| plane-tex-checks.iob | Texture textures/Checks, as offered: Check Size 32, second colour 0,0,0 | plane.iob | a TXT4 chunk | `plane-tex-checks.png` `plane-tex-checks-attributes.png` |
| plane-tex-checks-size10.iob | The same, Check Size 10 | plane-tex-checks.iob | first texture parameter | `plane-tex-checks-size10.png` `plane-tex-checks-size10-attributes.png` |
| plane-tex-checks-red.iob | The same as plane-tex-checks, texture Color Red 255 | plane-tex-checks.iob | second texture parameter | `plane-tex-checks-red.png` `plane-tex-checks-red-attributes.png` |
| plane-tex-checks-mix.iob | The same, Mix/Morph Value 0.25 | plane-tex-checks.iob | mix value | `plane-tex-checks-mix.png` `plane-tex-checks-mix-attributes.png` |
| plane-tex-two.iob | Checks added first, then Wood | plane-tex-checks.iob | two TXT4 chunks; Wood, added last, comes first | `plane-tex-two.png` `plane-tex-two-attributes.png` |
| plane-face-random.iob | Functions > Randomize Face Clrs, Random Seed 7 | plane.iob | CLST holds a colour of its own for each face | `plane-face-random.png` |
| plane-sharp-edges.iob | Pick Edges, Pick All, Make > Make Sharp Edges | plane.iob | an EFLG chunk, one byte 8f per edge | `plane-sharp-edges.png` |
| plane-subgroup.iob | Pick Faces, Pick All, Make > Make Subgroup, named WALL | plane.iob | an FGR3 chunk | `plane-subgroup.png` |
| plane-point-deleted.iob | Pick Points, the corner (50, 0, 50) picked and deleted | plane.iob | 3 points, 3 edges, 1 face | `plane-point-deleted.png` |
| plane-point-dragged.iob | Drag Points: the corner (50, 0, 50) dragged with the mouse to (138, 0, 123.67) | plane.iob | one point; SIZE and axis stay | `plane-point-dragged.png` |
| plane4x4.iob | Primitive Plane 100 x 100 with 4 x 4 sections: 25 points, 56 edges, 32 faces | plane.iob | more sections | `plane4x4.png` |
| plane4x4-twist90.iob | Functions > Deformations > Twist, Twist Angle 90, Local Z, Use Axis | plane4x4.iob | points only: -45 degrees at the bottom row to +45 at the top | `plane4x4-twist90.png` |
| plane4x4-taper.iob | Deformations > Taper, Scale Factor 0.5, Local Z, Use Axis, X and Y | plane4x4.iob | only the rows above the axis move; the top row is half as wide | `plane4x4-taper.png` |
| plane4x4-bend.iob | Deformations > Bend, Bend Distance 50, Local Z, Use Axis, in X | plane4x4.iob | only the row at z = 25 moves, by +50 in X | `plane4x4-bend.png` |
| axis-empty.iob | Object > Add > Axis and nothing else: no PNTS, EDGE or FACE. Name AXIS |  |  | `axis-empty.png` |
| mesh-points.iob | On an empty axis, Add Points: 3 loose points clicked in FRONT | axis-empty.iob | 3 points | `mesh-points.png` |
| mesh-edge.iob | Then Add Edges: two of them joined | mesh-points.iob | 1 edge | `mesh-edge.png` |
| mesh-face.iob | Then Add Faces: all three clicked | mesh-edge.iob | 3 edges, 1 face | `mesh-face.png` |
| two-grouped.iob | plane-name (ZETA, translated 200,0,0) and plane, both picked, Group | plane.iob | parent ZETA with child PLANE in one OBJ | `two-grouped.png` |
| group-nested.iob | two-grouped plus plane-color, both picked, Group: the third joins as a second child (renamed PLANE.1) | two-grouped.iob | one more child | `group-nested.png` |
| group-in-group.iob | plane-color loaded first, then two-grouped, Pick All, Group | group-nested.iob | a group inside a group | `group-in-group.png` |
| torus-default.iob | Primitive Torus as offered: Ring Radius 100, Tube Radius 50, 24 x 12 sections, Stagger Points: 288 points, 864 edges, 576 faces |  | many faces | `torus-default.png` |
| sphere-perfect-1.iob | Add > Sphere (mathematical sphere, no mesh), as created |  |  | `sphere-perfect-1.png` |
| sphere-perfect-r25.iob | The same, Transformation > Size 25, 25, 25 | sphere-perfect-1.iob | SIZE | `sphere-perfect-r25.png` |
| ground-moved.iob | Add > Ground, Translate 0, 0, -30 |  |  | `ground-moved.png` |

## DXF exports (Object > Save DXF)

| File | Options | Made from | Pictures |
|---|---|---|---|
| plane-polyface.dxf | Save DXF with the options as offered: default layer, no colour numbers, PolyFace Mesh | plane.iob | `plane-polyface-dxf.png` |
| plane-3dface.dxf | "3D Face" format, default layer, no colour numbers | plane.iob | `plane-3dface-dxf.png` |
| plane-color-byobject.dxf | 3D Face, default layer, "One color per object" starting at 1. The object is 12,34,56: the number is not its colour | plane-color.iob | `plane-color-byobject-dxf.png` |
| plane-layer-walls-color3.dxf | 3D Face, "Specify layer name" WALLS, "Specify color number" 3 | plane.iob | `plane-layer-walls-color3-dxf.png` |
| plane-polyface-walls-color3.dxf | PolyFace Mesh, layer WALLS, colour 3 | plane.iob | `plane-polyface-walls-color3-dxf.png` |
| move-frac-3dface.dxf | 3D Face, layer WALLS, colour 3 (the options of the export before stayed set) | plane-move-frac.iob | `move-frac-3dface-dxf.png` |
| move-frac-3dface-plain.dxf | 3D Face, default layer, no colour numbers | plane-move-frac.iob | `move-frac-3dface-plain-dxf.png` |
| two-grouped-byname.dxf | 3D Face, "Layer name = object name", "One color per object" starting at 3 | two-grouped.iob | `two-grouped-byname-dxf.png` |
| twist90-polyface.dxf | PolyFace Mesh, layer = object name, one colour per object starting at 3 | plane4x4-twist90.iob | `twist90-polyface-dxf.png` |

## About the pictures
- `plane-move-big`: the object is far outside the views, which do not move; they are empty.
- `plane-scale-tiny`: a dot at the origin.
- `plane-quickedges`: drawn by its quick edges only, and it has none, so only the axis shows.
- `mesh-points`: loose points show only in the point modes, so only the axis shows.
- `group-nested`, `group-in-group`: the third plane lies exactly on the second, so two squares show for three objects.
- DXF pictures are the DXF file as Imagine reads it back: PolyFace Mesh comes in as one object `FMESH`, 3D Face as `3DFACE`,
  each with the same points, edges and faces as the object it came from (`two-grouped-byname` and `twist90-polyface`: 8/10/4
  and 25/56/32).

## Not here, and why
- Text and fonts (Spline Editor, Font Object), Forms, Cycle, Stage, Action and rendering: partly in the folder above
  (`forms/`, `cycle/`, `stage/`, `methods/`), not varied here.
- Brush maps: one is in `../methods/flagplane.iob`.
- States, Freeze, Bones, Particles, Latticize, Wave, Applique, Skin, Merge, edited path knots, molds with other settings:
  not made.
- Accented names: not tried.
- Two separate objects in one file: the program does not do it. Saving with two ungrouped objects picked asks
  `Overwrite existing file ?`; see the format notes.
- Units, scale and sheet size: Imagine has no drawing units and no sheet.

## Left open in the reader
`INT1` on a light (12 bytes, meaning unknown), the last 8 bytes of `FGR3`, the per-parameter flags at +126 of `TXT4`,
`PRP2` byte 7, `PTH2` (paths).
