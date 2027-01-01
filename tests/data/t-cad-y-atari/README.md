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

## The film's drawing: a brick orchard wall with an arched door (made 30 December 2026)

GRID 15.0*10.0 (1 pixel across = 1/3 inch), so the dots are about a foot apart. Positions as above (640x400 screen pixels).

| file | exactly what is in it |
|---|---|
| WALL.TEX | grid dots; bricks in two lifts, (75,188)-(507,90) and (75,350)-(507,188): 12 ft by 8 ft; half-ellipse cut and two half-ellipse rings centred (291,188), corners (390,100) and (363,124); doorway (219,188)-(363,350); 9 radial joints every 18 degrees; 5 plank lines and a bottom rail; strap hinges (solid pattern) (219,204)-(327,212) and (219,298)-(327,306); filled circle at (345,258), radius 6; coping (63,76)-(519,90) filled with the third pattern; ground line y 350; "ORCHARD WALL", "12 FT", and "8 FT" reading upwards (type 1, size 13); two dimension lines |
| DOOR.PEX | part S of WALL.TEX, box (183,96)-(399,346): the door with its arch, 217 x 126 pixels |
| WALL.MAT | PRINT `dis` after MAT > bricks (common, Double, 28.00 per 100) and boxes (75,350)-(219,90), (363,350)-(507,90), (219,188)-(363,90) on WALL.TEX with the grid at 15.0*10.0: 984 off, £0.28, £275.5 |

`reopened/wall.png` is WALL.TEX loaded again after a restart (the status bar shows the running program's 45x32, which the file does not
store). `reopened/door.png` is DOOR.PEX converted with `notes/tools/tex_read.py`, not reopened in the program. No polygon was drawn, so there is no .POL.

## Files that other software wrote

The ones in `written/` were made by oldcad, and T-CAD-Y opened them in CONFIG > LOAD and saved them again on 1 January 2027, under
the same name with a Z in front. The pictures are its whole screen after it opened each of them.

| File | What is in it |
|---|---|
| MADE.TEX | A box 240 by 160 inches at the scale of the grid 22.0*16.0, where the program measures it as 20'0" by 13'4". In it a circle of radius 30, 3 pixels wide, a half grey square with a square hole, a hatched square, a black box with a white line across it, a dashed line, a line 4 inches wide, "Ten foot box", and "Up" reading upwards |
| CHNG.TEX | `fine/EVERY.TEX` without its circle, with the box 40 to the right, and a wide line along the bottom |
| HALL.TEX | STudent-CAD2's `hall.zei`, made to fit the sheet |
