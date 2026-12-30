# Test drawings made in Key CAD Complete 6.0 (DOS, 1993; Softkey Software Products)
Our own drawings. Default sheet 8.5x11 in, feet, 1 ft = 1 in; coordinates typed in feet, origin bottom
left. Everything on layer 1, solid, slim, unless said. NAME.png = NAME.KCF reopened after a restart.

| file | contents |
|---|---|
| LINE | line (1,1)-(4,2) |
| LINEDASH | as LINE, style DASHED (dashes too fine to see on screen) |
| LINETHIK | as LINE, thickness THICK |
| LINELAY2 | as LINE, layer 2 (cobalt) |
| BOX | rectangle (1,1)-(4,3) |
| BOXFILL / BOXHATCH | as BOX, bitmap fill "Box" / hatch "Grid" |
| EXPLODED | rectangle (1,1)-(4,3) exploded into four lines, saved on layer 2 |
| CIRCLE | centre (5,4), radius 2 |
| ARC-CW / ARC-CCW | centre (5,4), start (7,4), end (5,6), clockwise (270 deg) / counter-clockwise (90 deg) |
| PENTAGON | centre (5,4), first vertex (7,4) |
| BEZIER | ends (2,2) and (7,2), control point (4,6) |
| POLYLINE | (1,1) (4,1) (4,3) (6,4) |
| SPLINE | through (1,1) (3,4) (5,2) (7,4) |
| FREEHAND | 3 segments put down with the pointer |
| TAPE | tape width 0.5 along (1,1) (5,1) (5,4) |
| GENERATE | x=2*SIN(13t), y=2*COS(13t), t 0..360, 50 steps, at (5,4) |
| TEXT | "Old CAD 123" at (2,4), height 0.25, width 0.2, left |
| DIM | linear dimension, parallel, "Notch" arrows, (6,2)-(3,3) |
| COORD | two coordinate labels, at (3,3) and (4,4) |
| RADIUS | circle centre (5,4) radius 2 with radius dimension (diameter is in DIAMETER) |
| ANGLE | angle dimension, centre (3,3), points (6,3) and (6,5), measured clockwise |
| LEADER | leader, tip (2,2), bend (4,4) |
| FILLET / CHAMFER | lines (1,1)-(6,1) and (1,1)-(1,5), corner filleted r 0.5 / chamfered 1 x 1 |
| OFFSET | the same two lines plus a copy of the horizontal one offset 1 up |
| XTEND | lines (5,.5)-(5,5), (1,2)-(3,2) extended to x=5, (1,3)-(8,3) |
| SYMBOL | symbol SYM1 (box (1,1)-(3,2) + circle centre (2,3) r 0.5, reference (1,1)) |
| SYM1.LIB | that symbol exported; SYM1.lib-imported.png = Library > Use after import |
| ALL.KCF | box (1,1)-(4,3), circle (6,4) r 1, line (1,4)-(4,6), text "Old CAD 123" at (5,1) |
| DIAMETER | circle centre (5,4) radius 2 and a diameter dimension (3,4)-(7,4) |
| TRIM | lines x=3 and x=6 from y=1 to 5; a line (1,3)-(8,3) trimmed against both, leaving (3.006,3) to (5.992,3) as saved |
| JOIN | two lines (1,1)-(3,3) and (3,3)-(5,1) made one by Complex > Adjust > Join (points saved as (1.002,0.996) (3.006,3.010) (5.010,0.996)) |
| MODIFY | rectangle (2,2)-(5,4) changed by Modify to DASHED, THICK, hatch "Cross"; linear dimension (2,1)-(5,1) changed to inches ("36.000 IN") |
| PLACED | symbol BLOCK (box 2 x 1, made from the rectangle (2,2)-(4,3)), placed with Library > Use at (6,5), scale 1, angle 0; the original rectangle stays |

Exports of ALL: ALL.DXF, .PLT (Plot to file, HP7470), .PCX, .SCR (= the BIN export), .PIC, .WPG.
ALL.<type>-imported.png = that export imported into a blank sheet (DXF, PLT, PIC, WPG: all four objects
come back; PIC turns the circle into segments and brings the sheet outline; PCX places a bitmap).
BIN/SCR was not re-imported.

## DIAL: sundial plate and gnomon (the drawing made in the film)

Units inches, 1:1, default sheet, origin bottom left. `DIAL.png` is `DIAL.KCF` loaded again after a restart.
The lettering uses the second text font: load `ROMAN.FNT` (File > Transfer > Import > FNT Secondary)
before the text shows. The canvas colour is not part of the drawing.

| file | contents |
|---|---|
| DIAL.KCF | layer 7: circle centre (3.75,3.95) r 3.25 and its offset copy 0.55 inside. Layer 6: 13 hour lines from (3.75,3.0) to the inner circle, at 90 and 90 +/- 9.771, 20.362, 32.732, 48.074, 67.368, 90 degrees (latitude 40; the afternoon ones mirrored). Layer 3: numerals VI..XII..VI and "I COUNT ONLY / SUNNY HOURS" (ROMAN), symbol STAR16 from MISC.LIB at scale 0.05 at (3.75,1.55), "SUNDIAL PLATE", "LATITUDE 40", "GNOMON", "CUT ONE OF EACH". Layer 4: gnomon, a closed polyline (7.4,3) (9.8,3) (9.8,5.014), hatch Vertical. Layer 1: angle dimension at (7.4,3) (reads 39.996), length dimensions 2.400 IN and 6.500 IN |
| DIAL.DXF, DIAL.PIC, DIAL.WPG, DIAL.PCX, DIAL.SCR | the same drawing exported by the program after the reload (PCX and BIN/SCR with the whole drawing area as the window) |
| DIAL.PLT | plotted to a file, device HP7470, factor 1.016 |
