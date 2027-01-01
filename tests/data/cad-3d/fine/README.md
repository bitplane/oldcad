# CAD-3D 1.0: a finer set of test drawings

51 more drawings for `testdata/`: 48 `.3d` and 3 `.ani`. Drawn for these tests in CAD-3D 1.0 (Atari ST, 1986) in the Hatari emulator, with the free EmuTOS in place of Atari's system, on the black and white screen. The program saved every file. Only the file names were changed afterwards.

After a restart every `.3d` was loaded and saved again under another name: all 48 came out byte for byte the same. The three `.ani` were played in the program's player, `ANIMATE.PRG`. `../../notes/c3d.py` and `ani.py` read every file, and `check_fine.py` there compares them with the numbers below. No names of people or paths are in the files. After a short object name there's leftover text of earlier names.

The program can't save an empty drawing, and it writes only its own formats (`.3d`, `.ani` and screen pictures, which `testdata/` has).

`pictures/NAME.png` shows the program's four windows with the file loaded again: camera top left, then top, right and front, in wire frame. Shade, colour and lights don't show in wire frame, so `box`, `box-shade4`, `box-light-a0` and `box-lights-off` also have a `-solid` picture.

How numbers go: outlines were clicked on a grid of 0.8 units. X goes right and Y up in the top view, Z towards the viewer. A stretched solid runs from Z -6 to 6. Unless it says otherwise a file has one object in colour 1, shade 7, and light A on with strengths 7, 4, 3.

"box" below is BOX: X -8 to 8, Y -4 to 4, Z -6 to 6, 8 points, 12 triangles. All 48 `.3d` opened again.

## Ready-made solids (Generate menu), one each

| File | What is in it | Picture |
|---|---|---|
| `sphere1.3d` | Sphere 1, radius 9, 26 points, 48 triangles | `sphere1.png` |
| `sphere2.3d` | Sphere 2, 114 points, 224 triangles | `sphere2.png` |
| `sphere3.3d` | Sphere 3, 482 points, 960 triangles. Points of the spheres are up to 0.1 off radius 9 | `sphere3.png` |
| `torus.3d` | Torus, 512 points, 1024 triangles, 50 across and 15 thick | `torus.png` |
| `cube.3d` | Cube, -6 to 6 each way | `cube.png` |
| `wedge.3d` | Wedge, X -6 to 6, Y -4 to 4, Z -6 to 6, 6 points | `wedge.png` |

## Stretched outlines

| File | What is in it | Picture |
|---|---|---|
| `box.3d` | BOX, 1 slice. The base for the pairs below | `box.png`, `box-solid.png` |
| `prism.3d` | PRISM: corners -8,-4; 0,8; 8,-4 | `prism.png` |
| `box-10segments.3d` | box in 10 slices, name SEG10: 44 points, 84 triangles | `box-10segments.png` |
| `box-50segments.3d` | box in 50 slices (the most), name EXTMAX: 204 points, 404 triangles | `box-50segments.png` |
| `extrude-50points.3d` | STAR50: 50 points (the most), every second one at radius 14.4 and 10.4, each then on the grid. 100 points, 196 triangles | `extrude-50points.png` |
| `offgrid.3d` | OFFGRID, grid off: corners -7.3,-3.8; 1.3,8.8; 9.1,-5.2 | `offgrid.png` |
| `tiny.3d` | TINY, grid off: corners 0,-0.1; 0,0.2; 0.3,-0.1 | `tiny.png` |

## Spun outlines, as distance from the axis and Z

| File | What is in it | Picture |
|---|---|---|
| `spin-cone.3d` | CONE, 12 pieces: 0,8; 6.4,-4; 0,-4. 14 points, 24 triangles | `spin-cone.png` |
| `spin-3segments.3d` | SPIN3, 3 pieces (the fewest): 4,4; 8,4; 8,-4; 4,-4 | `spin-3segments.png` |
| `spin-32segments.3d` | SPIN32, the same in 32 pieces | `spin-32segments.png` |
| `spin-48segments.3d` | SPINMAX, 48 pieces (the most): 4,0; 8,4; 8,-4 | `spin-48segments.png` |

## One thing done to box

| File | What is in it | Picture |
|---|---|---|
| `box-shade4.3d` | Reshade: shade 4. Each triangle's last byte is 4, not 7 | `box-shade4.png`, `box-shade4-solid.png` |
| `box-colour2.3d` | Reshade: colour 2, shade 7. The byte is 14. Looks like `box` in black and white | `box-colour2.png` |
| `box-light-a0.3d` | light A has strength 0. Byte 11 differs | `box-light-a0.png`, `box-light-a0-solid.png` |
| `box-lights-off.3d` | light A switched off. Byte 5 differs | `box-lights-off.png`, `box-lights-off-solid.png` |
| `box-view-changed.3d` | ambient light 7, hidden-line mode and another camera before saving. **Same bytes as `box`**: none of it is stored | `box-view-changed.png` |
| `box-turn-top30.3d` | turned 30 degrees clockwise in the top view. The corner 8,4 is at 8.93,-0.54 | `box-turn-top30.png` |
| `box-turn-top-minus30.3d` | turned -30 degrees in the top view. The corner 8,4 is at 4.93,7.46 | `box-turn-top-minus30.png` |
| `box-turn-right30.3d` | turned 30 degrees in the right view. The corner Y 4, Z 6 is at Y 6.46, Z 3.20 | `box-turn-right30.png` |
| `box-turn-front30.3d` | turned 30 degrees in the front view. The corner X 8, Z 6 is at X 9.93, Z 1.20 | `box-turn-front30.png` |
| `box-scale60.3d` | scaled to 60 percent, all three ways | `box-scale60.png` |
| `box-scale130.3d` | scaled to 130 percent | `box-scale130.png` |
| `box-drag-horizontal.3d` | dragged with Horizontal on: 33.33 to the right | `box-drag-horizontal.png` |
| `box-drag-vertical.3d` | dragged with Vertical on: 20 up | `box-drag-vertical.png` |
| `box-drag-omni.3d` | dragged with Omni: 33.33 right and 20 up | `box-drag-omni.png` |

## Universe, Group and Home

| File | What is in it | Picture |
|---|---|---|
| `off.3d` | OFF: X 8 to 16, Y 8 to 12. The base | `off.png` |
| `off-turn-universe.3d` | turned 90 degrees in the top view round 0,0,0: X 8 to 12, Y -16 to -8 | `off-turn-universe.png` |
| `off-turn-group.3d` | turned 90 degrees round its own middle: X 10 to 14, Y 6 to 14 | `off-turn-group.png` |
| `off-scale-universe.3d` | 60 percent from 0,0,0: X 4.8 to 9.6, Y 4.8 to 7.2, Z -3.6 to 3.6 | `off-scale-universe.png` |
| `off-scale-group.3d` | 60 percent round its middle: X 9.6 to 14.4, Y 8.8 to 11.2 | `off-scale-group.png` |
| `off-home.3d` | after Home: X -4 to 4, Y -2 to 2 | `off-home.png` |

## Two objects, delete, Save group, Merge

| File | What is in it | Picture |
|---|---|---|
| `two-boxes.3d` | AAA (X -16 to -8, Y -4 to 4) and BBB (X 8 to 16, colour 2) | `two-boxes.png` |
| `two-boxes-deleted.3d` | BBB deleted. **Same bytes as `box-a`**: nothing of it stays | `two-boxes-deleted.png` |
| `two-boxes-save-group.3d` | only AAA chosen, then Save group. Also the same bytes | `two-boxes-save-group.png` |
| `box-a.3d` | AAA drawn alone | `box-a.png` |
| `box-b.3d` | BBB drawn alone | `box-b.png` |
| `merge.3d` | `box-a` loaded, `box-b` merged. Same objects as `two-boxes` | `merge.png` |
| `merge-same-name.3d` | `box-a` merged into itself: the program asked for a new name, COPY. Two objects in one place | `merge-same-name.png` |

## Cuts, before and after

| File | What is in it | Picture |
|---|---|---|
| `hole-before.3d` | BIG (X and Y -12 to 12) and PIN: a spin of 4 pieces, radius 3.2, Z -8 to 8 | `hole-before.png` |
| `hole.3d` | BIG - PIN, name HOLE: a square hole right through, 28 points, 56 triangles | `hole.png` |
| `pocket-before.3d` | the same BIG and PIN from Z 0 to 9.6, in colour 2 shade 3 | `pocket-before.png` |
| `pocket.3d` | BIG - PIN, name POCKET: a hole 6 deep, 23 points, 42 triangles, 18 of them with the PIN's colour | `pocket.png` |

## Animations

Black and white screen, of `box`.

| File | What is in it | Picture |
|---|---|---|
| `wire-edges.ani` | one picture, wire frame, recorded with Modes > Edges only. 12 triangles | `wire-edges.png`, and `wire-edges-all-lines-in-player.png`, the same file with All lines chosen in the player |
| `wire-all-lines.ani` | the same, recorded with All lines. The program doesn't store that setting: the two differ only by a dot in some points, as two recordings of one view can | `wire-all-lines.png` (player set to All lines) |
| `six-pictures.ani` | six pictures, solid, the camera 30 degrees further round each time. 6, 6, 4, 6, 6, 4 triangles | `six-pictures.png`, one of the six |

## Not here

Version 2 of the program and its format (see `cyber-studio-atari`). Colour pictures and 14 shades: `testdata/` has them. Names the program refuses: two alike, or none.
