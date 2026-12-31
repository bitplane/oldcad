# PolyWog 1.94: finer test files

Made in PolyWog 1.94 by Ben Discoe (Amiga) on FS-UAE, A1200, Kickstart 3.1. PolyWog writes five text formats: Sense8 NFF 2.1 (`.nff`), VideoScape `3DG1` (`.geo`), VR386 (`.plg`), Slim (`.3d`) and, export only, POV-Ray (`.pov`).
45 drawings, 184 files. Every file here was written by PolyWog; the short files that were typed and loaded are not included.

Coordinates are X Y Z in PolyWog units. Objects are named `newobject` or `untitled` unless said. New faces are white (`0xffffff`).

The pictures are of each file opened again after a restart, in the Top view with Fake3D on; the object list below shows the vertex and polygon counts. 153 of the 155 loadable files opened; `pts.nff` and `line.nff` did not (below). The 29 POV files are export only and have no picture. Pictures differ little between some formats because they hold the same mesh. A wireframe can't show an end cap made of one polygon (cyl and cylopen look alike; the list counts differ), normals, colour-free attributes or two-sidedness.

## Not here

- An empty drawing: all five save commands answer "Problem saving: There was nothing in that file."
- Lines: no format writes a line (see `line`); an NFF of an object with no face holds only the header, so its points are lost.
- PolyWog has no text, dimensions, curves, hatches, layers, groups, symbols, line styles or units, so there is nothing to draw for them. Bevel, Unfold and Convex Hull are disabled in the menu.
- Not made: move/rotate/scale by dragging (no typed values), Spin, Merge Vertices, Spread edges, Flatten, the other regular solids (Octahedron, Cube, Dodecahedron, Cuboctahedron), GEO detail polygons (syntax unknown).
- Names with spaces: the NFF loader refuses them (error 2005). NFF `viewpos`/`viewdir` are read and not written back.

## Drawings

In Pictures, ✗ marks a file that did not open.

| Drawing | What is in it | Pair of / differs in | Files | Pictures |
| --- | --- | --- | --- | --- |
| pts | Clicked in the Top view: 4 points (±50,0,±50), no face |  | nff geo plg 3d | nff ✗ geo plg 3d |
| line | Clicked in the Top view: 2 points (±50,0,0) joined with Create > Line, no face | pts | nff geo plg 3d | nff ✗ geo plg 3d |
| tri | Clicked in the Top view: A(-50,0,-50) B(50,0,-50) C(0,0,50), Poly3 clicked A B C; face 0 1 2 | base | nff geo plg 3d pov | nff geo plg 3d |
| tricw | Same points, Poly3 clicked A C B; face 0 2 1 | tri: winding | nff geo plg 3d pov | nff geo plg 3d |
| tri2s | Same as tri with the Bothsides button on | tri: two-sided | nff geo plg 3d pov | nff geo plg 3d |
| trinorm | tri.nff loaded, Operations > Autogenerate vertex norms; normal (0,-1,0) on all 3 vertices | tri: normals | nff geo plg 3d pov | nff geo plg 3d |
| trimirror | tri.nff loaded, Flip/Swap XYZ > Flip Z about the origin; Z negated: (-50,0,50) (50,0,50) (0,0,-50) | tri: mirrored | nff geo plg 3d pov | nff geo plg 3d |
| uv | Loaded from a short NFF typed by us, then saved again: tri with normals (0,-1,0) and UV (.125,.25) (.75,.375) (.5,.875) | trinorm: UV | nff geo plg 3d pov | nff geo plg 3d |
| view | Loaded from a short NFF typed by us, then saved again: tri with header lines `viewpos 0 0 -200` and `viewdir 0 0 1`, object named view. PolyWog drops both lines | tri: nothing left but the name | nff | nff |
| big | Loaded from a short NFF typed by us, then saved again: (±100000,0,-100000) and (0,50000,100000), one face | large numbers | nff geo plg 3d pov | nff geo plg 3d |
| frac | Loaded from a short NFF typed by us, then saved again: 8 points (±12.5,0,-12.5) (0,0,12.5) (±0.4,0,±0.6) (±1.5,0,±2.5) (0.125,7.75,-7.75), one face on the first three | fractions, negatives | nff geo plg 3d pov | nff geo plg 3d |
| long | Loaded from a short NFF typed by us, then saved again: triangle (±25,0,-25) (0,0,25) in an object with a 40-character name | long name | nff geo plg | nff geo plg |
| quad | Clicked in the Top view: 4 points (±50,0,±50), one Poly4 | pts: a face | nff geo plg 3d pov | nff geo plg 3d |
| pent | Clicked in the Top view: 5 points, one 5-corner Poly |  | nff geo plg 3d pov | nff geo plg 3d |
| two | Loaded from a short NFF typed by us, then saved again: two triangles, (-60,0,-20) (-20,0,-20) (-40,0,20) and (20,0,-20) (60,0,-20) (40,0,20) | base | nff geo plg 3d pov | nff geo plg 3d |
| two-erased | two loaded, the left triangle area-selected and Edit > Erase: 3 points, 1 face are left, nothing of the erased one stays | two: deleted | nff geo plg 3d pov | nff geo plg 3d |
| two-objects | tri.nff and tetra.nff loaded, then Save All to NFF: two objects in one file (NFF only) | tri + tetra | nff | nff |
| tetra | Polyhedra > Tetrahedron, defaults (edge 100) | base | nff geo plg 3d pov | nff geo plg 3d |
| stellate | tetra, Select All, Stellate magnitude 25, radially, from each polygon centre: 8 points, 12 triangles | tetra: stellated | nff geo plg 3d pov | nff geo plg 3d |
| icosa | Polyhedra > Icosahedron, defaults (edge 100): 12 points, 20 triangles | base | nff geo plg 3d pov | nff geo plg 3d |
| freq2 | icosa, Frequency Tesselation 2: 42 points, 80 triangles | icosa: subdivided | nff geo plg 3d pov | nff geo plg 3d |
| geodesic | freq2, Normalize all vertices | freq2: rounded | nff geo plg 3d pov | nff geo plg 3d |
| box | Polyhedra > Box: Width (X) 100, Height (Y) 50, Depth (Z) 25; 8 points, 6 quads | base | nff geo plg 3d pov | nff geo plg 3d |
| boxacad | Same box saved with View > AutoCAD Axes. **Files are byte for byte those of box**: the axis choice is not saved | box: view axes | nff geo plg 3d | nff geo plg 3d |
| boxvr | Same box saved with View > VR386/Vscape Axes (NFF, GEO only). Also identical to box | box: view axes | nff geo | nff geo |
| boxtri | box, Operations > Subdivide Quads: 8 points, 12 triangles | box: subdivided | nff geo plg 3d pov | nff geo plg 3d |
| dual | box, Operations > Create Dual: 6 points, 8 triangles (object name dual_untitled) | box: dual | nff geo plg 3d pov | nff geo plg 3d |
| extrude | quad.nff loaded, Select All, Extrude magnitude 50, Linear, Single wall: points at Y=0 and Y=50, 6 quads | quad: extruded | nff geo plg 3d pov | nff geo plg 3d |
| cyl | Cylinder radius 50, height 100, 8 divisions, single polygon at each end: 16 points, 10 faces | base | nff geo plg 3d pov | nff geo plg 3d |
| cyltri | Same, triangles for the ends: 18 points, 24 faces | cyl: end caps | nff geo plg 3d pov | nff geo plg 3d |
| cylopen | Same, no polygon at the ends: 16 points, 8 faces | cyl: end caps | nff geo plg 3d | nff geo plg 3d |
| cylnorm | cyl with Create vertex normals: the ends get points of their own (32 points, 10 faces); the 16 side points carry normals | cyl: normals | nff geo plg 3d | nff geo plg 3d |
| cone | Cone radius 50, height 100, 8 divisions, triangles for the end: 10 points, 16 triangles | base | nff geo plg 3d pov | nff geo plg 3d |
| conep | Same, single polygon for the end: 9 points, 9 faces | cone: end cap | nff geo plg 3d pov | nff geo plg 3d |
| globe | Globe radius 50, phi 4, theta 8: 26 points, 32 faces (triangles and quads) | base | nff geo plg 3d pov | nff geo plg 3d |
| many | Globe radius 100, phi 16, theta 24: 362 points, 384 faces | globe: many faces | nff geo plg 3d pov | nff geo plg 3d |
| torus | Torus radii 80 and 20, phi 6, theta 12: 72 points, 72 quads |  | nff geo plg 3d pov | nff geo plg 3d |
| col | Loaded from a short NFF typed by us, then saved again: 20 triangles, one colour each, the last four two-sided (table in notes/format.md) | colours | nff geo plg 3d pov | nff geo plg 3d |
| colgeo | col.geo loaded back, saved as NFF: what the GEO loader keeps | col | nff | nff |
| col2 | col.geo loaded back, saved as GEO again | col | geo | geo |
| colplg | col.plg loaded back, saved as NFF | col | nff | nff |
| col3d | col.3d loaded back, saved as NFF | col | nff | nff |
| col3 | col.3d loaded back, saved as GEO | col | geo | geo |
| codes | Typed GEO with colour codes 0..16, 255, 0x00ff0000, 0x12345678 (one triangle each), loaded and saved | colour codes | nff geo plg | nff geo plg |
| desc | Typed PLG with 20 surface descriptors (one triangle each), loaded and saved | descriptors | nff geo plg 3d | nff geo plg 3d |

## Files that are byte for byte the same

- `box`, `boxacad`, `boxvr`: the view's axis convention is not saved.
- `tri`, `tri2s`, `trinorm`, `uv` in `.3d`, `.geo`, `.pov` (and the first three in `.plg`): these formats have no two-sided flag, normals or UV. Their `.nff` files differ.
- `box.pov`, `cyl.pov`, `extrude.pov`, `pent.pov`, `quad.pov`, `torus.pov`: a comment only, because no face has three corners.
- `pts.nff`, `line.nff`: the header only.

## Checked with the reader

`../../notes/read_polywog.py` reads all 184 files. Compared by script with the typed numbers: vertex and face counts, typed coordinates, box, sphere, torus, cylinder and cone sizes, normals, UV and the two-sided flag agree. Two things differ from the input by design: PLG coordinates are truncated, and `two` lists its faces in reverse order of the typed input (PolyWog reverses face order when loading).

## Files that did not open

- `line.nff`: "NFF file has a bogus viewpoint (error 2006)": a loose line with no face, again header only
- `pts.nff`: "NFF file has a bogus viewpoint (error 2006)": PolyWog wrote the three header lines only and cannot load its own file
