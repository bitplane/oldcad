# WinRail 5.0 Demo: small test drawings

WinRail 5.0, German shareware demo, by Gunnar Blumert (1993–2001), run under Wine. Each plan was drawn new from an empty plan in the program, saved with **Datei → Speichern unter** as `.ral` and again as `.DXF`, then opened again in a restarted program and pictured. All 81 opened again.

Coordinates are model millimetres, x right and y **up** (as stored; the on-screen ruler counts y downwards). Points given as clicked were snapped to the 10 mm mouse grid and may be 1 to 3 mm off in the file; lines and pieces placed by typed numbers are stored as listed (local offsets of 1 mm are part of how WinRail stores them). `empty`, joined and isolated track, grades, a structure and the 3D part are in the folder above.

## Lines and polylines

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| line.ral, .DXF | A line from (300, −300) to (700, −300), width 0, no solder pads, black (colour name Black), layer 000 | base | png |
| line-w5.ral, .DXF | width (Breite) 5 mm | `line`: width | png |
| line-red.ral, .DXF | colour red | `line`: colour | png |
| line-pad10.ral, .DXF | Lötaugen-Durchmesser 10 mm (stored as 20) | `line`: solder pads | png |
| line-colorname.ral, .DXF | colour name `Feeder` instead of `Black` | `line`: name. Not shown at this setting, so the picture equals `line` | png |
| line-layer1.ral, .DXF | on layer 001, which is then shown | `line`: layer. Picture equals `line` | png |
| line-layer1-hidden.ral, .DXF | on layer 001, not shown | `line-layer1`: visibility. The picture is empty on purpose | png |
| line-layer1-named.ral, .DXF | layer 001 named `Scenery` and hidden | `line-layer1-hidden`: layer name. Shown again after the rename, so the picture equals `line` | png |
| line-fixed.ral, .DXF | Fixiert | `line`: fixed (red pins) | png |
| line-height50.ral, .DXF | height 50 mm | `line`: height. Not visible in plan view | png |
| line-moved.ral, .DXF | moved with Verschieben X 100, Y 50: (400, −350) to (800, −350) | `line`: position | png |
| line-negative.ral, .DXF | moved X −500, Y −600: (−200, 300) to (200, 300) | `line`: negative x, positive y. Off the board, so the picture is empty | png |
| line-far.ral, .DXF | moved X 30000: (30300, −300) to (30700, −300) | `line`: large x. Pictured at 1:100, the small stroke at the top right | png |
| line-rot30.ral, .DXF | turned 30° (Element drehen), about its centre | `line`: angle | png |
| line-rot0.1.ral, .DXF | turned 0.1° (12.5 was typed; the program took 0.1) | `line`: angle. Too small to see at this scale | png |
| line-diagonal.ral, .DXF | (300, −300) to (700, −600) | `line`: end point | png |
| line-short.ral, .DXF | (300, −300) to (310, −300) | `line`: length | png |
| poly-open.ral, .DXF | one wiring object: (300,−300) (500,−500) (700,−300) (900,−400) | `line`: 3 segments | png |
| poly-closed.ral, .DXF | (300,−300) (700,−300) (700,−600) (300,−600) (300,−300) | `poly-open`: closed | png |
| poly-mirrored.ral, .DXF | poly-open, then Spiegeln: a second, mirrored object appears from x 900 to 1500 | `poly-open`: mirrored copy | png |

## Two objects

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| two-lines.ral, .DXF | `line` and a second one 200 mm below, (300,−500) to (700,−500) | `line`: two objects | png |
| two-deleted.ral, .DXF | the second one deleted again | `two-lines`: deletion. Picture equals `line` | png |
| two-deleted-then-new.ral, .DXF | then a new line at y −700 | `two-deleted`: new object, ID 3 again | png |
| two-grouped.ral, .DXF | the two grouped | `two-lines`: group. Picture equals two-lines | png |
| two-front.ral, .DXF | first line brought to the front (Nach vorne stellen) | `two-lines`: record order. Picture equals two-lines | png |

## Text

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| text.ral, .DXF | Text field `Abc 123` at the click (500, −500): Liberation Sans Regular, size 24, black, layer 000 | base | png |
| text-accents.ral, .DXF | `Größe äöü éàç ß µ°` | `text`: characters outside ASCII | png |
| text-multiline.ral, .DXF | `First line` / `Second line` / `Third line` | `text`: three lines | png |
| text-empty-line.ral, .DXF | `Above`, an empty line, `Below` | `text`: empty line | png |
| text-long.ral, .DXF | one line of 212 characters, `The quick brown fox … to the harbour.` | `text`: long string | png |
| text-size48.ral, .DXF | size 48 | `text`: size | png |
| text-serif.ral, .DXF | Liberation Serif | `text`: face | png |
| text-bolditalic.ral, .DXF | Bold Italic | `text`: weight and slant | png |
| text-red.ral, .DXF | text colour red | `text`: colour | png |
| text-rot30.ral, .DXF | font turned 30° (Schriftart → Drehen), clockwise on screen | `text`: angle | png |
| text-rot90.ral, .DXF | font turned 90° | `text`: angle | png |
| text-moved.ral, .DXF | moved X 100, Y 50 | `text`: position | png |

## Dimensions

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| dim.ral, .DXF | clicked (300,−500) then (700,−500); the program recorded (299,−497)–(700,−500) and shows 401.0 mm | base | png |
| dim-flipped.ral, .DXF | Text um 180° gedreht | `dim`: text flip | png |
| dim-reversed.ral, .DXF | clicked from right to left; shows 402.0 mm | `dim`: direction | png |
| dim-vertical.ral, .DXF | clicked (300,−300), (300,−700); shows 404.0 mm | `dim`: vertical | png |
| dim-diagonal.ral, .DXF | clicked (300,−300), (600,−700); shows 503.8 mm | `dim`: slope | png |

## Track pieces (H0 demo library)

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| track-straight.ral, .DXF | One 200 mm straight Fl-6101, position typed as X 1000, Y 500 (Mittig): ends at (900, −450) and (1100, −450), price 202.50, filled, sleepers and bed on, not fixed, article label off | base | png |
| track-short.ral, .DXF | the next, shorter straight in the part strip | `track-straight`: part | png |
| track-curve.ral, .DXF | 36° curve Fl-6120 (tile 5), position typed as X 1000, Y 500 (Mittig) | `track-straight`: part | png |
| track-curve-wide.ral, .DXF | the curve of tile 9 | `track-curve`: radius and angle | png |
| track-curve-attached.ral, .DXF | track-straight with a tile-5 curve attached at (1100, −450); the two ends link to each other | `track-straight`: connection | png |
| track-turnout.ral, .DXF | turnout (tile 13, Fl-6170 left) | `track-straight`: part | png |
| track-curved-turnout.ral, .DXF | curved turnout (tile 15) | `track-turnout`: part | png |
| track-threeway.ral, .DXF | three-way turnout (tile 17) | `track-turnout`: part | png |
| track-slip.ral, .DXF | slip or crossing (tile 18) | `track-turnout`: part | png |
| track-turnout-mirrored.ral, .DXF | turnout, then Spiegeln: the opposite hand, Fl-6171, is added beside it | `track-turnout`: mirrored copy | png |
| track-straight-rot30.ral, .DXF | turned 30° | `track-straight`: angle | png |
| track-curve-rot30.ral, .DXF | turned 30° | `track-curve`: angle | png |
| track-curve-rot180.ral, .DXF | turned 180° | `track-curve`: angle | png |
| track-fixed.ral, .DXF | Fixiert | `track-straight`: fixed (red pins) | png |
| track-layer1.ral, .DXF | layer 001, then shown | `track-straight`: layer. Same picture | png |
| track-price.ral, .DXF | price 9.90 | `track-straight`: price. Same picture | png |
| track-article-label.ral, .DXF | article number printed | `track-straight`: label | png |
| track-no-fill.ral, .DXF | Füllen off | `track-straight`: one byte. Same picture in double-line display | png |
| track-no-sleepers.ral, .DXF | Schwellen off | `track-straight`: one byte. Same picture | png |
| track-no-bed.ral, .DXF | Böschung drucken off | `track-straight`: one byte. Same picture | png |
| track-fill-red.ral, .DXF | fill colour red | `track-straight`: colour. Same picture | png |

## Display and board settings (stored in the plan)

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| view-filled.ral, .DXF | track-straight shown as a filled double line with sleepers | `track-straight`: display | png |
| view-line.ral, .DXF | shown as a single line | `track-straight`: display | png |
| view-no-fill.ral, .DXF | filled display, the piece has Füllen off | `view-filled`: fill | png |
| view-no-sleepers.ral, .DXF | filled display, Schwellen off | `view-filled`: sleepers | png |
| view-fill-red.ral, .DXF | filled display, red fill | `view-filled`: fill colour | png |
| view-board1600x900.ral, .DXF | board 1600 × 900 mm instead of 4000 × 2000 | `track-straight`: board size. Same picture | png |

## Generators and other objects

| Files | Contents | Pair of / what differs | Picture |
| --- | --- | --- | --- |
| flex-straight.ral, .DXF | Spezial → Flexgleis formen: straight, length 500, placed by a click near (1000, −500); origin stored (1001, −547) | base | png |
| flex-left.ral, .DXF | curved left, radius 500, angle 90° | `flex-straight`: shape | png |
| flex-left-r300.ral, .DXF | radius 300 | `flex-left`: radius | png |
| flex-right.ral, .DXF | curved right, radius 500, 90° | `flex-left`: direction | png |
| helix.ral, .DXF | Gleiswendel: radius 285, total height 200, at least 100 per turn, left; saved as 8 stock pieces. Pictured at 1:20 | base | png |
| parallel.ral, .DXF | track-straight, then Parallelgleise with the offered values: a second straight 100 mm away | `track-straight`: parallel piece | png |
| terrain-line.ral, .DXF | poly-closed at height 100, then Spezial → Geländehöhe anpassen: the terrain grid gets x 0, 300, 700, 4000 and y 0, 300, 600, 2000 (downwards) with z 100 inside. Pictured with the Landschaft tool | `poly-closed`: terrain | png |
| ramp.ral, .DXF | track-straight, then Rampe/Sockel: 10 mm extra width, 45°, base 0 | `track-straight`: ramp object | png |
| group-tracks.ral, .DXF | a straight and a turnout (typed positions 700, 500 and 1100, 700), grouped | base | png |
| graphic-bmp.ral, .DXF | `mixed.BMP` inserted with Grafik einfügen at (500, −400) | base | png |
| mixed.ral, .DXF | closed rectangle (200,−200)–(1800,−1200), a straight, a curve and a turnout, the text `Station yard` at (1200, −900), a dimension below (1599.0 mm) | base | png |
| many-lines.ral, .DXF | 150 separate lines in 15 columns 200 mm apart and 10 rows 130 mm apart, the first (100,−100)–(200,−180) | base | png |

## Other formats WinRail writes

`line`, `text`, `track-curve-attached` and `mixed` are also saved as BMP, PCX, JPG, PNG, WMF and EMF (`NAME.BMP` and so on). The rasters are cut to the extent of the drawing (the horizontal line gives a picture 1 pixel high) and can include board grid lines. The metafiles carry the text `C:\DRAW\NAME.ral`. Pictures (`pictures/NAME-BMP.png` and so on): BMP, JPG and PNG read with Pillow; PCX (one plane of packed 24-bit BGR, which Pillow refuses) with a small decoder; WMF and EMF with LibreOffice, which draws the dimension text of `mixed` far too large.

DXF is export only, so no DXF was opened in WinRail; its entities were read by script. A multi-line text breaks the DXF group-code pairing.

## Not here

Easement (`EASEMENT.RAL` above), flex track inserted between two ends or reshaped by its handles, OLE objects, printing, `.gpl` import, crossover/ladder generator, component libraries (`SHED.BDF`/`.BLB` above). Lines take no description text in Eigenschaften.

`format.md` and `read_ral.py` cover the fields these files show.
