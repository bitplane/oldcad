# Free_Dee test drawings: one of each

Program: Free_Dee, by Matthew Carey, 1989 (Atari ST). Made in the program by us (Hatari, EmuTOS 1.4, monochrome ST). These add to the first set in `..`.

Each name has `NAME.ASC` (text), `NAME.DEE` (binary, same model), `NAME.GEM` (the program's Metafile export, Large, in the view given; made with GDOS 1.1 and a GEM metafile driver, which are not included) and `pictures/NAME.png`.
Every .DEE was loaded again after a restart and exported once more: the metafile was byte for byte the same as the first for all but empty and the two stairs (whose `.GEM` is that second export).

**Coordinates below are in file order: (X, depth, height).** The program names them X, Z, Y. Numbers were typed in the position box. Files were saved under 8-character names and renamed (contents untouched).

| Name | Points | Contents | Pair / what differs | View | Opened again |
|---|---|---|---|---|---|
| **Points and lines** | | | | | |
| empty | 0 | nothing: .ASC and .DEE are 0 bytes; the metafile has no lines. The .DEE crashes the program on loading, so the picture is of the .ASC loaded | - | plan | .ASC yes; .DEE crashes the program |
| point | 1 | one point (100,50,50), flag 0 | line-zero-length (a second point) | plan, one dot | yes |
| point-origin | 1 | one point (0,0,0) | point | plan; the dot is on the window edge and does not show | yes |
| line-x | 2 | (100,50,50)-(180,50,50) | base of the lines | plan | yes |
| line-x-settings-changed | 2 | the same line, saved with cursor, centre, jump 7, rotation 33, sector -45, factor 2.5 and Elevation all changed | line-x: .ASC and .DEE byte-identical, only the metafile view differs | elevation | yes |
| line-height | 2 | (100,50,40)-(100,50,120) | line-x (other axis) | elevation | yes |
| line-depth | 2 | (100,40,50)-(100,120,50) | line-height | plan | yes |
| line-3d | 2 | (60,40,30)-(200,170,150) | line-x | plan | yes |
| line-fraction | 2 | (100.12345678,50.25,50.5)-(180.87654321,50.25,50.5) | line-x | plan | yes |
| line-negative | 2 | (-100,-40,-50)-(-20,-5,-10) | line-x | plan; off the window | yes |
| line-large | 2 | (0,0,0)-(9999.99999999,1234.5,9999); metafile coordinates wrap round | line-x | plan | yes |
| line-tiny | 2 | (1e-08,3e-08,2e-08)-(0.0001,0.0003,0.0002), exponents in the .ASC | line-x | plan; at the window corner, does not show | yes |
| line-zero-length | 2 | (100,50,50) twice, second visible | point | plan, one dot | yes |
| polyline-open | 4 | (100,50,50) (180,50,50) (180,130,50) (100,130,50) | base | plan | yes |
| polyline-closed | 5 | the same and back to (100,50,50) | polyline-open (one more point) | plan | yes |
| polyline-gap | 5 | the same five points, the third with flag 0 | polyline-closed (one flag) | plan | yes |
| flags-2-minus1-7 | 6 | (100,50,50,0) (180,50,50,1) (180,90,50,2) (100,90,50,-1) (100,90,90,7) (150,0.001,50,1): loaded from flags-typed-input.ASC and saved by the program | flags-typed-input.ASC | plan | yes |
| append-dee | 4 | line-x, then line-height appended from its .DEE file | line-x | elevation | yes |
| **Circles and arcs (centre (140,50,50) unless given; radius 40; start point (180,50,50) unless given; 30-degree base is testdata/CIRCPLAN)** | | | | | |
| circle-sector-90 | 5 | sector 90: 4 lines | CIRCPLAN | plan | yes |
| circle-sector-120 | 4 | sector 120: 3 lines | circle-sector-90 | plan | yes |
| circle-sector-minus30 | 13 | sector -30: 12 lines, the other way round | CIRCPLAN (point order) | plan | yes |
| circle-sector-7 | 53 | sector 7: 52 lines, ends at 364 degrees | CIRCPLAN | plan | yes |
| circle-sector-100 | 5 | sector 100: 4 lines, ends at 400 degrees | circle-sector-90 | plan | yes |
| circle-sector-1 | 361 | sector 1, centre (140,90,50), start (180,90,50): 360 lines, 361 points | CIRCPLAN (many points) | plan | yes |
| circle-radius-0 | 13 | sector 30, start = centre: 13 identical points | CIRCPLAN | plan, one dot | yes |
| circle-start-off-plane | 13 | sector 30, start (180,50,80), cursor height 50: the other 12 points are at height 50 | CIRCPLAN | plan | yes |
| arc-minus30 | 2 | one sector of -30 degrees, start (180,90,50), centre (140,90,50) | arc-180 | plan | yes |
| arc-180 | 2 | one sector of 180: a straight line to (100,90,50) | arc-minus30 | plan | yes |
| arc-across-zero | 2 | one sector of 60 from (174.64101615,110,50), centre (140,90,50): ends at about (174.641,70,50) | arc-minus30 | plan | yes |
| **Whole-model changes (base: testdata/BASE, (100,50,50) (180,50,50) (180,50,90) (180,90,90); centre (140,70,70))** | | | | | |
| yaw-30 | 4 | yaw 30 | BASE | plan | yes |
| yaw-minus90 | 4 | yaw -90 | testdata/YAW (+90) | plan | yes |
| roll-30 | 4 | roll 30 | BASE | elevation | yes |
| pitch-30 | 4 | pitch 30 | BASE | lateral | yes |
| expand-0.9 | 4 | expansion 0.9 (the default) | BASE | plan | yes |
| expand-0 | 4 | expansion 0: four points all at the centre | expand-0.9 | plan, one dot | yes |
| expand-0.3333333 | 4 | expansion 0.3333333 | expand-0.9 | plan | yes |
| move-negative | 4 | moved by X -20, depth -20, height -10 | BASE | plan | yes |
| copy-turned | 8 | copy with a yaw of 90 between the second and third f10: BASE turned, then the unturned BASE added 80 further back in depth (8 points) | testdata/COPY | plan | yes |
| **Blocks (base: (100,50,50) (140,50,50) (140,50,90) (180,90,90) (180,90,50); block from the 2nd to the 4th point; centre (140,70,70))** | | | | | |
| block-base | 5 | the base, block marked when saved (marks are not in the file) | - | plan | yes |
| block-move | 7 | block moved X +20, depth +20 (7 points) | block-base | plan | yes |
| block-yaw-90 | 7 | block yawed 90 (Alt+Y) | block-base | plan | yes |
| block-roll-90 | 7 | block rolled 90 (Alt+R) | block-base | elevation | yes |
| block-reflect-plan | 7 | Shift+f5: the block is turned upside down (heights 50 and 90 swap) | block-base | lateral | yes |
| block-reflect-elevation | 7 | Shift+f4: the block is swapped front to back (depths 50 and 90 swap) | block-base | elevation | yes |
| **Solids and larger drawings** | | | | | |
| box | 18 | X 100..180, depth 40..80, height 60..120: front and back faces and four joining edges (18 points) | base of the box metafiles | picture perspective elevation, metafile plan | yes |
| pyramid | 10 | base X 100..180, depth 50..130 at height 50, apex (140,90,130) | - | picture perspective elevation, metafile plan | yes |
| drum-8-sided | 22 | 8-sided circle (sector 45) about (140,90,50), a copy 70 higher, two upright lines | - | picture perspective elevation, metafile plan | yes |
| three-circles | 75 | 24-sided circles (sector 15) of radius 40 about (140,100,100) in plan, elevation and lateral | - | plan | yes |
| square-with-hole | 30 | square X 80..200, depth 30..150 at height 50; circle radius 30, sector 15, about (140,90,50) | - | plan | yes |
| mixed | 23 | lines with negative X, a lone point, a 12-sided circle, three 45-degree arc sectors in elevation, a line with fractions (23 points) | - | plan | yes |
| **Command lists** | | | | | |
| cml-stairs-repeat1 | 5 | model made by a list of Right x5, Insert, Up x5, Insert, typed 1 repeat, from (100,80,50) with cursor jump 4 | cml-stairs-repeat5 | plan | yes |
| cml-stairs-repeat5 | 13 | the same keys, typed 5 repeats (13 points against 5) | cml-stairs-repeat1 | plan | yes |

## Other files

| File | What it is |
|---|---|
| box-gem-elevation.GEM, box-gem-lateral.GEM | the box exported in Elevation and Lateral Elevation |
| box-gem-perspective-plan.GEM, box-gem-perspective-elevation.GEM | the box exported in perspective (pictures of the same names) |
| box-gem-small.GEM | plan, "Small" metafile: joined lines as one polyline (pair: box.GEM) |
| box-gem-paper-sideways.GEM | plan, paper set to Sideways: byte-identical to box.GEM |
| cml-stairs-repeat1.CML, cml-stairs-repeat5.CML | the command lists of the two stairs; they differ only in word 0 (2 and 6). `pictures/*-run.png`: loaded and run after a restart. In the repeat1 run the model was empty, so the first Insert only placed a point and one step line is missing |
| cml-all-keys.CML | 30 recorded keys of most kinds (arrows, Clr Home, arc, circle, yaw, roll, pitch, expand, centre, reflections, move, copy, f9, f1, the +/- keys, views); word 0 = 1. Loads and runs; leaves only small points (`pictures/cml-all-keys-run.png`) |
| flags-typed-input.ASC | typed by us, not written by the program: flags 2, -1, 7, words after numbers, `1.5e2 1e-3`, and a last line starting `+120`, which the program does not read |

## Not here

Two pairs of pictures are identical, and should be: point and line-zero-length (one dot), point-origin and line-tiny (nothing shows).

Printing (needs a GEM printer driver). Colour, line style, layers, text, dimensions, hatches, symbols, units: the program has none. Mouse drawing and appending .ASC are in the first set.

Found while making these: `../../notes/format.md`. The steps of each drawing: `../../notes/tools/fine-spec.py`.
