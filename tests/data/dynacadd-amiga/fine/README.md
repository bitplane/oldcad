# DynaCADD 2.04 (Amiga): one drawing of each

Made in DynaCADD 2.04.04 by Ditek International on an emulated Amiga (FS-UAE, Kickstart 3.1, 68882) by typing the commands and positions. Numbers are in cm on an A4 landscape sheet unless said. Each drawing NAME is the part NAME.PRT (3D data, empty here) with the folder NAME holding Sheet.DPT (2D entities) and Sheet.DWG (sheet settings), and the exports NAME.DEF (DEF 3.0) and NAME.DXF (the 2D DXF option). To open one in DynaCADD: Setze > Zeichnung, Teil laden NAME, then Zeichnung laden Sheet.

Every drawing was opened again after a restart of the emulator (restarted again every twelve drawings); the picture is of that reopened sheet, and the file selector showed CAD:Parts/NAME while it was opened.

## Base and one change to one line. "L" is the line (2,2)-(12,7), layer 0, colour 1, style 0, width 1.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `empty` | nothing drawn | - | picture | yes |
| `line` | L | - | picture | yes |
| `line-colour` | L in colour 3 | line: colour | picture | yes |
| `line-style` | L in pen style 1 (HIDDEN) | line: style | picture | yes |
| `line-width` | L in width 3 (stored index 2) | line: width | picture | yes |
| `line-layer` | L moved to layer 5 | line: layer | picture | yes |
| `line-moved` | L moved by (2,4): (4,6)-(14,11) | line: position | picture | yes |
| `line-copied` | L and a copy moved by (0,4) | line: one more record | picture | yes |
| `line-rotated` | L turned 30 degrees about (2,2) | line: angle | picture | yes |
| `line-mirrored` | L mirrored about x=14: (26,2)-(16,7) | line: position | picture | yes |
| `line-fraction` | line (1.2345678,2.5)-(12.000001,7.333333) | line: numbers | picture | yes |
| `line-negative` | line (-5,-3)-(12,7); view zoomed to extents | line: negative numbers | picture | yes |
| `line-large` | line (0,0)-(100000,50000); view zoomed to extents | line: very large numbers | picture | yes |
| `two-lines` | L and (2,10)-(12,10) | line: second line | picture | yes |
| `two-lines-one-deleted` | two-lines with the second deleted; the deleted record is gone from the file | two-lines, line | picture | yes |

## Layers, sheet and page settings (all with a line; the settings are in Sheet.DWG).

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `layer-named` | L; layer 5 named WALLS | line: layer name | picture | yes |
| `layer-active` | layer 5 selected with SELLAYER (which turns all other layers off), then L drawn on it | line: active layer, layers off | picture | yes |
| `layer-off` | L on layer 5 and (2,10)-(12,10) on layer 0; layer 5 off, so only the second line shows | two-lines | picture | yes |
| `layer-locked` | L on layer 5, layer 5 locked | line-layer: lock | picture | yes |
| `units-mm` | units mm; line typed (20,20)-(120,70), the same place as L | line: units | picture | yes |
| `units-inch` | units inch; line typed (1,1)-(5,3) inches | line: units | picture | yes |
| `paper-a3` | sheet A3 (42 x 29.7 cm) instead of A4; L | line: sheet size | picture | yes |
| `scale-2-1` | drawing scale 2:1; L | line: scale | picture | yes |
| `origin-moved` | L, then the page origin moved to (2,2). The record keeps (2,2)-(12,7); the origin is in the settings | line: origin | picture | yes |

## Entities.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `point` | point (5,5) | - | picture | yes |
| `polyline-open` | three lines (2,2),(8,2),(8,8),(14,8) | - | picture | yes |
| `polyline-closed` | three lines (2,2),(8,2),(8,8), back to (2,2) | polyline-open: closed | picture | yes |
| `box` | rectangle (4,5)-(20,14), stored as four lines | - | picture | yes |
| `polygon` | regular hexagon, centre (10,10), corner (14,10) | - | picture | yes |
| `circle` | centre (10,10), radius 3 | - | picture | yes |
| `offset` | circle (10,10) radius 3 and an offset copy 1 outside (radius 4) | circle | picture | yes |
| `arc` | centre (10,10), radius 4, 0 to 90 degrees | - | picture | yes |
| `arc-reversed` | same points picked the other way round: 90 to 360 degrees | arc: direction | picture | yes |
| `arc-across-0` | centre (10,10), radius 4.243, -45 to 45 degrees | arc: crosses 0 | picture | yes |
| `ellipse` | centre (10,10), radii 6 and 3 | - | picture | yes |
| `ellipse-turned` | centre (10,10), radii 5 and 2, turned 36.9 degrees | ellipse: angle | picture | yes |
| `ellipse-arc` | centre (10,10), radii 6 and 3, 0 to 90 degrees (record type 7) | ellipse: arc | picture | yes |
| `bezier` | control points (3,5),(6,12),(12,12),(15,5) | - | picture | yes |
| `bspline` | the same control points as a B-spline | bezier: curve type | picture | yes |
| `solid-triangle` | filled (5,5),(15,5),(10,12) | - | picture | yes |
| `solid-quad` | filled (5,5),(15,5),(15,12),(5,12) | - | picture | yes |
| `fillet` | lines along y=5 and x=15 rounded with radius 2: (5,5)-(13,5), arc centre (13,7), (15,7)-(15,12) | - | picture | yes |
| `group` | line (5,5)-(15,5) and circle (10,10) r 2 in one group | - | picture | yes |

## Hatching. The rectangle is (5,5)-(15,12) unless said; hatches are stored as plain lines in a group.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `hatch-lines` | line hatch at the default angle (0) and spacing 0.635 | - | picture | yes |
| `hatch-angle` | line hatch at 45 degrees | hatch-lines: angle | picture | yes |
| `hatch-spacing` | line hatch spacing 1.5 | hatch-lines: spacing | picture | yes |
| `hatch-hole` | line hatch round a circle (10,8.5) r 2 | hatch-lines: hole | picture | yes |
| `hatch-pattern` | pattern hatch, the default pattern | hatch-lines: pattern | picture | yes |
| `hatch-pattern-2` | pattern two places further on in Setze > Schraffurmuster (brickwork) | hatch-pattern: pattern | picture | yes |
| `section-outline` | rectangle (12,12)-(24,18) with circle (18,15) r 1 | - | picture | yes |
| `section-hatched` | the same, line hatched | section-outline: hatch | picture | yes |

## Text "HELLO 123" in LEROY_R, width 0.254, height 0.3175, at (5,10) unless said.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `text` | as above | - | picture | yes |
| `text-height` | height 1 (typed 10, which is mm) | text: height | picture | yes |
| `text-width` | width 0.8 (typed 8, mm) | text: width | picture | yes |
| `text-turned` | turned 30 degrees | text: angle | picture | yes |
| `text-slanted` | slant -15 degrees | text: slant | picture | yes |
| `text-centre` | centred on (5,10); the stored anchor is the left end | text: justification | picture | yes |
| `text-right` | right justified on (5,10) | text: justification | picture | yes |
| `text-font` | font BRUSH | text: font | picture | yes |
| `text-accents` | "ø5 ±0.1 45° äöüßÄ", typed with %%c %%p %%d %%nnn | text | picture | yes |
| `text-multiline` | three lines, LINE ONE / LINE TWO / THREE: one text record each | text | picture | yes |
| `text-long` | A-Z, a-z, 0-9 three times over (one record) at (1,10) | text | picture | yes |

## Dimensions (each stored as lines, solids and text in a group).

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `dim-horizontal` | (5,8) to (17,8), dimension line at y=5: "12,000" | - | picture | yes |
| `dim-vertical` | (8,5) to (8,14), line at x=5: "9,000" | - | picture | yes |
| `dim-aligned` | (5,5) to (14,12): "11,402" | - | picture | yes |
| `dim-radius` | circle (10,10) r 4, leader to (16,15): "R 4,000" | - | picture | yes |
| `dim-diameter` | the same circle, diameter: "ø8,000" | dim-radius | picture | yes |
| `dim-angle` | lines from (5,5) to (15,5) and (13,13): "45,000°" | - | picture | yes |
| `dim-chain` | chain over x = 4, 10, 15 at y=8: "6,000", "5,000" | - | picture | yes |
| `dim-baseline` | baseline over the same points: "6,000", "11,000" | dim-chain: kind | picture | yes |
| `dim-precision-0` | dim-horizontal with precision 0: "12" | dim-horizontal: precision | picture | yes |
| `dim-tolerance` | with automatic tolerance display on | dim-horizontal: tolerance | picture | yes |
| `dim-text-above` | text above the dimension line | dim-horizontal: text place | picture | yes |
| `dim-arrow-circles` | circles instead of arrowheads | dim-horizontal: arrow type | picture | yes |
| `dim-arrow-ticks` | ticks | dim-horizontal: arrow type | picture | yes |
| `dim-arrow-open` | open arrowheads | dim-horizontal: arrow type | picture | yes |
| `leader` | leader (5,5),(9,9),(13,9) with the text NOTE | - | picture | yes |
| `centre-mark` | circle (10,10) r 4 with a centre line mark (DIMCLINE) | - | picture | yes |
| `dimensions` | hatched rectangle with hole and three dimensions | section-hatched | picture | yes |

## Figures (symbols). figures/tri.FIG is the triangle (0,0),(3,0),(3,1) with its insertion point at the first corner.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `figure-twice` | tri inserted at (5,5) and (12,5), two groups | - | picture | yes |
| `figure-rotated` | at (5,5), turned 30 degrees | figure-twice: rotation | picture | yes |
| `figure-scaled` | at (5,5), X scale 3, Y scale 1 (uneven) | figure-twice: scale | picture | yes |
| `figure-mirrored` | at (5,5), X scale -1 | figure-twice: mirror | picture | yes |
| `figure-loose` | placed with POLYFIG (P-Figur): no group | figure-twice: grouping | picture | yes |
| `figure-nested` | figures/pair.FIG (tri at (2,2) and (2,4)) inserted at (6,6) and (12,6). The copies inside are not kept apart: each insertion is one group of six lines | - | picture | yes |

## Many objects.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `many-circles` | 300 circles r 0.3 in a 20 x 15 array from (1,1), steps 1.3 and 1.2 | - | picture | yes |
| `everything` | point, lines, box, circle, arc, ellipse, Bezier, B-spline, solid, text, dimension, figure | - | picture | yes |

## Notes

- Arrowheads and the circles and ticks that replace them are only a few pixels wide in the pictures; the DEF and the reader show the difference.
- The view is the whole sheet, so the pictures are small in the corner the drawing is in. A hidden layer is not drawn.
- text-centre and text-right differ from text only in where the lettering starts.

- Pictures that are byte for byte the same, and why: line, line-layer, layer-locked and two-lines-one-deleted (layer and lock do not show, and a deleted line leaves only L); dim-horizontal and dim-arrow-open (a hollow head is too small to differ on screen).
- The reader `../../tools/read_dynacadd.py` reads every Sheet.DPT, DEF and FIG here and the measured fields of Sheet.DWG; entity counts agree between DPT and DEF in all of them. It does not read DXF or the rest of the settings file.

## Not here

- 3D, the other export formats (3D DXF, Imagine, Sculpt, LightWave, VideoScape, Caligari), plot, PostScript, raster and point outputs: see the sets one folder up (`../`).
- DEF 2.0 and older native layouts: this version writes neither.
- Closed splines, curve editing, user line styles, copy to layer, stretch, trim, divide, macros, stored pictures and construction planes.
