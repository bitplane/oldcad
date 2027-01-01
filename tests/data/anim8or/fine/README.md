# Anim8or 0.9: one of each (fine set)

Made in Anim8or 0.9 (R. Steven Glanville, build of 29 January 2005) under Wine, through its own menus and dialogs. `.an8` is the program's
own text format (`../../notes/format.md`, reader `../../notes/tools/an8.py`). Numbers were typed in the editors unless a row says they came
from a drag. Units are the program's own. Each file was opened again after a restart of the program (the name checked in its Window menu)
and photographed: `pictures/NAME.png`, Front / Top / Left / Perspective in wireframe, smooth shading for materials and some meshes, the
Front view alone for figures, the editor views and time line for scenes. The plain first set, one folder up, is not repeated here.

"Pair" names the file that differs from it in the one thing described.


## Empty files, and a box moved, turned and sized (base: a block 40 x 20 x 10 at the origin, typed in its editor)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `empty-project.an8` | File > New, saved at once: header and environment only, no object |  | yes |
| `project-description.an8` | the same with Window > Project Info filled in: "Test drawing: an empty project with a description.". Empty, like empty-project | empty-project | yes |
| `object-renamed.an8` | box-base with the object named "thing" (Settings > Object). Same picture as box-base: names don't show | box-base | yes |
| `box-base.an8` | block 40 x 20 x 10, divisions 1 1 1, at (0,0,0), name cube01, default material |  | yes |
| `box-negative.an8` | location (-25,-10,-5) | box-base | yes |
| `box-fraction.an8` | location (0.125,-0.25,3.333), size 12.5 x 7.25 x 0.5 | box-base | yes |
| `box-huge.an8` | size 100000 x 50000 x 25000 (written 1e+005); picture framed to fit. **picture is empty**: the views (also with Frame Selected) cannot show a block this large | box-base | yes |
| `box-tiny.an8` | size 0.001 x 0.002 x 0.003; picture framed to fit | box-base | yes |
| `box-rot-x90.an8` | Edit > Rotate > Rotate X 90: quaternion (x y z w) | box-base | yes |
| `box-rot-z90.an8` | Rotate Z 90 | box-base | yes |
| `box-rot-custom.an8` | Rotate Custom: X 10, Y 20, Z 30 degrees | box-base | yes |
| `box-scale2.an8` | Edit > Scale > by 2: the size is rewritten (80 x 40 x 20) | box-base | yes |
| `box-scale-custom.an8` | Scale Custom 1.25 (one factor only): 50 x 25 x 12.5 | box-base | yes |
| `box-stand-ground.an8` | Edit > Locate > Stand on Ground: origin (0,10,0) | box-base | yes |
| `box-cut.an8` | the block cut (Edit > Cut): an object with nothing in it. Empty, like empty-project | box-base | yes |
| `box-hidden.an8` | the block hidden (Edit > Hide) before saving. **The file is byte for byte box-base**: hiding is not saved, and it reopens shown | box-base | yes |
| `box-copy-paste.an8` | copied and pasted: cube01 and cube02 in the same place (so the picture equals box-base) | box-base | yes |

## Built-in solids (Build > Primitives, then the solid tool; all saved as meshes, centred on the origin; their size comes from the drag, not typed)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `solid-cube.an8` | cube: 8 points, 6 faces, farthest point 76.56 from the origin |  | yes |
| `solid-octahedron.an8` | octahedron: 6 points, 8 faces, farthest point 88.4 from the origin |  | yes |
| `solid-dodecahedron.an8` | dodecahedron: 20 points, 12 faces, farthest point 47.32 from the origin |  | yes |
| `solid-great-dodecahedron.an8` | great dodecahedron: 12 points, 12 faces, farthest point 51.96 from the origin |  | yes |
| `solid-great-stellated-dodecahedron.an8` | great stellated dodecahedron: 32 points, 60 faces, farthest point 123.87 from the origin |  | yes |
| `solid-truncated-icosahedron.an8` | truncated icosahedron, with its two materials "Light Blue" and "Deep Red": 60 points, 32 faces, farthest point 44.2 from the origin |  | yes |
| `solid-great-truncated-icosahedron.an8` | great truncated icosahedron, two materials: 132 points, 80 faces, farthest point 44.2 from the origin |  | yes |

## Cylinders (base: diameter 20 both ends, length 40, 12 x 8, both caps, at the origin)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `cylinder-upright.an8` | the base |  | yes |
| `cylinder-lon24-lat2.an8` | Lon/Lat 24 x 2 | cylinder-upright | yes |
| `cylinder-cone.an8` | End diameter 0 | cylinder-upright | yes |
| `cylinder-no-caps.an8` | Start and End caps both unticked | cylinder-upright | yes |
| `cylinder-open-start.an8` | Start cap unticked: `capstart` is gone, `capend` stays | cylinder-upright | yes |

## Materials (box-base with one new material, applied; default: ambient .3, diffuse .7, specular .2 white, rough 32, grey 224)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `mat-green.an8` | "green": diffuse (0,255,0); ambient follows it (the "=" button) | box-base | yes |
| `mat-ambient-blue.an8` | "ambblue": "=" off, ambient (0,0,255), diffuse left grey: `lockambiantdiffuse` is gone | box-base | yes |
| `mat-specular-red.an8` | "specred": specular colour (255,0,0) | box-base | yes |
| `mat-emissive-green.an8` | "glow": emissive (0,255,0), weight 0.5: an `emissive{}` chunk appears | box-base | yes |
| `mat-weights.an8` | "weights": ambient .55, diffuse .9, specular .8, emissive .1 (black) | box-base | yes |
| `mat-rough8.an8` | "rough8": Rough 8 | box-base | yes |
| `mat-brilliance3.an8` | "brill3": Brilliance 3: a `brilliance{}` chunk appears. Same picture as mat-not-applied: brilliance isn't shown in the editor | box-base | yes |
| `mat-trans.an8` | "half": Trans 0.25: `alpha{63}` | box-base | yes |
| `mat-two-sided.an8` | "twoside": Two Sided, front (255,0,0), back (0,0,255): a `backsurface{}` beside `surface{}`. The picture shows the front only | box-base | yes |
| `mat-not-applied.an8` | "spare" (255,0,255) made but not applied: stored in the object, the block keeps the default | mat-green | yes |
| `mat-file-tab.an8` | "shared" (255,255,0) made on the File tab: a top-level `material{}` before the objects | mat-green | yes |

## Text (typed with the text tool; Arial, size 100, location (0,0,0) unless said)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `text-size100.an8` | "AB8" |  | yes |
| `text-size200.an8` | size 200 | text-size100 | yes |
| `text-bold.an8` | Bold ticked: `bold{}` | text-size100 | yes |
| `text-italic.an8` | Italic ticked: `italic{}` | text-size100 | yes |
| `text-courier.an8` | font "Courier New". Picture is the same as text-size100: the Wine used here has no Courier New and drew another font | text-size100 | yes |
| `text-accents.an8` | "éàçñß µ°": written as octal escapes in L"..." | text-size100 | yes |
| `text-long.an8` | "The quick brown fox jumps over the lazy dog 0123456789 " three times (165 characters, one line). The line runs past the view | text-size100 | yes |
| `text-extruded.an8` | "AB8" extruded 20, 1 segment: a group of three meshes (one per letter, with holes) | text-size100 | yes |

## Splines and what is built from them (the square: four straight segments drawn with the line tool, about 41.6 on a side, not closed, its last knot on the first)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `spline-square.an8` | one path, 5 corner knots |  | yes |
| `spline-two-paths.an8` | two separate one-segment lines: path01 and path02 |  | yes |
| `spline-joined.an8` | the same after Build > Join Splines: one `pathcom` with two `bezier{}`. Same picture as spline-two-paths | spline-two-paths | yes |
| `spline-square-filled.an8` | Build > Fill: a mesh, 5 points, 3 triangles, no texcoords | spline-square | yes |
| `extrude-square.an8` | Extrude along Z, length 20, 1 segment, both caps: 10 points, 10 faces | spline-square | yes |
| `extrude-square-nocaps.an8` | the same with both caps off: 4 faces | extrude-square | yes |
| `extrude-square-segs4.an8` | length 40, 4 segments: 25 points, 16 faces | extrude-square | yes |
| `lathe-square-y.an8` | the square lathed: 6 sections about Y. The spline stays beside the mesh | spline-square | yes |

## Modifiers (a cylinder diameter 10, length 40; a box dragged round it upwards, Bind Modifier; the amount typed in the Modifier Editor)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `mod-twist90.an8` | twist, 90 |  | yes |
| `mod-bend45.an8` | bend, angle 45 | mod-twist90 | yes |
| `mod-curvature.an8` | curvature 0.5 | mod-twist90 | yes |
| `mod-skew.an8` | skew 0.5, angle 0 (two parameters) | mod-twist90 | yes |
| `mod-taper.an8` | taper 0.5 | mod-twist90 | yes |
| `mod-twist90-unbound.an8` | mod-twist90 after Unbind Modifier: modifier and cylinder are siblings. The editor still draws the box twisted | mod-twist90 | yes |
| `mod-twist90-effected.an8` | after Effect Modifier: a mesh of 108 points, 98 faces; modifier and cylinder gone | mod-twist90 | yes |

## Groups, joining and mesh editing

| file | what is in it | pair | opened again |
|---|---|---|---|
| `group-boxes.an8` | cube01 20x20x20 at (-30,0,0) and cube02 10x20x30 at (30,0,0), grouped: the group gets an origin and the children are relative to it. Same picture as group-ungrouped | group-ungrouped | yes |
| `group-ungrouped.an8` | the same group ungrouped again: the positions are back as typed | group-boxes | yes |
| `boxes-joined.an8` | the two blocks joined (Join Solids): one mesh, 16 points, 12 faces, with a `pivot{}`. Same picture as group-ungrouped | group-ungrouped | yes |
| `mesh-box-offset.an8` | block 40x20x10 at (30,0,0) converted to mesh: 8 points, 6 faces |  | yes |
| `mesh-box-flipped.an8` | Flip Normals: only the order of each face's corners changes | mesh-box-offset | yes |
| `mesh-box-mirrored.an8` | Build > Mirror, X: a second mesh "mesh02" at (-30,0,0) with orientation (0,0,0,-1) | mesh-box-offset | yes |
| `mesh-box-subdivided-faces.an8` | Subdivide Faces, tension 0: 26 points, 24 faces | mesh-box-offset | yes |
| `mesh-box-morph.an8` | Morph Targets > New "morph01": a `morphtarget{}` on the object and empty `morphoffsets` in the mesh. Same picture as mesh-box-offset: the target has no offsets | mesh-box-offset | yes |

## Figures (Figure mode; the root bone is 10 long)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `figure-bone20.an8` | a bone "bone01" of 20 inserted under the root |  | yes |
| `figure-bone-named-long.an8` | named "arm", length 55.5 | figure-bone20 | yes |
| `figure-bone-xyz-limits.an8` | free on X (-10, 5, 20), Y (-30, 0, 45), Z (-90, 15, 90): min, default, max | figure-bone20 | yes |
| `figure-bone-locked.an8` | "Locked" ticked: `locked{}`. Same picture as figure-bone20: the lock isn't drawn | figure-bone20 | yes |
| `figure-bone-cylinder.an8` | Build > Add Cylinder on bone01 (the editor as it opens): length 20, diameters 1 | figure-bone20 | yes |

## Scenes (Scene mode; 72 frames, camera01 at (150,100,200), FOV 60)

| file | what is in it | pair | opened again |
|---|---|---|---|
| `scene-light.an8` | one light added as it comes: infinite, at (0,200,0), colour 204 |  | yes |
| `scene-light-moved.an8` | light location (100,50,-25) | scene-light | yes |
| `scene-light-local.an8` | Local light: `local{}`, inradius 500, outradius 5000 | scene-light | yes |
| `scene-light-spot.an8` | Spot light: inradius 500, outradius 5000, inangle 30, outangle 40 | scene-light | yes |
| `scene-camera2.an8` | Add Camera: "camera02" at (0,0,0), number 2 | scene-light | yes |
| `scene-nogrid.an8` | Environment: Ground Grid off: `groundgrid{0}`. Ground grid isn't shown in the editor views, so as scene-fog | scene-light | yes |
| `scene-fog.an8` | Environment: fog on, start 100, end 400, max 80 %. Fog isn't shown in the editor views | scene-light | yes |

## Bigger

| file | what is in it | pair | opened again |
|---|---|---|---|
| `many-cubes.an8` | 220 blocks (cube01 ... cube220), 20 across and 11 down, each 8.316 on a side, placed by dragging |  | yes |
| `everything.an8` | object01: a block with material "green", a sphere, a cylinder, a line and the text "ALL"; object02: a sphere; scene01 with a light. Picture is the object editor (object02 is the one open) |  | yes |

## Not here

- Other formats: Anim8or saves only `.an8`. Object > Export (3DS, OBJ, VTX, C), Render to File (BMP, JPG, AVI) and imports are in the first set.
- Textures (first set: `cube-texture`), sequences and keys (first set), lights with shadows rendered, environment and bump maps, skinning and weights,
  morph offsets that move points, the point editor's tools on a few faces, Loop Cut, Bridge, Detach and the other mesh edits, UV editing,
  Attach to Path, Face Target, background images.
- Text cannot be converted with Convert to Mesh (nothing happens); it can be extruded (`text-extruded`).
- A new scene or figure that nothing was done to is not written: such a file equals `empty-project`.
