# Test drawings: AutoSketch 2.0 for Acorn Archimedes (release 2.0, 3 April 1989)

Made in the program (by Ben Halpern, Kern Sibbald and John Walker; Archimedes conversion David Thompson and Mike Somekh; Autodesk).
`skd/` the program's drawings (RISC OS filetype &DE9, written `name,de9`), `dxf/` its DXF export of each except `plate`, `png/` each opened again after a restart (640x480 screen; `point.png` is from before saving).
Limits 0,0 to 12,9, snap 1, layer 1, black (7), solid, standard font height 0.3, unless said.

| name | contents |
|---|---|
| line | line (1,1)-(5,4) |
| line_end55 | as line, end at (5,5) |
| line_red | as line, colour red (1) |
| line_dashed | as line, line type Dashed |
| line_layer2 | as line, on layer 2 |
| box | box (1,1)-(5,4) |
| circle | centre (4,4), radius 2 |
| circle_r1 | centre (2,2), radius 1 |
| arc | three points (2,2) (4,4) (6,2): half circle, centre (4,2), r 2 |
| point | point (3,3) |
| polygon | triangle (2,2) (6,2) (4,5) |
| fill | the same triangle as a Fill Region |
| curve | curve through control points (1,1) (3,4) (5,1) (7,4), 8 segments |
| text | `TEST123` at (2,3), standard font, height 0.3 |
| dim_horiz | horizontal dimension (2,2)-(6,2), line at y=4, reads 4.000 |
| dim_vert | vertical dimension (2,2)-(2,6), line at x=4, reads 4.000 |
| dim_align | aligned dimension (2,2)-(6,5), placed at (3,5), reads 5.000 |
| dim_angle | lines (2,2)-(7,2) and (2,2)-(6,6) with a 45.000 degree dimension |
| group | box (1,1)-(3,3) as a group, and a line (1,5)-(3,7) outside it |
| part | the drawing `line` inserted as a part at (6,4): one line (7,5)-(11,8) |
| plate | box (2,2)-(10,7); four circles r 0.5 at (3,3) (9,3) (9,6) (3,6); horizontal dimension (2,2)-(10,2), line at y=1, reads 8.000; vertical dimension (10,2)-(10,7), line at x=11, reads 5.000; text `PLATE` at (2,8). Snap 0.5, grid on. No DXF |
| fillet_chamfer | box (1,1)-(5,5) broken into lines, one corner filleted r 0.5, one chamfered 0.5 |
| typed | typed points: (4,3)-(2,30) typed `4,3` `2,30`; (1,1)-(3,1) by `r(2,0)`; (1,2)-(3,2) by `p(2,0)`; (4,2)-(4,4) by `p(2<90)`; (7,3)-(7,5) by `p(2,90)` |
| typed_snap | line (1.25,1.3)-(5,4), both ends typed with Snap 1 on: typed points are not snapped |
| units_dec | Units decimal, 1 digit, suffix `mm`: horizontal dimension (2,2)-(7,2), line at y=1, reads `5.0mm` |
| units_arc | as units_dec, then Units set to Architectural 1/8": the first dimension keeps `5.0mm`; a vertical one (7,2)-(7,7) reads `5"` |
| text_h06 | as `text` but height 0.6 |
| text_ang30 | as `text` but angle 30 degrees |
| text_wide2 | as `text` but width factor 2 |
| text_slant20 | as `text` but obliquing angle 20 degrees |
| text_romans | as `text` but font `romans` |
| limits24 | line (1,1)-(5,4) with limits 0,0 to 24,18 |
| base11 | line (1,1)-(5,4), part base set to (1,1) by pointing |
| part_base11 | `base11` inserted as a part at (6,6): one line (6,6)-(10,9) |
| attach_center | circle centre (4,4) r 2, and a line from its centre (picked with Attach, Center only, by clicking the circle) to (8,4) |
| curve_seg2 | the control points of `curve`, Drawing Segments 2 |
| ring6 | Ring Array, 6 items, of a circle r 1 at (3,5) about (5,4) |
| boxarray34 | Box Array, 3 rows 4 columns, spacing 2, of a circle centre (2,2) r 1 |

`other/`: `plot_hpgl` (plot to file, HP 7475), `slide` (Make slide). Both are of the screen or drawing open at the time: `plot_hpgl` shows a circle radius 1 at (2,2) and a line (1,6)-(3,8); `slide` is only 43 bytes, made from what was then an empty screen, and was not opened with View slide: a header sample, no more.

## compass_rose (the drawing in the film)

`skd/compass_rose,de9` as saved in the film, `dxf/compass_rose,dea`, `other/compass_rose,dec` (slide), and `png/compass_rose.png`, the `.skd` opened again after a restart. The DXF was written after naming the reopened drawing with Save as, so that the block names carry no disc path.
Limits 0,0 to 12,9, snap 0.5, one unit taken as one foot. Circles r 4 and 3.4 about (6,4.5), black. A group of four (ring array, 4 items about the centre) of: blue fill region (6,4.5) (6,7.9) (5.5,5); blue polygon (6,4.5) (6,7.9) (6.5,5); red fill region (6.5,5) (7.8,6.3) (6.4,5.7); red polygon (6.5,5) (7.8,6.3) (7.2,4.9). Letters N E S W in `romanc`, height 0.42. Eight ticks: line (7.3,7.64)-(7.53,8.2) in a ring array of 8. Vertical dimension over the outer circle at x=11, `8.0 ft` (decimal, 1 digit, suffix ` ft`).
