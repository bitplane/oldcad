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
