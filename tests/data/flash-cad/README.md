# Test drawings, FLASH! CAD 1.8 (menu: Rel. 1.89), DIGITARCH (A. Durbe', D. Tommei, F. Farhat)

Made by us in the program, each from empty tables, units INCHA (a plain number is inches), default level, operator name the default `ARCHI`.
"Reopened" = loaded with LOAD FILES > NEW after a restart and shown with F1; "after save" = F1 overview straight after saving, not reopened.
The grey rectangle in pictures is the overview's view frame, not part of the drawing.

| file | contents | picture |
|---|---|---|
| LINE0010.DGB | one green horizontal line, 10 | after save |
| LINE0020.DGB | same, 20 long (pair with LINE0010) | after save |
| LINE10UP.DGB | one green vertical line, 10 (pair with LINE0010) | after save |
| LINE10RD.DGB | LINE0010 in red (colour 2) | after save |
| LINES002.DGB | three green lines forming a Z: two horizontals of 10 joined by a diagonal | reopened |
| BOX10X05.DGB | rectangle 10 x 5 drawn as four lines | reopened |
| ARC00005.DGB | full circle of radius 5 drawn with ARCS (clicks: centre, +5,0, then -5,+5); 25 segments | reopened |
| DXFBOX01.DXF | DXF export of BOX10X05 ("Keep the group (block) names? (Y/N)" answered N) | imported with LOAD > DXF (DXFBOX01.png); the left side is outside the overview |
| ELLIPSE1.DGB | one ellipse: centre, second point +4,+2 | reopened |
| POLYGON1.DGB | one hexagon: centre, corner 4 to the right | reopened |
| CURVE001.DGB | open parabolic curve through four points: start, +3,+3, +3,-3, +3,+3 | reopened |
| DASHLN01.DGB | one dashed line, 10 long (compare LINE0010, solid) | reopened |
| HATCH001.DGB | 8 x 6 rectangle with HATCH CC, default angle and spacing | reopened |
| GRID0001.DGB | GRID: cell 2 x 1, far corner +8,+4 from the cell's corner | reopened |
| TEXTSZ01.DGB | text ABC, size 1 high x 0.6875 wide, default font FONT27 | reopened |
| TEXTSZ02.DGB | text ABC, size 2 high x 1.375 wide (pair with TEXTSZ01) | reopened |
| ROOM0001.DGB | 20 x 12 rectangle, circle of radius 3 at its centre (both one group), text ROOM1 1 high below the circle; description `plate` | reopened |
| ROOM0002.DGB | ROOM0001 plus one offset dimension under the plate, reading 1'-8 5/8" (pair with ROOM0001) | reopened |
| ROOM0002.DXF | DXF export of ROOM0002; block names question answered N | imported with LOAD > DXF (ROOM0002-dxf.png); edges partly outside the overview |
| ROOM0004.DGB | ROOM0001 drawing with its offset dimension reading 1'-8'' (pair with ROOM0001 and with ROOM0002) | reopened |
| PLATE001.DGB | the guide's worked drawing: 20 x 12 plate and radius 3 circle (one group), ROOM1 1 high, offset dimension 1'-8''; description `plate` | reopened |
| PLOT0001.PLT | PLOTTER > HPGL > FILE, scale 1:100: PLATE001 with an extra 8 x 4 rectangle to its right | PLOT0001.png is drawn from the file's pen moves; the program's LOAD > HPGL refused it |
| RECT0001.DGB | one 8 x 4 rectangle, level 11 (the default), no description | reopened |
| FILT0001.DGB | RECT0001 with its top right corner filleted, radius 1 (pair with RECT0001) | reopened |
| GCPY0001.DGB | FILT0001's group plus one copy of it (COPY SNG) straight below (pair with FILT0001) | reopened |
| BLCK0001.DGB | the 8 x 4 rectangle as a 3D block (height 31.25, EXTRU) and one view point, height 8, rotation 45, below it | reopened |
| LEVL0001.DGB | RECT0001 moved to level 2 (pair with RECT0001) | reopened |
| LEVL0002.DGB | LEVL0001 plus a 4 x 2 rectangle inside it, also on level 2 | reopened |
| LEVL0003.DGB | the same with the 4 x 2 rectangle on level 11: two levels (pair with LEVL0002) | reopened |

All sizes are inches. ARC00005 radius 5, BOX10X05 10 x 5 etc. above are inches too.

## NINETY.DGB (from the film)
A birthday cake, saved in the film and loaded again after a restart. Inches, drawn from the keyboard. Three 3D blocks
from 12-sided polygons (radius 8, 6, 4; colours 6, 5, 1; bases 0, 4, 8; height 4 each), nine hexagonal candles by
radial copy (colour 2, base 12, height 3), nine four-sided flames (colour 3, base 15, height 1), four hexagonal cherries
(colour 2, base 4, height 1; one block and three group copies at 90 degrees), a set-off dimension `1'-4''` and the
text `NINETY` (size 3 x 2). `NINETY.DXF` is the same drawing exported after the take, loaded afresh and saved with SAVE FILES > DXF (group names
kept). `NINETY.png` is the overview
(F1) and `NINETY-3d.png` the perspective view (F2), both after loading.
