# PolyWog 1.94 test drawings

The cube, triangle and object-list drawings are unmodified exports of models made in Ben Discoe's Amiga PolyWog 1.94. Coordinates are in PolyWog units. The four editable formats were opened again in PolyWog after restarting the emulator. The two POV-Ray exports were included unchanged by a small render scene. They show what the exporters actually wrote.

## Cube

The Polyhedra > Cube constructor used edge length 100. The object is centred at (0, 0, 0), with eight vertices at the combinations of ±50 along X, Y and Z, and six white quadrilateral faces. The object was named `cube`.

| Drawing | Contents | Picture after opening |
| --- | --- | --- |
| cube.nff | Named cube, eight points and six one-sided white quads | PolyWog |
| cube.geo | Same indexed geometry, VideoScape colour 15 | PolyWog |
| cube.plg | Same indexed geometry, whole-number point coordinates and descriptor `0x0fff` | PolyWog |
| cube.3d | Same indexed geometry and RGB (255, 255, 255) | PolyWog |
| cube.pov | Header only. The exporter drops all six quadrilaterals | POV-Ray, zero objects |
| cube-tri.nff | Same eight vertices after Operations > Subdivide Quads, with twelve one-sided white triangles | PolyWog |
| cube-tri.pov | The same twelve white triangles as independent POV-Ray triangle blocks | POV-Ray, twelve objects |

## Triangle and loose line

The three points of named object `triangle` are (−25, 0, −25), (25, 0, −25) and (0, 0, 25), in that order. Its single triangle uses all three vertices. The palette requester wrote RGB (0, 0, 5) when slot 5 was chosen. The **Bothsides** toolbar toggle was on when the face was created.

A fourth vertex at (35, 0, 0) and a line from the vertex at (25, 0, −25) were added after generating the normals. The editor before export shows the line. In all four exports of that edit, the fourth vertex remains but the edge disappears.

| Drawing | Contents | Picture after opening |
| --- | --- | --- |
| triangle-both.nff | Three points, one two-sided face, RGB (0, 0, 5) | PolyWog |
| triangle-normal.nff | Same as `triangle-both.nff` with one generated (0, −1, 0) normal at each vertex | PolyWog, normals displayed |
| triangle-line.nff | Same as `triangle-normal.nff` plus the fourth point. The line to it is absent | PolyWog |
| triangle-line.geo | Four points, one triangle with colour code 0 | PolyWog |
| triangle-line.plg | Four points, one triangle with descriptor `0x0b05` | PolyWog |
| triangle-line.3d | Four points, one triangle with RGB (0, 0, 5) | PolyWog |
| objects.nff | Save All to NFF with the triangulated `cube` and the four-point `triangle` as two named objects. The cube's triangle order and starting corners changed on re-export, while winding and geometry agree | Triangle current, cube current |

The viewer draws one current object at a time. The objects list in the two Save All screenshots shows that both meshes loaded. The POV scene adds a background, two lights and a camera for the export proof. To render either variant from this directory, use `povray +I../notes/pov-preview.pov +W800 +H600 +A -D` and add `Declare=EmptyCube=1` to render the header-only export.

## Wire cloche from the film

The film starts with an edge-60 icosahedron, divides each face at frequency two, then rounds the vertices about their centre. Erase removes the bottom 17 vertices and 44 triangles. Flatten puts all twelve boundary joints on the same plane. The triangles represent the wire layout in the editor, with the bottom left open.

The saved dome has 25 vertices, 36 triangles and 60 distinct edges. Twelve edges form the rim, with all twelve joints at Y = 0. The crown rises 50.976 units from the rim, and the measured span between opposite rim joints is 101.952 units. The film uses one unit per centimetre.

| Drawing | Contents | Picture after opening |
| --- | --- | --- |
| cloche.nff | The filmed Sense8 NFF 2.1 save, named `Cloche` | PolyWog after restart |
| cloche.geo | VideoScape 3DG1 with the same positions and triangle indices | PolyWog after restart |
| cloche.plg | VR386 mesh with the same triangle indices and whole-number positions | PolyWog after restart |
| cloche.3d | Slim text mesh with the same positions and triangle indices | PolyWog after restart |
| cloche.pov | POV-Ray text with 36 triangles and coordinates repeated per face | POV-Ray 3.7 render |

The render scene includes the unchanged POV-Ray export. It reverses the exported Y direction for the camera and adds lights and a floor. Run `povray +Icloche-preview.pov +Opictures/cloche.pov.png +W900 +H675 +A -D` from this directory.
