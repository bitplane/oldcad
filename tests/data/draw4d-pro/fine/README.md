# Fine test drawings: Draw4D-Pro 1.0 (Amiga, Adspec Programming, 1991)

All drawn by us, each in a new drawing, with typed numbers (FS-UAE, A1200). Coordinates are program units:
X across, Z down the screen in the front view (angles 90,180,0), Y into the screen. Number fields take whole
numbers only (a typed `1.5` gives 15), so there is no fractional file. Colour 200,200,200 and Ref 200 unless said.
Files changed through Set Reflectivity or Light Attributes (`colour-*`, `ref-100`, `trn-*`, `hrd-100`, `light-*`)
were saved with the polygon still selected (flag 0x02, drawn white), so against `rect-base` that bit differs too.
Each file was opened again after a restart; the picture is the editor at that moment. Reader:
`python3 -B -I ../../notes/tools/read4d.py FILE.4d`; format in `../../notes/format.md`. Workbench icons
(`.info`) are not kept.

### Basics and coordinates

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `empty.4d` | New drawing, saved with nothing in it (463 bytes) |  | `pictures/empty.png` | yes |
| `rect-base.4d` | Tools > Make A Rectangle, Length 6000, 0, 4000, centre 0,0,0: 1 polygon, corners X +-3000, Z +-2000 | the base of most pairs | `pictures/rect-base.png` | yes |
| `point-one.4d` | Manual Entry: a polygon of one point (3000,0,2000). Nothing is drawn for it |  | `pictures/point-one.png` | yes |
| `line.4d` | Manual Entry: 2 points (-6000,0,-3000), (5000,0,4000) | the base of the line pairs | `pictures/line.png` | yes |
| `polyline.4d` | 3 points (-6000,0,-3000), (5000,0,4000), (6000,0,-5000); drawn closed (every polygon is) | `line` plus one point | `pictures/polyline.png` | yes |
| `polygon-concave.4d` | 5 points (-6000,0,-5000), (6000,0,-5000), (6000,0,5000), (0,0,-1000), (-6000,0,5000) |  | `pictures/polygon-concave.png` | yes |
| `coords-negative.4d` | 2 points (-9000,-8000,-7000), (-1000,-2000,-3000) | all six numbers negative | `pictures/coords-negative.png` | yes |
| `coords-large.4d` | 2 points (0,0,0), (1000000,2000000,-3000000) | large numbers | `pictures/coords-large.png` | yes |
| `line-moved.4d` | `line`, then Move Poly with 5000,0,1000 (the current point is the second): (-6000,0,-6000), (5000,0,1000) | `line`: every point shifted by Z -3000 | `pictures/line-moved.png` | yes |
| `line-point-moved.4d` | `line`, then Move Pnt with 5000,0,-4000: (-6000,0,-3000), (5000,0,-4000) | `line`: one point | `pictures/line-point-moved.png` | yes |

### Planes, arcs, solids

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `rect-xy.4d` | Make A Rectangle 6000, 4000, 0: in the XY plane. View 60,0,210 |  | `pictures/rect-xy.png` | yes |
| `rect-yz.4d` | Make A Rectangle 0, 6000, 4000: in the YZ plane. View 60,0,210 |  | `pictures/rect-yz.png` | yes |
| `view-3d.4d` | `rect-base` seen at view angles 60,0,210 | `rect-base`: the view only | `pictures/view-3d.png` | yes |
| `rect-grid.4d` | rectangle 6000 x 4000 with Grid On, Segments X 3, Z 2: 6 polygons | `rect-base`: grid | `pictures/rect-grid.png` | yes |
| `many-400.4d` | rectangle 20000 x 20000, Grid On, 20 x 20 segments: 400 polygons |  | `pictures/many-400.png` | yes |
| `triangles.4d` | `rect-base`, Select All, Tools > Triangles: 2 triangles | `rect-base`: split | `pictures/triangles.png` | yes |
| `box.4d` | Make A Rectangle 6000, 5000, 4000: 6 polygons. View 60,0,210 |  | `pictures/box.png` | yes |
| `box-grid.4d` | the same with Grid On, Segments 3, 1, 2: 22 polygons | `box`: grid | `pictures/box-grid.png` | yes |
| `arc-360.4d` | Make An Arc, Angle 360, Segments 12, centre 0: one polygon of 12 points, radius 10000, in the XZ plane |  | `pictures/arc-360.png` | yes |
| `arc-90.4d` | Angle 90, Segments 6: one polygon of 7 points from (0,0,-10000) to (10000,0,0), closed by the chord | `arc-360`: angle and segments | `pictures/arc-90.png` | yes |
| `extrude.4d` | a 6000 x 4000 rectangle, Extrude with Offset 0,5000,0: 6 polygons. View 60,0,210 | `view-3d`: extruded | `pictures/extrude.png` | yes |
| `extrude-taper.4d` | Offset 0,5000,0, Final X, Y, Z % 50, 100, 50: the far end is half size, shrunk towards the corner that was the current point | `extrude`: taper | `pictures/extrude-taper.png` | yes |
| `extrude-segments.4d` | Offset 0,5000,0, Segments 3: 14 polygons, cuts at Y 1666 and 3333 | `extrude`: segments | `pictures/extrude-segments.png` | yes |
| `extrude-open.4d` | Offset 0,5000,0, Last Poly Off: 5 polygons | `extrude`: no end cap | `pictures/extrude-open.png` | yes |
| `lathe-4.4d` | line (3000,0,-3000)-(0,0,3000), axis Z, Sweep Angle 360, Segments 4: a square pyramid; the profile line stays, plus 8 triangles. View 60,0,210 |  | `pictures/lathe-4.png` | yes |
| `lathe-90.4d` | the same, Angle 90, Segments 3: the line plus 6 triangles | `lathe-4`: angle and segments | `pictures/lathe-90.png` | yes |

### Changing things

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `colour-red.4d` | `rect-base` with Red, Grn, Blu 255, 0, 0 | `rect-base`: colour | `pictures/colour-red.png` | yes |
| `colour-rgb.4d` | `rect-base` with Red, Grn, Blu 10, 120, 230 | `rect-base`: colour (three different values) | `pictures/colour-rgb.png` | yes |
| `ref-100.4d` | `rect-base` with Ref 100 | `rect-base`: Ref (200 to 100) | `pictures/ref-100.png` | yes |
| `trn-50.4d` | `rect-base` with Trn 50 typed. Stored as two bytes 32 32 | `rect-base`: Trn | `pictures/trn-50.png` | yes |
| `trn-100.4d` | `rect-base` with Trn 100 typed. Stored as 64 64 | `trn-50`: value | `pictures/trn-100.png` | yes |
| `hrd-100.4d` | `rect-base` with Hrd 100 typed (third byte after the Trn byte) | `rect-base`: Hrd | `pictures/hrd-100.png` | yes |
| `rotate-y90.4d` | `line` drawn from (-6000,0,-3000) to (5000,0,4000), then Rotate Requester Y 90: (12000,0,-7000), (5000,0,4000). It turned about the current point (the second) | `line`: rotated | `pictures/rotate-y90.png` | yes |
| `rotate-z45.4d` | `rect-base` at view 60,0,210, Rotate Requester Z 45: (-1242,4242,-2000), (-1242,4242,2000), (3000,0,2000), (3000,0,-2000) | `view-3d`: rotated about its edge X 3000 | `pictures/rotate-z45.png` | yes |
| `scale.4d` | `rect-base`, Scale Defaults 200, 100, 50, ACCEPT: X +-6000, Z +-1000 (about the middle) | `rect-base`: scale | `pictures/scale.png` | yes |
| `clone-offset.4d` | `rect-base`, Clone with Offset 0,0,6000: 2 polygons, the second at Z 4000..8000 | `rect-base`: a copy | `pictures/clone-offset.png` | yes |
| `two-polys.4d` | two triangles: (-6000,0,-4000), (-2000,0,-4000), (-4000,0,-1000) and (2000,0,1000), (6000,0,1000), (4000,0,4000) | base of the next two | `pictures/two-polys.png` | yes |
| `delete-one.4d` | the same, first triangle selected and deleted: 1 polygon left (it is gone from the file) | `two-polys`: delete | `pictures/delete-one.png` | yes |
| `hide-one.4d` | the same, first triangle selected and hidden (icon 9R): both are in the file, one is drawn | `two-polys`: hide | `pictures/hide-one.png` | yes |
| `fill-on.4d` | `rect-base` with Defaults > Fill Defaults: Light Mode and Fill Mode On. Byte 0xdb is 3 (0 in `rect-base`) | `rect-base`: render settings | `pictures/fill-on.png` | yes |
| `space-two.4d` | `rect-base` in space 1; a second space with triangle (-5000,0,-5000), (5000,0,-5000), (0,0,3000). Saved while in space 2; view of space 2 is 100,180,46 | `rect-base`: a second space | `pictures/space-two.png` | yes |

### Lights and text

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `light-default.4d` | `rect-base` made a light (Make Poly A Light, defaults). The editor draws it like a polygon | `rect-base`: light | `pictures/light-default.png` | yes |
| `light-red.4d` | Light Attributes Red, Grn, Blu 255, 40, 10 | `light-default`: colour | `pictures/light-red.png` | yes |
| `light-range.4d` | Start Strength 0.5, End Strength 2, Range 50000 | `light-default`: strength and range | `pictures/light-range.png` | yes |
| `text-ab.4d` | Write Text "AB", font Block4D, Spacing 200, Position 0: 5 polygons (outlines and holes) |  | `pictures/text-ab.png` | yes |
| `text-spacing.4d` | the same with Spacing 2000 | `text-ab`: spacing | `pictures/text-spacing.png` | yes |
| `text-lower.4d` | Write Text "ab 1!": 7 polygons |  | `pictures/text-lower.png` | yes |

### Textures (taken over from the unfinished session of 31 December, opened again here)

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `tex-base.4d` | rectangle 6000 x 10000 in XZ, centre 0: 1 polygon | base of the texture files | `pictures/tex-base.png` | yes |
| `tex-slot.4d` | the same with `Disk2:Textures/Checks.bru` loaded in texture slot 1, on no polygon (566 bytes) | `tex-base`: a texture loaded | `pictures/tex-slot.png` | yes |
| `tex-set.4d` | the same, Set Texture on the polygon (599 bytes), saved with it still selected (flags 0x53) | `tex-slot`: texture assigned | `pictures/tex-set.png` | yes |
| `tex-set2.4d` | the same, deselected before saving (flags 0x51) | `tex-set`: selection only | `pictures/tex-set2.png` | yes |
| `tex-aa.4d` | the same with Antialiasing switched in Texture Assign, deselected | `tex-set2`: antialiasing | `pictures/tex-aa.png` | yes |

### A bit of everything, in every format

| File | What is in it | Pair: what differs | Picture | Opened again |
|---|---|---|---|---|
| `scene.4d` | a red box 6000 x 4000, extruded 4000 along Y and open at one end (5 polygons), and a white light 2000 square at X -9000..-7000, Y -9000, Z -6000..-4000. View 60,0,210 |  | `pictures/scene.png` | yes |

## Other formats, from `scene.4d`
| File | What | Picture |
|---|---|---|
| `scene.pic` | render screen > Save IFF: ILBM of the picture on screen (Light and Fill Mode Off, so a wireframe) | `pictures/scene-render.png` (ffmpeg) |
| `scene.clip` | render screen > Save PDraw Clip, default settings (Professional Draw clip) | none (nothing here opens it) |

The program writes no older versions and no exchange format such as DXF.

## Not here
- Paths, eye path, deform levels and animation: see the first set in `..` (`anim`, `follow`, `walkpath`).
- Mirror, drag moves, point delete: first set. Lathe of a flat outline: first set.
- An arc with a negative angle makes nothing, so there is no clockwise arc file.
- Set Shading, Assign A Light, texture attributes (colour, strength, map, axis), two texture slots,
  Join Polys, Cleanup, Meld, Stretch, Slant, extrude along a path, own fonts, accented letters, Save 24 Bit.
