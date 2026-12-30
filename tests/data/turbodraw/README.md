# TurboDraw test drawings (made by us in TurboDraw, Daytron Electronics Inc., DOS, EGA, 29 Dec 2026)

`.DRW` native drawings. `opened/NAME.png` = the file loaded again after a restart (cropped: menu column left out).
Sheet A (11 x 8.5 in) unless noted. Positions below are screen pixels at view 1:1; format in `../notes/format.md`.
Text is neutral; a search for account names and paths found none. Unused record bytes hold leftover program memory.

| file | contents |
|---|---|
| SHAPES | rectangle, rounded rectangle, diamond, triangle (top row); circle with centre `+`, ellipse, zigzag of 3 lines |
| LINES | plain line, arrow, double arrow, dot end, two dot ends, open-circle end, one "hop" symbol |
| CURVES | control-point curve, half circle, quarter circle, 90 degree arc (top); curve with arrow, corner (below). (the 4-click tangent curve is not in this file) |
| WAVES | the same five zigzag points with "long wavy" (left) and "wavy" (right) |
| DIMS | two short smooth curves, a horizontal line (perpendicular tool on empty space), a dimension reading 1.94 |
| PERP | a sloping line and a line at right angles to it |
| TEXT | two-line text, regular font: `REGULAR TEXT ABC abc 0123` / `second line` |
| LTYPE1..5 | one line (100,100)-(300,100): single, double, triple, dotted, dashed |
| COL_WHIT, BLUE, GREE, CYAN, RED, MAGE, AMBE | the same line with colour white, blue, green, cyan, red, magenta, amber (screen shows white) |
| COL_BACK | the same line after returning to white |
| FONT_SMA / REG / LAR | `Sample 123` in small, regular, large font |
| ED_BASE | one rectangle (200,100)-(300,150): compare with the ED_ files |
| ED_EN141 / ED_RE70 | that rectangle enlarged 141.4% / reduced 70.7% about its centre |
| ED_ROTZ / ED_ROTX | rotated about Z (tilted) / about X (flattened) |
| ED_MOVE | moved |
| ED_STYLE | changed to dotted with cHange style |
| ED_PASTE | triangle; the rectangle cut and pasted twice |
| ED_LAST | a triangle added, then removed with delete Last obj (so equals ED_BASE in content) |
| PART | the rectangle written with "Write from sel" (triangle not included) |
| BORDER | Config "border Lines" and "iNfo box" (sheet letter A) |
| LIBRARY | transistor, resistor, NAND gate from DRAW0.LBR |
| OBJNAME | the same, with the transistor named `PARTA` |
| EDTEXT0 / EDTEXT | `OLD TEXT` / the same text edited to `OLDER TEXT` |
| SIZE_B, SIZE_AP, SIZE_E | the ED_BASE rectangle on sheet B (17x11), A' (8.5x11), E (44x34; stored numbers are doubled) |
| TRYONE | a box and a line (save test); also `.PCX` (768x448, 1 bit) and `.TIF` (1664x1272, 1 bit) |
| SHAPES.PCX | PCX export of SHAPES |
| COLR | four single lines, top to bottom: red (colour 4), white (0), blue (1), cyan (3, got by picking Blue then Green) |
| COLR.PLT | HP-GL plot of COLR, plotter set to HP 7475A: pens SP5, SP1, SP2, SP4 (no picture: TurboDraw cannot read plots) |
| SYM1, SYM2 | the two symbol drawings for MYLIB: a small box plus a circle; a circle alone |
| MYLIB.LBR | symbol library built by TBSYMB from SYM1 and SYM2, icon menu (`opened/MYLIB.png` = its menu after load liBrary) |

## The film's drawing

Sheet A, view 1:1. Also written from the reopened drawing: `SLED.PCX`, `SLED.TIF` and `SLED.PLT` (the File > plOt
output, HP-GL, driver set for a 7475A on COM1). `opened/SLED.png` is `SLED.DRW` loaded again after a restart.

| file | contents |
|---|---|
| SLED | one side of a hand sled, quarter size: four lines and four half circles (rail, curled nose, shoe, rounded tail), three knee rectangles (one drawn, cut, pasted three times), a rope-hole circle, a seat board, three MECH.LBR wood screws rotated a quarter turn, dimensions reading `7-1/2`, `2.00` and `2.00`, title `HAND SLED - ONE SIDE` (large), `CUT TWO.  SCALE 1:4` and `ROPE HOLE` (regular), one arrow |
