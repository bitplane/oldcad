# GIGA-CAD Plus test drawings (our own, made in the program, Version 2.0, VICE x64sc)

Program by Stefan Vilsmeier and Stefan Lippstreu, published by Markt & Technik, 1986.
Each `ob.NAME.seq` is the program's object file, SEQ `ob.NAME`, taken off the disk with `c1541`.
Coordinates below are in units (x depth, y right, z down); read with `../notes/tools/obread.py -v`.

| File | Contents |
|---|---|
| `ob.box2.seq` (185) | The **corrected box**: `ob.box` with surface 1 (the first one drawn) moved 10 units right (Korrektur A, then ↑, 6, `10`). Surface 1 runs y = -40..60, surfaces 2-6 are unchanged (-50..50): surfaces do not share corners. Pair with `ob.box`: only the y of four points differs. `ob.box2-reopened.png`. |
| `ob.box3.seq` (361) | A **body made with a macro**: `ob.box2` made into the macro `kasten` (Makro C), then a copy inserted (Makro A) and left where it was, so the two coincide. 12 surfaces, 48 points, parts `KASTEN ` and `6120 ` (the second name is a typing slip of ours at the prompt `Neuer Makro-Name ?`). `ob.box3-reopened.png`. |
| `ob.box4.seq` (364) | The same with the copy named `kasten2` and moved 120 units right (6, `120`): surfaces 7-12 are 1-6 with y + 120. Parts `KASTEN ` and `KASTEN2 `. Pair with `ob.box3`: the move and the name. `ob.box4-reopened.png` (the copy runs off the right edge). |
| `pi.box1.prg` (8194) | A **saved picture** (PRG `pi.box1`): the box of `ob.box` turned with Form key 2 = 30 and key 3 = 20, hidden line and shading, light 500, 0, -200, saved from screen 1, so the menu bar and logo are in it. `pi.box1-read.png` is drawn from the file by `../notes/tools/piread.py`; `pi.box1-reopened.png` is the program showing it after a restart. |
| `ob.rect1.seq` (49 bytes) | One surface, 4 corners, in the plane x = 0: (y,z) = (130,-30) (130,30) (29,30) (30,-30). A rectangle 100 wide, 60 high, drawn around the origin and then moved 80 to the right with key 6. The third corner is 1 unit off (cursor placement). `ob.rect1-reopened.png`: after quitting the emulator, starting again and loading it (front view). |
| `ob.rect0.seq` (49 bytes) | Script intent: the rectangle of rect1 drawn around the origin, not moved. Surfaces actually in the file (1), each as (x,y,z): flag 0x0: (0,50,-30) (0,50,30) (0,-50,30) (0,-50,-30). Loaded again after a restart: `ob.rect0-reopened.png`. Pair with rect1: they differ in the move of 80 to the right (rect1 also has one corner 1 unit off). |
| `ob.box.seq` (185 bytes) | 6 surfaces, 24 points, no named part. The rectangle of rect0 (plane x = 0, 100 wide, 60 high), duplicated with `+`, the duplicate moved with key 4 value 80 (it went away from the viewer, to x = -80), then joined with `*`. Surface 1 the original, 2 the copy, 3-6 the sides. `ob.box-reopened.png`: loaded after a restart, front view (looks like the rectangle). Pair with rect0: one surface pulled into a box. |
| `ob.cone.seq` (354 bytes) | Rotation body: outline (axis, height 30 above centre) - (30 right, 30 below) - (axis, 30 below), 6 facets, 360 degrees, edge lines `nein`, name `kegel`. 12 surfaces of 4 points (one point of each doubled), 1 named part `KEGEL `. Radius 30, height 60. `ob.cone-reopened.png`: after a restart, front view. |

| `ob.loch.seq` (104 bytes) | 3 surfaces, 12 points, no named part. Surface 1: a rectangle 100 x 99 in the plane x = 0; surface 2: a **hole** in it (made with `@`), 40 x 39, flag **0x80**; surface 3: a face drawn in the **3D-Editor** with one corner 20 units back (x = -20). `ob.loch-reopened.png`: loaded after a restart, front view. |

Pictures of calculated displays (screen only, not files of the program): `ob.box-turned-shaded.png` is the box after Form key 2 = 30
and key 3 = 20, shading on; `ob.cone-turned-shaded.png` the cone after Form key 3 = 30, shading on. Light at the default 500, 0, -200.
The turned states were not saved as objects.

`ob.box2`, `ob.box3`, `ob.box4` and `pi.box1` were written back to a fresh copy of the program disk with `c1541`, the emulator was started from power-on, and each was loaded in the program: the `*-reopened.png` pictures.

## Water stand for a dog (from the film)

A dish on a post with a square slab: a 12-facet rotation body (132 surfaces, part name DISH) and a box of 6 surfaces.
10 units = 1 inch: dish 12 in across and 3 in deep, post 2 in, base 6 in, slab 8 x 8 x 1 in, 15 in high.
Turned 30 degrees about the upright axis and tipped -20 degrees.

- ob.dogstand.seq: the object file, saved in the film; ob.dogstand-reopened.png after a restart
- pi.dogshade.prg: screen picture, shaded, light at 500,-300,-300; pi.dogshade-decoded.png (drawn from the file by a script, not reloaded in the program)
- pi.dogstand.prg: screen picture of the same object with hidden lines; pi.dogstand-decoded.png (drawn from the file by a script, not reloaded in the program)
