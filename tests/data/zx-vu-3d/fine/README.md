# VU-3D: the finer set

Made in VU-3D (Psion Software Ltd and Sinclair Research, 1982), ZX Spectrum 48K, side A, in the Fuse 1.6.0 emulator, with the program's own Save (data files) and Picture > Keep (screens). Each `.tzx` holds one tape file; its name is the tape header's. It goes with the plain set in `../`, which is not repeated here.

The program writes nothing else to tape: no export, no older versions. Picture > Print (ZX Printer) has one example in `../`.

**How they were made.** Every file starts from the program freshly loaded (a snapshot taken at the first screen), so two files differ only where the drawing differs. Coordinates are cursor positions on the drawing board, typed and read back from the screen; a plane number is the `Z=` shown in Create.

**Opened again.** All of them, each in a restarted program: data files with VU-3D's own Load, after which the 12,330 bytes in memory equalled the file (0 differences); screens with `LOAD "" SCREEN$`, equal in the upper two thirds and in the attributes of rows 0 to 19. `pictures/NAME.png` is that reopened state. Wire-frame pictures were turned to ROT 028,028 and magnified to 1.83 (`big` at 1.00); `empty` and `full` show the program's message instead; files with a stored view (`disp` to `lightbr`) are shown as loaded. Three results look alike on purpose: a wire frame does not show the light or an open top (`cube-hidden.png`, `cubeopen-hidden.png` and `*-shaded.png` do), and `deleted` and `abandoned` are the same model as `cube`.

**Leftovers.** As in the plain set, bytes past the counts and in unused working tables are remains of the model that came with the program (or, in `abandoned`, of our own first model). A reader must go by the counts.

**The reader** (`../../notes/tools/vu3d.py`) was run over all 46 data files and compared by script (`../../notes/tools/fine/verify.py`) with the typed numbers: header name, planes, vertex positions (within 1.5 for scaled figures), face count, indices in range, view distance, magnification, angles and light. All agree. The view numbers of `full` are what the file holds, not anything we set.

## Data files (`CODE 32812,12330`)

### Base and boxes

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `cube.tzx` | **Base.** Square (120,72) (160,72) (160,112) (120,112), planes 0 to 20, closed | 8, 6 | - | - |
| `cubeopen.tzx` | As `cube`, answered Y to "top open" | 8, 5 | `cube` | last-plane face missing |
| `cube40.tzx` | Square as base, planes 0 to 40 | 8, 6 | `cube` | depth |
| `cube1.tzx` | Square as base, planes 0 to 1 | 8, 6 | `cube` | depth, the least possible |
| `empty.tzx` | Create, then Quit with nothing drawn: 0 vertices, 0 faces. Display says `No data present` | 0, 0 | `cube` | no model |
| `big.tzx` | Square (0,0) (240,0) (240,144) (0,144), the whole drawing board, planes 0 to 20 | 8, 6 | `cube` | largest coordinates |
| `corner.tzx` | Triangle (0,0) (40,0) (0,40), planes 0 to 20 | 6, 5 | `tri` | in the lower left corner |
| `tiny.tzx` | Triangle (120,72) (121,72) (121,73), planes 0 to 1 | 6, 5 | `tri` | smallest figure |

### Other sections (planes 0 to 20, closed)

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `tri.tzx` | Triangle (120,102) (94,57) (146,57) | 6, 5 | `cube` | 3 sides |
| `penta.tzx` | Regular pentagon, radius 30 about (120,72), first point at the top | 10, 7 | `cube` | 5 sides |
| `hexa.tzx` | Hexagon, radius 30 | 12, 8 | `penta` | 6 sides |
| `gon16.tzx` | 16 sides, radius 40 | 32, 18 | `hexa` | 16 sides |
| `ell.tzx` | L shape (100,52) (150,52) (150,72) (120,72) (120,102) (100,102) | 12, 8 | `cube` | concave |
| `star.tzx` | Five-pointed star, 10 points, radii 40 and 16 about (120,72) | 20, 12 | `ell` | concave, 10 sides |

### Shapes that change from plane to plane

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `pyramid.tzx` | Base square on plane 0; Reduce to `MAG= .00` on plane 20: four vertices at one point (140,92) | 8, 6 | `cube` | end ring |
| `cone.tzx` | 12 sides, radius 30, planes 0 to 30, reduced to `MAG= .00`: twelve vertices at (120,72) | 24, 14 | `pyramid` | round |
| `flared.tzx` | Base square, Magnify twice (`MAG= 1.40`) on plane 20: 56 square (112 to 168, 64 to 120) | 8, 6 | `cube` | end ring |
| `ball.tzx` | 8 sides, radius 12, MAG 1.0, 1.6, 2.0, 2.2, 2.0, 1.6, 1.0 at planes 0, 5, 10, 15, 25, 30, 35 | 56, 50 | - | many rings |
| `leanx.tzx` | Base square, figure moved to X 140-180 on plane 20 | 8, 6 | `cube` | moved in X |
| `leany.tzx` | Moved to Y 92-132 on plane 20 | 8, 6 | `leanx` | moved in Y |
| `leandl.tzx` | Moved to X 100-140, Y 52-92 on plane 20 | 8, 6 | `leanx` | moved the other way |

### Several figures

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `uneven.tzx` | Squares X 60-100 and 140-180, Y 52-92. First closed on plane 10, second on plane 30 | 16, 12 | `late` | two ends |
| `late.tzx` | Square X 70-110 from plane 0; second square X 130-170 opened on plane 10; both closed on plane 20 | 16, 12 | `uneven` | two starts |
| `three.tzx` | Three squares of side 40 at X 40, 100, 160 (Y 52-92), planes 0 to 20 | 24, 18 | `cube` | 3 figures |
| `cup.tzx` | Square (100,52)-(150,102); on plane 4 an inner square (110,62)-(140,92); both closed with top open on plane 30 | 16, 11 | `nest3` | hollow |
| `nest3.tzx` | Three squares one inside another: (80,32)-(170,122), (95,47)-(155,107), (110,62)-(140,92), planes 0 to 20 | 24, 18 | `three` | nested |
| `full.tzx` | 16 sides, radius 40, Magnify on each odd plane and Reduce on each even one (`MAG=` 1.20, 1.00 in turn) until `MEMORY FULL` after plane 13. No closing face. Saved from the main menu. See below | 224, 209 | `gon16` | as large as the program holds |

### Things done to the model

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `deleted.tzx` | Two lines drawn, the second removed with Delete, then the base square finished: byte for byte `cube` | 8, 6 | `cube` | nothing |
| `abandoned.tzx` | A 16-sided model made first, Abandoned, then `cube`. Leftovers of the first lie past the counts | 8, 6 | `cube` | leftover bytes only |
| `modreduce.tzx` | `cube`, then Modify: Reduce once on plane 0 (32 square, 124 to 156, 76 to 108) | 8, 6 | `cube` | Modify |
| `modmove.tzx` | `cube`, then Modify: on plane 20 the figure moved by +20, +10 | 8, 6 | `cube` | Modify, arrows |
| `modfig.tzx` | Squares X 60-100 and 140-180 (Y 52-92) planes 0 to 20; Modify: Figure, then Magnify, on plane 0: the second is 48 square there | 16, 12 | modfirst2 in `../` | Modify, Figure |
| `modmid.tzx` | Base square, Magnify once on plane 10 (48 square), closed on plane 20. Then Modify: Next z, Magnify on plane 10 (MAG 1.20 to 1.40): plane 10 is 56 square, plane 20 stays 48 | 12, 10 | `cube` | Modify on a middle plane |

### View settings saved with the model (each is `cube`, then Display, then Save)

| File | What is in it | Vertices, faces | Pair of | What differs |
|---|---|---|---|---|
| `disp.tzx` | Display entered and left, nothing touched | 8, 6 | `cube` | Display's tables are filled |
| `rotone.tzx` | First angle 35, second 0 (five steps of key 8) | 8, 6 | `disp` | first ROT |
| `rottwo.tzx` | Second angle 35 (five steps of key 7) | 8, 6 | `disp` | second ROT |
| `viewmag.tzx` | ROT 28,28; MAG 1.83 | 8, 6 | `hidden` | magnification |
| `viewsmall.tzx` | ROT 28,28; MAG 0.37 | 8, 6 | `hidden` | magnification |
| `near.tzx` | ROT 28,28; distance Z=70 | 8, 6 | `hidden` | distance |
| `far.tzx` | ROT 28,28; distance Z=230 | 8, 6 | `hidden` | distance |
| `hidden.tzx` | ROT 28,28; Picture > Hidden line used before saving (`pictures/hidden-shown.png`) | 8, 6 | `disp` | angles |
| `lightal.tzx` | ROT 28,28; MAG 1.83; shaded with light above, left (byte 12292 = 1) | 8, 6 | `viewmag` | light |
| `lightac.tzx` | Light above, centre (4) | 8, 6 | `lightal` | light |
| `lightar.tzx` | Light above, right (7) | 8, 6 | `lightal` | light |
| `lightcc.tzx` | Light centre, centre (5) | 8, 6 | `lightal` | light |
| `lightbr.tzx` | Light below, right (9) | 8, 6 | `lightal` | light |

## Screens (`SCREEN$`, `CODE 16384,6912`; not models)

| File | What is on it | Pair of | What differs |
|---|---|---|---|
| `keephid.tzx` | The base cube, ROT 28,28, MAG 1.83, hidden lines removed | `keepshade` | drawing style |
| `keepshade.tzx` | The same, shaded, light above left | `keephid` | drawing style |
| `keepink.tzx` | Wire frame after Picture > Colour: border 1, banner paper 2, banner ink 0, screen paper 6, screen ink 2 | `keephid` | colours |

## `full`

224 vertices and 209 faces. The program let us Save it, and loads it, but Display answers `Out of memory` (in the session that made it too, and `1) to try again` gives the same), so its picture is that message. Its stored view reads distance 310, magnification 2.45, angles 176 and 120 although Display never ran: building a model this large writes over those bytes.

## Not here

Colours from main menu 7 (not stored in a data file). Points, lines, text, dimensions, layers, symbols and curves: the program has none. An open outline: End always closes it. Negative coordinates: the board starts at 0. A model saved after Change colours would equal `cube`.
