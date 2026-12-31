# AMX 3D Zicon v1.1: finer test drawings

Made in AMX 3D Zicon v1.1 by Zicon Computer Graphics (1986) on an Amstrad CPC 6128 in Caprice32. Each `.3d` is the file the program's
SAVE one File wrote to disc, taken out of the disc image whole (the bytes after the &1A are the program's machine's left-overs).
Format: `../../notes/format.md`. Reader: `../../notes/tools/zicon3d.py`. The first, plainer set is in `..`; it is not repeated here.

The program saves only this one object format, plus a screen dump. It has points and straight lines, nothing else: no curves, text,
colours, line styles, layers, symbols or solids.

Unless the table says otherwise the last line of a file is Dist 1000, Move 50, Zoom 100, step 0.392699082 (Rot 45), Pers 1000.
Coordinates are as typed or computed; the files hold them to 9 digits. Sketch positions were pointed, not typed, so they are a few units off the aim.
Points/lines below are read from each file.

| File | What is in it | Points/lines | Pair of, and what differs | Picture | Opened again |
|---|---|---|---|---|---|
| prism.3d | TubeMaker 3 sides, 2 levels, side 200, level 150: radius 100, auto-centred, so x = 75 and -75, y = 0 and +/-86.6025403, z = -75 and 75. Point 0 has y = -4.47035E-08, not 0 | 6/9 | the base of most pairs | pictures/prism.png | yes |
| tube-3levels.3d | TubeMaker 3 sides, 3 levels, side 200, level 75: 9 points, z = -75, 0, 75 | 9/15 | prism: a middle ring | pictures/tube-3levels.png | yes |
| polygon-5.3d | TubeMaker 5 sides, 1 level, side 200: a flat pentagon, radius 161.8 | 5/5 | - | pictures/polygon-5.png | yes |
| tube-6.3d | TubeMaker 6 sides, 2 levels, side 200, level 100: radius 173.2 | 12/18 | - | pictures/tube-6.png | yes |
| polygon-36.3d | TubeMaker 36 sides, 1 level, side 200: radius 199.2, nearly a circle | 36/36 | - | pictures/polygon-36.png | yes |
| tube-typed-decimals.3d | TubeMaker 5 sides, 2 levels, typed side 33.3 and level 12.7: the program keeps whole numbers, so side 33 and level 13 | 10/15 | - | pictures/tube-typed-decimals.png | yes |
| tube-large.3d | TubeMaker 4 sides, 2 levels, side 2000, level 500: points at 1414.2, z = +/-250. All of it is outside the view, so the picture is empty | 8/12 | - | pictures/tube-large.png | yes |
| tube-350points.3d | TubeMaker 35 sides, 10 levels, side 300, level 50: 350 points, 665 lines, close to the most this shape can have | 350/665 | - | pictures/tube-350points.png | yes |
| polygon-400.3d | TubeMaker 400 sides, 1 level, side 300: 400 points (the most), 400 lines, point numbers above 255 | 400/400 | - | pictures/polygon-400.png | yes |
| scale-x50.3d | prism, Magnify X 50, Y 100, Z 100 | 6/9 | prism: x halved | pictures/scale-x50.png | yes |
| scale-y200.3d | prism, Magnify Y 200 | 6/9 | prism: y doubled | pictures/scale-y200.png | yes |
| scale-z400.3d | prism, Magnify Z 400 | 6/9 | prism: z = +/-300 | pictures/scale-z400.png | yes |
| scale-33.3d | prism, Magnify 33, 33, 33: not-whole numbers | 6/9 | prism: all x 0.33 | pictures/scale-33.png | yes |
| scale-x-minus100.3d | prism, Magnify X -100: a mirror image | 6/9 | prism: x negated | pictures/scale-x-minus100.png | yes |
| scale-z-huge.3d | prism, Magnify Z 10000000000: z = +/-7.5E+09 (E notation). The front face projects to almost nothing | 6/9 | prism: z x 100000000 | pictures/scale-z-huge.png | yes |
| scale-tiny.3d | prism, Magnify .000001 on all three: every coordinate is about 1E-06 or less (E notation, negative exponent) | 6/9 | prism: all x 1E-08 | pictures/scale-tiny.png | yes |
| rot-x-icon1.3d | prism, 1st icon once (45 degrees about X) | 6/9 | prism | pictures/rot-x-icon1.png | yes |
| rot-x-icon2.3d | prism, 2nd icon once | 6/9 | rot-x-icon1: other direction | pictures/rot-x-icon2.png | yes |
| rot-y-icon3.3d | prism, 3rd icon once (45 degrees about Y) | 6/9 | prism | pictures/rot-y-icon3.png | yes |
| rot-y-icon4.3d | prism, 4th icon once | 6/9 | rot-y-icon3: other direction | pictures/rot-y-icon4.png | yes |
| rot-z-icon5.3d | prism, 5th icon once: 45 degrees anticlockwise in the screen | 6/9 | prism | pictures/rot-z-icon5.png | yes |
| rot-z-icon6.3d | prism, 6th icon once: 45 degrees clockwise | 6/9 | rot-z-icon5: other direction | pictures/rot-z-icon6.png | yes |
| rot-z-360.3d | prism, 5th icon eight times: back to the start, with rounding left in the numbers | 6/9 | prism: rounding only | pictures/rot-z-360.png | yes |
| move-up.3d | prism, up arrow once (Move = 50): y + 50 | 6/9 | prism | pictures/move-up.png | yes |
| move-down.3d | prism, down arrow once: y - 50 | 6/9 | prism | pictures/move-down.png | yes |
| move-right.3d | prism, right arrow once: x + 50 | 6/9 | prism | pictures/move-right.png | yes |
| move-left.3d | prism, left arrow once: x - 50 | 6/9 | prism | pictures/move-left.png | yes |
| dist-icon7.3d | prism, 7th icon once: Dist 900. Points unchanged | 6/9 | prism: last line, 1st number | pictures/dist-icon7.png | yes |
| dist-icon8.3d | prism, 8th icon once: Dist 1100 | 6/9 | prism: last line, 1st number | pictures/dist-icon8.png | yes |
| status-dist-2000.3d | prism, STATUS Dist 2000 | 6/9 | prism: last line, 1st number | pictures/status-dist-2000.png | yes |
| status-move-10.3d | prism, STATUS Move 10 | 6/9 | prism: last line, 2nd number | pictures/status-move-10.png | yes |
| status-zoom-250.3d | prism, STATUS Zoom 250 | 6/9 | prism: last line, 3rd number | pictures/status-zoom-250.png | yes |
| status-rot-30.3d | prism, STATUS Rot 30: stored as 0.261799388 (30 x pi / 360) | 6/9 | prism: last line, 4th number | pictures/status-rot-30.png | yes |
| status-pers-500.3d | prism, STATUS Pers 500 | 6/9 | prism: last line, 5th number | pictures/status-pers-500.png | yes |
| status-dist-minus2000.3d | prism, STATUS Dist -2000: a negative number in the settings line; the view comes out reversed | 6/9 | status-dist-2000: sign | pictures/status-dist-minus2000.png | yes |
| rot-30.3d | prism, Rot set to 30, then 5th icon once | 6/9 | status-rot-30: points turned 30 degrees | pictures/rot-30.png | yes |
| move-10.3d | prism, Move set to 10, then right arrow once: x + 10 | 6/9 | status-move-10: x + 10 | pictures/move-10.png | yes |
| mirror-x.3d | prism, Mirror: MOVE on X: x negated | 6/9 | prism | pictures/mirror-x.png | yes |
| mirror-y.3d | prism, Mirror twice (MOVE on X and Y, then MOVE on X again): only y negated. The shape looks the same, the points are in other places | 6/9 | prism | pictures/mirror-y.png | yes |
| mirror-z.3d | prism, Mirror twice (MOVE on all three, then MOVE on X and Y): only z negated | 6/9 | prism | pictures/mirror-z.png | yes |
| mirror-xy.3d | prism, Mirror: MOVE on X and Y, then Cancel | 6/9 | prism: x and y negated | pictures/mirror-xy.png | yes |
| mirror-xyz.3d | prism, Mirror: MOVE on all three | 6/9 | prism: x, y, z negated | pictures/mirror-xyz.png | yes |
| triangle.3d | TubeMaker 3 sides, 1 level, side 200: points (75,0) (-75,86.6) (-75,-86.6); lines 0-1 1-2 2-0 | 3/3 | the base of the Edit and lasso pairs | pictures/triangle.png | yes |
| edit-take-1.3d | triangle, Edit, Line Take 0-1: 3 points, 2 lines | 3/2 | triangle: one line gone from the list | pictures/edit-take-1.png | yes |
| edit-take-2.3d | triangle, Line Take 0-1 and 1-2: point 1 is left with no line | 3/1 | edit-take-1: one more line gone | pictures/edit-take-2.png | yes |
| edit-crushed.3d | edit-take-2, Edit, Crush Data: the unused point is removed, lines renumbered to 1-0 | 2/1 | edit-take-2 | pictures/edit-crushed.png | yes |
| points-only.3d | triangle, all three lines taken: 3 points and no lines; the line count is written as -1 | 3/0 | triangle | pictures/points-only.png | yes |
| points-crushed-once.3d | points-only, one Crush Data: it removes points 0 and 2 and misses the one between, leaving 1 point, no lines | 1/0 | points-only | pictures/points-crushed-once.png | yes |
| empty.3d | a second Crush Data: an empty drawing, both counts -1 and only the settings | 0/0 | points-crushed-once | pictures/empty.png | yes |
| edit-add.3d | polygon-5, Edit, Line add 0-2: the new line is last in the list | 5/6 | polygon-5: one line more | pictures/edit-add.png | yes |
| lasso-move.3d | triangle, point 0 lassoed, right arrow once: it is at (125,0), the others stay | 3/3 | triangle | pictures/lasso-move.png | yes |
| lasso-rotate.3d | triangle, point 0 lassoed, 5th icon once: pushed out by Move and turned 45 degrees, to (88.39, 88.39) | 3/3 | triangle | pictures/lasso-rotate.png | yes |
| lasso-pull-in.3d | triangle, point 0 lassoed, 7th icon once: pulled towards the Z axis by Move, to (25,0); Dist stays 1000 | 3/3 | triangle | pictures/lasso-pull-in.png | yes |
| sketch-line.3d | Sketch: Move, Execute, pointed at (-100,0) and (100,0); stored (-103,-4) (102,-4). 2 points, 1 line, no doubled points | 2/1 | - | pictures/sketch-line.png | yes |
| sketch-square.3d | Sketch, one run round a rectangle aimed at (+/-100, +/-80): 5 points (the closing one is a second point near the first), 4 lines | 5/4 | - | pictures/sketch-square.png | yes |
| sketch-square-extruded.3d | the same kind of rectangle, drawn again, with Z Value 100: 10 points (z = 50, then z = -50), 13 lines | 10/13 | sketch-square: extruded (positions differ by a few units) | pictures/sketch-square-extruded.png | yes |
| sketch-two-runs.3d | Sketch, two separate runs (Move starts each): (-160,-42)-(-62,26) and (60,62)-(163,-38). The second point was aimed at (-60,60); the pointer stopped short in y | 4/2 | - | pictures/sketch-two-runs.png | yes |
| sketch-two-runs-extruded.3d | two runs aimed at (-160,-40)-(-60,60) and (60,60)-(160,-40), Z Value 100: 8 points, 7 lines. Only 3 of the 4 joining lines: point 3 has none to its copy | 8/7 | sketch-two-runs: extruded (drawn again) | pictures/sketch-two-runs-extruded.png | yes |
| sketch-no-move.3d | Sketch, one Execute at (120,60) with no Move first: a line from (0,0) to (122,62), then a third point on the second and a line of no length | 3/2 | - | pictures/sketch-no-move.png | yes |
| two-files.3d | LOAD two Files prism + polygon-5, then SAVE: one object, 11 points, 14 lines, the line numbers of the second raised by 6 | 11/14 | prism and polygon-5 | pictures/two-files.png | yes |
| two-files-move-first.3d | LOAD two Files triangle + polygon-5, key 1 (only the first), up arrow twice: the triangle is 100 higher, the pentagon where it was | 8/8 | two-files-move-second: which object moved | pictures/two-files-move-first.png | yes |
| two-files-move-second.3d | the same with key 2: the pentagon is 100 higher | 8/8 | two-files-move-first | pictures/two-files-move-second.png | yes |
| mix.3d | LOAD two Files sketch-square-extruded + triangle, key 1, 3rd icon (45 degrees about Y, first object only), key 2, STATUS Dist 1500: 13 points, 16 lines | 13/16 | - | pictures/mix.png | yes |

## How they were made

The program was started by hand (the lines of ZICON.BAS), with 255 poked into its joystick key translations before `RUN"init`, so
that button presses type nothing: `for a=&85a9 to &85d3 step 7:poke a,255:next`. Cancel is the Z key and Execute the X key of
Caprice32's keyboard joystick; Move is CPC key 78 (patched emulator, `../../notes/how-to.md`). Screen pictures were taken after a
restart, with each file loaded again and its name checked in the top left box; "-" under "Opened again" means that was not done.

## Not here

- No new screen dumps (`.zsc`): one is in `../box-screen.zsc`. None of the Re-Origin view either.
- No Epson printer dump (OUTPUT > Epson Dump) and no `.zgr` (OUTPUT > Graphics writes nothing). SphereMaker does not work.
- `.BAK` files (the older copy when a name is saved twice) are the same format and were left out.
- Re-Origin and Colours change only the screen, not the file.
- A tube of 36 sides and 10 levels never finished (the program's arrays hold 700 lines and it writes sides x levels joins), and
  Level size 32000 (and 16000 with 2 levels) stopped it with `Overflow in 1780`.
- Six pictures show an empty view, rightly: `empty`, `points-only` and `points-crushed-once` (no lines), `tube-large` (all off the screen),
  `scale-tiny` and `scale-z-huge` (everything shrinks to a dot or less).
