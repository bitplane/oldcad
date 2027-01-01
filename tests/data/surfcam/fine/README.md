# SURFCAM 6.1 demo: finer test drawings

SURFCAM 6.1 for Windows (demo, build 27), by Surfware Inc., 1996, run under Wine. Made for these tests; nothing here is a sample from the package.
They add to the older set in `../../../testdata/` (parts, surfaces, trimmed surfaces).

## How the files were made

- `*.dem` (34): typed into the program and saved by it. The demo saves nothing else. **Everything after the first 94 bytes is scrambled**, and differently at each save (`line` and `line-again`), so a reader can only recognise them. Their length does follow the contents (see `../../notes/format.md`). Nothing was done to get round the scrambling.
- `*.dsn` (28): SURFCAM's own open format, written by the maker's IGES reader (SURFCAM Utilities > DSN Translators > Read > IGES) from the `*.igs` file of the same name. Not drawn in the program, and not saved by it. These can be read.
- `*.igs` (28): the input, written by our script `../../notes/tools/mkpairs.py`. Not SURFCAM output.
- `pictures/`: each `.dem` and `.dsn` opened again in the program after a restart, whole screen. The program fits the drawing to the screen when it opens a file, so `text` and `text-big`, or `line` and `line-negative`, look much alike (the `S:` value in the box at the bottom left differs). It shows a `.DEM` name in the title bar for a `.dsn` too. `point.dem`/`point.dsn` and `line-huge.dem`/`line-huge.dsn` hold the same things, so their pictures are identical. `*.layers.png` show the layer list (V visible, I invisible).

All 62 `.dem` and `.dsn` files opened again. Numbers are x, y, z in inches, top view. "Colour" is SURFCAM's number: 9 blue, 12 red, 15 white.

## Drawn in the program (`.dem`)

White (15) on layer 0 unless said.

| File | What is in it | Pair of, and what differs |
|---|---|---|
| `empty.dem` | Nothing |  |
| `line.dem` | A line from 1,1 to 4,1 | base |
| `line-again.dem` | The same, drawn and saved a second time | line: nothing |
| `line-red.dem` | Colour 12 | line: colour |
| `line-layer3.dem` | The line on layer 3, named TESTLAYER | line: layer |
| `line-layer-name.dem` | The line on layer 3, named OTHER | line-layer3: layer name |
| `line-layer-hidden.dem` | A line 1,2 to 4,2 on layer 0, and 1,1 to 4,1 on layer 3 TESTLAYER, which is set invisible | layer 3 hidden |
| `line-moved.dem` | From 1,1 to 4,2 | line: one end |
| `line-z.dem` | From 1,1,0 to 4,1,2.5 | line: one z |
| `line-negative.dem` | From -1,-1,-1 to -4,-1,-1 | line: signs |
| `line-huge.dem` | From 0,0 to 1000000,250000 | line: size |
| `line-deleted.dem` | Two lines, 1,1-4,1 and 1,2-4,2, then the second deleted before saving | line: a deleted object (not kept in the file, by its length) |
| `point.dem` | A point at 1,2,3 |  |
| `circle.dem` | Circle, radius 1, centre 3,3 |  |
| `circle-r2.dem` | Radius 2 | circle: radius |
| `arc.dem` | Arc, radius 2, centre 3,3, from 0 to 90 degrees |  |
| `arc-across0.dem` | From 270 to 90 degrees | arc: angles, across 0 |
| `rect.dem` | Rectangle (four lines) from 1,1 to 5,3 |  |
| `string.dem` | Line > String, as lines: 1,1,0 - 3,1,0 - 3,2,0 - 5,4,1 |  |
| `polyline.dem` | The same points as one polyline | string: object type |
| `polyline-closed.dem` | The polyline with 1,1,0 added at the end | polyline: closed |
| `fillet2d.dem` | Lines 1,1-4,1-4,4 with Create > Fillet, radius 0.5 |  |
| `chamfer.dem` | The same lines with Create > Chamfer, 0.1 x 0.1 | fillet2d: corner |
| `text.dem` | "SURFCAM TEST 123", font romans.shx, height 0.2, upper left at 1,2 | base for text |
| `text-big.dem` | Height 0.5 | text: height |
| `text-angle.dem` | Angle 30 degrees | text: angle |
| `text-red.dem` | Colour 12 | text: colour |
| `text-two-lines.dem` | A second line, "second line" | text: lines |
| `text-accent.dem` | Typed as "Ünit café 90° ±½"; the font shows boxes for the non-ASCII letters. What was stored is not known | text: characters |
| `dim-radius.dem` | Circle radius 1 at 3,3 with a radius dimension "R 1.0000" | circle |
| `dim-diameter.dem` | The same with a diameter dimension, 2.0000 | dim-radius: kind |
| `dim-angular.dem` | Lines 1,1-5,1 and 1,1-4,4 with an angle dimension, 45.00 |  |
| `leader.dem` | The line of `line` with a leader from 2,1 and the text "NOTE" (placed by mouse) | line |
| `many.dem` | 273 lines 0.25 long, 21 across by 13 up, 0.35 apart, the first from 1,1 (Transform > Distance copies) |  |

A straight dimension and millimetres are in the older set (`dims.dem`, `mm.dem`).

## Converted from IGES (`.dsn`, with the `.igs`)

Colour 15, layer 1 ("Iges Layer 1") unless said.

| File | What is in it (as the reader reads it) | Pair of, and what differs |
|---|---|---|
| `empty.dsn` | No entities, no layer: 94 bytes. The IGES file holds only a note, which the reader drops |  |
| `line-base.dsn` | A line from 1,1 to 4,1 | base |
| `line-red.dsn` | Colour 12 (IGES colour 2) | line-base: one byte |
| `line-blue.dsn` | Colour 9 (IGES colour 4) | line-base: one byte |
| `line-layer5.dsn` | Layer 5, "Iges Layer 5" | line-base: layer |
| `line-end-moved.dsn` | To 4,2 | line-base: one end |
| `line-reversed.dsn` | From 4,1 to 1,1 | line-base: direction |
| `line-z.dsn` | To 4,1,2.5 | line-base: one z |
| `line-negative.dsn` | From -1,-1,-1 to -4,-1,-1 | line-base: signs |
| `line-huge.dsn` | From 0,0 to 1000000,250000 | line-base: size |
| `line-tiny.dsn` | From 0,0 to 0.000125,0.0000625 | line-base: size |
| `line-mm.dsn` | The IGES file is marked millimetres; the `.dsn` is byte for byte `line-base.dsn` | line-base: unit, not stored |
| `matrix.dsn` | The base line through an IGES matrix (quarter turn, 6 along x): stored as 5,1 to 5,4 | line-base: transformed |
| `point.dsn` | A point at 1,2,3 |  |
| `circle.dsn` | Circle, radius 1, centre 3,3 |  |
| `arc-0-90.dsn` | Arc, radius 2, centre 3,3, 0 to 90 degrees |  |
| `arc-270-90.dsn` | 270 to 90 degrees (stored as start direction 0,-1,0 and sweep 180) | arc-0-90: angles, across 0 |
| `ellipse.dsn` | 4 wide, 2 high, centre 3,2: stored as a NURBS curve of order 3 with 9 points |  |
| `polyline-open.dsn` | Polyline 1,1,0 - 3,1,0 - 3,2,0 - 5,4,1 |  |
| `polyline-closed.dsn` | Polyline 1,1 - 4,1 - 2.5,3 - 1,1 | polyline-open: closed, other points |
| `composite.dsn` | IGES composite curve: stored as a line 1,1-3,1, an arc (centre 3,2, radius 1) and a line 4,2-4,4, with nothing that joins them |  |
| `group.dsn` | IGES group of a line and a circle: the file holds both twice |  |
| `subfigure.dsn` | IGES subfigure (a line 0,0-1,0) placed at 2,2 and, twice the size, at 2,4: stored as two plain lines |  |
| `nurbs-cubic.dsn` | Cubic NURBS curve, points 1,1 - 2,3 - 4,3 - 5,1 | base |
| `nurbs-weight.dsn` | The second point has weight 3 | nurbs-cubic: one weight |
| `surf-flat.dsn` | Flat surface from 1,1 to 4,3, orders 2 x 2 | base |
| `surf-flat-red.dsn` | Colour 12 | surf-flat: colour |
| `many.dsn` | 300 points, 20 across (0.4 apart) by 15 up (0.35 apart) from 0,0 |  |

## What isn't here, and why

- Any export of a `.dem`: the demo writes no DXF, CADL, STL, IGES or plot.
- The utility's other writers (CSF, DES, FST, VDA, old-format DSN) and its gear profiles: "Software Interface Module is not responding. Sim is not active", so they need the dongle. Cam profiles and involutes were not run (involutes were refused before).
- The IGES reader drops line style, line width, the IGES hidden flag, units, colour definitions, text, dimensions and leaders, so there are no `.dsn` pairs for those.
- SURFCAM has no hatch or fill. Line styles, symbols and blocks were not looked for.
- Surfaces, trimming, layers with names and the 3D curves drawn in the program: see the older set.
