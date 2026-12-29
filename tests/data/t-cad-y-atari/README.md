# T-CAD-Y test drawings (made 29 December 2026)

T-CAD-Y by T. S. Rose ("Terry"), V 295020, Atari ST, medium resolution. Made in the program. Positions below are clicks in 640x400 screen
pixels; in the file: sheet x = x - 1, y = y / 2 - 10 (550 x 175 sheet). No grid dots and inch units (status 45.0*32.0 Ft) unless said.
`reopened/NAME.png` is each one loaded again after the emulator was restarted (the grid/unit text there is the running program's, not the file's).

| file | exactly what is in it |
|---|---|
| BOX.TEX | one box, corners (100,100)-(220,180); shown as 10'0" x 7'5" |
| RBOX.TEX | the same box with rounded corners (BOX picked with both buttons) |
| BOX22.TEX | the same box after GRID 22.0*16.0: same box pixels plus grid dots; shown as 5'0" x 3'8" |
| BOXMM.TEX | the same box in mm mode, grid 13.9*9.80: plus grid dots; shown as 3.048 x 2.272 |
| CIRC.TEX | circle, centre (200,200), second click (260,200) (radius 60) |
| ELLI.TEX | ellipse, centre (200,200), second click (300,240) (radii 100 across, 40 screen lines) |
| LINE.TEX | line (100,100)-(300,200), solid, width 1 |
| WIDE.TEX | the same line, thicker (width chosen with the right button in S line) |
| DASHED.TEX | the same line, line style 2 (dashed), width 1 |
| CLINE.TEX | continuous line, 3 segments: (100,100)-(200,100)-(200,200)-(100,200) |
| POLY.TEX | open polyline of 5 points: (100,100) (250,60) (350,160) (300,280) (140,240) |
| POLY.POL | the same polygon saved with MORE > poly S (see notes/format.md for its points) |
| ARCH.TEX | arch with ends (100,200), (300,200), curve set at (200,100) |
| TRIA.TEX | triangle (100,240) (300,240) (200,100) |
| PARA.TEX | parallelogram from (100,100) (300,100) (350,200) |
| PEN.TEX | PEN stroke dragged (100,200)-(200,120)-(300,200): separate short marks |
| FSHAPE.TEX | F/shape box, width 96, height 48 (inches), placed at click (150,150) |
| TEXT.TEX | "Test 123", type 1, angle 0, size 13, at (100,150) |
| TEXT90.TEX | "Test 123", type 1, angle 900, size 13, at (100,200): reads upwards |
| STEPS.TEX | steps, tread 10, riser 8, 6 steps, left-button direction, set at (150,120) |
| BRICKS.TEX | bricks over the area (100,200)-(300,100) |
| FILL.TEX | the BOX.TEX box drawn with FILL on, brick pattern (second entry of the second pattern set) |
| SFILL.TEX | the BOX.TEX box, then S FILL clicked inside with the same pattern |
| ERASE.TEX | SFILL.TEX with ERASE dragged along the top edge (100,100)-(220,100) |
| INVERT.TEX | ERASE.TEX plus a box (160,60)-(300,140) drawn with INVERT on |
| PART1.PEX | part S of a sheet, box (90,90)-(230,190): 141 x 50 pixels (the filled box, part of the second box) |
| SHAPES.TEX | F/shape: circle radius 48 placed at click (121,121); diamond width 96, height 96 placed at click (301,121) |
| GLASS.MAT | materials list with two parts: GLASS "plain", size 0, 63 s.ft at .68 = £42.84; TIMBER LENGTHS "pine" 4*2, 25 ft at .44 = £11 |
| CONCRETE.MAT | materials list: CONCRETE "readymix", depth 0.5 Ft, price 50, one box 10'0" x 7'5": "1 q.yd", £50 |

`reopened/part1.png`: PART1.PEX placed on the INVERT sheet. `reopened/poly-pol.png`: POLY.POL placed on an empty sheet.
