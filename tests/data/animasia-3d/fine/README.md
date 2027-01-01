# Animasia 3-D test drawings: one of each

103 project files (ProDOS type $C5, auxiliary type $C008, the `#C5C008` suffix), made with Animasia 3-D 1.1b1 (shareware, by Michael Lutynski) on an emulated Apple IIGS (MAME), 31 December 2026 and 1 January 2027. All are our own drawings. The file name is the name in the window title. Every file was opened again in a freshly started machine; `pictures/NAME.png` is that reopened window (so every row below: opened again, yes).

How: scripts in `../../notes/tools/data/` (`specs.py` has the exact clicks and typed numbers of each drawing). Format and reader: `../../notes/format.md`, `../../notes/tools/a3d.py`.

Read the pictures knowing this: the default view draws lines only, so a change of reflection, gloss, opacity, light, most flags or inheritance looks the same as its pair. The value is in the file and was checked there with the reader.

Positions are in the program's units, Y upwards. Angles, percentages: as typed into the program.

## Base drawings and shapes

| File | Contents | Pair of / what differs |
|---|---|---|
| empty | a new world saved unchanged with File > Save As: lights, cameras, ground, anchor, no object of ours | - |
| one.rect | the base: one flat rectangle (Box tool, dragged 40 x 20 screen pixels: 7.08 x 8.49 units), position set to (0, 40, 0) | - |
| two.rects | two such rectangles, `rectangle 1` at (-15, 40, 0) and `rectangle 2` at (15, 40, 0) | one.rect + a second |
| three.rects | two.rects plus `rectangle 3` at (0, 25, 0) | two.rects |
| many.64 | one.rect selected all, copied and pasted six times over: 64 rectangles, all at (0, 40, 0) | one.rect |
| path.open | open path of 3 points (an inverted V), `path 1` | - |
| poly.triangle | triangle drawn with the Polygon tool, `polygon 1` | - |
| oval | Oval tool, dragged 40 screen pixels right and 20 down from the centre: 24 points | - |
| mesh | Mesh tool, default 4 columns x 3 rows: 20 points, 31 edges, 12 surfaces | - |
| rect.in.rect | one polygon surface with a rectangular hole, made with a narrow "bridge" from the outer outline: 12 points | - |
| everything | one.rect, an oval, an open path, a triangle, a second rectangle made green, and an added radial light | - |

## Solids and surface tools (each from one.rect, the rectangle selected)

| File | Contents | Pair of / what differs |
|---|---|---|
| box | Extrude, default depth 20: 8 points, 12 edges, 6 surfaces | one.rect |
| cone | Cone, default length 20: 5 points, 8 edges, 5 surfaces | one.rect |
| bevel | Bevel, defaults 2.5 / 2.5, 1 segment: 8 points, 12 edges, 6 surfaces | one.rect |
| lathe | the two left corners selected as the axis, Lathe 360 degrees, 12 slices: 26 points, 60 edges, 36 surfaces | one.rect |
| ring | top left corner selected, Ring 360 degrees, 12 slices: 48 points, 96 edges, 48 surfaces | one.rect |
| spiral | top left corner selected, Spiral 1 coil, 18 slices, 25 apart: 76 points, 220 edges, 146 surfaces | one.rect |
| path.extruded | a rectangle (not moved to y = 40) carried along a 3-point path by Path Extrude; the path stays as a second object | - |
| subdivided | its surface Command-clicked, Object > Subdivide Surfaces: 5 points, 8 edges, 4 triangles | one.rect |
| to.paths | Object > Convert Surfaces to Paths: 4 points, 3 edges (an open outline) | one.rect |
| to.surfaces | an open 3-point path, Object > Convert Paths to Surfaces: 3 points, 3 edges | - |
| fused | two.rects, select all, Object > Fuse: one object of 8 points, 2 surfaces, at (-15, 40, 0) | two.rects |
| fixed | size set to 200 / 100 / 100 %, then Object > Fix: size reads 100 % again and the points are changed | one.rect; compare rect.sized |

## One value changed (Object Info unless said; pair of one.rect)

| File | Contents | Pair of / what differs |
|---|---|---|
| rect.moved | position (10, 40, 0) | position |
| rect.far | position (1000, -500, 250.5) | large, negative, not whole |
| rect.fraction | position (0.5, -0.25, 0.001) | small numbers |
| rect.turned.z | orientation Z 30 degrees | orientation |
| rect.turned.xyz | orientation 30, 45, 60 degrees | all three angles |
| rect.sized | size 200 / 50 / 100 % | size |
| rect.size.neg | size -100 / 100 / 100 % (a mirror) | negative size |
| rect.color | body colour 100 / 50 / 0 % | colour |
| rect.red | red swatch of the tool palette: red 46.7 % (0x7777), green and blue 0 | colour |
| rect.green | green swatch: green 46.7 %, red and blue 0 | colour |
| rect.hidden | Visible box cleared (drawn dashed) | visibility |
| rect.fov | field of view 30 degrees | field of view |
| rect.ambient | ambient reflection 25 % (default 50) | ambient |
| rect.bodyrefl | body reflection 75 % (default 100) | body |
| rect.hilight | highlight reflection 80 % (default 50) | highlight |
| rect.gloss | highlight glossiness 10 (default 5) | gloss |
| rect.hlcolor | highlight colour 100 / 0 / 0 % | highlight colour |
| rect.intensity | light intensity 2 (default 1) | intensity |
| rect.opacity | opacity 50 % (default 100) | opacity |
| rect.boxed | Appearance > Box | flag |
| rect.outline | Appearance > Outline | flag |
| rect.surfcolor | Appearance > Surface Coloring | flag |
| rect.selfillum | Appearance > Self-Illuminated | flag |
| rect.forcesolid | Appearance > Force Solidity | flag |
| rect.fhollow | Appearance > Force Hollowness | flag; pair of rect.forcesolid |
| rect.renamed | Object > Rename to `Box of ours 123` | name |

## Things done to an object

| File | Contents | Pair of / what differs |
|---|---|---|
| rect.copied | copied and pasted: two objects of the same name and place | one.rect |
| rect.deleted | two.rects with `rectangle 2` deleted (Delete key): it is gone from the file | two.rects |
| triangle.right | right triangle (Polygon tool) | - |
| tri.flip.lr | Object > Flip, Left with Right | triangle.right |
| tri.flip.tb | Object > Flip, Top with Bottom | triangle.right |

## Links (`1`, `2`, `3` are the rectangles)

| File | Contents | Pair of / what differs |
|---|---|---|
| link.2.to.1 | 2 made a child of 1 | two.rects |
| link.1.to.2 | 1 made a child of 2 (objects are then stored 2, 1) | link.2.to.1 |
| unlinked | linked, then Unlink | two.rects |
| link.chain | 3 child of 2, 2 child of 1 | three.rects |
| link.siblings | 2 and 3 both children of 1 (stored 1, 3, 2) | three.rects |
| noinh.ori.ori | link.2.to.1 with Appearance > Inherit Orientation from Orientation unticked on 2 | link.2.to.1 |
| noinh.pos.ori | Inherit Position from Orientation unticked on 2 | link.2.to.1 |
| noinh.pos.siz | Inherit Position from Size unticked on 2 | link.2.to.1 |
| noinh.siz.siz | Inherit Size from Size unticked on 2 | link.2.to.1 |
| two.moved | two.rects, rectangle 1 to (-15, 50, 0) | two.rects; pair of link.par.moved |
| two.turned | two.rects, rectangle 1 turned Z 30 degrees | two.rects; pair of link.par.turned |
| link.par.moved | parent to (-15, 50, 0); the child follows | link.2.to.1 |
| link.par.turned | parent turned Z 30 degrees | link.2.to.1 |
| link.par.sized | parent size 200 / 200 / 100 % | link.2.to.1 |
| link.chi.moved | child position Y set to 10 (child positions are relative to the parent: it was (30, 0, 0)) | link.2.to.1 |

## Time and key moments (pair of one.rect; saved at the time shown in the picture)

| File | Contents | Pair of / what differs |
|---|---|---|
| time.1s | time set to 00:01.00, nothing changed: no new key record | one.rect |
| key.pos.1s | at 1 s, position (10, 40, 0) | 2 position keys |
| key.pos.at0 | key.pos.1s, then time set back to 0 | current time only |
| key.pos.2s | the change made at 2 s | key time |
| key.pos.1s2s | (10, 40, 0) at 1 s and (-10, 40, 0) at 2 s | 3 position keys |
| key.ori.1s | at 1 s, orientation Z 90 | orientation key |
| key.size.1s | at 1 s, size X 200 % | size key |
| key.color.1s | at 1 s, colour 100 / 0 / 0 % | colour key |
| key.vis.1s | at 1 s, Visible cleared | visibility key |
| key.opac.1s | at 1 s, opacity 50 % | opacity key |
| key.par | two.rects, at 1 s rectangle 1 to (-15, 50, 0) | two.rects |
| link.key.par | the same with 2 a child of 1 | key.par |
| tween.off | Animation > Auto-Tweening switched off, then key.pos.1s | key.pos.1s: a jump, not a tween |
| tween.pref.off | Auto-Tweening switched off, no key added | one.rect: a world setting |
| mark.pos.1s | at 1 s, Animation > Mark Object Position | a key with the old value |
| mark.ori.1s | at 1 s, Mark Object Orientation | - |
| mark.size.1s | at 1 s, Mark Object Size | - |
| mark.color.1s | at 1 s, Mark Object Body Color | - |

## Cameras, lights, views and world settings (pair of one.rect)

| File | Contents | Pair of / what differs |
|---|---|---|
| cam.movein | Camera > Move In once: Main camera from (0, 30, -100) to (0, 30, 0). **The picture is black**: the camera is now level with the rectangle | camera position |
| cam.moveout | Camera > Move Out once: (0, 30, -200) | camera position |
| key.cam.movein | at 1 s, Move In (black at 1 s, as above) | camera position key |
| cam.fov.20 | Camera > Field of View 20 degrees | camera field of view |
| camera.added | Camera > Add Camera: `camera 1`, which is then the current view | new camera object |
| persp.off | Camera > Perspective switched off | - |
| light.direct | Object > Add Lights, Directional, 100 %: `directional 1` | new light (hidden group) |
| light.radial | Add Lights, Radial, distance 20: `radial 1` | light.direct |
| light.spot | Add Lights, Spotlight, cone 60.009 degrees, distance 20: `spot 1` | light.radial |
| view.solids | Image > Display as Solids | display mode |
| view.shadeless | Image > Shading switched off (no difference in the lines view) | shading |
| view.white | Image > White Background | background |
| view.top | saved in the Top view (Command-3) | current camera |
| names.shown | Object > Names switched on | world setting |
| centers.shown | Object > Centers switched on | world setting |
| fps.10 | Timeline window, FPS 10 (default 3) | frames per second |

## Not here

- Animation files (type $C2) and Export Image pictures (type $C0/$0002): see `../` (10, 12 are animations, 05, 13 exported pictures). None of them is a second copy of the numbers, and no new ones were made. The program writes no DXF or text export (it only imports DXF).
- Older format versions: the program writes one.
- Text, dimensions, hatches, line styles and layers: the program has none.
- Groups of our own, background colour other than white, Set Scale, Animate to Disk settings, Accel/Decel and Duplicate Attributes, Import DXF: not made.
- Subdivide Surfaces with no surface selected does nothing, so there is no subdivided box.
