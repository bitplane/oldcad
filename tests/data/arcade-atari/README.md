# ARCADE 1.2 test drawings

Made in ARCADE 1.2 (M. Kemmer & F. Walter, 1992; Atari ST). `.BID` is one layer, `.ZNG` a drawing that names its layer
files. Each `NAME.png` shows NAME opened again after a restart of the machine. Sheet: the program's default
(16 x 11 inch landscape). File coordinates are 500 units per cm (0.02 mm), x right, y down.

| File | Contents |
|---|---|
| LINE.BID | one line (2,2)-(10,2) cm |
| RECT.BID | rectangle (2,4)-(8,8) cm, default attributes (solid outline, no fill) |
| RECTFIL.BID | as RECT, with the brick fill pattern (stored as 9). Differs from RECT in one setting |
| RECTDASH.BID | as RECT, second line style (dashed, stored as 2). Differs from RECT in one setting |
| CIRCLE.BID | full circle, centre (10,8) cm, radius 3 cm |
| ELLIPSE.BID | full ellipse, centre (10,8) cm, radii 4 and 2 cm |
| QUARTER.BID | quarter-ellipse sector, centre (8,10) cm, radii 6 and 4 cm, 180 to 270 degrees |
| ORTHO.BID | closed polygon (third tool), a rectangle of corners (10,4) (16,4) (16,8) (10,8) cm |
| TEXT.BID | text `Pla 13` at (2,2) cm, height 2 mm |
| TEXTBIG.BID | as TEXT, height 6 mm |
| SHAPES.BID | a mixed, untidy sheet: single line segments, one rectangle, several arc and ellipse sectors (various angles), a full ellipse, the text `PLAN12...` |
| TWOA.BID | rectangle (2,4)-(8,8) cm |
| TWOB.BID | circle, centre (14,6) cm, radius 2 cm |
| TWO.ZNG | drawing of two layers: B1 = TWOA.BID, B2 = TWOB.BID. Names the folder `C:\ARCADE\T\` |
| SHOP.ZNG | the drawing from a shop's wiring plan. B1 = WALLS.BID, B2 = WIRES.BID. Names `C:\PLAN\` and the symbol folder `C:\ARCADE\SYMBOLE.DAT\` (SHOP.png shows it opened again) |
| WALLS.BID | layer 1: brick-filled wall rectangles (outside (0.6,0.5)-(11.6,5.5) cm, two 1.5 cm door openings), two quarter-arc door swings with their door lines (the second a mirrored copy), bench (3.2,0.9)-(8.2,1.9), saw (4.9,3.6)-(7.3,4.8), texts `BENCH` and `TABLE SAW`, 3 mm |
| WIRES.BID | layer 2: symbols from the program's HAUS.SMD (lamp, one switch, two junction boxes, three double outlets, two 3-wire marks, supply arrow), wires in the second line width, text `SHOP WIRING`, 5 mm |

No symbol file (`.SMD`) and no free-polygon (fourth tool) file.
