# Imagine 4.0 (Impulse, 1995; written by Zack Knutson and Scott Kirvan): test objects

Made in the Detail Editor. `.iob` = Imagine object (IFF FORM TDDD). Units are Imagine units; Z is up.

"Box" = Object > Add > Primitive > Tube, radius 50, height 100, Circle Sections 4, Vertical Sections 1, Stagger Points off,
Close Bottom and Close Top on. So it is a square prism with corners on the X and Y axes, base at Z=0: 10 points
(5 bottom incl. centre, 5 top incl. centre), 24 edges, 16 triangular faces, object name TUBE.

| File | Contents | Picture (reopened after a restart) |
|---|---|---|
| box.iob | the box, axis at 0,0,0 | reopened-box.png |
| box-line.iob | box.iob plus one loose line (Add Lines): (-78, 114.3333, 0) to (-78, 35, 0). 12 points, 25 edges | reopened-box-line.png |
| box-line-x100.iob | box-line.iob moved +100.001 in X (Transformation > Translate): axis and all points | reopened-box-line-x100.png |
| box-line2.iob | box plus a different loose line (from the first save test) | reopened-box-line2.png |
| box-line-3dface.dxf | Save DXF, "3D Face" format, default layer, no colour numbers, of box-line moved +0.001 in X (that state is not among the .iob files): 16 3DFACE on layer 0; **the loose line is not written** | none |
| box-line2-polyface.dxf | Save DXF, defaults ("PolyFace Mesh"), of box-line2: one POLYLINE, 12 vertices, 16 faces; the loose line's points are written, nothing joins them | none |

The DXF files were not loaded back into Imagine.

## Second set (second explore agent)

"box.iob" is the box described above. All 25 `.iob` files of this set were reopened in one run after an emulator restart: the
editor emptied (Pick All, Delete), one file loaded, one picture taken before picking it. The pictures were compared (none
equal another) and looked at on one sheet; each shows its object (ground: the X and Y lines from the origin; open path: only
its axis can be told apart; closed path: a circle in TOP). `import-line-circle-3dface.dxf` was typed by us, not written by
Imagine: one LINE, one CIRCLE, one 3DFACE.

| File | How it was made | Picture |
|---|---|---|
| sphere6x4.iob | Add > Primitive > Sphere, radius 50, Circle Sections 6, Vertical Sections 4 | reopened-sphere6x4.png |
| disk6.iob | Primitive Disk, radius 50, Sections 6 | reopened-disk6.png |
| cone4.iob | Primitive Cone, radius 50, height 100, Circle Sections 4, Vertical 1 (we clicked Close Bottom on) | reopened-cone4.png |
| torus6x4.iob | Primitive Torus, Ring Radius 100, Tube Radius 30, Ring Sections 6, Tube Sections 4 | reopened-torus6x4.png |
| plane2x2.iob | Primitive Plane 100 x 100, 2 x 2 sections | reopened-plane2x2.png |
| sphere-perfect.iob | Add > Sphere (mathematical sphere, no mesh) | reopened-sphere-perfect.png |
| ground.iob | Add > Ground | reopened-ground.png |
| openpath.iob | Add > Open Path, as created | reopened-openpath.png |
| closedpath.iob | Add > Closed Path, as created (pair with openpath.iob: they differ inside `PTH2`) | reopened-closedpath.png |
| outline3.iob | Add > Axis plus an outline of two lines (Add Lines in FRONT), about 50 to 85 units right of the axis | reopened-outline3.png |
| spin6.iob | outline3, Mold > Spin 360, 6 sections | reopened-spin6.png |
| sweep6.iob | outline3, Mold > Sweep 360, 6 sections | reopened-sweep6.png |
| extrude.iob | outline3, Mold > Extrude, length 100, 1 section | reopened-extrude.png |
| replicate2.iob | outline3, Mold > Replicate, length 100, 2 copies | reopened-replicate2.png |
| conform-cyl.iob | plane2x2, Conform to Cylinder, radius 50, object width 160 | reopened-conform-cyl.png |
| sphere-moved.iob | sphere6x4, Translate 13, 7, 31 | reopened-sphere-moved.png |
| box-rot30z.iob | box.iob, Rotate Z 30 | reopened-box-rot30z.png |
| box-scaled.iob | box.iob, Scale 2, 1, 0.5 | reopened-box-scaled.png |
| sliced.iob | box.iob and sphere-moved, Slice, then Pick All and Group | reopened-sliced.png |
| joined.iob | box.iob and sphere-moved, Join | reopened-joined.png |
| grouped.iob | box.iob (parent) and sphere-moved, Group | reopened-grouped.png |
| splitjoined.iob | joined, then Split: nothing was split | reopened-splitjoined.png |
| box-red.iob | box.iob, name REDBOX, colour 255,0,0, reflect 100,100,100, texture Checks (size 32) | reopened-box-red.png |
| dxf-own.iob | Load DXF of import-line-circle-3dface.dxf with default options: only the 3DFACE came in | reopened-dxf-own.png |
| dxf-faces.iob | Load DXF of box-line-3dface.dxf with default options | reopened-dxf-faces.png |
| split-picked.iob | box.iob, part picked with Drag Box in Pick Faces mode, Object > Split, Pick Groups, Pick All, Save. Holds: TUBE: 3 points, 3 edges, 1 faces. | reopened-split-picked.png |
| dxf-own-2d.iob | Load DXF of import-line-circle-3dface.dxf with Ignore "2D" unticked: one object LINE, 43 points, 78 edges, 38 faces (the LINE as 1 edge, the CIRCLE as a filled disk of 36 faces round a centre point, the 3DFACE as 2 faces). | reopened-dxf-own-2d.png |

## Project, Stage and Action editors (`stage/`)

Paths in this section are inside `stage/`.

Imagine 4.0, by Zack Knutson and Scott Kirvan, Impulse Inc., 1995 (title screen). Our own scene. The staging files refer
to `Results:box.iob` and `Results:sphere-perfect.iob`, which are `box.iob` and `sphere-perfect.iob` of this folder's parent.

Scene at frame 1 (positions also read from the POS2 chunks): box (object name TUBE) at -90,0,0; perfect sphere (SPHERE) at
80,0,40; white point light (LIGHTSOURCE, Cast Shadows ticked) at -150,-250,200; camera at 0,-600,120, alignment X -10, Z 0.

| File | What is in it | Picture, and was it opened again? |
|---|---|---|
| `demo.imp/staging-1frame` | The scene, Highest Frame 1. 1274 bytes | `stage-view-1frame.png` (before saving). Not reopened after a restart |
| `demo.imp/staging-4frames` | Same, Highest Frame 4. End frame raised to 4 on CAMERA position/alignment/size, GLOBALS actor/size, TUBE all four, SPHERE actor/alignment/size. SPHERE position and all of LIGHTSOURCE still end at frame 1. **No second position key.** 1274 bytes | `reopened-staging-4frames.png`: Action Editor after an emulator restart and Project > Open |
| `demo.imp/small.pix/specs` | Rendering subproject "small": 320x200, aspect 6:7, ILBM 24-bit, HAM, Imagine movie format. Saved with method Scanline, later changed to Trace and B/W Wire; this copy was taken while it was set to Scanline | Program read it in the same session only |
| `render-scanline.iff` | Frame 1, Scanline. IFF ILBM, 320x200, 24 planes | `render-scanline.png` (ffmpeg) |
| `render-trace.iff` | Frame 1, Trace | `render-trace.png` (ffmpeg) |
| `render-bwwire.iff` | Frame 1, B/W Wire | `render-bwwire.png` (ffmpeg); also seen with Show in the program |

The box looks like a rounded cup in the scanline and trace pictures (probably Phong smoothing, on by default).
To use a staging file, name it `staging` inside a project drawer (`NAME.imp`).

### Added: movement, ANIM

`demo.imp/staging-4frames-move` (1308 bytes): as staging-4frames, plus a second SPHERE position bar, frames 2-4, Tween Position, ending
at 0,0,60 (from 80,0,40), and all four LIGHTSOURCE bars ending at frame 4. Looping unticked.
`demo.imp/staging-4frames-move-looping`: **differs in one byte**: Looping ticked (LOOP chunk).
`move-frame1.iff`, `move-frame4.iff` (with `move-frame1.png` and `move-frame4.png`, scaled x3): frames 1 and 4 rendered from it, Scanline, 160x100, 32 colours.
`move-160x100.anim`: looping ANIM of the four frames, made by Movie > Make and played with Play Loop.
`reopened-staging-4frames-move.png`: the Action editor after a restart. It was taken when the sphere's end position was still
80,0,150 (bars look the same).
`reopened-staging-4frames-move-values.png`: the final file after a restart: SPHERE bar 2-4, end position 0,0,60.

## Forms editor (`forms/`)

Paths in this section are inside `forms/`.

Imagine 4.0, by Zack Knutson and Scott Kirvan, Impulse Inc., 1995. Our own shapes. New form: 8 points, 5 slices, X-Y cross section,
two former views, top and bottom sealed, no fixed symmetry. Saved files are IFF FORM TDDD with a FOR2 chunk.

| File | What is in it |
|---|---|
| `ball8.form` | The new form, untouched (1118 bytes). `ball8-in-forms.png`: as made |
| `ball8-moved.form` | One point of the front profile dragged outwards (right side). `ball8-moved-in-detail.png`: loaded in the Detail editor |
| `ball8-sym.form` | Then FS (front symmetry) on and the left point dragged out: both sides now mirror each other |
| `ball8-key.form` | Then a 9th point added to the cross section, cross section #2 made a key, one of its points dragged out (1294 bytes). Reopened in the Forms editor after a restart |

ball8 and ball8-moved are the one-difference pair.

## Cycle editor (`cycle/`)

Paths in this section are inside `cycle/`.

Imagine 4.0, by Zack Knutson and Scott Kirvan, Impulse Inc., 1995. IFF FORM TDDD; each DESC has one ANID chunk (64 bytes) per key cell.

| File | What is in it |
|---|---|
| `group-converted.cyc` | Our `../grouped.iob` (a group of two objects) loaded and converted: one key (cell 0). `group-converted.png` |
| `group-key4.cyc` | The same after Goto cell 4, a Move drag that moved nothing visible, Make Key, Save: two keys, same pose. `group-key4.png`; reopened after a restart |
| `new-root-only.cyc` | Object > New: only the root axis (no geometry), keys at cells 0 and 4. Not reopened |

## Rendering methods, texture and brush (`methods/`)

One frame of the scene `stage/demo.imp` with two objects swapped in: `box-red.iob` (red, Checks texture) in place of the box and
`flagplane.iob` in place of the sphere. Each picture is 320x200, IFF ILBM 24-bit, rendered after a restart.

| File | What it is |
|---|---|
| `methods/flag.iff` | our own 64x64 24-bit ILBM brush: red, green, blue and white quarters in a yellow border |
| `methods/flagplane.iob` | Primitive Plane (100 x 100, 10 x 10 sections) with `flag.iff` as brush map, Color, Flat in X and Z. The object names the brush `Results:flag.iff` |
| `methods/bwwire.iff` | method B/W Wire |
| `methods/colorwire.iff` | method Color Wire |
| `methods/bwshade.iff` | method B/W Shade |
| `methods/colorshade.iff` | method Color Shade |
| `methods/scanline.iff` | method Scanline: texture and brush visible |
| `methods/trace.iff` | method Trace |
| `methods/methods.png` | the six side by side (top: B/W Wire, Color Wire, Scanline; bottom: B/W Shade, Color Shade, Trace); shows `flagplane.iob` read again from disk |

## The worked example (`walkthrough/`)

Built from an empty project by following the guide: a red ball (mesh sphere, radius 40), a white point light at -200,-300,200,
the new project's own camera, 4 frames, the ball moving from X -60 to X 60.

| File | What it is |
|---|---|
| `walkthrough/ball.iob` | the ball: object SPHERE, colour 255,0,0 |
| `walkthrough/first.imp/staging` | the script: 4 frames, camera, globals, light, ball with two position bars; names the ball `Results:ball.iob` |
| `walkthrough/first.imp/small.pix/specs` | subproject "small": Scanline, 160x100, aspect 6:7, ILBM-12bit, no HAM, ANIM |
| `walkthrough/first.imp/small.pix/pic0001` | still, frame 1 (IFF ILBM) |
| `walkthrough/first.imp/small.pix/pic0002` | still, frame 2 |
| `walkthrough/first.imp/small.pix/pic0003` | still, frame 3 |
| `walkthrough/first.imp/small.pix/pic0004` | still, frame 4 |
| `walkthrough/first.imp/small.pix/anim` | looping ANIM of the four stills (Movie > Make) |
| `walkthrough/frames.png` | the four stills side by side |
| `walkthrough/project-reopened.png` | Project Editor after a restart, project and subproject opened again |
| `walkthrough/anim-after-restart.png` | `anim` playing after the restart (Show ANIM) |

## The film's drawing: a trophy for a pie contest (`film/`)
- `film/trophy.iob`: TDDD object. A group: a spun profile named PRIZE (10 in tall, 6 in across; 8 units = 1 inch; red 170,25,15; specular 160) over a four-sided tube block (5 x 5 x 5 in, white, Phong off), lifted so its foot is at Z 0.
- `film/turf.iob`: TDDD ground plane named GRASS, colour 60,130,35.
- `film/prize.staging`: the project's staging file: camera at 200,-400,130, one point light at -80,-340,300 with Cast Shadows ticked, sky and ambient colours.
- `film/trophy-trace.iff` and `.png`: the program's own ray-traced picture, 640x400, 24-bit ILBM.
- `film/trophy.dxf`: Save DXF of the trophy.
- `film/reopened-trophy.png`: `trophy.iob` opened again in the Detail Editor after a restart.
