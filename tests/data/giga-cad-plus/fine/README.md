# GIGA-CAD Plus: fine test drawings

GIGA-CAD Plus, Version 2.0, by Stefan Vilsmeier and Stefan Lippstreu (Markt & Technik, 1986), Commodore 64.
Made on 31 December 2026 in VICE 3.9 x64sc (true drive emulation). Every file was written by the program itself and
taken off the D64 image with `c1541`. File `KIND.NAME.seq` / `.prg` is the program's file `KIND.NAME`.

How they were made: corners in the 2D editor were placed on exact pixels (the script writes the cross's position into
the program's two variables through the VICE monitor, then presses fire on the joystick), and every move, turn and
stretch was typed at the program's prompt. Scripts: `../../notes/tools/fine_*`. Reader: `../../notes/tools/gigaread.py`.

**Coordinates below** are units as drawn: **y** to the right, **z** up, **x** towards the viewer (the 2D editor draws in
x = 0). A file stores (x, y, z) with **z positive downwards**, int16 in 1/16 unit. R = the rectangle with corners
(y, z) (-40,30) (40,30) (40,-30) (-40,-30), drawn in that order. Q = the small one, (-30,20) (30,20) (30,-20) (-30,-20).

**Pictures.** `pictures/NAME.png` is the program's start menu after the file was loaded again into an empty program,
each from a disk of its own (front view: depth x is not visible there, so `rect`, `moved-x`, `edges-ja`, the
`part-*` ones and others look alike: they differ in depth, flags or names only). `move-far` is blank because it
is far off the screen. `pictures/NAME.views.png`, where given, is the
Editor after loading: side view (top left), front (top right), top (bottom right).
**Opened again:** all `ob.`, `ma.`, `tm.`, `va.` and `pi.` files were loaded by the program after a restart: for `ob.`
and `ma.` the file's point data were then found in its memory, for `tm.` and `va.` the numbers, and each `pi.` shows on
screen. The `hv.` parts were loaded renamed to `pi.` (the program's way to see them). The two `fi.` frames were **not**
played in the program's `GIGA.MOVIE`; their pictures are drawn by the reader. Pictures of `tm.`/`va.` show the name
being typed at load time, there is nothing else to see.

| file | what is in it | pair: what differs | picture |
|---|---|---|---|
| `ob.rect.seq` | R, one surface | base of most pairs | front |
| `ob.move-y.seq` | R, then key 6 (move y) `25` | rect: y + 25 | front |
| `ob.moved-x.seq` | R, key 4 (move x) `50`: goes 50 away from the viewer (x = -50) | rect: x only | front, views |
| `ob.moved-z.seq` | R, key 5 (move z) `20` | rect: z + 20 | front |
| `ob.move-frac.seq` | R, key 6 `0.3125` (= 5/16) | rect: y + 0.3125, the smallest step of the format shows | front |
| `ob.move-far.seq` | R, key 6 `1500`, key 5 `-1000`: y 1460..1540, z -1030..-970 | rect: large and negative numbers | front |
| `ob.turned-x.seq` | R, key 1 (turn about x) `30` | rect: the angle | front, views |
| `ob.turned-y.seq` | R, key 3 (turn about y) `30` | rect | front, views |
| `ob.turned-z.seq` | R, key 2 (turn about z) `30` | rect | front, views |
| `ob.stretched-y.seq` | R, key 9 `2`: 160 wide | rect | front |
| `ob.stretched-z.seq` | R, key 8 `0.5`: 30 high | rect | front |
| `ob.stretched-all.seq` | R, key 0 `1.5`: 120 x 90 | rect | front |
| `ob.triangle.seq` | (0,40) (50,-30) (-30,-30) |  | front |
| `ob.triangle-mirrored.seq` | the triangle, key 9 `-1` | triangle: y negated | front |
| `ob.concave.seq` | L shape: (-40,40) (-10,40) (-10,-10) (40,-10) (40,-40) (-40,-40) |  | front |
| `ob.circle-8.seq` | key C from (0,40), centre (0,0), 8 corners, 360: **9 points, first repeated**; drawn clockwise | circle-24: corner count | front |
| `ob.circle-24.seq` | the same with 24 corners: 25 points | circle-8 | front |
| `ob.arc-90.seq` | key C from (30,30), centre (0,0), 6 corners, angle 90 (crosses 0 degrees, clockwise to (30,-30)), then a corner at the centre: 8 points, radius 42.4 |  | front |
| `ob.arc-270.seq` | key C from (0,40), centre (0,0), 9 corners, angle 270, then the centre: 11 points | arc-90: angle | front |
| `ob.hole-square.seq` | outline (-50,40) (50,40) (50,-40) (-50,-40), hole (key @) (-20,20) (20,20) (20,-20) (-20,-20): second surface has flag 0x80 | hole-two | front |
| `ob.hole-two.seq` | the same outline, holes y -35..-10 and 10..35, z -20..20 | hole-square: two holes, both 0x80 after the outline | front |
| `ob.two-surfaces.seq` | Q at y - 60 (first), Q at y + 60 (second), drawn one after the other | two-reversed: order | front |
| `ob.two-reversed.seq` | the same, y + 60 first | two-surfaces: only the order of the surfaces | front |
| `ob.copy-apart.seq` | Q moved `-60`, then + (duplicate), copy moved `120` | byte-identical to two-surfaces: a copy is stored in full | front |
| `ob.deleted-first.seq` | two-surfaces, then Korrektur A, L: the first surface deleted | two-surfaces: nothing of the deleted one stays | front |
| `ob.part-deleted.seq` | part `BLATT` (Q at y - 60) and a loose Q at y + 60, then Makro B (delete `blatt`) | byte-identical to deleted-first: the part's name goes too | front |
| `ob.lifted-moved.seq` | two-surfaces, Korrektur A, arrow-up (lift) on the first, key 5 `50` | two-surfaces: z + 50 on the first surface only | front |
| `ob.box.seq` | R, +, key 4 `80`, *: 6 surfaces, x 0 to -80 | box-open: the original face | front, views |
| `ob.box-open.seq` | the same, SHIFT+*: the original face dropped, 5 surfaces | box | front, views |
| `ob.point-pulled.seq` | R, key . (pull a point), 3D cursor pushed back and right, . again: R and 4 triangles to (-45, 21, z 10) | rect | front, views |
| `ob.quad-3d.seq` | one surface drawn in the 3D-Editor: (x, y, z) (0,-55,0) (0,-55,12) (-6,-25,12) (-6,-25,0); positions are what the joystick gave |  | front, views |
| `ob.edges-ja.seq` | R, SHIFT+V `ja`, then V (edge lines visible): flag **0x40** | rect: one flag bit | front |
| `ob.part-empty.seq` | R, then SHIFT+M, new part `blatt`, **without** M: the name is in the file, the surface has part 0 | part-named | front |
| `ob.part-named.seq` | R, SHIFT+M `blatt`, M: surface flag 0x01, tail `BLATT ` | rect, part-empty | front |
| `ob.part-and-loose.seq` | Q at y - 60 in part `BLATT`, loose Q at y + 60: flags 0x01, 0x00 | two-surfaces | front |
| `ob.part-all.seq` | two-surfaces, Makro C (all as part) `alles`: both 0x01 | two-surfaces | front |
| `ob.part-copy.seq` | part `BLATT` (Q at y - 60), Makro A copy named `kopie`, moved `120`: flags 0x01, 0x02, two names | copy-apart: the copy is a second part | front |
| `ob.matrix-applied.seq` | Q; f3, turn z `30`, move y `40`, f3 (recorded), f1 (applied) |  | front, views |
| `ob.repeat-fan.seq` | Q moved y `60`; f3, turn y `45`, f3; W, function +, 5 repetitions, part `fan`: 6 surfaces, 45 degrees apart |  | front, views |
| `ob.rot-cylinder.seq` | rotation body (key R): profile (y,z) (0,30) (30,30) (30,-30) (0,-30), 8 facets, 360, edge lines `nein`, name `rolle`: 24 surfaces, those on the axis with a point twice | rot-cylinder-lines, rot-half | front |
| `ob.rot-cylinder-lines.seq` | the same with edge lines `ja`: flags 0x41 | rot-cylinder: bit 0x40 on all 24 | front |
| `ob.rot-half.seq` | the same, 4 facets over 180 degrees: 12 surfaces | rot-cylinder: half of it | front, views |
| `ob.rot-cone.seq` | profile (0,30) (30,-30) (0,-30), 6 facets, name `kegel`: 12 surfaces |  | front |
| `ob.sphere.seq` | rotation body, arc (key C) from (0,40) about (0,0), 10 corners, 180, 20 facets, name `kugel`: **200 surfaces**, 800 points | the large drawing | front |
| `ob.mixed.seq` | rectangle with a hole (y -130..-40, z 0..70); 12-corner circle about (-85,-20), radius 35; rotation body `saeule` (8 facets, edges ja, moved y 60); triangle (100,60) (140,60) (120,20) with edges on, part `DACH`: 28 surfaces |  | front |
| `ma.blatt.seq` | part `blatt` alone (Q), saved with Editor, Disk, B, a | ma.rolle | picture |
| `ma.rolle.seq` | the part `rolle` of rot-cylinder after Form turned it 20 about x and 25 about y: 24 surfaces | ma.blatt: many surfaces | picture |
| `tm.move.seq` | matrix 1 recorded in Form: move y `20` | tm.turn | picture |
| `tm.turn.seq` | matrix 1: turn z `30` | tm.move | picture |
| `va.axis.seq` | the variable axis as it is after a start (never moved) |  | picture |
| `pi.wire.prg` | screen picture of the turned cylinder, wire frame (menu bar and logo are part of the picture) | pi.hidden: mode | picture |
| `pi.hidden.prg` | the same, hidden lines (Modi C) | pi.wire | picture |
| `pi.shaded.prg` | the same, shaded (Modi D), light 500, 0, -200 | pi.hidden | picture |
| `hv.box1.prg` | `hv.box 1`: top left quarter of R at 4x resolution (Spezial A), 640 x 400 in four files | the other three | picture |
| `hv.box2.prg` | `hv.box 2`: top right |   | picture |
| `hv.box3.prg` | `hv.box 3`: bottom left |  | picture |
| `hv.box4.prg` | `hv.box 4`: bottom right |  | picture |
| `fi.turn1.prg` | `fi.turn 1`: film frame 1 (160 x 96) of R turned by matrix turn z `15` once | frame 2 | picture |
| `fi.turn2.prg` | `fi.turn 2`: turned twice (30 degrees) | frame 1 | picture |

## Byte-identical files, on purpose
- `ob.copy-apart` = `ob.two-surfaces`: duplicating (+) stores nothing that ties the copy to the original.
- `ob.deleted-first` = `ob.part-deleted`: a deleted surface, and a deleted part with its name, leave no trace.

## What the program has that is not here
- **An empty object:** Disk, B, a on an empty object returned to the menu without asking for a name.
- **`hz.` pictures** (10x resolution) and **multicolour** pictures; perspective, cut plane and intersection lines
  change only the picture, not the object.
- **`V` without SHIFT+V**, and **`M` without a chosen part**: the file came out the same as without the key.
- Films with parts moving against each other, moving light or cut plane (the frame files have the same layout).
- Turning, moving or stretching along the variable axis (keys A, B, C).
- The program has no export to other formats.

## Older set
`../` (one level up) holds the first set made in the program (box, cone, hole, saved picture and the film's dog stand).

`box.views.png` and `box-open.views.png` look the same: the sides draw the edges of the missing face. The files differ (6 and 5 surfaces).
