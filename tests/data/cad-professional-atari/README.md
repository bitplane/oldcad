# Test drawings made in CAD project 1.3 demo (Atari ST; D. Schwarzstein Software, 1987; Dieter Schwarzstein, Arne Schween, Claus Seyfarth)

All ours, 29 December 2026. `.CAD` is the only format the demo writes (no export; plotting and printing are disabled). Sheet A4
landscape (`Quer`), mm, scale 1:1, quadrant 1; origin top left, y down. Saved with the file manager's `SICHERN ALS:`.
The first 26 were made by `../notes/tools/make.py`; TXT10, TXT12, TXTN, PORTRAIT and SCRN by hand-driven steps (all sheet A4
landscape except PORTRAIT and SCRN).

**All files were opened again in a freshly started program**; `NAME.reopened.png` is the screen after that (the first 16 on
29 December, several per run, emptying the area with `ENTFERNEN:` between them). The icon columns hide the leftmost 25 pixels
(about 26 mm) of the sheet, so lines starting at x=20 begin under them.

| File | Contents (mm) |
|---|---|
| LINE1 | one line (20,30)-(80,30) |
| LINE2 | one line (20,30)-(80,60): pair with LINE1, the end's y differs |
| LINEARR | the line of LINE1 with the arrow icon (bottom, x=453) switched on: compare the bytes with LINE1 |
| RECT1 | rectangle (20,30)-(80,60), dialog |
| ROUND1 | rounded rectangle, dragged, box (105,105)-(210,168) |
| CIRCLE1 | circle, centre (50,50), diameter 40 |
| ARC1 | pair with CIRCLE1: start 0, end 90 degrees, `Radiusstrahlen: JA` |
| ARC3 | `KREISBOGEN durch 3 Punkte` dialog, points (20,50) (50,20) (80,50): stored as a full circle, centre (50,50), radius 30 |
| NGON6 | regular hexagon, centre (50,50), circumscribed diameter 40, first corner 0 degrees (a group with a centre cross) |
| POINT1 | one point at (50,50) |
| MARKER1 | one marker; the file holds no record (markers are not saved) |
| POLY1 | open polygon, clicked at (63,63) (168,63) (168,147) (105,189) |
| FREE1 | freehand line dragged through about (63,105) (105,63) (158,147) (210,105) |
| AUTO1 | `AUTO-FREIHANDLINIE` through (63,105) (105,63) (158,147) (210,105) |
| PAIR1 | two lines, (20,30)-(80,30) and (20,50)-(80,50) |
| GROUP1 | pair with PAIR1: the same two lines grouped |
| LINEB | one solid line (60,40)-(140,40): base for the next three |
| LINEDOT | LINEB with the third line icon (dotted) |
| LINEDASH | LINEB with the second line icon (dashed) |
| LINEW4 | LINEB with pen `Nr.4` (thicker); a brick pattern was still preset, so the first attribute word differs too |
| RECTB | rectangle (60,60)-(120,100), dialog: base for the next three |
| RECTBRCK | RECTB with the brick pattern (4th row, 5th column of the pattern box) |
| RECTBLK | RECTB filled black |
| RECTNOL | RECTB with `No Line`: nothing to see, white fill and no outline, so its picture is blank and does not by itself prove the load |
| TEXT1 | the text `ABC`, default size and style |
| TEXTMIX | the text `ABC` three times below each other, all default (meant as a size/style pair; those clicks did not take) |
| TXT10 | `ABC`, size 10, typed in the overview at screen dot (100,100): stored at (253.5,167.25) |
| TXT12 | pair with TXT10: the same with size button `12` pressed first |
| TXTN | pair with TXT10: the same click in the normal view (`NORMALANSICHT`): stored at (37.5,32.25), where it was typed |
| PORTRAIT | sheet A4 **`Hoch`** (portrait): rectangle (40,40)-(160,100), circle centre (100,70) diameter 40, text `PLATE` size 10 below, normal view |
| SCRN | `screen FILE` of a view enlarged by frame, showing a line (40,100)-(140,100) and its perpendicular from (60,60): A5 landscape, one group record of type 300 with box (0,0)-(210,131.25), the two lines scaled inside. Open it with sheet `A 5` `Quer` |

Reopened pictures: TXT10 and TXT12 are overview screens (the text is small), TXTN and PORTRAIT normal view, SCRN overview.

Notes: ARC1 shows no radius rays although `Radiusstrahlen: JA`. LINEARR shows no arrow head. Text is stored as if typed in the
normal view, so text typed in the overview (TEXT1, TEXTMIX, TXT10, TXT12) moves at the next redraw. TEXTMIX is not a size pair.

## FERRY (the drawing of the film, 30 December 2026)

Sheet A4 `Quer`, unit **Inch**, scale 1 : 12 (one inch on the sheet is one foot), normal view. 2252 bytes, 60 records, saved with
the `SAVE` icon. A marker for a ferry landing: two views of a brick pier 16 x 40 in with an 18 x 2 in cap. Typed rectangles (paper
inches, x right, y down): piers (18,20)-(34,60) and (62,20)-(78,60), large brick; caps (17,18)-(35,20) and (61,18)-(79,20), speckled;
stone tablet from the side (24,4)-(28,18) and its lower half from the front (64,11)-(76,18), white; its rounded top, an arc with
centre (70,11), diameter 12, 0 to 180 degrees (`Radiusstrahlen: JA`). A dragged line across the side view at y=11. Dragged, filled
black: the plate (front, about (65,11.5)-(75,16.5); its edge from the side, x 28 to 28.7) and two bolt heads at x 28.7 to 29.9. The
ground, dragged, earth pattern, (8,60)-(100,63). A line at y=14 from x=31 to 51, a line with arrow heads at x=48 from y=60 to 14,
and the texts `46 IN.`, `FERRY LANDING`, `1 IN. = 1 FT.`. Dragged points fall on whole screen dots (5.64 per inch).
`FERRY.reopened.png` is the screen after opening it in a freshly started program with the same sheet settings.

## Opened and saved again: `written/`

oldcad wrote these, and the program opened them and saved them under another name. `written/screen/` has its normal view of each.
What it saved is the same, byte for byte, except one bit in three records of MADE that changes nothing to see.

| File | Contents |
|---|---|
| MADE | One of each thing that a writer can say. Left to right from the top, in mm from the lower left: the line styles from (20,195) to (70,195), 4 apart. Lines 3, 5, 9 and 15 dots wide. Two lines with arrows. An arc with an arrow, a circle with centre (200,185) and radius 8, an ellipse and part of one. A zigzag pattern with a see-through one over it, black with white over it, a triangle with a grid, a black box with a hole, a circle with dots. Texts: plain with umlauts, underlined, slanted, a long word, small, two that go up, white on black |
| WHITE | A white line (30,30)-(200,150) and a white text on black paper in the drawing that it came from. Black on white here |
| FERRY2 | FERRY with its text FERRY LANDING changed to FERRY CHANGED and a line more, outside the picture |
| GARTEN | `../student-cad2/garten.zei` from STudent-CAD2 |
