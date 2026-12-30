# Test drawings made in Draw4D-Pro 1.0 (Amiga; Adspec Programming, 1991)

All drawn by us. Program units; format in `../notes/format.md`; `python3 -I ../notes/tools/read4d.py FILE.4d` lists the points.
Saved with Preferences > Save Icons on; the `.info` icons are not kept here.

| File | What is in it | Picture after restart |
|---|---|---|
| `box.4d` | Tools > Make A Rectangle, defaults (Length X 10000, Y 0, Z 10000, centre 0,0,0): 1 polygon, corners (+-5000,0,+-5000) | `box-reopened.png` |
| `linebox.4d` | the same plus one 2-point line (0,0,0)-(8000,8000,8000), by Preferences > Manual Entry. Differs from box by one polygon | `linebox-reopened.png` |
| `extrude.4d` | the box rectangle extruded (icon "diamond with arrows", one mouse drag upwards): 6 polygons, a cube, Y 0 to 10000 | `extrude-reopened.png` |
| `lathe.4d` | the box rectangle lathed (icon "three ovals", one drag to the right): 49 polygons, all at Y=0 (turned within its own plane, so it is flat) | `lathe-reopened.png` |

## Other output
| File | What |
|---|---|
| `box.clip` | Save PDraw Clip of box.4d's rendering, default settings (made in the save test) |
| `extrude.pic` | render screen > Save IFF of extrude.4d (wireframe, grey background); `extrude-pic.png` is ffmpeg's conversion |
| `extrude-24bit-empty.24` | Save 24 Bit, "Draw Display?" answered NO: header only (80 bytes, BODY length 0) |

Not made in this first set: several spaces, textures.

## Second set (explore agent 2), all from one rectangle
`base.4d` is Tools > Make A Rectangle with Length X 6000, Y 0, Z 4000, Center X 8000, Y 0, Z 3000: one polygon,
corners X 5000..11000, Z 1000..5000. Front view (90/180/0).

| File | What is in it, and how it differs | Picture, reopened after a restart |
|---|---|---|
| `base.4d` | the rectangle above | `base-reopened.png` |
| `rotate.4d` | base rotated 90 degrees about the origin with icon 6L: corners (999,0,-5000), (4999,0,-11000) | `rotate-reopened.png` |
| `clone.4d` | `rotate.4d` after icon 12L (clone): 2 identical polygons (they lie on each other, so the picture shows one) | `clone-reopened.png` |
| `scale.4d` | base scaled with icon 11R: X 7700..8300, Z 240..5760 | `scale-reopened.png` |
| `red.4d` | base with Set Reflectivity Red 255, Grn 0, Blu 0 | `red-reopened.png` |
| `light.4d` | that polygon made a light (Make Poly A Light, defaults): 1 light, 0 polygons (the editor shows it like `red.4d`) | `light-reopened.png` |
| `text.4d` | `light.4d` plus Write Text "AB", font Block4D, spacing 200: 1 light, 5 polygons | `text-reopened.png` |

`base-loaded.png` and `*-made.png` show the same drawings in the session that made them.

## Third set (agent 3): moved, mirrored, path, animation
`tri`, `tri-moved` and `tri-mirror` were opened again after a restart (`tri-reopened.png`, `tri-moved-reopened.png`,
`tri-mirror-reopened.png`; `tri-loaded.png` and `*-made.png` are from the sessions that made them).

| File | What is in it |
|---|---|
| `tri.4d` | New, Manual Entry: one 3-point polygon (0,0,0), (5000,0,-1000), (1000,0,-4000) |
| `tri-moved.4d` | the same triangle after Move Poly: current (third) point to (-8000,0,6000), right click: (-9000,0,10000), (-4000,0,9000), (-8000,0,6000) |
| `tri-mirror.4d` | `tri.4d` mirrored in X by dragging the Scale icon (11R) 260 px to the right: factor -0.95, not an exact mirror: (4875,0,0), (125,0,-1000), (3925,0,-4000) |
| `anim.4d` | `linebox.4d` with the line made a path (Movement Status On), no polygon assigned to it |
| `anim.anim` | Preview Animation of `anim.4d` with Save On, other settings default (30 frames asked). Rotation is 0 and nothing is assigned, so nothing should move |

## Fourth set: an object following a path
| File | What is in it | Picture |
|---|---|---|
| `anim-reopened.png` | picture of `anim.4d` opened again after a restart | |
| `follow.4d` | `anim.4d` with the rectangle assigned to the path (Paths > Assign A Path). Differs from `anim.4d` in the polygon's path number (0 to 1) and in pointers inside the path block | |
| `follow.anim` | Preview Animation of `follow.4d`, 10 frames, Save On: the rectangle travels along the path | `follow-anim-frames.png` (converted with ffmpeg) |

## Fifth set: the guide's worked example (made in a freshly started program)
| File | What is in it | Picture after restart |
|---|---|---|
| `walk.4d` | a red box (6000 x 10000 x 4000, X -3000..3000, Y 0..10000, Z -2000..2000: 6 polygons) and one white light (a 2000 square at -8000,-15000,-8000); view 60/180/210; Fill Defaults Light Mode and Fill Mode On | `walk-reopened.png` |
| `walkpath.4d` | `walk.4d` plus a path (0,0,0)-(12000,0,-8000), Movement Status On, everything assigned to it | `walkpath-reopened.png` |
| `texture.4d` | `walkpath.4d` with texture slot 1 = disk 2's `Textures/Checks.bru` set on the selected polygons and Textures On. The texture picture is not in the file (and not delivered here) | `texture-reopened.png`, rendering after restart `texture-reopened-render.png` |
| `walk.pic` | render screen > Save IFF of `walk.4d`: ILBM 320x200 | `walk-pic.png` (ffmpeg) |
| `walk.24` | render screen > Save 24 Bit of the same (24 Bit Size 160x100, Hires and Lace Off; came out 320x200, 24 planes) | `walk-24.png` (ffmpeg) |
| `walk.anim` | Preview Animation of `walkpath.4d`, 10 frames | `walk-frames.png` (ffmpeg) |

`texture-render.png` is the same rendering in the session that made it.

## Sixth set: deleting a point, mirroring
| File | What is in it | Picture |
|---|---|---|
| `two-polys.4d` | Make A Rectangle (6000 x 4000 centred on 8000,0,3000) and, by Manual Entry, a triangle (-9000,0,-5000), (-3000,0,-4000), (-7000,0,-1000) | `two-polys-loaded.png` (loaded again in the session that made it, not after a restart) |
| `point-deleted.4d` | `two-polys.4d` with the triangle's first corner clicked, icon 7R (the point is deleted) and then one mouse drag, which moved the next point: the triangle is now a 2-point line (600,0,1280)-(-7000,0,-1000) | `point-deleted-reopened.png`, after a restart |
| `mirror.4d` | `anim.4d` after Select All, icon 13R, right click: path and rectangle have every coordinate reversed; the path is now (0,0,0)-(-8000,-8000,-8000) | `mirror-reopened.png`, after a restart |

## The film's drawing: a wooden pull-toy engine
| File | What is in it | Picture |
|---|---|---|
| `engine.4d` | six red wheels (arcs about Y, radius 1400, extruded 800, cloned), black frame 13000 x 3600 x 1000, yellow cab, red roof, black window, green boiler (radius 1500, 7500 long), yellow headlamp, black chimney flaring to 160 %, yellow dome tapering to 50 %, one square light 2000 x 2000 at 6000,-9999,-8500. View 120/180/210, which came back on loading; Light and Fill Mode did not (every Fill Defaults switch read Off), so switch both on before Show Filled, or it draws wires. Made with the film's `tools/film.py` | `engine.4d.png` (opened again after a restart, then Show Filled with Light and Fill Mode switched on); `engine-rendered.png` (before saving, in the film's session) |
| `engine.anim` | Preview Animation of the same: Rot Z 360 in 24 frames, wireframe, IFF ANIM | — |
| `engine.pic` | render screen > Save IFF of the reopened `engine.4d`, filled and lit (IFF ILBM) | as `engine.4d.png` |
