# Test drawings made in Anim8or 0.9 (R. Steven Glanville, build of 29 January 2005)

All made in the program, under Wine 11. `.an8` is its own text format (see `../notes/format.md`). Units are the program's own.
`pictures/NAME.png` is the drawing opened again after a restart of the program (Front view, smooth shading).
Paths inside files are `C:\a8\...`. `check.bmp` is our 64x64 two-colour checker used as a texture.

## Pairs that differ in one thing
| base | variant | the difference |
|---|---|---|
| sphere-base (diameter 40, lon 12 lat 8, at origin, name sphere01, default material) | sphere-d60 | diameter 60 |
| | sphere-moved-x10 | origin (10 0 0): a `base{origin}` chunk appears |
| | sphere-named | name "ball" |
| | sphere-lon24 | longlat 24 8 |
| | sphere-geodesic | Geodesic, 2 divisions: `geodesic{2}` replaces `longlat` |
| cube-base (40x40x40, divisions 1 1 1, origin) | cube-tall | size 40 60 40 |
| | cube-divx2 | divisions 2 1 1 |
| | cube-red | material "red" (ambient and diffuse RGB 255 0 0) |
| cube-red | cube-red-trans | Trans field 0.5: `alpha{127}` |
| cube-red | cube-texture | diffuse texture "check" (decal), plus the `texture{}` chunk |
| cube-mesh (cube converted to mesh) | cube-mesh-pointmoved | one corner (20 20 20) dragged to about (30.8 30.6 20) |
| | cube-mesh-faceextruded | one face extruded by about 11.3 (12 points, 10 faces) |
| cylinder-base (diameter 20, length 40, 12x8, both caps, stands on origin along +Y) | cylinder-taper | top diameter 10 |
| | cylinder-open-end | End cap unchecked (no `capend{}`) |
| lathe-src (one 3-knot curve spline) | lathe | the same spline plus the mesh lathed from it (12 sections, Y axis, ends closed) |
| figure-onebone (root + bone01 length 20) | figure-twobones | bone02 (length 30) inserted between root and bone01 |
| figure-twobones | figure-skin | object01 attached to bone01, a 10-diameter sphere on bone02 |
| figure-zfree (bone01 free on Z, -90..90; sequence02 and scene01 empty of keys) | seq-onekey | one joint-angle key: bone01 Z, frame 12, 45 degrees |

## Others
- tetrahedron, icosahedron: built-in solids (saved as meshes). ngon: hexagon spline (closed). ngon-fill: it filled. ngon-extrude: it extruded (default length 20, 10 segments).
- spline-line: two straight segments (corner knots). spline-curve: 3 smooth knots. text: "Ab8", Arial 100.
- cube-to-subdiv: cube converted to a subdivision object (working 2, final 3).
- group-cube-sphere: a 40 cube and a sphere in a group. two-objects: object01 (cube) and object02 (sphere) in one project.
- cylinder-modifier: a cylinder inside a taper modifier (amount 0).
- seq-nokeys: figure + sequence with no keys and no joint limits. scene-figure: the figure placed in scene01 (camera01), no keys.
- scene-full: figure, keyed sequence and scene in one file (the sequence is NOT attached to the scene's figure).
- import-obj, import-3ds: exports/cube-texture.obj / .3ds imported into an empty project. OBJ loses material and texture; 3DS keeps both, gives 12 triangles in a group.

## exports/
- cube-texture.{3ds,obj,vtx,c}: Object > Export of cube-texture (there is no LWO export; no .mtl is written with the OBJ).
- scene-render-frame0.bmp: Render > Render to File, BMP, 160x120 (first of 72 numbered frames).
- scene-6frames.avi: AVI, 160x120, frames 0-5, "Full Frames (Uncompressed)".

## Figures, sequences, scenes, imports, point editing
| file | what is in it |
|---|---|
| `seq-twokeys.an8` | figure with a jointed bone; sequence of 40 frames with two keys on bone01 Z: frame 12 = 45 degrees, frame 20 = 90 degrees; a scene holding the figure |
| `scene-lights.an8` | the same, plus scene01 (72 frames): figure with sequence02 attached at frame 0, moved from (0,0,0) to (166.32,0,0) with position keys at frames 0 and 24; infinite light01 at (0,200,0) colour 204; cameras camera01 (active) and camera02; target01 (saved as `null`) |
| `import-lwo.an8` | a four-faced solid imported from a LightWave LWOB file: points (±20), surface "blue" (0,0,255) as material |
| `cube-edges-cut.an8` | 40-unit cube mesh with every edge cut in the middle (Cut Edges): 20 points, 6 faces of 8 corners |
| `scene-object.an8` | 40-unit cube standing on the ground (origin 0,20,0) with material "red", placed in scene01 as an object element; default camera, no lights of its own |
| `cylinder-bend90.an8` | a cylinder bound inside a bend modifier with angle 90 (the other modifier file has amount 0) |

## The film's drawing: `mailbox.an8`

A roadside mailbox, made in Anim8or 0.9 (by R. Steven Glanville) for the film, saved there and opened again after a restart (`mailbox-reopened-scene.png`, `mailbox-reopened-object01.png`). 1 unit = 1 inch, x along the box, y up, z to the front.

- `object01`: post, block 4 x 30 x 4 at (0,15,0); shelf, block 17 x 1 x 5.5 at (0,30.5,0); box, block 19 x 5 x 6.5 at (0,33.5,0); roof, cylinder diameter 6.5, length 19, 24 x 1 divisions, from (-9.5,36,0) along +x. Material "wood" (150,100,55) on post and shelf.
- `object02` (the flag): arm, block 0.75 x 9 x 0.25 at (0,4.5,3.5); plate, block 3 x 2.5 x 0.25 at (1.5,7.75,3.5). Material "red" (200,20,20).
- `figure01`: bone of 34.5 carrying object01, then a bone of 6 carrying object02, free on Z, limits 0 to 90, default 0.
- `sequence01`: 48 frames, Z angle 90 at frame 0 (flag down), 0 at frame 24 (flag up).
- `scene01` (72 frames): the figure with the sequence; camera at (42,45,56), default orientation, FOV 60; solid background (150,190,235), ground grid.

In `exports/`: `mailbox.3ds`, `.obj`, `.vtx`, `.c` are `object01` only (Object > Export writes the current object, so the flag is not in them). `mailbox-render0000.jpg` and `mailbox-render0024.jpg` are frames 0 and 24 of Render to File (JPG, quality 90, 1920 x 1080, antialiased). No AVI or BMP of this drawing.
