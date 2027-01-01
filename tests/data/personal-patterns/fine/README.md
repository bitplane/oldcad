# Personal Patterns 4 Deluxe: one of each

Made in the **Personal Patterns 4 Deluxe demo** (R3 112599, Water Fountain Software, Inc.,
New York) under Wine 11.0. This adds to the first set one folder up; nothing here needs it,
but the formats and the base measurements (`plain-a.mes`) are described there and in
`../../notes/format.md`. Scripts: `../../notes/tools/fine/`.

73 drawings (`.ptn`) and two measurement files (`.mes`).

**No `.ptn` could be opened again:** the demo greys the drawing window's File menu, so it
writes patterns and cannot read them. Each picture is the program's own Drawing window just
before saving, after which the file was read by `../../notes/tools/ptnread.py`. The squares
in the pictures are nodes. The grid, zoom and pan are not stored in the files.

## Drawn by hand in an empty Design/Draw window

Coordinates in inches as stored; line 2 is `Back`, y counts **down**. Positions were set by
the mouse at whole screen dots (15 to the inch at the starting zoom), so the typed numbers
below are what the file holds, to within 0.07 in for turned shapes.
Files that are byte-identical, and should be: `line-base` = `line-grid-on` (the grid is not
stored) = `middle-node-deleted`; `line-reversed` = `line-rotated-180`.

| File | What is in it | Pair of: what differs | Line 2, polylines / nodes | Picture | Opened again |
|---|---|---|---|---|---|
| `dot.ptn` | one click with Draw at (0,0): a polyline of one node |  | Back, 1 / 1 | `pictures/dot.png` | no |
| `dot-off-centre.ptn` | one click with Draw at (6,-4) | dot: position | Back, 1 / 1 | `pictures/dot-off-centre.png` | no |
| `line-base.ptn` | Line from (-5,0) to (5,0). Base of most pairs |  | Back, 1 / 2 | `pictures/line-base.png` | no |
| `line-reversed.ptn` | the same line drawn right to left: nodes in the other order | line-base: direction | Back, 1 / 2 | `pictures/line-reversed.png` | no |
| `line-diagonal.ptn` | Line (-5,-5) to (5,3) | line-base | Back, 1 / 2 | `pictures/line-diagonal.png` | no |
| `line-vertical.ptn` | Line (0,-5) to (0,5) | line-base | Back, 1 / 2 | `pictures/line-vertical.png` | no |
| `line-plus-quadrant.ptn` | Line (2,2) to (8,6): all coordinates positive |  | Back, 1 / 2 | `pictures/line-plus-quadrant.png` | no |
| `line-minus-quadrant.ptn` | Line (-8,-6) to (-2,-2): all coordinates negative | line-plus-quadrant: sign | Back, 1 / 2 | `pictures/line-minus-quadrant.png` | no |
| `line-fraction.ptn` | a short line between thirds of a screen step: (0.066667,0.066667) to (0.533333,0.8), not whole numbers |  | Back, 1 / 2 | `pictures/line-fraction.png` | no |
| `tiny-100.ptn` | at 100 % zoom: a line 100 screen dots long (1.075269 in) and one only 1 dot long (0.010753 in) | smallest step | Back, 2 / 4 | `pictures/tiny-100.png` | no |
| `far-plus.ptn` | two lines, the second about 548 to 608 inches out (view panned far right and down before drawing). The picture shows only the far line | large numbers | Back, 2 / 4 | `pictures/far-plus.png` | no |
| `far-minus.ptn` | two lines, the second near (-1030,-1117). The picture shows only the far line | far-plus: sign | Back, 2 / 4 | `pictures/far-minus.png` | no |
| `rectangle-four-lines.ptn` | 12 x 8 rectangle as four Line drags: four polylines of two nodes, corners repeated |  | Back, 4 / 8 | `pictures/rectangle-four-lines.png` | no |
| `rectangle-one-stroke.ptn` | the same rectangle as one closed Draw stroke: one polyline of 101 nodes, last = first | rectangle-four-lines | Back, 1 / 101 | `pictures/rectangle-one-stroke.png` | no |
| `circle-freehand.ptn` | Draw stroke round a circle, centre (0,0) radius 6, 73 nodes, closed |  | Back, 1 / 73 | `pictures/circle-freehand.png` | no |
| `arc-upper.ptn` | Draw stroke, upper half circle radius 6, from (-6,0) over (0,-6) to (6,0), 37 nodes |  | Back, 1 / 37 | `pictures/arc-upper.png` | no |
| `arc-upper-reversed.ptn` | the same half circle drawn from (6,0) to (-6,0) | arc-upper: direction | Back, 1 / 37 | `pictures/arc-upper-reversed.png` | no |
| `ellipse-freehand.ptn` | Draw stroke round an ellipse, half-axes 9 and 3.6 (there is no ellipse tool) | circle-freehand | Back, 1 / 69 | `pictures/ellipse-freehand.png` | no |
| `spiral.ptn` | one Draw stroke: a spiral of 346 nodes | many nodes in one polyline | Back, 1 / 346 | `pictures/spiral.png` | no |
| `lines-210.ptn` | 210 short lines in 14 rows of 15, each 1 x 1 in: 210 polylines | many objects | Back, 210 / 420 | `pictures/lines-210.png` | no |
| `cross-h-then-v.ptn` | level line (-5,0)-(5,0), then upright (0,-5)-(0,5) |  | Back, 2 / 4 | `pictures/cross-h-then-v.png` | no |
| `cross-v-then-h.ptn` | the same two lines drawn in the other order | cross-h-then-v: order in the file | Back, 2 / 4 | `pictures/cross-v-then-h.png` | no |
| `line-grid-on.ptn` | line-base with Options > Show Grid (1 inch) on. Byte-identical: the grid is not stored | line-base: grid | Back, 1 / 2 | `pictures/line-grid-on.png` | no |
| `node-added-not-moved.ptn` | Add Node in the middle of line-base: three nodes in a straight line | line-base: one node more | Back, 1 / 3 | `pictures/node-added-not-moved.png` | no |
| `node-added-moved.ptn` | the added node dragged to (0,-6): an open polyline of three nodes | node-added-not-moved | Back, 1 / 3 | `pictures/node-added-moved.png` | no |
| `polyline-two-added.ptn` | two added nodes dragged: (-5,0) (-2,-4) (2,4) (5,0) | line-base | Back, 1 / 4 | `pictures/polyline-two-added.png` | no |
| `middle-node-deleted.ptn` | node added, dragged to (0,-6), then removed with Delete: two nodes again | node-added-moved; should equal line-base | Back, 1 / 2 | `pictures/middle-node-deleted.png` | no |
| `line-moved.ptn` | line-base box-selected and dragged by (+3,-4) | line-base: moved | Back, 1 / 2 | `pictures/line-moved.png` | no |
| `end-moved.ptn` | right end of line-base dragged to (8,4) | line-base: one node moved | Back, 1 / 2 | `pictures/end-moved.png` | no |
| `line-rotated-45cw.ptn` | line-base turned 45 degrees clockwise (on screen) about (-5,0) | line-base: rotation | Back, 1 / 2 | `pictures/line-rotated-45cw.png` | no |
| `line-rotated-45ccw.ptn` | turned 45 degrees anticlockwise about (-5,0) | line-rotated-45cw: sense | Back, 1 / 2 | `pictures/line-rotated-45ccw.png` | no |
| `line-rotated-180.ptn` | turned 180 degrees about (0,0): the ends change places | line-base (compare line-reversed) | Back, 1 / 2 | `pictures/line-rotated-180.png` | no |
| `line-rotated-about-origin-30.ptn` | a line (2,0)-(8,0) turned 30 degrees clockwise about (0,0) | rotation about a point off the object | Back, 1 / 2 | `pictures/line-rotated-about-origin-30.png` | no |
| `separated-twice.ptn` | line-base cut with Separate at x=-2 and x=2: three polylines | line-base: split | Back, 3 / 6 | `pictures/separated-twice.png` | no |
| `separated-end-dragged.ptn` | cut at (0,0), then one of the two nodes there dragged to (0,-5): the halves are independent | separated-twice | Back, 2 / 4 | `pictures/separated-end-dragged.png` | no |
| `undo-move.ptn` | line-base moved, then Undo: the line as before, plus two empty polylines | line-base: Undo leaves separators | Back, 1 / 2, 2 empty | `pictures/undo-move.png` | no |
| `undo-delete-node.ptn` | node added, deleted, Undo: the added node is back, plus two empty polylines | node-added-not-moved: same picture, two separators more | Back, 1 / 3, 2 empty | `pictures/undo-delete-node.png` | no |
| `all-deleted.ptn` | line-base box-selected and removed with the Delete key: one empty polyline, nothing to show | the nearest to an empty drawing | Back, 0 / 0, 1 empty | `pictures/all-deleted.png` | no |
| `bit-of-everything.ptn` | lines, a node added, a separated line, a lone dot, a freehand circle and a zigzag: 6 polylines, 77 points |  | Back, 6 / 77 | `pictures/bit-of-everything.png` | no |

## Pattern pieces drafted by the program, sent to the Drawing window with its Draw button

From `plain-a.mes` (table in `../README.md`) unless said; seam allowance 0.625 unless said;
every other choice as the window opens. Slopers have no seam allowance. To make the program
offer to save a piece, a node was added on a line and deleted again; where the first set or
this one can be compared, that leaves the bytes unchanged. `blouse-semi-front-metric` is byte-identical to
`blouse-semi-front-waist-dart`: the unit setting does not reach the file. Line 2 `Front` means y counts
**up** in the file, `Back` down.

| File | What is in it | Pair of: what differs | Line 2, polylines / nodes | Picture | Opened again |
|---|---|---|---|---|---|
| `sloper-front-basic.ptn` | Slopers, front Basic Bodice. No seam allowance. Byte-identical to ../sloper-front.ptn | base of the front slopers | Front, 5 / 47 | `pictures/sloper-front-basic.png` | no |
| `sloper-front-basic-shoulder5625.ptn` | the same from plain-a-shoulder.mes (shoulder length 5.625 instead of 5.125) | sloper-front-basic: one measurement | Front, 5 / 47 | `pictures/sloper-front-basic-shoulder5625.png` | no |
| `sloper-front-basic-armhole725.ptn` | the same from plain-a-armhole.mes (front armhole level 7.25) | sloper-front-basic: armhole level | Front, 5 / 47 | `pictures/sloper-front-basic-armhole725.png` | no |
| `sloper-back-basic.ptn` | Slopers, back Basic Bodice |  | Back, 13 / 70 | `pictures/sloper-back-basic.png` | no |
| `sloper-front-vneck.ptn` | front V-neck | sloper-front-basic: style | Front, 10 / 30 | `pictures/sloper-front-vneck.png` | no |
| `sloper-front-armhole-dart.ptn` | front Armhole dart | sloper-front-basic: dart | Front, 8 / 49 | `pictures/sloper-front-armhole-dart.png` | no |
| `sloper-front-waist-underarm-dart.ptn` | front Waist/underarm dart (two darts) | sloper-front-basic: dart | Front, 6 / 50 | `pictures/sloper-front-waist-underarm-dart.png` | no |
| `sloper-front-princess.ptn` | front Princess line (two panels) | sloper-front-armhole-dart | Front, 9 / 76 | `pictures/sloper-front-princess.png` | no |
| `sloper-front-kimono.ptn` | front Kimono | sloper-front-basic | Front, 4 / 25 | `pictures/sloper-front-kimono.png` | no |
| `sloper-sleeve-basic.ptn` | Basic Sleeve |  | Front, 10 / 50 | `pictures/sloper-sleeve-basic.png` | no |
| `sloper-sleeve-gathered-short.ptn` | Gathered Short Sleeve with its band | sloper-sleeve-basic | Front, 15 / 86 | `pictures/sloper-sleeve-gathered-short.png` | no |
| `sloper-skirt-straight-front.ptn` | Straight skirt front (drawn lying along x) |  | Front, 11 / 25 | `pictures/sloper-skirt-straight-front.png` | no |
| `sloper-skirt-aline-back.ptn` | A-line skirt back | sloper-skirt-straight-front | Back, 12 / 38 | `pictures/sloper-skirt-aline-back.png` | no |
| `pants-basic-front.ptn` | Basic Pant front: basic waistband, side zipper, darts. Byte-identical to ../pants-front.ptn | base of the pants | Front, 21 / 79 | `pictures/pants-basic-front.png` | no |
| `pants-basic-front-pleats.ptn` | Styling: Pleats | pants-basic-front: pleats | Front, 25 / 106 | `pictures/pants-basic-front-pleats.png` | no |
| `pants-basic-front-pocket-cuff.ptn` | Pocket and Cuff ticked | pants-basic-front: pocket and cuff | Front, 22 / 83 | `pictures/pants-basic-front-pocket-cuff.png` | no |
| `pants-jeans-front.ptn` | Jeans front with fly pieces (picture zoomed out one step further) |  | Front, 24 / 122 | `pictures/pants-jeans-front.png` | no |
| `pants-jeans-back.ptn` | Jeans back with yoke, patch pocket and waist band | pants-jeans-front | Front, 28 / 114 | `pictures/pants-jeans-back.png` | no |
| `pants-shorts-woven-front.ptn` | Woven Shorts front | pants-basic-front: length | Front, 19 / 77 | `pictures/pants-shorts-woven-front.png` | no |
| `pants-stretch-front.ptn` | Stretch Pants front with stirrup piece |  | Front, 19 / 103 | `pictures/pants-stretch-front.png` | no |
| `blouse-semi-front-waist-dart.ptn` | Semi-fitted blouse front: jewel neck, waist dart, long sleeve; facing; seam 0.625. Byte-identical to ../blouse-front.ptn | base of the blouses | Front, 25 / 99 | `pictures/blouse-semi-front-waist-dart.png` | no |
| `blouse-semi-front-underarm-dart.ptn` | Styling: Underarm dart | blouse-semi-front-waist-dart: dart | Front, 22 / 103 | `pictures/blouse-semi-front-underarm-dart.png` | no |
| `blouse-semi-sweetheart-princess.ptn` | Sweetheart neckline, Princess line | blouse-semi-front-waist-dart: neck and seam | Front, 28 / 144 | `pictures/blouse-semi-sweetheart-princess.png` | no |
| `blouse-semi-front-seam0250.ptn` | the base with seam allowance 0.25 (pp4.cfg 250) | blouse-semi-front-waist-dart: seam allowance | Front, 25 / 99 | `pictures/blouse-semi-front-seam0250.png` | no |
| `blouse-semi-front-seam1500.ptn` | the base with seam allowance 1.5 (pp4.cfg 1500) | blouse-semi-front-waist-dart: seam allowance | Front, 25 / 99 | `pictures/blouse-semi-front-seam1500.png` | no |
| `blouse-semi-front-metric.ptn` | the base drafted with the program set to metric (pp4.cfg unit 2) | blouse-semi-front-waist-dart: unit | Front, 25 / 99 | `pictures/blouse-semi-front-metric.png` | no |
| `blouse-loose-tucks-front.ptn` | Loose blouse with tucks, front |  | Front, 15 / 66 | `pictures/blouse-loose-tucks-front.png` | no |
| `tunic-square-pocket-front.ptn` | Loose tunic front: square neckline, chest pocket, facing |  | Front, 22 / 67 | `pictures/tunic-square-pocket-front.png` | no |
| `dressshirt-fitted-collar.ptn` | Fitted dress shirt, Show Collar: the collar piece | a piece stored y-down (`Back`) | Back, 4 / 29 | `pictures/dressshirt-fitted-collar.png` | no |
| `shirt-dress-back-inverted-pleat.ptn` | men's Fitted Dress Shirt back with yoke, inverted pleat |  | Back, 29 / 143 | `pictures/shirt-dress-back-inverted-pleat.png` | no |
| `shirt-dress-sleeve.ptn` | men's dress shirt long sleeve with cuff |  | Front, 25 / 130 | `pictures/shirt-dress-sleeve.png` | no |
| `tshirt-front-chest-pocket.ptn` | T-shirt front with chest pocket |  | Back, 12 / 71 | `pictures/tshirt-front-chest-pocket.png` | no |
| `turtleneck-ribbed-front.ptn` | Turtle Neck front, as first shown, with its waist band piece |  | Back, 12 / 71 | `pictures/turtleneck-ribbed-front.png` | no |
| `sloper-front-basic-front-plus1in.ptn` | front Basic Bodice drafted from plain-a-front-plus1.mes (a size change: all eleven front measurements +1 in) | sloper-front-basic: size | Front, 5 / 47 | `pictures/sloper-front-basic-front-plus1in.png` | no |

## Measurements

Each was loaded again after a restart; the picture shows the main window and the box.

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| `plain-a-front-plus1.mes` | `plain-a` with each of the eleven front values 1 in larger (full length 19.125 ... front waist 17.125) | `../plain-a.mes`: size | `pictures/plain-a-front-plus1.png` | yes |
| `plain-a-backarmhole.mes` | `plain-a` with Back Armhole Level 7.5; loads with "Using your back armhole level." | `../plain-a.mes`: one value | `pictures/plain-a-backarmhole.png` | yes |

## What the program has that is not here

- No text, layers, colours, line styles, circles, true arcs, ellipses, splines, hatches,
  fills, symbols, groups or dimensions exist in the drawing window. "Circle", "arc" and
  "ellipse" here are freehand strokes, stored as straight segments.
- Measure shows lengths on screen only. There is no mirror, scale or copy command.
- DXF export needs `PP3DXF.exe`, which the demo does not ship; drawing Print is greyed.
  PostScript print-outs of the three patterns the demo prints are in `../print/`.
- Most of the sloper, blouse, shirt and pants choices (there are many more styles than the
  ones above), and their back and sleeve pieces.
- `.std` (read only), `.cfg` and the Jackets and Children files: see `../README.md`.
