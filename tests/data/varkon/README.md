# Drawings from Varkon 1.15B for Linux

All made for these tests with the 1997 program. Most were typed as programs in its language, MBS, and then run by Varkon. `tray`, `erased`, `levelset`, `twowin`, `rough` and `blank` were made or finished from the menus. oldcad doesn't read them yet.

- `*.RES`: the shapes that came out. This is the file to draw from.
- `*.MBO`: the program, compiled. `post.MBO`, `pair.MBO` and `board.MBO` are the library parts that other jobs use.
- `*.JOB`: views, windows, levels and settings.
- `*.RIT`: `rough` was made in drafting mode, where shapes are kept without a program.
- `*.MBS`: the program as we typed it. **This is the exact list of what's in each drawing.** `dims-listing.MBS` is the program's own print of `dims`.
- `dims.DXF` and `dims.PLT`: exports of `dims`, flat DXF and plot file. `block.DXF` is a 3D export.
- `screen/*.png`: each job on the program's screen, after it was closed, copied back and opened in a fresh start of the program. The three `-shaded.png` pictures show the Shade button, on a screen with 256 colours. `twowin.png` has both windows.

Lengths have no unit. We thought in mm. Angles are in degrees, counterclockwise. X runs to the right, Y up and Z towards you. In flat jobs (`DRAWING MODULE`) z is 0, or junk for dimensions.

Unless the table says otherwise a shape has pen 1, level 0 and a solid line. The files hold the date and time when they were made, in December 2026, and "Linux 2.0.33 #1", which isn't the real machine.

## Flat jobs

| Job | What's in it |
|---|---|
| `blank` | nothing |
| `linelong` with `line` | one line in space, 10, 20, 5 to 90, 60, 35. In `linelong` it ends at 115 |
| `fonts2` | five lines and two arcs, solid, dashed and dash-dot, with dashes of 3, 7 and 12 |
| `pens` | 16 lines with pen 0 to 15. Pen 0 can't be seen |
| `levelset` | four lines on levels 0, 1, 250 and 1999. Level 1 is called "Rails" and 250 "Posts". Levels 250 to 1999 are hidden, so two lines show. The grid is on, and a line at the end of the program sets the current pen to 3 |
| `arcs` | a circle and seven arcs: by centre, by two points and a radius of either sign, by three points, and one at a distance of 7 from another |
| `fillet` | roundings, a parallel, a square line, a line at 40 degrees, and tangents to one circle and to two |
| `texts` | ten short texts with different height, width, lean, angle, pen and font |
| `dims` | two lines, a circle and an arc, with all seven kinds of dimension |
| `dimset` | five dimensions of 67.125: rounded, two decimals, other sizes, without the number, and measured backwards |
| `erased` | `dims` after its radius dimension was deleted by hand. `.RES` has a -2 in its place, and the deleted line is still in `.MBO` |
| `hatch` | a five-sided shape with a hatch at 45 degrees, 5 apart |
| `hatchhol` | the same shape with two round holes, dashed hatch at 30 degrees in pen 2 |
| `groups` | two lines and a circle in three groups. One group holds another, and one line is in two groups |
| `curves2` | splines with and without given tangents, two conics, a curve joined from two lines and an arc, one 6 beside it, and a piece cut from a spline |
| `loop` | one line and one circle in a loop that runs four times |
| `flow` | constants, an `if`, a `goto` and a loop that counts down. Two parameters with prompts |
| `gaps` | two lines numbered 3 and 9, so most of the numbers are unused |
| `tray` | the side of a seed tray, 330 wide at the bottom, 360 at the top and 60 high, with 8 drain holes 40 apart. Drawn from the menus with the width as a parameter. The holes are a loop typed in the program's editor |
| `traynarr` | the same job with the width changed to 210 and nothing else. It has 5 holes. Behind the main table are leftovers of the first run |
| `rough` | drafting mode: a circle of radius 12 at 60, 20 and a line from 10, 10 to 90, 50 |

## Jobs in space

| Job | What's in it |
|---|---|
| `points` | three points, one in pen 4 and one on level 3 |
| `lines` | five lines and a point, with pens, a level and line styles |
| `line3` | a line and three points from two parameters, width 80 and count 3 |
| `line3w` | the same with the width changed to 95. Only the coordinates differ, and there are 776 bytes of the first run behind the main table |
| `csys` | six coordinate systems, moved and turned, with a line and an arc drawn inside one and a line inside another |
| `planes` | two flat faces, one with only three corners |
| `curve3` | a spline in space, and one that's laid flat |
| `part1`, `part1h` | the part `post` in a turned system, 100 high and 130 high |
| `parts3` | three posts with different numbers in three systems. One has pen 4 and level 5 from outside |
| `nested` | the part `pair` twice, which has two posts in it each time. A line runs from zero to the end of a line in one of the inner posts |
| `surcyl` | a spline pulled 50 along Z |
| `surrot`, `surrotf` | a spline turned from 30 to 200 degrees, a line turned all the way round |
| `surrule` | a surface between two splines |
| `sursweep` | a half circle swept along a spline |
| `surspl` | a surface through 4 × 3 points |
| `suroffs` | the surface of `surcyl` and another 8 away from it |
| `surconic` | a surface of conic sections between two curves |
| `surfac`, `surcub` | `surcyl` with an approximation in flat facets, and one in cubic patches |
| `surtrim` | `surspl` and a piece cut out of it |
| `surcomp` | two surfaces and the one joined from both |
| `uvcurve` | `surspl` with the curve where a plane cuts it, and two lines along u and v |
| `block` | six flat faces that make a box of 60 × 40 × 30, a tube beside it and a line right through |
| `rack` | a shelf unit from 8 copies of the part `board`, all placed by one of their own parameters: 1200 high, 620 wide, 250 deep, boards of 18. The number of shelves is worked out from the room a jar needs, 210, which gives 5 openings |
| `racktall` | the same with 300 for a jar. 3 openings |
| `twowin` | `block` with a coordinate system called END, a circle of radius 10 drawn in it, and a second window. That one was in perspective, which wasn't saved |
