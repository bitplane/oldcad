# Drawings from Varkon 1.15B for Linux

All made for these tests with the 1997 program. Most were typed as programs in its language, MBS, and then run by Varkon. `tray`, `erased`, `levelset`, `twowin`, `rough`, `blank` and the flat `pantry` jobs were made or finished from the menus. oldcad doesn't read them yet.

- `*.RES`: the shapes that came out. This is the file to draw from.
- `*.MBO`: the program, compiled. `post.MBO`, `pair.MBO` and `board.MBO` are the library parts that other jobs use.
- `*.JOB`: views, windows, levels and settings.
- `*.RIT`: `rough` was made in drafting mode, where shapes are kept without a program.
- `*.MBS`: the program as we typed it. **This is the exact list of what's in each drawing.** `dims-listing.MBS` is the program's own print of `dims`.
- `dims.DXF` and `dims.PLT`: exports of `dims`, flat DXF and plot file. `block.DXF` is a 3D export. The five `pantry` jobs have a DXF each, see below.
- `screen/*.png`: each job on the program's screen, after it was closed, copied back and opened in a fresh start of the program. The five `-shaded.png` pictures show the Shade button, on a screen with 256 colours. `twowin.png` has both windows.

Lengths have no unit. We thought in mm, and in inches for the `pantry` jobs. Angles are in degrees, counterclockwise. X runs to the right, Y up and Z towards you. In flat jobs (`DRAWING MODULE`) z is 0, or junk for dimensions.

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

## Pantry shelves: one number changed

Shelves under a beam that's 75 inches off the floor, for tall jars of beans and small jars of jam. This is the drawing from our film. `pantry4` and `pantryjars` are the film's own. The other three were made from them by changing one parameter, pressing Run and fitting the view, so the pairs show what a changed number does to the files. The `.MBS` files were written out by Varkon's own editor, and the texts of a pair differ in one line.

| Job | Parameter | Bottoms of the boards | Top | Shapes |
|---|---|---|---|---|
| `pantry3` | `rows` 3 | 0, 11.5, 23, 34.5, 40.5, 46.5, 52.5, 58.5, 64.5, 70.5 | 71.25 | 27 lines, 5 dimensions, 1 text |
| `pantry4` | `rows` 4 | 0, 11.5, 23, 34.5, 46, 52, 58, 64, 70 | 70.75 | 25 lines, 5 dimensions, 1 text |
| `pantry5` | `rows` 5 | 0, 11.5, 23, 34.5, 46, 57.5, 63.5, 69.5 | 70.25 | 23 lines, 5 dimensions, 1 text |
| `pantryjars` | `small` 4 | as `pantry4` | 70.75 | 1304 flat faces: 12 boards, 24 bean jars, 32 jam jars |
| `pantrytall` | `small` 5.5 | 0, 11.5, 23, 34.5, 46, 53.5, 61, 68.5 | 69.25 | 1122 flat faces: 11 boards, 24 bean jars, 24 jam jars |

All but `pantry4` have leftovers of earlier runs in `.RES`, behind the main table.

**The flat jobs.** Line 1 is the beam, -6, 75 to 34, 75. Each board is two lines from x 0 to x 28, at its bottom and 0.75 higher. Numbers 2 and 3 come from a loop, so `#2.4` is the bottom of the fourth board. Lines 4 to 9 are the sides and the outline: upright at x 0, 28, -0.75 and 28.75, and level at y 0 and at the top. These are in pen 1. The dimensions and the word Beam at 0, 76.3 are in pen 4. Figures and text are set to 2, arrows to 1.

| Number | Dimension | `pantry3` | `pantry4` | `pantry5` |
|---|---|---|---|---|
| 10 | height | 71.25 | 70.75 | 70.25 |
| 11 | room for beans | 10.75 | 10.75 | 10.75 |
| 12 | room for jam | 5.25 | 5.25 | 5.25 |
| 13 | length of a shelf | 28.00 | 28.00 | 28.00 |
| 14 | under the beam | 3.75 | 4.25 | 4.75 |

**The jobs in space.** `pantry-parts` has the parts that they call: `board`, `jar` and `drum`. This `board` isn't the one that `rack` uses, so keep them apart. X is along the shelf, Y up and Z to the front.

- Boards are 28 × 0.75 × 11.25, in pen 10. The two sides are 0.75 wide and as high as the top, at x -0.75 and x 28. The beam is a board of 38 × 4 × 15 from -5, 75, -3, in pen 8.
- A jar is two eight-sided drums, the body with 87% of the height and a lid with the rest and 78% of the width, in pen 11. A drum has eight faces round it and three on top, and no bottom.
- Bean jars are 9.5 high and 4.4 wide, in pen 3, at x 2.5, 7.1, 11.7, 16.3, 20.9 and 25.5 and z 8.5. Jam jars are 3 wide, in pen 5, at x 1.925 and then every 3.45, eight on a shelf, at z 9. All of them stand on their board. Only the front row is there.

**The DXF files.** Those of the flat jobs keep the drawing's own zero. They hold the lines as `LINE`, the word as `TEXT` and the dimensions as strokes. Those in space hold one `3DFACE` for each face, with the pen as its colour. We worked out all lines and faces from the numbers in the programs, and they're the same in the DXF files, to within 0.001. The lines are also the same in `.RES`.
