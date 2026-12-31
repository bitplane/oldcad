# JustCad 4.00 fine test drawings

Made in JustCad 4.00 by Jon Hoke (Windows, 2001), run under Wine, 31 December
2026 (the older ones 29 December). Each file holds one kind of thing, or differs
in one step from the file named under "Pair". `.jcd` is the drawing, `.dxf` the
program's own Release 12 export of the same drawing. All were opened again after
restarting the program; `pictures/` shows that.

**Numbers.** Inches in DXF orientation (x right, y up), as `read_justcad.py`
prints them. Positions came from clicks at whole canvas inches, so y is
negative. Unless said otherwise: layer 1, pen 3 (aqua), solid. The common line
"B" runs (100,−100)–(220,−100). The common line "H" runs (100,−200)–(220,−200)
and "ell" is H plus V, (100,−200)–(100,−140).

**Pictures.** The program chooses its own view on opening (then one or more
zoom-outs), so the scale differs between pictures, and three equal drawings at
different places can look alike. A few are cut at an edge. Small MS Sans Serif
text is drawn with wide letter spacing under Wine.

## Drawings

| File | Contents | Pair: what differs | DXF | Picture | Reopened |
|---|---|---|---|---|---|
| empty.jcd | No entities, 103-byte header | — | — | png | yes |
| line-base.jcd | Line B | the base for the next six | dxf | png | yes |
| line-red.jcd | B in pen 4 (red) | line-base: pen | dxf | png | yes |
| line-layer0.jcd | B on layer 0 | line-base: layer | dxf | png | yes |
| line-layer2.jcd | B on layer 2 | line-base: layer | dxf | png | yes |
| line-layer15.jcd | B on layer 15 | line-base: layer | dxf | png | yes |
| line-dashdot.jcd | B, style dash-dot | line-base: style | dxf | png | yes |
| line-dashdotdot.jcd | B, style dash-dot-dot | line-base: style | dxf | png | yes |
| pens8.jcd | Eight lines x 100–220 at y −40, −80 … −320, pens 1 to 8 in order | — | dxf | png | yes |
| styles5.jcd | Five lines x 100–300 at y −40 … −200: solid, dash, dot, dash-dot, dash-dot-dot | — | dxf | png | yes |
| ell.jcd | H and V | the base for the ell-* edits | dxf | png | yes |
| ell-moved.jcd | ell moved down 84.85 (y −284.85) | ell: Move | dxf | png | yes |
| ell-copied.jcd | ell and a copy 84.85 below | ell: Copy | dxf | png | yes |
| ell-mirrored.jcd | ell and its mirror image about x = 300 (second corner at (500,−200)) | ell: Mirror Copy | dxf | png | yes |
| ell-rotated30.jcd | ell turned 30° counterclockwise about (100,−200) | ell: Rotate | dxf | png | yes |
| ell-scaled2x3.jcd | X scale 2, Y scale 3 about (100,−200): ends (340,−200), (100,−20) | ell: Scale | dxf | png | yes |
| ell-deleted.jcd | V deleted, H left | ell: Delete (the record is gone) | dxf | png | yes |
| ell-fillet.jcd | Radius 20: arc centre (120,−180), and the two shortened lines | ell: Fillet | dxf | png | yes |
| box.jcd | Four lines, closed: (100,−200) (220,−200) (220,−120) (100,−120) | — | dxf | png | yes |
| zigzag.jcd | Four joined lines (100,−200) (140,−140) (180,−200) (220,−140) (260,−200), Ortho off | — | dxf | png | yes |
| radial-copy.jcd | Line (200,−200)–(260,−200) and copies at 22.5° and 45° (45° total, 3 copies) | — | dxf | png | yes |
| concentric-copy.jcd | Circle centre (200,−200) radius 40 and its copy, radius 50 | offset 10 | dxf | png | yes |
| trim.jcd | Line (180,−240)–(180,−160); H trimmed to end at x = 180 | — | dxf | png | yes |
| break.jcd | H with the part from x = 140 to 180 removed: two lines | dim-base: Break | dxf | png | yes |
| circle.jcd | Centre (200,−200), radius 60, by C2 | — | dxf | png | yes |
| circle-3point.jcd | The same circle by C3 | circle: byte-identical | dxf | png | yes |
| arc90.jcd | Centre (200,−200), radius 60, 0° to 90° | — | dxf | png | yes |
| arc270.jcd | 0° to 270° | arc90: sweep | dxf | png | yes |
| arc-3point.jcd | A3 through (260,−200), (200,−140), (140,−200): 0° to 180° | — | dxf | png | yes |
| curve.jcd | CV through (100,−200) (160,−140) (220,−200) (280,−140): stored as two arcs | — | dxf | png | yes |
| ellipse.jcd | Centre (200,−200), axis end (300,−200), ratio 0.5 | — | dxf | png | yes |
| ellipse-tilted.jcd | Centre (200,−200), axis end (280,−140), ratio 0.424 | ellipse: axis tilted | dxf | png | yes |
| point.jcd | One point (200,−200), a single pixel in the picture. Its DXF export was not written (DXF omits points) | — | — | png | yes |
| hexagon.jcd | PO with 6 sides, centre (200,−200), vertex (260,−200): six lines | — | dxf | png | yes |
| text-h4.jcd | "ABC", MS Sans Serif, height 4, at (100,−200) | — | dxf | png | yes |
| text-left.jcd | "ABC", Tahoma, height 20, left, at (200,−200) | the base for the next four | dxf | png | yes |
| text-centre.jcd | Centre justified | text-left: justification | dxf | png | yes |
| text-right.jcd | Right justified | text-left: justification | dxf | png | yes |
| text-underline.jcd | Underlined | text-left: underline | dxf | png | yes |
| text-30deg.jcd | Text angle 30° | text-left: angle | dxf | png | yes |
| text-accents.jcd | "é ñ ü ø ß £ ° ±", MS Sans Serif, height 20 (a capital Ø was typed; the file has ø) | — | dxf | png | yes |
| text-long.jcd | About 225 characters typed, the first 99 stored; height 8, at (50,−200) | — | dxf | png | yes |
| text-3lines.jcd | FIRST, SECOND, THIRD, three records at y −200, −222, −244 | — | dxf | png | yes |
| text-empty.jcd | Return on an empty entry, then line (100,−240)–(220,−240). No text record | dim-base: line 40 lower | dxf | png | yes |
| dim-base.jcd | Line H | the base for the dimensions | dxf | png | yes |
| dim-horizontal.jcd | H and its dimension, offset 40 up: 10'-0"; closed arrows, height 20 | dim-base: dimension | dxf | png | yes |
| dim-open-arrow.jcd | Open arrows | dim-horizontal: arrow style | dxf | png | yes |
| dim-slash.jcd | Slashes | dim-horizontal: arrow style | dxf | png | yes |
| dim-feet2.jcd | 10.00' | dim-horizontal: numeric display "2 Place Feet" | dxf | png | yes |
| dim-inch3.jcd | 120.000" | dim-horizontal: numeric display, 3-place inches | dxf | png | yes |
| dim-metric-point.jcd | Line (100,−200)–(218.11,−200), labelled "3m 0.231cm"; offset about 0.4 | dim-metric-comma: decimal mark | dxf | png | yes |
| dim-metric-comma.jcd | The same, "3m 0,231cm" | dim-metric-point | dxf | png | yes |
| dim-vertical.jcd | Line (200,−100)–(200,−220), dimension at x 240 | dim-horizontal: direction | dxf | png | yes |
| dim-rotated30.jcd | Line (100,−240)–(203.92,−180) dimensioned with Ortho 330 in the field (30° up) | dim-horizontal: angle | dxf | png | yes |
| dim-angle.jcd | Lines from (200,−200) to (300,−200) and (200,−100), AD: 90.000° | — | dxf | png | yes |
| dim-angle-dms.jcd | 90° 0' 0" | dim-angle: angular display (the header's underline flag is also on) | dxf | png | yes |
| dim-radius.jcd | Circle centre (200,−200) radius 60 and its radial dimension 5'-0" | circle: dimension | dxf | png | yes |
| leader.jcd | Leader "REF", arrow tip (200,−200), shoulder (260,−140) | — | dxf | png | yes |
| layer-named.jcd | H on layer 2, which is named "frame" | dim-base: layer and name | dxf | png | yes |
| layer-two.jcd | H on layer 1, (100,−240)–(220,−240) on layer 2 | — | dxf | png | yes |
| layer-hidden.jcd | The same, saved with layer 2 hidden | layer-two: byte-identical | dxf | png | yes |
| line-100000ft.jcd | Line from (100,−200), length 1,200,000 | dim-base: length | dxf | png | yes |
| line-negative.jcd | Two lines from (100,−200) to (−1100,−200) and (100,1000) | — | dxf | png | yes |
| line-small.jcd | Lines of length 0.01 at y −200 and 0.5 at y −240 | — | dxf | png | yes |
| lines-64.jcd | 64 lines of length 100 from (300,−250). 361 copies were asked for | — | dxf | png | yes |
| circles-320.jcd | 64 circles of radius 10 by Radial Copy, then four more sets by Copy | — | dxf | png | yes |
| everything.jcd | 26 entities: lines, circles, arc, ellipse, point, polygon, curve, text, linear, radial and angular dimensions, leader, pens 3 and 4, a dashed line, layers 1 and 2 | — | dxf | png | yes |
| place-flag.jcd | flag.jca placed at (200,−200) | the base for the next two | dxf | png | yes |
| place-flag-0and30.jcd | flag.jca placed at 0° and again with Associate angle 30° | place-flag: angle | dxf | png | yes |
| place-flag-reversed.jcd | Placed with Reverse on | place-flag: mirrored | dxf | png | yes |
| place-oneline.jcd | oneline.jca placed at (200,−200) | — | dxf | png | yes |
| hatched-linetile.jcd | linetile.jch in the area (100,−100)–(400,−400), scale 1: four lines | — | dxf | png | yes |
| hatched-arctile.jcd | arctile.jch in the same area: four lines and four arcs | hatched-linetile: pattern | dxf | png | yes |
| hatched-scale2.jcd | arctile at hatch scale 2 | hatched-arctile: scale | dxf | png | yes |
| hatched-45deg.jcd | arctile at hatch angle 45° | hatched-arctile: angle | dxf | png | yes |
| mline-source.jcd | Two parallel lines at y −200 and −220, the source of double.jcm | — | dxf | png | yes |
| mline-used.jcd | double.jcm drawn (100,−200) (220,−200) (220,−300): mitred, four lines | — | dxf | png | yes |

## Definition files

Each was loaded into a restarted program and used.

| File | Contents | Picture |
|---|---|---|
| flag.jca | Associate: lines (0,0)–(100,0) and (0,0)–(0,60) | png |
| oneline.jca | Associate with the first of those lines only | png |
| linetile.jch | Hatch tile 160 × 160 named LINETILE: one line | png |
| arctile.jch | Tile named ARCTILE: the line and an arc, centre (80,−80), radius 60, 90° to 0° | png |
| double.jcm | Multiple line DOUBLE: strokes at offsets −20 and 0 | png |

## Not here

* **Older versions of the formats.** 4.00 writes only its own `.jcd`, `.jca`,
  `.jch`, `.jcm` and DXF R12.
* **Plots.** Printing was not captured.
* **Changes of arrow size and of dimension tolerance, more fonts, Stretch,
  Move Dimension Text, Save Selected, Layers Load and Save.** A second font
  (Palatino) is in `../palatino.jcd`; arrow size and tolerance are described in
  `../../format.md` but have no file.
* No 3D, fills, line widths other than the pens, or nested Associates: the
  program has no command for them, or placing one gives plain entities.

## Checks

`../../read_justcad.py` reads all 82 files. 144 values typed while drawing were
compared by script with its output and agree. Every DXF's LINE, CIRCLE, ARC and
TEXT entries agree with the reader's numbers for the same drawing. Fields the
reader does not name: header offset 84, the unused numeric slots of each record,
and the dimension label position.
