# SunsetCAD 1.00 test drawings

These native SSDs were made from new drawings in Bruce Pearson’s SunsetCAD 1.00. Each file is an unmodified editor save. The **Reopened** column shows the drawing opened in SunsetCAD after restarting the editor. Coordinates and distances below are in inches unless stated. The sheet is landscape A (letter), with its border visible, scale 1 and origin (0, 0), except where noted. For the three A4 drawings made in inches, the reopened views use **Settings → Drawing → OK** followed by **Zoom Page** to recompute the page size in inches.

## Drawing tools and layers

Each row describes what to expect on screen or in the SSD. The first nine drawings build up the same sheet one feature at a time.

| File | Contents | Reopened |
|---|---|---|
| EXLINE.SSD | A solid black line on layer 0 from (4, 5) to (7, 6). | Picture |
| EXACTLB.SSD | EXLINE plus a solid black box from (8, 2) to (10, 3). | Picture |
| LAYERS.SSD | EXACTLB plus a dark-red dashed line from (4, 2) to (6, 3) on layer 2, named CUT. CUT is active. | Picture |
| CIRCLE.SSD | LAYERS plus a circle on CUT at (5, 7), radius 0.75. | Picture |
| ARC.SSD | CIRCLE plus a counterclockwise arc on CUT about (8, 6), radius 1, from 25° to 135°. | Picture |
| POINT.SSD | ARC plus a point on CUT at (6, 7), radius 0.12. | Picture |
| BEZIER.SSD | POINT plus a Bézier on CUT. Start (4.421875, 1.171875), end (5.390625, 1.578125), controls (6.28125, 0.46875) and (7.375, 1.203125) in that order. The SSD stores 20 grouped segments for the curve. | Picture |
| POLY.SSD | BEZIER plus an open polyline on CUT through (7.125, 4.625), (8.125, 4.203125) and (9.484375, 4.921875). | Picture |
| TEXT.SSD | POLY plus `PLATE` on CUT. Insertion (4, 4), left aligned, Liberation Sans, width 0.22, height 0.28, angle 12°. | Picture |
| PROTECT.SSD | LAYERS with Protect turned on for CUT. The red line remains visible. | Picture |
| HIDDEN.SSD | PROTECT with Display turned off for CUT. The red line is present in the SSD and hidden on opening. | Picture |
| METRIC.SSD | Landscape A4 sheet in millimeters. One solid black line from (25.4, 50.8) to (101.6, 50.8) on layer 0. | Picture |
| MOUSELN.SSD | Portrait A4 sheet drawn with quarter-inch snap. One black line on layer 0 from (5, 4.5) to (6.75, 6.5). | Picture |
| FLAGS.SSD | MOUSELN plus a copy of the line on layer 0 from (6.5, 2) to (8.25, 4). Empty layer 2 is active, with Display off and Protect on. | Picture |
| PLATE.SSD | Landscape A4 plate on layer 0 drawn with quarter-inch snap. Box from (3.75, 2) to (9, 6.5), with holes at (4.75, 3) and (7.75, 5.25), radii 0.25 and 0.75 respectively. Empty layer 2 has Display off and Protect on. | Picture |
| DRAINBRD.SSD | Cider press drain board from the SunsetCAD film. The 8 × 5 inch outline spans X = 1.5–9.5 and Y = 1.75–6.75, with four tangent radius-0.5 corner arcs. Fifteen diameter-0.375 holes are centered at every combination of X = 2.5, 4, 5.5, 7 or 8.5 and Y = 2.75, 4.25 or 5.75. The dark blue dashed guides on visible layer 1, `CENTERLINES`, run (1, 4.25)–(10, 4.25) and (5.5, 1.5)–(5.5, 7). The outline, holes, and two centered black labels occupy active layer 0. The title is at (5.5, 7.4) and the dimensions and drilling notes are at (5.5, 0.95). | Picture |

## Single editing operations and drawing setup

All geometry in this set is solid black on layer 0. Each edit starts with a fresh open of BASE. The original box is grouped in BASE, so picking any one edge selects all four.

| File | Contents | Reopened |
|---|---|---|
| BASE.SSD | Four independent segments and one box. The left corner is (3, 3)–(5, 3) and (3, 3)–(3, 5). The cross is (6, 4)–(6, 6) and (5, 5)–(7, 5). The box is (7.5, 2)–(9, 3). | Picture |
| COPY.SSD | Copies the box upward by 2.5. Added box spans (7.5, 4.5)–(9, 5.5). | Picture |
| MOVE.SSD | Moves the box by (−0.5, 2.5). The box now spans (7, 4.5)–(8.5, 5.5). | Picture |
| ERASE.SSD | Erases the box, leaving the four independent lines. | Picture |
| SCALE.SSD | Doubles the box about (7.5, 2). It now spans (7.5, 2)–(10.5, 4). | Picture |
| ROTATE.SSD | Rotates the box 90° counterclockwise about (7.5, 2) and erases the original. The new box spans (6.5, 2)–(7.5, 3.5). | Picture |
| MIRROR.SSD | Reflects the box across X = 7 and keeps the original. The added box spans (5, 2)–(6.5, 3). | Picture |
| RECTARR.SSD | Rectangular array of the box, two columns at spacing 1.75 and two rows at spacing 2.5. Includes the original and three new boxes with lower-left corners at (7.5, 4.5), (9.25, 2) and (9.25, 4.5). | Picture |
| POLARARR.SSD | Polar array of three boxes including the original. Centre (6, 4), step 90° counterclockwise. The new boxes span (7, 5.5)–(8, 7) and (3, 5)–(4.5, 6). | Picture |
| EXTEND.SSD | Extends the horizontal leg of the left corner to the box. Its right endpoint is (7.5, 3). | Picture |
| TRIM.SSD | Trims the upper arm of the cross at its horizontal line. The vertical segment now ends at (6, 5). | Picture |
| BREAK.SSD | Removes the vertical portion of the cross between Y = 4.75 and Y = 5.25. The two remaining vertical segments end at those heights. | Picture |
| FILLET.SSD | Rounds the left corner with a radius-0.5 quarter arc at (3.5, 3.5), with tangent points at (3, 3.5) and (3.5, 3). | Picture |
| CHAMFER.SSD | Bevels the left corner by 0.5 along each leg. The new segment joins (3.5, 3) to (3, 3.5). | Picture |
| EXPLODE.SSD | BASE with the four box sides made independent. The appearance is identical to BASE. | Picture |
| PGSCALE.SSD | BASE with Drawing Setup scale 2. Existing strokes stay in the same place. The cursor reports twice the coordinate values of BASE at the same physical locations. | Picture |
| PGORIGIN.SSD | PGSCALE with the drawing origin set to (1, 0.5) in physical page inches. Existing strokes stay in place and the displayed coordinates change. | Picture |
| PGENTRY.SSD | PGORIGIN plus a line entered from (4, 4) to (8, 4) at scale 2. It is stored at page coordinates (3, 2.5)–(5, 2.5). | Picture |
| FREE.SSD | BASE plus a line from (4, 7) to (6, 7.75), placed with the mouse using quarter-inch Snap. Orthogonal was off. | Picture |
| ORTHO.SSD | The same mouse positions as FREE with Orthogonal on. The line goes from (4, 7) to (6, 7). | Picture |

SSD files include opaque writer bytes, sometimes containing fragments of SunsetCAD dialog labels or font names. The fixtures retain them as written. The format notes describe the fields checked against these drawings.
