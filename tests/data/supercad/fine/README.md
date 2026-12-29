# SuperCAD test drawings, second set

Made for this purpose in SuperCAD (Atari ST, German; a public-domain program of 1987, its author's name isn't known to us), under EmuTOS 1.3 in Hatari. No names or paths in the files. `screen/` has every file opened again after a restart of the program (menu and button bars cut off; 4 units are one dot). The three `blatt` files are the same bytes, and only `blatt1` has a picture.

Positions are x,y in file units (1/320 inch), y down, from the upper left of the sheet. Unless said: A4 upright, layer 1, solid line, width 1, plain ends, hollow. Angles here are degrees counterclockwise from the right.

## Order of records, editing

| File | What is in it |
|---|---|
| basis.zng, basis.bid | In this order: line 240,168 to 640,168; rectangle 240,328 640,528; circle 1200,328 r 120. The `.bid` is its layer saved by itself |
| weg.zng | `basis`, the rectangle marked and deleted |
| kopie.zng | `weg`, the circle marked and copied: second circle at 1230,358 |
| versetzt.zng | `kopie`, the line marked and moved down to y 728. It's now the last record |
| markiert.zng, markiert.bid | `basis` with the line only marked and unmarked. Order: rectangle, circle, line |

## Arcs and normalised shapes (each file has one object)

| File | What was drawn |
|---|---|
| bogen30.zng | arc at 640,528 r 240, from 30, swept 90 counterclockwise: stored 30 to 120 |
| bogen300.zng | the same from 300, swept 100: stored 300 to 40 |
| bogenneg.zng | from 90, swept 60 **clockwise**: stored 30 to 90 |
| ebog300.zng | elliptic arc 640,528, radii 240 120, 300 to 40 |
| sekt300.zng | filled slice 640,528 r 240, 300 to 40, pattern 1 |
| rechtab.zng | rectangle drawn from 240,168 to 640,368 |
| rechtauf.zng | the same drawn from 640,368 to 240,168. Same bytes |
| elliab.zng | ellipse 1200,328, radii 240 120, second point lower right |
| elliauf.zng | the same with the second point upper left. Same bytes |
| kreisli.zng | circle 1200,328 r 160, radius point to the left |

## Sheet formats

| File | What is in it |
|---|---|
| eckea4.zng | A4 upright: a line from 1400,3168 to the far corner 2560,3624 |
| eckeq.zng | A4 sideways: 2400,2168 to 3616,2560. Layer +28 is 2 |
| eckea3.zng | A3: 2400,4168 to 3616,5120. Layer +28 is 1 |
| rand.zng | A4 upright: a line 1400,328 to 3400,328, past the right edge of the sheet |
| blatt1.zng | A4 upright: line 240,168 to 640,168 |
| blatt2.zng, blatt3.zng | the same drawing saved again after choosing A3, then A4 sideways. **Same bytes**: the format of an existing layer doesn't change |

## Symbols

`winkel` is the lopsided symbol of the first set (`../../testdata/winkel.smd`: four lines, a filled rectangle, a circle, the letter R) and `ring` its `ring.smd` (circle and rectangle).

| File | What is in it |
|---|---|
| slot2.zng | `ring` loaded as symbol file **2**, placed once at 800,328 |
| slot3.zng | `winkel` loaded as file **3**, placed once at 1200,528 |
| drei.bid | a layer using three files: 1 `winkel`, 2 `ring`, 3 `winkel`. `ring` at 800,328; `winkel` of file 1 at 1400,328; of file 3 at 1800,728, and turned 90 at 1200,928. No drawing can be saved with these |
| dreh180.zng | `winkel` at 1200,528, turned left twice: turn 180, mirror 0 |
| spieg3.zng | the same, mirrored both ways: turn 0, mirror 3. Differs from `dreh180` in the R |
| kleinst.zng | `winkel` at 1200,528 made smaller until it stops: scale 3 (0.3) |
| groesst.zng | made bigger until it stops: scale 40 (4.0) |
| nest.smd | one symbol NEST, made from a placed `ring` and a line. Holds circle, rectangle, line; no placed symbol |
| nest.zng | NEST placed once at 800,328 |
| arten.smd | one symbol ARTEN: rectangle, filled slice (pattern 1, 30 to 130), elliptic arc (top half), flood fill (pattern 10) in the rectangle |
| arten.zng | four copies of it: at 640,248 as made; 640,728 mirrored left to right; 640,1208 upside down; 1920,688 turned 90 |
| grkl.smd | two symbols. GROSS, page 0: rectangle 2080 x 1200. KLEIN, **page 1**: rectangle 16 x 16 |

## Text

| File | What is in it |
|---|---|
| umlaut.zng | typed with a German keyboard, height 10: `öäü` at 240,168, `ÖÄÜ` at 240,328, `'#~§` at 240,488. Atari character set, not cp437 |
