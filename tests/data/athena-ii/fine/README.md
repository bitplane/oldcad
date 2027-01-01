# Athena II 1.80: fine test drawings

Made in Athena II 1.80 (Iliad Software, Utah, 1987) on an Atari ST in Hatari with EmuTOS, 1 January 2027, by claude-sonnet.
Units INCH, origin mid screen, Y up, grid 0.25 with snap on. Points are typed or snapped, so the numbers are exact.
97 drawings (.AII). Every one was opened again with LOAD after a restart of the program; `pictures/NAME.png` is that screen
after REPAINT (the program shows no file name; each picture matched the one taken when the file was saved).
`part-circle-lines.PRT` is a part made with CREATE PART: circle r 1 and lines (-1,0)-(1,0), (0,0)-(0,2) around its origin.

Several files of one session share left-over settings (the marked layers, the text and arrow size typed as exact 0.25);
the first 70 settings bytes are stale memory (`../../notes/format.md`).

## Plots (second opinion on the numbers)
`NAME.PLT` is PLOT of NAME.AII with the Roland DGY-800 driver, caught from the printer port: arc-across0, circle, dim-horizontal, elliptical-arc, layers-three, line-base, line-dashdot, line-dashdot-width3, point-tools, text-rotated30.
0.1 mm units. Fills are not plotted, and plotting a B-spline crashes the program, so none of those is here.

## Not here
- An empty drawing: SAVE writes no file.
- Isometric Menu (needs three drawn views); INSERT/DELETE of spline and fill control points, ADD/REMOVE CNTR LINE, MERGE.
- DEGAS picture and GDOS print: one of each is in `..` (TROUT.PI3, BOXLINE.PI3, SCALE1-PRINT.PRN). NEO needs a colour screen.
- The other line and point tool variants not listed, and other drawing units than INCH and MILLIMETER.

## Files
| file | contents | pair: what differs |
|---|---|---|
| line-base.AII | one line (-4,-2)-(4,2), solid, width 1, layer AA |  |
| line-dotted.AII | line (-4,-2)-(4,2), style 3 dotted | line-base: style 3 dotted |
| line-dashdot.AII | line (-4,-2)-(4,2), style 4 dash-dot | line-base: style 4 dash-dot |
| line-longdash.AII | line (-4,-2)-(4,2), style 5 long dash | line-base: style 5 long dash |
| line-dashdotdot.AII | line (-4,-2)-(4,2), style 6 dash-dot-dot | line-base: style 6 dash-dot-dot |
| line-width2.AII | line (-4,-2)-(4,2), width 2 | line-base: width 2 |
| line-width3.AII | line (-4,-2)-(4,2), width 3 | line-base: width 3 |
| line-dashdot-width3.AII | line (-4,-2)-(4,2), style 4 and width 3 | line-base: style 4 and width 3 |
| layer-AB.AII | line (-4,-2)-(4,2) on layer AB (layer byte 0x01) | line-base: layer (picture identical) |
| layer-PP.AII | line (-4,-2)-(4,2) on layer PP (0xFF), the last of 256 | line-base: layer (picture identical) |
| layers-three.AII | lines (-4,-2)-(4,2) on AA, (-4,-1)-(4,3) on BA, (-4,0)-(4,4) on AP |  |
| layers-three-BA-hidden.AII | the same with layer BA switched off under VISIBLE | layers-three: visible mask |
| line-parallel-1.5.AII | line (-4,0)-(4,0) and its parallel at distance 1.5: (-2,1.5)-(2,1.5) |  |
| line-perpendicular.AII | line (-4,-1)-(4,3) and the perpendicular tool: points picked at (-2,3) and (1,-3) |  |
| line-angle30-len5.AII | line-at-angle tool: anchor (-4,-2), angle 30, length 5 |  |
| line-vertical-horizontal.AII | vertical tool: (-3,2),(-2,-2) gives (-3,2)-(-3,-2); horizontal tool: (0,1),(4,-1) gives (0,1)-(4,1) |  |
| line-point-to-end.AII | line (-4,0)-(0,0), point (3,-2), and the point-to-end-of-line tool: (3,-2)-(0,0) |  |
| line-join-ends.AII | lines (-5,2)-(-1,2), (-4,-1)-(2,-1) and the join tool: (-5,2)-(2,-1) |  |
| polyline-open.AII | polyline tool (-5,-2) (-3,1) (-1,-2) (1,1) (3,-2): 4 lines |  |
| polyline-closed.AII | polyline (-3,-2) (3,-2) (0,3) and back: 3 lines |  |
| tangent-point-circle.AII | circle (-2,0) r 1.5 and the tangent from (3,3) |  |
| tangent-two-circles.AII | circles (-3,0) r 1 and (2,0) r 2, outer tangent above |  |
| tangent-two-circles-crossed.AII | the same circles, crossing tangent | tangent-two-circles: which side of the second circle was clicked |
| point.AII | one point (1,1) |  |
| point-tools.AII | points made by middle of line (-3,2), end of line (-1,4), centre of circle (3,0), intersection (-3,2); their source lines and circle |  |
| circle.AII | circle centre (0,0) radius 2 |  |
| circle-centrelines.AII | the same with CENTER LINES ON | circle: centre lines |
| circle-dashed.AII | the same, style 2 | circle: style |
| circle-2points.AII | circle through 2 points (-2,1), (4,1): centre (1,1) r 3 |  |
| circle-3points.AII | circle through (-1,0) (1,2) (3,0): centre (1,0) r 2 |  |
| arc-0-90.AII | arc centre (0,0), begin (3,0), end (0,3): 0 to 90 degrees |  |
| arc-90-0.AII | begin (0,3), end (3,0): 90 to 0, counter-clockwise (270 degrees) | arc-0-90: begin and end swapped |
| arc-across0.AII | begin (2,-2), end (2,2): 315 to 45 degrees, across 0 |  |
| arc-3points.AII | arc through (3,0) (0,-3) (-3,0): stored 180 to 0 |  |
| ellipse.AII | ellipse centre (0,0), semi-axes 3 and 1 |  |
| ellipse-tall.AII | semi-axes 1 and 3 | ellipse: axes |
| elliptical-arc.AII | elliptical arc centre (0,0), semi-axes 4 and 2, 0 to 90 |  |
| corner.AII | lines (-3,-2)-(-3,2) and (-3,-2)-(3,-2) |  |
| fillet-r0.25.AII | corner filleted, radius 0.25: both lines shortened, arc 180-270 | corner: fillet |
| fillet-r1.AII | radius 1 | fillet-r0.25: radius |
| text.AII | 'ATHENA 123' at (-3,0), height 0.25, angle 0 |  |
| text-size1.AII | the same, height 1 | text: height |
| text-edited-size0.5.AII | placed at 0.25, then EDIT TEXT SIZE 0.5 | text: height |
| text-rotated30.AII | ADD ROTATED TEXT, angle 30 | text: angle |
| text-rotated90.AII | ADD ROTATED TEXT, angle 90 | text: angle |
| text-rotated-45.AII | ADD ROTATED TEXT, angle -45, stored 315 | text: angle |
| text-lowercase.AII | 'abcdefghij klmnopqrs tuvwxyz' at (-5,0) (the font draws small capitals) |  |
| text-punctuation.AII | two texts: !"#$%&'()*+,-./:;<=>? at (-5,1) and @[\]^_`{\|}~ at (-5,-1) |  |
| text-long.AII | typed 'THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789'; only the first 30 characters are kept |  |
| text-not-displayed.AII | text 'ATHENA 123' at (-3,0) and line (-3,-1)-(2,-1), saved with DO NOT DISPLAY TEXT: opens with the text hidden |  |
| dim-horizontal.AII | rectangle (-3,-1)-(3,1), horizontal dimension of the bottom edge at y=-2: 6.000 |  |
| dim-horizontal-arrow0.5.AII | the same, ARROW SIZE 0.5 | dim-horizontal: arrow size |
| units-mm.AII | the same drawn with units MILLIMETER: same numbers, unit name differs | dim-horizontal: unit name only |
| dim-vertical.AII | vertical dimension of the right edge: 2.000 |  |
| dim-aligned.AII | line (-3,-1)-(3,2), aligned dimension: 6.708 |  |
| dim-angle.AII | lines from (-3,-1) to (3,-1) and (1,3), angle dimension: 45.000 |  |
| dim-diameter.AII | circle r 2, diameter dimension: 4.000 DIA |  |
| dim-radius.AII | arc r 2 (0-90), radius dimension: 2.000 R |  |
| dim-leader.AII | leader with text 'LEADER' from (-3,-2) to (-1,1) |  |
| dim-row1-4.AII | three lines from (0,0), the 4th button of row 1 on each: an arrowhead at (0,0) along each line |  |
| dim-baseline-row2-1.AII | vertical lines at x=-5,-2,2; row 2 button 1: 3.000 and 7.000 from the base |  |
| dim-baseline-row2-3.AII | the same with row 2 button 3: same values and picture | dim-baseline-row2-1: button |
| dim-baseline-row2-2.AII | horizontal lines at y=-3,0,2; row 2 button 2: chained 3.000, 2.000 |  |
| dim-baseline-row2-4.AII | the same lines, button 4: 3.000, 5.000 from the base | dim-baseline-row2-2: chain or base line |
| fill-triangle.AII | fill (-3,-2) (3,-2) (0,2), pattern 1 |  |
| fill-triangle-border.AII | the same with BORDER on (screen looks the same) | fill-triangle: word +22 |
| fill-triangle-opaque.AII | with OPAQUE on | fill-triangle: word +20 |
| fill-last-pattern.AII | same triangle, last button of the Fill Menu: hatch 12 | fill-triangle: style and index |
| fill-all36.AII | 36 unit squares in 4 rows of 9, filled with the 36 buttons in order; first at (-7,2.5), step 1.5 right and 1.5 down |  |
| spline.AII | B-spline control points (-4,-2) (-2,2) (2,2) (4,-2) |  |
| spline-point-moved.AII | third control point moved to (2,4) | spline: one control point |
| spline-closed.AII | (0,-3) (-3,0) (0,3) (3,0) (0,-3) |  |
| xf-base.AII | line (-4,0)-(-1,1) (this and the other xf- files were saved with DISPLAY TEXT off) |  |
| xf-move.AII | MOVE by (2,-2) | xf-base: moved |
| xf-copy.AII | COPY by (2,-2): 2 lines | xf-base: copy added |
| xf-rotate30.AII | ROTATE 30 about (-4,0) | xf-base: rotated |
| xf-rotate-copy90.AII | ROTATE COPY 90 about (-4,0) | xf-base: copy added |
| xf-mirror.AII | MIRROR about x=0 | xf-base: mirrored |
| xf-scale0.5.AII | SCALE 0.5 about (-4,0) | xf-base: scaled |
| xf-break.AII | BREAK ITEM at (-2.5,0.5): 2 lines | xf-base: broken (same picture) |
| xf-move-layer.AII | MOVE LAYER by (2,-2): moves all on the current layer | xf-move: same result by another command |
| xf-change-layer.AII | CHANGE LAYER to BA | xf-base: layer (same picture) |
| xf-array2x3.AII | circle (-6,-4) r 0.25, ARRAY COPY 2 rows 3 columns, spacing 2 across and 1.5 up: 13 circles (3 rows of 4 and a spare copy on the first) |  |
| cross.AII | lines (-4,0)-(0,0) and (-2,2)-(-2,-2) |  |
| cross-trimmed.AII | TRIM of the part right of the vertical line: (-4,0)-(-2,0) | cross: trimmed |
| two-lines.AII | (-4,0)-(-1,1) and (1,-1)-(4,1) |  |
| two-lines-one-erased.AII | second line erased (Erase Menu): gone from the file | two-lines: one entity |
| two-lines-undo.AII | second line removed with the Undo key | two-lines: one entity |
| part-placed.AII | part-circle-lines.PRT placed at (-3,1): type 5, 2 lines, circle, type 5 |  |
| part-placed-twice.AII | placed at (-3,1) and (3,-1) | part-placed: second part (stored first) |
| part-one-broken.AII | BREAK PART on the one at (3,-1) | part-placed-twice: type 5 records gone (same picture) |
| part-one-erased.AII | the part at (-3,1) erased with the Erase Menu | part-placed-twice: one part gone |
| part-library-radiator.AII | RADIATOR.PRT of the disk's Architecture Library (Iliad's own symbol) placed at (0,0): 4 lines and a text inside a part |  |
| negative-coordinates.AII | lines (-6,-5)-(-1,-1) and (-6,-1)-(-1,-5) |  |
| numbers-large-small.AII | typed angle and length: (0,0) length 123456.75 at 0 degrees; (-4,2) length 0.000125 at 90 degrees |  |
| many-circles.AII | 301 circles r 0.25: ARRAY COPY 14 rows, 19 columns, spacing 0.75, from (-7,-5.5) |  |
| all-in-one.AII | 24 entities: solid, dashed and width-3 lines, rectangle, circle, arc, ellipse, point, B-spline, fill, text, dimension, line on layer BB |  |
