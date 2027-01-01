# Finer test drawings: Design Your Own Home: Architecture 2.5 (Apple IIGS)

The program was written by Rodger Smith and published by Abracadata, Ltd. Every file here was made by us in it,
under MAME (apple2gs), on 1 January 2027, and saved by the program. Each drawing was opened again after a restart:
`pictures/NAME.png` is that reopened view (title bar = file name). `NAME#C5C000` = ProDOS file NAME, type $C5,
auxiliary type $C000. ProDOS names allow no hyphen, so names use full stops.

Numbers are stored drawing pixels, (v,h) = down, across. At 1/4" = 1', feet-inches (the default), 1 ft is about
9.9 px across and 7.85 down (dimension labels: 80 px across = 8'1'', 70 px down = 8'11''). Stored boxes of filled
shapes include the pen, so a rectangle dragged (30,20)-(70,100) is stored 30,20,71,101. Start values unless said:
first pen width, white fill, 1 x 1 page, 1' grid not shown.

| file | what is in it (typed) | pair with: what differs | records as read (first two) |
|---|---|---|---|
| LINE | one black line, typed (v30,h20)-(v30,h100), 1st pen width | base | 1: line 30,20,30,100 |
| LINE.MOVED | the line at v50 | LINE: position | 1: line 50,20,50,100 |
| LINE.DIAG | line (30,20)-(70,100) | LINE: direction | 1: line 30,20,70,100 |
| LINE.W3 | third pen width (3) | LINE: width | 1: line 30,20,30,100 |
| LINE.W5 | fifth pen width (5) | LINE: width | 1: line 30,20,30,100 |
| LINE.RED | the line selected, then red (colour 7) | LINE: colour (fill and pen both 7) | 1: line 30,20,30,100 |
| WALL | wall tool (double line), third width, (30,20)-(30,100) | LINE: tool | 1: wall 30,20,30,100 |
| WALL.W5 | fifth width | WALL: width | 1: wall 30,20,30,100 |
| WALL.CORNER | two walls meeting at (30,100), the second down to (80,100) | WALL: second wall | 2: wall 30,100,80,100; wall 30,20,30,100 |
| RECT | rectangle dragged (30,20)-(70,100), white fill, black outline | base | 1: rectangle 30,20,71,101 |
| RECT.RED | drawn with red chosen | RECT: fill colour | 1: rectangle 30,20,71,101 |
| RECT.BRICK | first pattern of the pattern row (brick) | RECT: fill pattern | 1: rectangle 30,20,71,101 |
| RECT.PAT4 | fifth pattern (diagonal lines) | RECT.BRICK: pattern | 1: rectangle 30,20,71,101 |
| RECT.EDITPAT | the brick pattern after three of its pixels were set to blue in Options > Patterns | RECT.BRICK: edited pattern | 1: rectangle 30,20,71,101 |
| RECT.TRN | selected, then Trn (transparent) | RECT: fill not painted | 1: rectangle 30,20,71,101 |
| RECT.W5 | fifth pen width | RECT: width | 1: rectangle 30,20,75,105 |
| RRECT | rounded rectangle over the same two points | RECT: tool | 1: rounded rectangle 30,20,71,101 |
| OVAL | oval over the same two points | RECT: tool | 1: oval 30,20,71,101 |
| CIRCLE | oval dragged (30,20)-(64,60), round on screen | OVAL: box | 1: oval 30,20,65,61 |
| ARC | arc dragged from (30,20) to (70,100) | base | 1: arc 30,20,70,100 |
| ARC.REV | dragged from (70,100) to (30,20) | ARC: direction | 1: arc 30,20,70,100 |
| ARC.UP | dragged from (70,20) to (30,100) | ARC: direction | 1: arc 30,20,70,100 |
| ARC.DOWN | dragged from (30,100) to (70,20) | ARC: direction | 1: arc 30,20,70,100 |
| POLY | polygon clicked at (v,h) (40,20) (20,60) (35,110) (80,90) (75,30) | - | 1: polygon 20,20,81,111 |
| FREE | free-hand shape through about (40,30) (25,50) (30,80) (55,100) (80,75) (70,45) | - | 1: freehand 25,30,81,101 |
| STUD | stud tool dragged (40,20)-(40,100): 12" on centre, board 2 x 4 inch x 8 ft, orientation 1, white | base | 1: stud run 40,20,42,101 |
| STUD.BLACK | drawn with black chosen (hardly differs on screen: the studs are 2 px high) | STUD: fill | 1: stud run 40,20,42,101 |
| STUD.16 | 16" on centre (Options > Stud Tool) | STUD: spacing | 1: stud run 40,20,42,101 |
| DIM | dimension dragged (50,20)-(50,100), label 8'1'' | base | 1: dimension 50,20,50,100 |
| DIM.LONG | to h140, label 12'1'' | DIM: length | 1: dimension 50,20,50,140 |
| DIM.V | vertical, (20,50)-(90,50), label 8'11'' | DIM: direction | 1: dimension 20,50,90,50 |
| DIM.CM | scale set to metric (1:50), then a dimension dragged (50,20)-(50,100): label 253.1 cm | DIM: units | 1: dimension 50,15,50,95 |
| TEXT | "room a", Shaston 8, black, clicked at (40,30) | base | 1: text 40,25,50,79 |
| TEXT.B | "room b" | TEXT: one letter | 1: text 40,25,50,79 |
| TEXT.RED | red | TEXT: colour | 1: text 40,25,50,79 |
| TEXT.BOLD | Bold | TEXT: style | 1: text 40,25,50,85 |
| TEXT.ITAL | Italic | TEXT: style | 1: text 40,25,50,79 |
| TEXT.UNDER | Underline (stored; Shaston draws no line on screen, so the picture looks like TEXT) | TEXT: style | 1: text 40,25,50,79 |
| TEXT.16 | size 16 | TEXT: size | 1: text 40,25,59,123 |
| TEXT.TIMES | Times 8 | TEXT: font | 1: text 40,25,52,60 |
| TEXT.TWO | "line one", Return, "line two": two text records | TEXT: lines | 2: text 50,25,60,94; text 40,25,50,93 |
| TEXT.LONG | "the quick brown fox jumps over the lazy dog 0123456789" typed from h5; stored as two records, cut after 38 characters | TEXT: length | 2: text 40,274,50,404; text 40,0,50,283 |
| DOOR | Objects > Doors, the quarter-circle swing door (third row, first), left where it appears: the middle of the window | base | 2: line 71,143,47,143; arc 47,113,71,143 |
| DOOR.FLIPH | then Adjust > Flip Horizontal | DOOR | 2: line 71,114,47,114; arc 47,114,71,144 |
| DOOR.FLIPV | then Flip Vertical | DOOR | 2: line 48,143,72,143; arc 48,113,72,143 |
| DOOR.ROTR | then Rotate Right | DOOR | 2: line 71,113,71,143; arc 47,113,71,143 |
| DOOR.ROTL | then Rotate Left | DOOR | 2: line 47,143,47,113; arc 47,113,71,143 |
| DOOR.RED | then red | DOOR: colour | 2: line 71,143,47,143; arc 47,113,71,143 |
| DOOR.UNGRP | then Edit > UnGroup: a line and an arc | DOOR: group | 2: line 71,143,47,143; arc 47,113,71,143 |
| DOOR.TWICE | the door dragged to about h50, then a second one | DOOR: placed twice | 4: line 71,143,47,143; arc 47,113,71,143 |
| WINDOW | Objects > Windows, second of the first row | - | 2: line 44,127,74,127; rectangle 44,107,76,149 |
| STAIRS | Objects > Stairs, first | - | 10: line 47,112,70,112; line 47,122,70,122 |
| BATH | Objects > Bath, bathtub (second row, first) | - | 3: rectangle 58,109,61,116; rounded rectangle 50,112,70,144 |
| ELEC | Objects > Electrical, second row, first | - | 2: polygon 51,119,65,137; oval 51,117,68,139 |
| OTHER | Objects > Other, second row, first | - | 4: oval 51,117,56,140; rounded rectangle 48,129,52,135 |
| OTHER.MORE | Objects > Other, More, the one symbol there | - | 2: rectangle 46,123,74,134; rectangle 44,121,76,136 |
| KEY.A | the letter a typed with no text tool: a long bathtub appears | - | 3: rectangle 59,104,61,109; rounded rectangle 54,105,66,150 |
| TWO | red rectangle (30,20)-(70,80), then blue (50,60)-(90,120) | base | 2: rectangle 50,60,91,121; rectangle 30,20,71,81 |
| TWO.BACK | blue one selected, Move To Bottom | TWO: drawing order | 2: rectangle 30,20,71,81; rectangle 50,60,91,121 |
| TWO.GRP | Select All, Group | TWO: group | 2: rectangle 50,60,91,121; rectangle 30,20,71,81 |
| TWO.LOCK | red one locked | TWO: lock | 2: rectangle 50,60,91,121; rectangle 30,20,71,81 |
| TWO.CLEAR | blue one Cleared: its record is gone | TWO: deletion | 1: rectangle 30,20,71,81 |
| TWO.PASTE | blue one copied and pasted: the copy lands in the middle of the window | TWO: third object | 3: rectangle 39,98,80,159; rectangle 50,60,91,121 |
| TWO.SWAP | Swap of the red and blue swatches: records unchanged, palette words 4 and 7 exchanged | TWO: palette only | 2: rectangle 50,60,91,121; rectangle 30,20,71,81 |
| OBJ.SOURCE | red rectangle and blue oval, grouped (this group was saved as a custom object) | - | 2: oval 30,70,61,111; rectangle 30,20,61,61 |
| OBJ.PLACED | that custom object placed in a new drawing from Objects > Custom | OBJ.SOURCE: position | 2: oval 44,133,75,174; rectangle 44,83,75,124 |
| SCALE18 | RECT, then Scale 1/8" = 1' with Rescale Objects off | RECT: scale words only | 1: rectangle 30,20,71,101 |
| SCALE18.R | the same with Rescale Objects on: coordinates halved | SCALE18: rescaled | 1: rectangle 15,10,36,50 |
| SCALE1 | RECT, then 1" = 1' | RECT: scale | 1: rectangle 30,20,71,101 |
| METRIC | RECT, then Metric (scale code 11, 1:1) | RECT: units | 1: rectangle 30,20,71,101 |
| GRID | RECT, then Grid 1', Show Grid | RECT: grid shown | 1: rectangle 30,20,71,101 |
| GRID2 | RECT, then Grid 2', Show Grid | GRID: spacing | 1: rectangle 30,20,71,101 |
| PAGES | RECT, then Drawing Size 3 wide x 2 high | RECT: pages | 1: rectangle 30,20,71,101 |
| FAR | Drawing Size 8 x 8, scrolled to the far corner, one rectangle (large numbers; the picture is scrolled there too) | - | 1: rectangle 2716,2333,2757,2414 |
| ROTR.EDGE | line (4,2)-(4,62) by the top edge, then Rotate Right: negative v | - | 1: line -20,32,28,32 |
| HOUSE | five walls (fourth width), swing door, window, bathtub, stairs, a dimension, "kitchen", "bath", an oval, a brick rectangle | - | 27: rectangle 62,100,89,123; oval 55,45,71,76 |
| MANY | 208 rectangles, 16 columns 15 apart and 13 rows 8 apart, from (5,10), each dragged 6 x 10 | - | 208: rectangle 101,235,108,246; rectangle 101,220,108,231 |

## The other files the program writes

| file | what | picture |
|---|---|---|
| MYOBJS#C5C002 | Objects > Save To Disk: one custom object, the group of OBJ.SOURCE (2 records, no header). Loaded again after a restart and placed | MYOBJS.png |
| MYPATS#C5C005 | Options > Patterns > Save: 48 patterns of 32 bytes, the program's set with three blue pixels in the first. Loaded again after a restart | MYPATS.png |
| PAINT.RECT.1#C10000 | File > Save Paint Files of RECT.EDITPAT (name typed: Paint.Rect; the program added .1): a 32,768-byte super hi-res screen, 320 mode. The program was not asked to open it | PAINT.RECT.1.png (converted by `notes/tools/shr.py`, not a screenshot) |
| ARCH.CLIPBOARD#C5C003 | the clipboard file after the Copy of TWO.PASTE: 1 record, the blue rectangle | none |

## What is not here, and why

- **An empty drawing:** Save, Save As and Close are dim while a drawing has no object, even after clearing all.
- **DXF, plot or text export:** the program has none.
- **Accented letters:** Option-E then E typed "caf" and no e-acute.
- **Arrange Text, Scan, Overlay, printing, Mix / Blend / Dupe of colours** (a Mix and Blend pair is in `../drawings`),
  the house libraries (the maker's own drawings).

## How they were checked

`python3 notes/tools/verify.py testdata/fine` compares what the reader (`notes/tools/arch.py`) finds with the typed
numbers: 142 checks, none differ, and every file ends exactly on a record. How sure each field is: `notes/format.md`.

Four files of the first set in `../drawings` (ARC1, DIM1, RRECT1, WALL1) had been cut at 512 bytes by our extracting
script (GS/OS stores a file whose second block is all zeros as a sparse file). Their missing zeros were put back on
1 January 2027.
