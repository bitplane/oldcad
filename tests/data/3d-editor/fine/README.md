# 3D Editor: finer test scenes

Drawn for this purpose in 3D Editor 2.16 for Acorn RISC OS (1994), on RISC OS 5.30 in RPCEmu, in January 2027. They add to the set in `testdata/` (its README explains axes, views and file types) and don't repeat it. There are no names or paths in the files.

- Every scene starts from the clean empty one (`testdata/empty.050`), which has the colours Chalk (90,85,80), Rust (70,35,15), Moss (30,55,20) and Slate (35,45,60) in percent.
- `.050` is the scene (Acorn file type 050), `.qrt` and `.bau` are the program's exports of it, `-VIEW.draw` is an Acorn Draw export.
- Positions are x right, y up, z away from you, in whole units. Positions and numbers below were typed, except where a row says otherwise. Outlines were clicked.
- "The plane" is -120,-40,30 -90,85,30 65,110,30 140,-25,30. "The lamp" is at -150,120,-200, aimed at 20,30,40, parallel, colour 90,80,70, distance 800, radius 600, as `testdata/lampparallel.050`.
- "Flag" is an object with the plane in it, moved by 100,0,0.
- Pictures: `pictures/NAME-VIEW.png`, the program's window after it was started afresh and the saved file opened again (2 units a dot at 100 %). Blank pictures are right: `object-empty` and `object-unplaced` have nothing in Root.

| File | What is in it | Pair of, and what differs | Pictures | Opened again |
|---|---|---|---|---|
| colour-diffuse | the plane in Rust, whose diffuse is 10,20,30 | `testdata/painted`: Rust's diffuse only | persp, xy | yes |
| colour-mirror | the plane in Rust, which has mirror 20,30,40 | `testdata/painted`: mirror | persp, xy | yes |
| colour-transmit | the plane in Rust, which has transmission 81,82,83 | `testdata/painted`: transmission | persp, xy | yes |
| colour-index | the plane in Rust, refractive index 1.45 | `testdata/painted`: index | persp, xy | yes |
| colour-smooth | the plane in Rust, which is smooth | `testdata/painted`: smooth, not faceted | persp, xy | yes |
| colour-rename | the plane in Rust, renamed to the 19 letters Abcdefghijklmnopqrs | `testdata/painted`: the name | persp, xy | yes |
| colour-new | the plane with no colour, and a fifth colour Extra 11,22,33 that nothing uses | `testdata/plane`: one colour more | persp, xy | yes |
| painted-moss | the plane in Moss | `testdata/painted`: colour 2 in place of 1 | persp, xy | yes |
| plane-far | a plane -100,-100,0 -100,100,0 100000,60000,0 100,-100,0. The screen draws the far corner in the wrong place | numbers beyond 16 bits | persp, xy | yes |
| plane-negative | a plane -400,-250,-300 -390,-100,-300 -200,-120,-300 -210,-240,-300 | all numbers negative | persp, xy | yes |
| scaled | the plane, scaled 2,0.5,1 | `testdata/plane`: scale only | fraction-persp, fraction-xy, persp, xy | yes |
| scaled-fraction | the plane, scaled 1.2345,-0.5,1. The file has 1234,-500,1000 | `scaled`: the factors | persp, xy | yes |
| turn-negative | the plane, -35 typed for Z. The file has 325 | `testdata/turnz`: the angle | persp, xy | yes |
| turn-400 | the plane, 400 typed for Z. The file has 40 | `testdata/turnz`: the angle | persp, xy | yes |
| two-planes | the plane, then a plane -300,-200,0 -300,-100,0 -200,-100,0 -200,-200,0. Also exported as Draw in all five views, as a QRT directory (`two-planes.qrtdir`, the same bytes as the `.qrt`) and as BAU directories (`two-planes.baudir-s-BAUFile` is the one file in them; the folders v, d and t are empty) | `testdata/plane`: a second item | persp, xy | yes |
| deleted | `two-planes`, then the first plane deleted with the Delete key. No trace of it is read | `two-planes`: one item gone | persp, xy | yes |
| fitted | the plane after Fit to a box: source points left at 0,0,0 and 0,99,0, destination 0,0,0 and 0,200,0. The program made the corners -120,-82,28 -90,171,28 63,222,28 138,-52,28 | `testdata/plane`: the points | persp, xy | yes |
| pasted | the plane, copied and pasted. The copy is at 100,100,100 | `testdata/plane`: a second item | persp, xy | yes |
| extrude-circle | seven points clicked round 0,0, the circle button, Top and Bottom on, depth 80: a lidded six-sided solid, radius about 111 | an extrusion with a hexagon outline | iso, persp, xy | yes |
| matrix-1x1 | a matrix of 1 by 1 faces | `testdata/grid`: the size | iso, persp, xy | yes |
| matrix-400 | a matrix of 20 by 20 faces (points 100 apart from 0,0,0), scaled 0.2,0.2,1 | 400 faces | iso, persp, xy | yes |
| sweep-default | outline -50,150 -150,50 -100,-100, through 360 degrees with the 10 faces offered | `testdata/sweepall`: 10 faces, not 8 | iso, persp, xy | yes |
| sweep-3faces | the same outline, 3 faces | `sweep-default`: faces | iso, persp, xy | yes |
| sweep-spiral | the same outline, 720 degrees, 20 faces, y shift 10 a face | `sweep-default`: turns and shift | iso, persp, xy | yes |
| sweep-togrid | the same outline, 8 faces, then Convert to matrix | `testdata/sweepall`: a matrix, not a sweep | iso, persp, xy | yes |
| unmeshed | `testdata/meshed` made again, then split with Ctrl-L into two planes. Numbers above 0 are now 2 lower than typed: 1 from joining, 1 from splitting | `testdata/meshed`: split again | persp, xy | yes |
| object-empty | an object Empty with nothing in it, not placed | `testdata/empty`: one object more | persp, xy | yes |
| object-unplaced | Flag, not placed anywhere | `object-name10`, `testdata/placed`: no placed item in Root | persp, xy | yes |
| object-name10 | an object with the 10-letter name Abcdefghij, holding the plane at 0,0,0, placed once at 0,0,0 | `testdata/placed`: the name | persp, xy | yes |
| placed-twice | Flag placed at 0,0,0 and at -200,50,0 | `testdata/placed`: a second instance | persp, xy | yes |
| placed-turnx | Flag placed at 0,0,0, then 35 typed for Y, which is 35,0,0 in the file (about x) | `testdata/placedturn`: the axis | persp, xy | yes |
| make-root | Flag, then Object, Make root while inside it. Flag is object 0, Root is object 1 and empty. The screen draws the plane about 5 times too big and turned round; the file and exports have it right | `object-unplaced`: which object is the main one | persp, xy | yes |
| lamp-colour | the lamp in colour 10,20,30 | `testdata/lampparallel`: colour | persp, xy, xz | yes |
| lamp-distance | the lamp with distance 1234 | `testdata/lampparallel`: distance | persp, xy, xz | yes |
| lamp-radius | the lamp with radius 321 | `testdata/lampparallel`: radius | persp, xy, xz | yes |
| lamp-angle | the lamp as a spotlight with beam angle 45.7 | `testdata/lampspot`: angle | persp, xy, xz | yes |
| lamp-moved | the lamp at 150,-120,200 | `testdata/lampparallel`: position | persp, xy, xz | yes |
| lamp-two | the lamp, and a point light at 200,-100,0 aimed at 20,30,40, colour 40,50,60, distance 800, radius 600 | two lamps | persp, xy, xz | yes |
| viewed-near | the plane, viewer 20 sideways, 30 up, 2000 away | `testdata/viewed`: distance (2000, not 5000) | persp, xy | yes |

## Opened again
All 39 were opened from their files after the program had been started afresh, and saved once more. The bytes were the same but for the zoom at 28, which is -1 in place of 100 (as in `testdata/`). `pasted` was opened in a second start, and `viewed-near` and `make-root` in a third.

## Reading them
`new/notes/3d-editor.py` reads all of them to the last byte. `new/notes/verify.py` checks it against the numbers above, and every corner of every QRT and BAU export against it. All agree.

## Not here
- Lines, circles, text, dimensions, hatching, layers: the program has none.
- Surfaces of the kinds tube, Bezier and profiled extrusion, which the program's listing names: no tool makes them.
- Dropping one scene onto another: it can't be saved afterwards.
- Pictures of View, Preview: its colours in our screen mode weren't true to the numbers, so none are kept. `testdata/screen/` has some.
- A wireframe doesn't show colours or a lamp's settings, so the pictures in those pairs look the same.
- Copy and Paste make the program hang when the scene is closed. The saved `pasted` is good.
