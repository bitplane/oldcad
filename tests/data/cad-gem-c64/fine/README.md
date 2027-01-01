# CAD GEM test drawings, one of each

CAD GEM (Wesley James and Anthony Manso, 1985; no version number shown) in VICE 3.9 x64sc with a 1541.
Each drawing was made in a freshly started program: coordinates typed at CREATE, then joined; the `edit-*`
files start from `square.seq` loaded again and the `resaved`, `rot-*`, `shift-*`, `scale-*` and `distort-*`
files from `box.seq`. Each was saved to its own blank disk; `NAME.seq` is that SEQ file taken off the disk
(its disk name is byte 1 followed by the name in capitals). Format: `../../notes/format.md`.

Then every file was loaded in a freshly started program. `pictures/NAME.png` is what VIEW shows (perspective:
a box shows two rectangles). `NAME.list.txt` is the program's own EDIT > LIST > PRINTER of it: points with 4
decimals (cut, not rounded), then lines counted from 1. X right, Y down, Z away from the viewer.

| file | contents | pair of / differs | picture | list | reopened |
|---|---|---|---|---|---|
| line.seq | one line (-60,-20,0)-(60,20,0) | base | yes | yes | yes |
| line-x.seq | line (-60,-20,0)-(61,20,0) | line: X of point 2 | yes | yes | yes |
| line-y.seq | line (-60,-20,0)-(60,21,0) | line: Y of point 2 | yes | yes | yes |
| line-z.seq | line (-60,-20,0)-(60,20,30) | line: Z of point 2 | yes | yes | yes |
| line-rev.seq | same points, line joined from point 2 to point 1 | line: line is 1,0 | yes | yes | yes |
| line-twice.seq | same line joined twice | line: two equal lines | yes | yes | yes |
| line-dot.seq | one point (0,0,0) and a line from it to itself |  | yes | partly | yes |
| line-extra.seq | line plus a third point (0,50,0) with no line | line: an unused point | yes | yes | yes |
| axes.seq | three lines from (0,0,0) to (60,0,0), (0,60,0), (0,0,60) |  | yes | yes | yes |
| open.seq | polyline (-90,30) (-45,-30) (0,30) (45,-30) (90,30), Z 0, 4 lines | base of closed | yes | yes | yes |
| closed.seq | the same plus line 5-1 | open: closing line | yes | yes | yes |
| triangle.seq | (-50,40,0) (50,40,0) (0,-40,0), 3 lines |  | yes | yes | yes |
| hexagon.seq | (60,0) (30,52) (-30,52) (-60,0) (-30,-52) (30,-52), Z 0, 6 lines |  | yes | yes | yes |
| square.seq | (-50,-30) (50,-30) (50,30) (-50,30), Z 0, 4 lines | base of the edit-* files | yes | yes | yes |
| hole.seq | squares of half-side 60 and 30, both centred, Z 0, 8 lines |  | yes | yes | yes |
| box.seq | wireframe box X -40..40, Y -30..30, Z -20..20: 8 points, 12 lines | base of the VIEW files | yes | yes | yes |
| resaved.seq | box loaded and saved again unchanged | box: only the name | yes | yes | yes |
| pyramid.seq | base (-50,40,-50) (50,40,-50) (50,40,50) (-50,40,50), apex (0,-60,0), 8 lines |  | yes | yes | yes |
| limits.seq | (-99,-99,-99) (159,-99,-99) (159,99,0) (-99,99,0), 4 lines | near the ends of the accepted range | yes | yes | yes |
| z-big.seq | line (-50,0,-99)-(50,0,160); 160 is the largest Z accepted |  | yes | yes | yes |
| zigzag.seq | 40 points X=-78+4i, Y alternately -30, 30, Z = 10*(i mod 5), i = 0..39; 39 lines | many objects | yes | yes | yes |
| name-long.seq | line; CREATE "PART 2", saved as "part 2 of 10": spaces are dropped, name PART2OF10 | line: name | yes | yes | yes |
| name-diff.seq | line; CREATE "first", saved as "second": the file holds SECOND | line: name | yes | partly | yes |
| two-one.seq | the line and the triangle (-50,40) (50,40) (0,-40) as two figures; SAVE AS ONE FIGURE? Y | two-sep | yes | yes | yes |
| two-sep.seq | the same, answered N: figures AA and BB | two-one: F=2 | yes | - | yes |
| three-sep.seq | AA, BB and CC = one point (0,0,0) with a line to itself; N | two-sep: third figure | yes | - | yes |
| edit-add-line.seq | square, then EDIT > ADD > LINES joining point 1 to 3 | square: a diagonal | yes | yes | yes |
| edit-add-point.seq | square, then EDIT > ADD > POINTS (0,60,0). **The program loses the point**: P stays 4, the figure range says 0-4 | square: range only | yes | yes | yes |
| edit-del-line.seq | square, line 1 (points 1-2) deleted with D in EDIT > LINES | square: 3 lines | yes | partly | yes |
| edit-del-point.seq | square, point (0,60,0) added, then deleted with D in EDIT > POINTS. **Damaged by the program**: P=3, lines still use point 4 (-50,30,0), which is not written | square | yes | yes | yes |
| edit-del-joined.seq | square, D on point 2, which has lines: nothing is deleted | square: only the name | shows the error | - | **no**: LOAD stopped with ?STRING TOO LONG ERROR (15-character name, probably the cause) |
| edit-move.seq | square, point 3 picked up in EDIT > POINTS and moved by joystick to (62,39,0) | square: one point | yes | yes | yes |
| rot-right.seq | box, VIEW > ROTATE > RIGHT 45 | box | yes | partly | yes |
| rot-down.seq | box, ROTATE > DOWN 30 | box | yes | yes | yes |
| rot-clk.seq | box, ROTATE > CLKWISE 90 (not exact: 29.968, not 30) | box | yes | yes | yes |
| shift-right.seq | box, SHIFT > RIGHT 10 | box: X+10 | yes | yes | yes |
| shift-down.seq | box, SHIFT > DOWN 10 | box: Y+10 | yes | yes | yes |
| shift-farther.seq | box, SHIFT > FARTHER 20 | box: Z+20 | yes | yes | yes |
| scale-2.seq | box, SCALE 2 | box | yes | yes | yes |
| scale-half.seq | box, SCALE .5 | box | yes | yes | yes |
| scale-third.seq | box, SCALE .333 (fractions such as -13.320001) | box | yes | yes | yes |
| distort-width.seq | box, DISTORT > WIDTH 2 | box | yes | yes | yes |
| distort-height.seq | box, DISTORT > HEIGHT 2 | box | yes | yes | yes |
| distort-depth.seq | box, DISTORT > DEPTH 2 | box | yes | partly | yes |

## Notes on the pictures and lists

- `line-rev` and `line-twice` look the same as each other, as do `two-sep` and `three-sep` (the third figure is a
  single dot at the middle): the difference is in the file only. `line-dot` is one pixel. In `axes` the Z axis
  points straight away from the viewer. `limits` runs off the screen in perspective.
- A list marked `partly` holds the points only: the lines did not reach the printer file.
- `edit-add-point.list.txt` and `edit-del-point.list.txt` show one point more than the file holds, at (0,0,0):
  the figure range still counts it.

## Not here, and why

- Text, circles, arcs, colours, line styles, layers, symbols, dimensions, hatching, units: the program has none
  (its ready-made symbol and shape files are its own samples and are not copied).
- Line with no join: SAVE with points but no lines writes nothing, so there is no points-only file.
- VIEW > MOVE: does nothing with one figure; not used.
- ROTATE UP, LEFT, COUNTER and SHIFT LEFT, UP, CLOSER: the mirror images of the ones here.
- Screen pictures and the EXPORTER program's formats: CAD GEM has no command that saves one.
- Older or other versions, DXF, plot files: there are none. The text printout is the only export.

## Scripts

`../../notes/tools/`: `cadgem_read.py` (reader), `check.py FINEDIR` (compares every file with the typed numbers
and with the program's printout), `data-set/` (how the files were made, run inside `tools/box`).
