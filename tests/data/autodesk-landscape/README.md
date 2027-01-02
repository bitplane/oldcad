# Test drawings, Autodesk Home Series Landscape R2 (GCADD 6.1.1)

Made by us in the program. Each `NAME.GCD` with its `NAME.DXF` (DXF Save, AutoCAD R11/R12), `DRAW01.DWG` from ACAD
Save (AC1009). `pictures/NAME.png`: the GCD loaded again after a restart (Load, Refresh, view all). Units: inches
inside the file; the program shows feet and inches. Points clicked by mouse are not round numbers; typed ones are.

| File | Contents |
|---|---|
| DRAW01 | One each, DRAW menu: solid line (10'), rectangle, circle (radius 4'), arc; dashed line (10'), contour (3 segments, green, line type 127), dashed rectangle (10' x 6'), dashed circle (radius 4'), dashed arc. Dashed = line type 44. 17 entities. |
| TEXT01 | Text lines: "SMALL 12 inchEDITED" (12", made as "SMALL 12 inch" and then changed with Edit Text), "MEDIUM 24 inch", "LARGE 48 inch", "U-Pick 6 inch"; at 24": "PROFESSIONAL font" (ROMANC), "BOLD font" (HELVET), "HAND WRITE font" (ARCHITEK, overlaps the large line), "ROT 90", "ROT 45". Others are Hand Write, 0 degrees. |
| DIM01 | A rectangle, a vertical line, a slanted line; horizontal, vertical and aligned dimensions (23' 6 3/8", 14' 5 1/2", 20' 8 7/8"), an area label "340 sq ft", a Point/Note "PATIO". |
| PLAN01 | A 30' x 20' rectangle of walls with plan symbols: 36" swing door D36, 16' garage door G16, 48" window W48, 72" sliding door S72 (the doors break the wall lines). |
| SHOP02 | The 21 trees of SYM02 plus the program's Shop List as text in the drawing (9 plan-view trees listed). |
| SURF01 | Six equal rectangles, each filled from SURFACES: top Earth, Grass, Concrete; bottom Bricks, 2x4 Deck, 2x6 Deck. The fills are hatch blocks HCH1...HCH6. |
| SIDE01 | One rectangle filled with SIDING Brick (chosen through Preview). |
| EDIT01 | Results of the CHANGE menu: a rectangle minus one side (that side moved away with Move Objct), a line copied 3 times at equal steps, a rectangle turned 45 degrees and its Area Copy, a line with a hole (Break) whose right piece was then stretched into a slant, a circle enlarged 2x (Chnge Size), two lines joined with Trim/Extnd. |
| STYLE01 / STYLE02 | A pair: 48" elevation window (WS48E) and 36" elevation door (DW36E) on one insertion point. In STYLE02, CHNG STYLE > Window > Double Hung Divided was applied; nothing else differs in how they were made (both also hold a short L of wall line, lower right). Both also hold a short L of wall line at the lower right. |
| SIZE01 | Deciduous tree A (DEC1) twice: default 5' (scale 1) and 20' picked from the size menu (scale 4). |

## SYM01-SYM08: every symbol on the menus (120), block name and screen place (640x480 pixels of the drawing view)
Items are in menu order, left to right then down. Big games and pools overlap.

**SYM01** (32): D30 D36 D42 DW30E DW36E DW42E S36 S48 S60 S72 S36E S48E S60E S72E G8 G10 G16 GP8E GP10E GP16E W24 W36 W48 W60 W72 W84 WS24E WS36E WS48E WS60E WS72E WS84E

**SYM02** (21): DEC1 DEC2 DEC3 DEC4 DHEDGE GCOVER DEC1E DEC2E DEC3E DEC4E EVG1 EVG2 EVG3 EVG4 PALM EHEDGE EVG1E EVG2E EVG3E EVG4E PALME

**SYM03** (12): DSHRUB1 DSHRUB2 DSHRUB3 ESHRUB1 ESHRUB2 ESHRUB3 DSHRUBE1 DSHRUBE2 DSHRUBE3 ESHRUBE1 ESHRUBE2 ESHRUBE3

**SYM04** (10): SP360 SP270 SP240 SP180 SP120 SP90 SQUARE CNTRSTRP ENDSTRP SIDESTRP

**SYM05** (13): FENCE1 FENCE RRTIE1 RRTIE BWALL1 RSTONE HSTONE FSTONE HOSEBIB NORTH WIND SUNRISE SUNSET

**SYM06** (12): CHAIR LOUNGE PICNIC UMBRELLA SPA GAZEBO GRILL GLIGHT CAR RPOOL OPOOL KPOOL

**SYM07** (11): BADMIN BBALL BBHOOP DECKTEN HORSE SHUFFLE SWING TENNIS1 TENNIS2 TBALL VBALL

**SYM08** (9): SHEDFP SHEDFF SHEDFS SHEDGP SHEDGF SHEDGS SHEDGMP SHEDGMF SHEDGMS

SYM01 also has the wall lines the doors and windows sit in.

## SUNDECK (the film's drawing)

`SUNDECK.GCD` as saved in the film, with `SUNDECK.DXF` (DXF Save) and `SUNDECK.DWG` (ACAD Save) of the same drawing
loaded again; `pictures/SUNDECK.png` is the GCD loaded after leaving the program and starting it again.
Plan: house 18' x 20' (DRAW Rectangle, typed), 36" plan swing door (flipped to swing in) in its east wall, 48" plan
window in its north wall, a 12' x 12' deck (three solid lines and a 2 X 6 Deck surface), two 9' fence symbols end to
end, three 3' evergreen shrubs (Evg a), a lawn chair, Sunrise and North Arow, a road as two solid lines, one horizontal
dimension deck to fence (6' 11 9/16", Medium). Elevation below: wall 20' x 9' and roof 22' x 5' (typed rectangles),
36" elevation door, 48" elevation window, Wood Shake on the roof, Wood 1 on the wall with the door and window left
out of the boundary, two 3' elevation shrubs, a dashed line for the top of a fence. Medium text: ROAD, SUN DECK,
FROM THE ROAD, TOP OF FENCE.

Every drawing here also has `NAME.DWG` (ACAD Save, AC1009), saved after loading the GCD again (added 1 January 2027 by
the later drawing run, which also exported `PLAN01.DXF` again: the first one was a copy of `SYM01.DXF`). The DWGs were
not opened in another program; each holds the coordinates of its DXF's top-level lines and placements. One-of-each
drawings: `fine/`.
