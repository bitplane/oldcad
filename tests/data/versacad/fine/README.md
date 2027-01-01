# VersaCAD Design 5.3: finer test drawings (one kind of thing each)

Our own drawings, made on 1 January 2027 in VersaCAD Design 5.3 (Versacad Corporation, 1988) under DOSBox-X and saved
with Filer > Save. The plain first set is one folder up (`../README.md`); this one does not repeat it.

- Coordinates were typed in Absolute input mode: inches, X right, Y up (3D: Z up). Properties are the defaults unless said.
- `NAME.2D` / `NAME.3D` is the program's own file. Beside each: `NAME.DXF` (2D only; `dlink /d`), `NAME.IGS` (`ilink`,
  IGES 3.0) and `NAME.TWG` (`vlink /t`), written by the program's own translators from that file. The IGES headers name
  the source file and the emulator's date. The translated files were not read back.
- `pictures/NAME.png` is the file opened again with Filer > Get after restarting the program (800x600 screen; (0,0) is
  the lower left of the drawing area, 24 dots an inch). In 2D the message under the drawing names the file. All 94
  opened. B3LARGE's picture was taken after Camera > Full (the box is far outside the starting view).
- The program writes no user name or path into these files.
- `../../notes/tools/check-fine.py` compares every `.2D` and `.3D` here with the typed numbers; all agree.
- **One difference that is not the subject:** the 56 drawings made after `LEVOFF` kept its level mask (settings record
  3, byte 4 = 0xFA: level 2 off, "all levels" off) instead of 0xFF. None of them has an object on level 2. So a pair such
  as `BASE` / `ORIGIN` also differs there.

## Properties (all: line (1,1)-(5,3); each differs from BASE in one thing)

| file | what is in it | pair of | picture |
|---|---|---|---|
| `BASE.2D` | colour 1, level 1, pen 1, density 1, width 1, style 1, group "new", Z 0/0 |  | `pictures/BASE.png` |
| `COLOR2.2D` | colour 2 | `BASE` | `pictures/COLOR2.png` |
| `COLOR15.2D` | colour 15 (nearly black on screen) | `BASE` | `pictures/COLOR15.png` |
| `COLOR999.2D` | colour 999 | `BASE` | `pictures/COLOR999.png` |
| `STYLE2.2D` | line style 2 | `BASE` | `pictures/STYLE2.png` |
| `STYLE7.2D` | line style 7 (dots) | `BASE` | `pictures/STYLE7.png` |
| `STYLE63.2D` | line style 63, the highest | `BASE` | `pictures/STYLE63.png` |
| `WIDTH31.2D` | width 31, the most | `BASE` | `pictures/WIDTH31.png` |
| `DENS15.2D` | density 15, the most (looks the same) | `BASE` | `pictures/DENS15.png` |
| `PEN31.2D` | pen 31 (looks the same) | `BASE` | `pictures/PEN31.png` |
| `LEVEL250.2D` | level 250 (looks the same) | `BASE` | `pictures/LEVEL250.png` |
| `GRPNAME7.2D` | group name `ab-12_x` (looks the same) | `BASE` | `pictures/GRPNAME7.png` |
| `ZNEG.2D` | Z top -1, bottom -2.5 (looks the same) | `BASE` | `pictures/ZNEG.png` |
| `UPDPROPS.2D` | line (2,2)-(6,3) changed afterwards with Modify > Properties: style 2, width 5, level 3, pen 2, colour 3, group `upd` | `LINE2B` | `pictures/UPDPROPS.png` |

## Numbers, origin, levels

| file | what is in it | pair of | picture |
|---|---|---|---|
| `EMPTY.2D` | no objects |  | `pictures/EMPTY.png` |
| `NEGATIVE.2D` | line (-5,-3)-(5,3) | `BASE` | `pictures/NEGATIVE.png` |
| `FRACTION.2D` | line (1.0625,1.1)-(5.3333,3.14159) | `BASE` | `pictures/FRACTION.png` |
| `HUGE.2D` | line (1,1)-(1000000,500000) | `BASE` | `pictures/HUGE.png` |
| `TINY.2D` | line (1,1)-(1.0001,1.0001): one dot on screen | `BASE` | `pictures/TINY.png` |
| `ORIGIN.2D` | user origin set at (10,5) (F3), then (1,1)-(5,3) typed: stored from (11,6). The origin was cleared before saving | `BASE` | `pictures/ORIGIN.png` |
| `LEVELS2.2D` | lines (1,1)-(5,3) on level 1 and (1,3)-(5,5) on level 2 |  | `pictures/LEVELS2.png` |
| `LEVOFF.2D` | the same with level 2 switched off and All levels = No: the second line is stored but not shown | `LEVELS2` | `pictures/LEVOFF.png` |

## Objects

| file | what is in it | pair of | picture |
|---|---|---|---|
| `ARC0.2D` | arc, centre (8,8), counterclockwise from (10,6) to (10,10): across 0 degrees |  | `pictures/ARC0.png` |
| `ARC0CW.2D` | the same arc drawn the other way round: from (10,10) to (10,6) with Direction (same picture) | `ARC0` | `pictures/ARC0CW.png` |
| `RECTB.2D` | rectangle, corners (1,1) then (5,3) |  | `pictures/RECTB.png` |
| `RECTREV.2D` | corners (5,3) then (1,1): stored with negative width and height (same picture) | `RECTB` | `pictures/RECTREV.png` |
| `POLY3.2D` | 3-sided polygon, centre (8,8), radius point (10,8) |  | `pictures/POLY3.png` |
| `POLY180.2D` | 180-sided ("Other"), centre (8,8), radius point (12,8) |  | `pictures/POLY180.png` |
| `ELLB.2D` | ellipse, centre (8,8), minor end (8,12), major end (16,8) |  | `pictures/ELLB.png` |
| `BRKELL.2D` | that ellipse after Construct > Break > Two pnts (16,8), (8,12): the quarter 0-90 degrees is left, an elliptical arc | `ELLB` | `pictures/BRKELL.png` |
| `BEZIER2.2D` | one Bezier from (1,1) to (9,1); control points stored as (3,7) and (6.75,5.5) |  | `pictures/BEZIER2.png` |
| `SPLCLAMP.2D` | spline through (1,1), (3,4), (6,2), (9,5) with both ends Clamped (3 Bezier records) | `../SPLINE.2D` (ends In) | `pictures/SPLCLAMP.png` |
| `SPLCLOSE.2D` | spline through (3,3), (9,3), (9,9), (3,9), (3,3): closed, 4 records |  | `pictures/SPLCLOSE.png` |

## Text (0.25 x 0.25, font 1)

| file | what is in it | pair of | picture |
|---|---|---|---|
| `TEXTB.2D` | `Text abc` at (2,2) |  | `pictures/TEXTB.png` |
| `TEXT45.2D` | the same turned to 45 degrees with Modify > Properties | `TEXTB` | `pictures/TEXT45.png` |
| `TEXTPUNC.2D` | ``!"#$%&'()*+,-./:;<=>?@`` at (2,4) and `0123456789` at (2,2) |  | `pictures/TEXTPUNC.png` |
| `TEXTSYM.2D` | `a[b]c`, `d^e_f`, `g{h}i\|j~k` at (2,6), (2,5), (2,4). (A string with a backslash or backquote did not get entered: left out) |  | `pictures/TEXTSYM.png` |
| `TEXT29.2D` | 29 characters of `abcdefghij...` at (1,2): the longest held in one record |  | `pictures/TEXT29.png` |
| `TEXT30.2D` | 30 characters: spills into a second record | `TEXT29` | `pictures/TEXT30.png` |
| `TEXT31.2D` | 31 characters | `TEXT30` | `pictures/TEXT31.png` |
| `TEXT50.2D` | 50 characters | `TEXT30` | `pictures/TEXT50.png` |
| `TEXTLONG.2D` | 72 characters, the most the input line took (90 were typed) | `TEXT30` | `pictures/TEXTLONG.png` |
| `TEXT3.2D` | `AA` (2,8), `BBBBBB` (3,6), `CCCCCCCCCC` (4,4) |  | `pictures/TEXT3.png` |
| `TEXTJR.2D` | TEXT3 after Modify > Text > Justify > Right on x = 12: x becomes 11.375, 9.875, 8.375 | `TEXT3` | `pictures/TEXTJR.png` |
| `TEXTJC.2D` | Justify > Center on x = 12: x becomes 11.6875, 10.9375, 10.1875 | `TEXT3` | `pictures/TEXTJC.png` |

## Things done to an object

| file | what is in it | pair of | picture |
|---|---|---|---|
| `LINE2B.2D` | line (2,2)-(6,3), the base |  | `pictures/LINE2B.png` |
| `MOVELINE.2D` | Modify > Move to (10,10) | `LINE2B` | `pictures/MOVELINE.png` |
| `SWAPLINE.2D` | Move with Swap to (10,10): same place reversed, stored from (10,10) with d = (-4,-1) | `MOVELINE` | `pictures/SWAPLINE.png` |
| `ROTLINE.2D` | Modify > Rotate, handle to the typed point (2,6): now upright, length 4.1231; the angle field stays 0 | `LINE2B` | `pictures/ROTLINE.png` |
| `RECT2B.2D` | rectangle (2,4)-(6,6), the base |  | `pictures/RECT2B.png` |
| `ROTRECT.2D` | Rotate once by 90 degrees: the angle field holds it | `RECT2B` | `pictures/ROTRECT.png` |
| `SCLRECT.2D` | Scale, factor 2: 8 x 4 | `RECT2B` | `pictures/SCLRECT.png` |
| `ARCB.2D` | arc, centre (8,8), (11,8) to (8,11) |  | `pictures/ARCB.png` |
| `IMGARC.2D` | Modify > Image in the vertical line x = 10: angle pi, centre (12,8) | `ARCB` | `pictures/IMGARC.png` |
| `IMGRECT.2D` | rectangle mirrored the same way: angle pi, height -2 | `RECT2B` | `pictures/IMGRECT.png` |
| `DELLINE.2D` | LINE2B plus line (2,5)-(6,6), which was then deleted: only one record in the file | `LINE2B` | `pictures/DELLINE.png` |
| `EXPRECT.2D` | rectangle after Modify > Explode: 4 lines | `RECT2B` | `pictures/EXPRECT.png` |
| `ORDERLC.2D` | line (4,4)-(12,12) colour 2, then circle centre (8,8) r 3 colour 3 |  | `pictures/ORDERLC.png` |
| `ORDERCL.2D` | circle first, then the line | `ORDERLC` | `pictures/ORDERCL.png` |
| `COPY3.2D` | circle (2,2) r 1 and Modify > Copy > Repeat > One dir, total 3, step 5: centres x = 2, 7, 12 |  | `pictures/COPY3.png` |
| `SCENE.2D` | line (2,2)-(6,3), rectangle (2,4)-(6,6), arc centre (4,9) r 2 0-90 degrees, text `ABC` at (2,12) |  | `pictures/SCENE.png` |
| `WINSAVE.2D` | SCENE zoomed with Window > In to about (1,1)-(9,7) and that view saved as window `detail` (header gets an 8th record) | `SCENE` | `pictures/WINSAVE.png` |
| `MANY.2D` | 300 circles r 0.25 (Copy > Repeat > Two dir 20 x 15), centres x = 1 + 1.25 i, y = 1 + 1.25 j |  | `pictures/MANY.png` |

## Symbols (`MYLIB.2DL` symbol 1, a door: line up 3 and a quarter arc, placed at (8,8))

| file | what is in it | pair of | picture |
|---|---|---|---|
| `SYMBASE.2D` | plain |  | `pictures/SYMBASE.png` |
| `SYMUNEV.2D` | X factor 2, Y factor 0.5 | `SYMBASE` | `pictures/SYMUNEV.png` |
| `SYMROT45.2D` | rotated 45 degrees (Units rotation 45) | `SYMBASE` | `pictures/SYMROT45.png` |
| `SYMGLOB.2D` | Global on, current colour 3: the placed record carries the properties | `SYMBASE` | `pictures/SYMGLOB.png` |
| `SYMUNIT2.2D` | Units > Symbol scale 2 | `SYMBASE` | `pictures/SYMUNIT2.png` |
| `SYMEXPL.2D` | then Modify > Explode: a line and an arc, no symbol | `SYMBASE` | `pictures/SYMEXPL.png` |

## Hatching (hatch lines are ordinary lines with a set number)

| file | what is in it | pair of | picture |
|---|---|---|---|
| `HHOLES.2D` | rectangle (2,2)-(12,10) with circles r 1.5 at (5,6) and (9.5,6) as holes; spacing 0.5, 45 degrees: 38 lines |  | `pictures/HHOLES.png` |
| `HNEST.2D` | the rectangle with circles r 3 and r 1 at (7,6), one inside the other: hole and island, 42 lines | `HHOLES` | `pictures/HNEST.png` |
| `HCROSS.2D` | the rectangle, spacing 1 at 45 (set 1) and at 315 (set 2), 13 lines each |  | `pictures/HCROSS.png` |
| `HHEX.2D` | hexagon centre (8,8), radius point (13,8); spacing 1, angle 0: 9 lines |  | `pictures/HHEX.png` |
| `HSTYLE.2D` | the rectangle, spacing 1, angle 90, with line style 3 and colour 3 current: 11 lines |  | `pictures/HSTYLE.png` |

## Everything

| file | what is in it | pair of | picture |
|---|---|---|---|
| `ALL.2D` | hatched rectangle (22,2)-(27,6); `../DIMBASE.2D` merged in (dimension and its text); line (14,2)-(20,5); circle (17,10) r 2; ellipse centre (24,10); arc centre (4,12); hexagon (11,16); spline (14,14), (17,18), (20,14), (23,18); point (26,14); text `ALL TOGETHER` (14,20); symbol 1 at (2,17) |  | `pictures/ALL.png` |

## 3D

| file | what is in it | pair of | picture |
|---|---|---|---|
| `B3BASE.3D` | box (0,0,0)-(4,3,2), name `box`, group `new`, colour 1, level 1 |  | `pictures/B3BASE.png` |
| `B3NEG.3D` | box (-5,-4,-3)-(-1,-1,-1) | `B3BASE` | `pictures/B3NEG.png` |
| `B3FRAC.3D` | box (0.125,0.1,0)-(4.5,3.25,2.75) | `B3BASE` | `pictures/B3FRAC.png` |
| `B3LARGE.3D` | box (1000,1000,1000)-(1004,1003,1002) | `B3BASE` | `pictures/B3LARGE.png` |
| `B3LEVEL7.3D` | level 7 (same picture as B3BASE) | `B3BASE` | `pictures/B3LEVEL7.png` |
| `B3GROUP.3D` | group `walls` (same picture) | `B3BASE` | `pictures/B3GROUP.png` |
| `B3COLOR5.3D` | colour 5 | `B3BASE` | `pictures/B3COLOR5.png` |
| `B3TWO.3D` | B3BASE plus box (6,0,0)-(8,2,5) | `B3BASE` | `pictures/B3TWO.png` |
| `B3COPY.3D` | B3BASE and Modify > Copy of it to (6,0,0) | `B3BASE` | `pictures/B3COPY.png` |
| `B3DEL.3D` | B3TWO with the second box deleted (same picture as B3BASE): it is gone from the file's object list | `B3TWO` | `pictures/B3DEL.png` |
| `B3IMAGE.3D` | box (1,0,0)-(4,3,2) after Modify > Image in the YZ plane at x = 0: now x -4 to -1 |  | `pictures/B3IMAGE.png` |
| `B3VIEW.3D` | B3BASE looked at down Z (Camera > Eye > Z) and saved as window `plan` | `B3BASE` | `pictures/B3VIEW.png` |
| `EMPTY3D.3D` | no objects |  | `pictures/EMPTY3D.png` |
| `CYL3.3D` | whole cylinder, length 3, radius 2, base centre (0,0,0), 40 sides |  | `pictures/CYL3.png` |
| `FRUSTUM.3D` | the same with Radius on: radius1 2, radius2 0.5 | `CYL3` | `pictures/FRUSTUM.png` |
| `HALFCYL.3D` | half cylinder | `CYL3` | `pictures/HALFCYL.png` |
| `QUARTCYL.3D` | quarter cylinder | `CYL3` | `pictures/QUARTCYL.png` |
| `SPHERE8.3D` | sphere radius 2 at (0,0,0) with Sides 8 |  | `pictures/SPHERE8.png` |
| `SPHOCT.3D` | an eighth of a sphere, radius 2, 40 sides |  | `pictures/SPHOCT.png` |

## Not here

- Already one folder up: the other line properties, chains, circle and arc methods, points, fonts and text sizes, block
  text, multilines, fillet and the other Construct commands, dimensions of every kind, units and scales, group copies and
  isometric views, libraries, plot spool files, display list, macro, colour table, bill of materials, shade files, 2D
  exports from 3D and the object editor's `.3DO`.
- Not made: accented text (no way found to type it); a symbol inside a symbol and symbols with attributes (not tried;
  the bill of materials uses its own tables instead of attributes); surfaces with holes (the 3D polygon records have a
  hole field, but no command for it was found); freehand (spline Stream); freehand or solid fill (there is none).
- `MYLIB.2DL` (the library the symbol drawings used) is the same file as one folder up.
