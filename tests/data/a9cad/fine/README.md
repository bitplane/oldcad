# A9CAD 2.2.1 (A9Tech Inc., 2004): finer test drawings

Drawn by us in A9CAD 2.2.1 under Wine 11. Each name is here as `.dwg` and `.dxf` (both AC1015, AutoCAD 2000, the only version offered) and `.emf` (File > Export to EMF of the same drawing). Coordinates were typed at the command line. Pictures in `pictures/` are the DWG opened again after a restart, zoomed to extents and out one step, so a picture shows shape and look, not position: moved or scaled drawings can look like their base.

`../../notes/tools/dxf_read.py` reads the DXF; `check_fine.py` compares this folder with the typed numbers (no differences). The DWG was not decoded. "Opened" means A9CAD showed the file name in its title bar after a restart: DWG and DXF.

## Empty drawing and the base line

The base of the line pairs is LINE (1,1)-(9,5), layer 0, everything BYLAYER.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| empty | nothing drawn |  |  | png | DWG, DXF |
| base-line | the base line |  |  | png | DWG, DXF |
| line-color-30 | colour 30 (orange) | base-line | 62=30 | png | DWG, DXF |
| line-color-byblock | current colour set in Active Document Settings (BYBLOCK button, OK), then drawn: 62=0, linetype Continuous, lineweight 0 | base-line | 62, 6, 370 | png | DWG, DXF |
| line-after-settings-ok | Active Document Settings opened, OK pressed with nothing changed, then drawn: 62=0, 6=Continuous, 370=0 | base-line | the same three groups: the OK alone does it | png | DWG, DXF |
| line-dashdot | linetype DASHDOT | base-line | 6 | png | DWG, DXF |
| line-center | linetype CENTER | base-line | 6 | png | DWG, DXF |
| line-dashdot-ltscale | DASHDOT, then Linestyle Scale 0.25 (set after drawing) | line-dashdot | $LTSCALE 0.25 (and the current properties, see above) | png | DWG, DXF |
| line-lineweight-211 | lineweight 2.11 mm | base-line | 370=211 | png | DWG, DXF |
| line-penwidth | Pen Width 0.25 | base-line | VDEXTRAPARAM, pen width | png | DWG, DXF |
| line-layer-walls | new layer Walls (colour 7) made first, line drawn on it; it is the current layer | base-line | layer table, $CLAYER, 8 | png | DWG, DXF |
| line-layer-accented | the same with the layer called `Wände é` | line-layer-walls | the name | png | DWG, DXF |

## Things done to a line

Each starts from the base line.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| line-moved | Move by (10,5): (11,6)-(19,10) | base-line | 10, 11 | png | DWG, DXF |
| line-copied | Copy by (0,3): two lines, the second (1,4)-(9,8) | base-line | one more LINE | png | DWG, DXF |
| line-rotated-90 | Rotate 90 about (1,1): (1,1)-(-3,9) | base-line | 11/21 | png | DWG, DXF |
| line-scaled-2 | Scale 2 about (1,1): (1,1)-(17,9) | base-line | 11/21 | png | DWG, DXF |
| line-mirrored-keep | Mirror in x = 0, original kept: plus (-1,1)-(-9,5) | base-line | one more LINE | png | DWG, DXF |
| line-mirrored-delete | the same, original deleted | line-mirrored-keep | original gone | png | DWG, DXF |
| line-erased | a second line (1,5)-(9,1) drawn and erased: no trace of it in the DXF | base-line | nothing in the entities | png | DWG, DXF |
| line-undone | a second line (1,5)-(9,1) drawn and undone | line-erased | - | png | DWG, DXF |
| line-offset | Offset 1, upper side: second line (0.553,1.894)-(8.553,5.894) | base-line | one more LINE | png | DWG, DXF |
| line-broken | Break from (3,2) to (5,3): (1,1)-(3,2) and (5,3)-(9,5) | base-line | two LINEs | png | DWG, DXF |
| line-trimmed | line (5,0)-(5,6) added, base line trimmed at it: (1,1)-(5,3) | base-line |  | png | DWG, DXF |
| line-extended | lines (1,1)-(3,2) and (9,0)-(9,6); the first extended to (9,5) | base-line |  | png | DWG, DXF |
| lines-unjoined | LINE (0,0)-(4,0) and LINE (4,0)-(4,3) |  |  | png | DWG, DXF |
| lines-joined | the same, Join: one open LWPOLYLINE, 3 vertices | lines-unjoined | LINE LINE becomes LWPOLYLINE | png | DWG, DXF |
| line-pasted | base line copied and pasted at (3,7): LINE and an INSERT of block VDRAWCLIP... | base-line | block and INSERT | png | DWG, DXF |

## Numbers

One line each.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| line-negative | (-12.5,-7.25)-(-0.125,-0.5) | base-line | coordinates | png | DWG, DXF |
| line-far | (1000000,2000000)-(1000004,2000003) | base-line | coordinates | png | DWG, DXF |
| line-tiny | (0,0)-(0.00004,0.00003) | base-line | coordinates | png | DWG, DXF |
| line-decimals | (0.123456789,1.000000001)-(3.14159265358979,2.71828182845905) | base-line | all digits kept | png | DWG, DXF |

## Rectangles and fills

Rectangle (0,0)-(6,4), a closed LWPOLYLINE. A fill adds a HATCH. The vertices carry rounding noise (5.999999999999986).

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| rectangle-base | no fill |  |  | png | DWG, DXF |
| rectangle-penwidth | Pen Width 0.25. It is in the file, but after reopening A9CAD draws it thin and shows Pen Width 0 (a line keeps its width) | rectangle-base | VDEXTRAPARAM | png | DWG, DXF |
| rectangle-hatch-bdiagonal | Hatch BDiagonal (52=45) | rectangle-base | HATCH, VDEXTRAPARAM | png | DWG, DXF |
| rectangle-hatch-fdiagonal | Hatch FDiagonal (52=135) | rectangle-hatch-bdiagonal | angle, fill mode | png | DWG, DXF |
| rectangle-hatch-diagcross | Hatch DiagCross (two definition lines) | rectangle-hatch-bdiagonal | 77, 78, fill mode | png | DWG, DXF |
| rectangle-hatch-horizontal | Hatch Horizontal (52=0) | rectangle-hatch-bdiagonal | angle, fill mode | png | DWG, DXF |
| rectangle-hatch-vertical | Hatch Vertical (52=90) | rectangle-hatch-bdiagonal | angle, fill mode | png | DWG, DXF |
| rectangle-solid-fillcolor-5 | Fill Color 5, Fill Mode Solid | rectangle-base | SOLID HATCH with 62=5 | png | DWG, DXF |
| rectangle-hatch-bdiagonal-bkcolor-2 | BDiagonal with Fill Bk Color 2 (yellow) | rectangle-hatch-bdiagonal | only the third VDEXTRAPARAM number | png | DWG, DXF |
| circle-in-solid-rectangle | the solid blue rectangle, then CIRCLE (3,2) r 1 inside: not a hole, just an outline on top | rectangle-solid-fillcolor-5 | one more CIRCLE | png | DWG, DXF |

## Arcs, ellipse, points

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| arc-300-60 | ARC centre (0,0) r 5, 300 to 60 degrees (across 0) |  |  | png | DWG, DXF |
| arc-90-0 | the same, 90 to 0: 270 degrees counter-clockwise | arc-300-60 | 50, 51 | png | DWG, DXF |
| ellipse-other-axis-longer | centre (0,0), axis end (2,0), other axis 4: major (0,4), ratio 0.5 |  |  | png | DWG, DXF |
| point-typed | POINT, placed by clicking then X 2, Y 3 typed in the panel. The picture is one dot |  |  | png | DWG, DXF |
| point-style | Point Style "Cross Square", Point Size 0.5, then the same point: $PDMODE 34, $PDSIZE 0.5 (drawn as cross and circle) | point-typed | $PDMODE, $PDSIZE (and 62=0 etc. from the settings OK) | png | DWG, DXF |

## Text

Base: TEXT `BASE`, height 1, typed at (0,0), left/bottom.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| text-base | the base text |  |  | png | DWG, DXF |
| text-height-2-5 | height 2.5 | text-base | 40 | png | DWG, DXF |
| text-color-1 | colour 1 | text-base | 62 | png | DWG, DXF |
| text-lowercase | string changed to `Base lower` in the panel | text-base | 1 | png | DWG, DXF |
| text-accents | `Grüße é à ñ ø ° ± µ` (typed in the panel; a capital Ø was typed, ø was stored) | text-base | 1 | png | DWG, DXF |
| text-long | 273 characters: `The quick brown fox ... dog. ` six times and `END`; too small to read in the picture | text-base | 1 | png | DWG, DXF |
| text-empty | string deleted in the panel: **no TEXT is written**. Picture blank, same as `empty` | text-base | entity gone | png | DWG, DXF |
| text-h-center | panel "Center": 72=2, drawn **right**-aligned at (0,0) | text-base | 72, 10 | png | DWG, DXF |
| text-h-right | panel "Right": 72=1, drawn **centred** | text-base | 72, 10 | png | DWG, DXF |
| text-h-aligned | Aligned: 72=3, second point in 11, height becomes 0.961 | text-base | 72, 40, 11 | png | DWG, DXF |
| text-h-fit | Fit: 72=5, width factor 41=0.961 | text-base | 72, 41, 11 | png | DWG, DXF |
| text-v-baseline | vertical Baseline | text-base | no 73, 10/20 | png | DWG, DXF |
| text-v-top | vertical Top | text-base | 73=3 | png | DWG, DXF |
| text-v-center | vertical Center | text-base | 73=2 | png | DWG, DXF |
| text-rotation-90 | Rotation Angle 1.570796326795 (radians) in the panel | text-base | 50=90 | png | DWG, DXF |
| text-penwidth | Pen Width 0.1 | text-base | VDEXTRAPARAM | png | DWG, DXF |
| text-style-new | new text style NOTE made and set current, then the text. (A font was picked from the list but the style saved Liberation Sans Regular) | text-base | STYLE table, 7 | png | DWG, DXF |
| text-style-italic | style NOTE with Italic ticked | text-style-new | font file in the style | png | DWG, DXF |

## Blocks (Edit > Paste)

The program has no block command; Paste makes one. Original: base line and CIRCLE (5,1) r 1.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| group-unpasted | the line and circle |  |  | png | DWG, DXF |
| group-pasted | copied and pasted at (13,1): block + INSERT | group-unpasted | block, INSERT | png | DWG, DXF |
| group-pasted-twice | pasted again at (25,1): two INSERTs of one block | group-pasted | one more INSERT | png | DWG, DXF |
| insert-base | originals erased, then pasted: only the INSERT at (13,1) | group-pasted |  | png | DWG, DXF |
| insert-rotated-90 | the INSERT rotated 90 about (13,1) | insert-base | 50 | png | DWG, DXF |
| insert-scaled-2 | scaled 2 about (13,1) | insert-base | 41, 42, 43 | png | DWG, DXF |
| insert-mirrored | mirrored in x = 11, original deleted: at (9,1), 42=-1, 50=180 | insert-base | 10, 42, 50 | png | DWG, DXF |
| insert-exploded | exploded: LINE (13,2)-(21,6) and CIRCLE (17,2) in the entities | insert-base | INSERT replaced | png | DWG, DXF |
| insert-nested | INSERT at (13,1), LINE (13,8)-(21,8); both copied and pasted at (25,1): a block holding a LINE and an INSERT | insert-base | nested block | png | DWG, DXF |

## Dimensions

Aligned dimension (0,0)-(8,6), line through (2,6): measures 10.

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| dim-base | STANDARD style |  |  | png | DWG, DXF |
| dim-textheight-arrow | style: Text Height 0.6, Arrow Size 0.5 | dim-base | DIMSTYLE 140, 41; block | png | DWG, DXF |
| dim-precision-1 | style: linear Decimal Precision 1 (shows 10.0) | dim-base | DIMSTYLE 271 | png | DWG, DXF |
| dim-tolerance | style: Enable Tolerance ticked | dim-base | DIMSTYLE 71 | png | DWG, DXF |

## Settings and larger drawings

| File | What is in it | Pair of | What differs | Picture | Opened |
|---|---|---|---|---|---|
| settings-geometry | Geometry tab: origin 2,3; snap 0.5, 0.25; grid 2, 4; limits (-100,-50)-(100,50); then the base line | line-after-settings-ok | $LIMMIN, $LIMMAX, VPORT | png | DWG, DXF |
| lines-300 | 300 LINEs in one command, points (i//2, 0 or 10) for i = 0..300: a square wave |  |  | png | DWG, DXF |
| mix | rectangle (0,0)-(6,4) BDiagonal; circle (10,2) r 2; arc (16,2) r 2 0-180; ellipse (22,2), axis end (25,2), other axis 1; polyline (0,6)(2,9)(4,6)(6,9); layer Notes with text `MIXED DRAWING` at (8,6); aligned dimension (0,0)-(6,0) through (3,-2) |  |  | png | DWG, DXF |

## Pictures that are the same

Zooming to extents hides position and size, so these groups of pictures are identical pixel for pixel although the files differ: the base line with its layer, colour-BYBLOCK, settings, move, scale, erase and undo variants (`base-line`, `line-after-settings-ok`, `line-color-byblock`, `line-erased`, `line-undone`, `line-moved`, `line-scaled-2`, `line-layer-walls`, `line-layer-accented`, `settings-geometry`); `empty` and `text-empty`; `group-unpasted`, `insert-base`, `insert-exploded`, `insert-scaled-2`; `line-far` and `line-tiny`; `lines-unjoined` and `lines-joined`; `rectangle-base` and `rectangle-penwidth` (see the table); `text-base`, `text-height-2-5`, `text-style-new`; `text-h-aligned`, `text-v-baseline`, `text-v-top`, `text-v-center`.

The `.emf` was exported right after saving, from the drawing as made (not after reopening), so it shows what the reopened picture may not (the rectangle Pen Width). It is byte-identical for the drawings that look alike, and also for `text-h-fit` and `text-v-top`: the export seems not to carry the width factor.

How they were made: `../../notes/tools/fine/` (one recipe per drawing in `gen.py`).

## Not here

- Circle, arc, rectangle, ellipse, polyline, the six dimension kinds, explode, fillet, image, layer colour/linetype/frozen/locked/current: one of each is in the folder above (`../README.md`).
- BYBLOCK colour on an existing object: the BYBLOCK button of the colour box in the property panel writes 256 and changes nothing. `line-color-byblock` gets it through the settings.
- Polyline arc segments (Ctrl+A gave none under Wine). Bold text. A font other than the default.
- Older versions: the program writes none. Plot files: no printer. There is no spline, freehand, donut, attribute, 3D or block-library command.
