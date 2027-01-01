# MINOS for Windows 2.2: finer test drawings

MINOS is by Régis Le Boité, 1989 to 1998. These add to the set in `testdata/`: one thing per file, and pairs that differ in one thing. All were made for these tests by scripts that click and type, and **all 51 were opened again after a restart of the program**; the pictures in `pictures/` are of that. MINOS shows no file name, but each was opened into an empty program. The computer's clock was set to 1 June 1999, so the dates in the files are not real.

Numbers are X,Y or X,Y,Z. One step is 1 mm unless it says otherwise. Z is 0 where it is left out. In the top view X runs down the picture and Y to the right. Lines are black, circles blue and curves green when they have no look of their own. The sphere, torus and pipe were saved in the view with four windows.

Some pictures are the same on purpose, because the screen does not show the difference: `line-base`, `line-black`, `line-black-width-02`, `line-named` and `line-two-deleted`; `line-two` and `line-two-reversed`; `units-inch` and `units-metre`; `text-plate` and `text-2d-element`. The files differ (`line-two-deleted` has the same content as `line-base`).

## Other formats

Written by the program from the opened drawing of the same name.

- `.igs` (9): IGES. Lines, arcs, circle, curve, point. It says millimetres for `units-inch` too.
- `.wrl` (5): VRML 2.0, only the finished solid, as triangles.
- `.ps` (10): PLOT, printed to a file through Wine's PostScript printer, scale FITTED, no frame. A second opinion on shapes only: all strokes come out black, thin and solid, so `line-red.ps`, `line-black-dashed.ps` and `line-black-width-08.ps` say no more than `line-base.ps`. `line-red.ps` and `everything.ps` were plotted with COLOR chosen.


## Lines: the base and one change each

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `line-base.ids` | An open line -20,-30 to 10,30. No colour or style of its own |  | igs, ps | png | yes |
| `line-black.ids` | The line, clicked with black: it now has a look (colour 8) | line-base: a look |  | png | yes |
| `line-red.ids` | The same in red (colour 3) | line-black: colour | ps | png | yes |
| `line-black-dashed.ids` | Black, dashed | line-black: style | ps | png | yes |
| `line-black-dashdot.ids` | Black, dash and dot | line-black: style |  | png | yes |
| `line-black-width-02.ids` | Black, width 0.2 (stored as 1). Looks like 0.1 on the screen | line-black: width |  | png | yes |
| `line-black-width-08.ids` | Black, width 0.8 (stored as 7), the widest | line-black: width | ps | png | yes |
| `line-named.ids` | Named WALL_A. The screen shows no names | line-base: name |  | png | yes |
| `line-moved.ids` | Moved by 0,-20,0, no copy: -20,-50 to 10,10. The file also keeps the move as a matrix | line-base: moved |  | png | yes |
| `line-two.ids` | The line, then a second one 10,-30 to -20,30 |  |  | png | yes |
| `line-two-reversed.ids` | The same two, drawn in the other order. Looks the same | line-two: order |  | png | yes |
| `line-two-deleted.ids` | `line-two`, then the second line deleted by its name. Nothing of it is in the file | line-two, line-base |  | png | yes |

## Points, outlines, circles, curves

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `point-one.ids` | One point at -5,0,0 |  | igs | png | yes |
| `rect-command.ids` | Made with RECT from -20,-30 to 10,30: stored as a closed shape of 4 points | line-base: same corners |  | png | yes |
| `polyline-63.ids` | A polyline of 63 points, the most there is: x = -31, -30, … 31, y = -8, 8, -8, … |  | igs | png | yes |
| `circle-one.ids` | A circle, radius 15, round 0,0 |  | igs, ps | png | yes |
| `arc-ccw.ids` | An arc through 0,20, -20,0 and 0,-20 |  | igs | png | yes |
| `arc-cw.ids` | The same half circle, typed from 0,-20 to 0,20 | arc-ccw: direction |  | png | yes |
| `arc-across-zero.ids` | An arc through -14,14, 0,19.79899 and 14,14: 90 degrees |  |  | png | yes |
| `arc-over-half.ids` | An arc through 20,0, -20,0 and 0,-20: 270 degrees | arc-ccw: sweep | igs, ps | png | yes |
| `curve-12-points.ids` | A curve by control points. 12 were typed, -20,-40 0,-35 -20,-28 10,-20 -30,-12 0,-5 -10,5 20,10 -30,18 0,25 -20,32 10,40; it kept the first 10 (degree 9) |  | igs | png | yes |
| `curve-through-10.ids` | A curve through -20,-40 0,-31 -20,-22 10,-13 -30,-4 0,5 -10,14 20,23 -30,32 0,40. It swings far outside the picture between the points |  |  | png | yes |

## Numbers and units

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `coords-huge.ids` | A line -1000000.5,-2000000.25 to 1000000.5,2000000.25. **The program does not draw it**: the picture shows only "WARNING: Bad hidden line removal". The numbers in the file are right |  |  | png | yes |
| `coords-fine.ids` | A polyline -12.345678,-23.456789,0.000012, then 0.000034,0,-0.001, then 12.345678,23.456789,99999.5 |  | igs | png | yes |
| `units-inch.ids` | `line-base` with one step = 1 inch. Looks the same | line-base: unit | igs | png | yes |
| `units-metre.ids` | `line-base` with one step = 1 m. Looks the same | line-base: unit |  | png | yes |

## Words

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `text-plate.ids` | PLATE, font 1, height 10, 10 from letter to letter, middle and centre on 0,0 |  | ps | png | yes |
| `text-height-20.ids` | Height 20 | text-plate: height |  | png | yes |
| `text-spacing-6.ids` | 6 from letter to letter (Length) | text-plate: spacing |  | png | yes |
| `text-top.ids` | The point is at the top of the letters | text-plate: up and down |  | png | yes |
| `text-bottom.ids` | The point is at the bottom | text-plate: up and down |  | png | yes |
| `text-left.ids` | The point is at the left end | text-plate: across |  | png | yes |
| `text-right.ids` | The point is at the right end | text-plate: across |  | png | yes |
| `text-2d-element.ids` | The line "2D Elem." set to YES. Looks the same | text-plate: one byte |  | png | yes |
| `text-symbols.ids` | `AB 12 é-à-ç !?&()+%`, 4 from letter to letter. Font 1 leaves gaps for é, à, ç and %; they are in the file as Latin-1 |  | ps | png | yes |
| `text-long.ids` | 300 characters typed (`N01456789.N02456789.…`), height 4, 1 from letter to letter. 63 were kept |  |  | png | yes |

## Hatching and planes

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `hatch-square.ids` | A closed shape -20,-20 to 10,20, hatched at 30 degrees, 2 apart, pattern IRON |  |  | png | yes |
| `hatch-angle-75.ids` | At 75 degrees | hatch-square: angle |  | png | yes |
| `hatch-step-5.ids` | 5 apart | hatch-square: spacing |  | png | yes |
| `hatch-hole.ids` | The square with a hole -12,-8 to 2,8, made into a face, then hatched | hatch-square: a hole | ps | png | yes |
| `plane-level.ids` | A plane through 0,0,7 30,0,7 0,20,7. The screen shows it as two lines |  |  | png | yes |
| `plane-sloped.ids` | A plane through 10,0,0 0,20,0 0,0,30 | plane-level: slope |  | png | yes |

## Solids

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `solid-sphere.ids` | An arc in the XZ plane from 0,0,-15 through 15,0,0 to 0,0,15, turned into a ball. 512 faces |  | wrl | png | yes |
| `solid-torus.ids` | A circle of radius 5 round 20,0,0 in the XZ plane, turned round the Z axis. 1024 faces |  | wrl | png | yes |
| `solid-extrude-circle.ids` | A circle of radius 10 pulled up by 20 |  | wrl | png | yes |
| `solid-extrude-string.ids` | A line -10,20 -10,0 10,0 10,20 and an arc on through 0,30, made into one, pulled up by 12 |  | wrl | png | yes |
| `surface-extrude-curve.ids` | A curve with control points -20,-30 0,-10 -20,10 0,30, pulled up by 15 as a SURFACE: one patch |  |  | png | yes |
| `solid-pipe-round.ids` | A circle of radius 3 in the YZ plane along 0,0,0 20,0,0 20,30,0 |  | wrl | png | yes |

## Many things

| File | What is in it | Differs from | Also | Picture | Opens again |
|---|---|---|---|---|---|
| `lines-300-drawn.ids` | 300 lines drawn (x -40 to -30, y = -40, -39.75, … 34.75). **Only 252 are in the file**, up to y = 22.75. The picture after opening is shorter than the screen was when it was saved | `lines-in-sets` |  | png | yes, 252 lines |
| `lines-in-sets.ids` | A line -40,-40 to -35,-40, 99 copies of it 0.75 apart in y as one set, and that set copied 5 times, 8 apart in x. 595 lines, all there |  |  | png | yes |
| `everything.ids` | A red polyline, a hatched square, a circle, an arc, a curve, a box, a round bar and the word ALL |  | ps | png | yes |

## Not here

- Layers, dimensions, solid fill, arrowheads: the program has none.
- Libraries, links, copies that are turned, mirrored or scaled, lights, views, flat drawings, cuts and joins: in `testdata/`.
- Circles that touch other lines (8 commands): not tried; they would be stored as circles.
- Rounding (FILT), cutting a patch, changing a step in the tree: "Branch not found".
- The number of strips in a round solid: setting Seg/Circ to 8 changed only how circles are drawn.

## The reader

`new/notes/tools/minos.py` reads all 51 to the last byte, and what it says was compared by script with the numbers above. It had to learn one thing: the byte for "2D Elem." in a text. `new/notes/format.md` has the rest that these files showed.
