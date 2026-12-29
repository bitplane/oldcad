# TurboDraw: finer test drawings (made by us in TurboDraw, Daytron Electronics Inc., DOS, 29 Dec 2026)

63 `.DRW` files. `opened/NAME.png` = the file loaded again after a restart, in EGA on an A sheet (menu column cropped).
Saved again from that load, every record matched (see `../../notes/format.md`, Additions). EGA, A sheet, view 1:1,
white single lines unless said. "(x,y)" = the pixel clicked in the 640x350 EGA screen; stored x = (px-64)*5.5625,
y = (py-1)*7.14 units of 1/400 inch. The program writes only .DRW for drawings (PCX, TIF, HP-GL samples are in `..`).
Unused record bytes hold leftover program memory.

| files | contents |
|---|---|
| SZ_C, SZ_D, SZ_W, SZ_W2, SZ_W3, SZ_W4 | rectangle (200,100)-(300,150) on sheets C, D, W, W2, W3, W4 (old ED_BASE is the A one) |
| SZ_BP, SZ_CP, SZ_DP, SZ_EP, SZ_WP, SZ_W2P, SZ_W3P, SZ_W4P | the same on B', C', D', E', W', W2', W3', W4'. SZ_EP is shown at half scale by the program, so its numbers are twice the others |
| VW_11, VW_HALF, VW_X2 | one rectangle saved at view 1:1, 1/2, X2 (identical) |
| VW_HALFD, VW_X2D | the rectangle clicked at the same pixels while at view 1/2, X2 |
| CGA_BOX, CGA_CIRC | saved by the CGA driver (640x200): rectangle at window pixels (200,100)-(300,150), y doubled in the window; circle centre (320,200), radius to (384,200) |
| MGC_BOX, MGC_CIRC | saved by the Hercules driver (720x348): rectangle, pointer at (200,100)-(300,150); circle (320,100) to (384,100) |
| RS_CGA, RS_MGC | CGA_BOX and MGC_BOX loaded under EGA and saved: same records, EGA header |
| HC_T, HC_B, HC_L, HC_R | half circle tool: (200,150)>(300,150); (300,150)>(200,150); (250,200)>(250,100); (250,100)>(250,200) |
| HC_DIAG | half circle (200,100)>(300,170) |
| QC_UL, QC_UR, QC_LR, QC_LL | quarter circle tool, four quadrants: (200,150)>(250,115)>(300,150)>(250,185)>(200,150) |
| QC_REV | quarter circle (250,115)>(200,150): QC_UL with the ends swapped |
| QC_BIG | quarter circle (150,300)>(500,80), unequal width and height |
| ARC_90, ARC_180, ARC_270, ARC_45 | arc tool, centre (250,150), start (300,150), end (250,185), (200,150), (250,115), (285,175) |
| ARC_A30, A60, A90, A120, A180, A270 | arc tool, centre (350,180), start (450,180), end (437,219), (400,247), (350,258), (300,247), (250,180), (350,102) |
| ARC_FAR | as ARC_A90 but end clicked at (350,320), well off the circle |
| CV_UP, CV_DN, CV_FLAT | three-click "curve": (200,200)(250,120)(300,200); (200,120)(250,200)(300,120); (150,200)(350,160)(500,200) |
| TANG | curve with two tangents: (200,200)(200,120)(350,120)(350,200) |
| ELBOW | rounded corner: (200,100), corner (200,200), (300,200) |
| CARROW | curve with arrow head: (200,200)(250,120)(350,200) |
| HOP | one "hop" symbol at (300,150) |
| COL7 | line (200,100)-(300,100) with Blue, Green, Red picked in turn (colour 7) |
| ST_CIRC | dotted circle, centre (300,180), radius to (364,180) |
| ST_CURVE | the CV_UP curve in red, dashed |
| ST_ARC | half circle (200,150)>(300,150) in blue, triple |
| TXT7, TXT8, TXT9, TXT20 | text at (200,100): the first 7, 8, 9, 20 letters of the alphabet |
| LIB_ALL | each of the 51 symbols of the program's DRAW0.LBR once, in library order, 9 to a row (some overlap): the only file with record types 3 and, apart from arrows in the old library files, 8 |
