# Free_Dee test drawings
Program: Free_Dee, by Matthew Carey, 1989 (Atari ST). Made in the program by us (Hatari, EmuTOS 1.4, mono).
Each name has `NAME.ASC` (text), `NAME.DEE` (binary, same model) and `pictures/NAME.png` (the .DEE opened after a restart).
Coordinates below are (X, height, depth), as the program's position box names them; files store X, depth, height.
"c(140,70,70)" is the rotation centre used. PITCH.DEE and ROLL.DEE were saved under mistyped names (PTCH, RLL) and renamed.

| Name | Points | Contents | Picture view |
|---|---|---|---|
| LINE | 2 | one line (100,50,50)-(180,50,50) | plan |
| NOLINE | 2 | same two points, second flag 0: no line (pair with LINE) | plan, two dots |
| NEGX | 2 | line from (180,50,50) to (-20,50,50): negative X | plan, runs off the left |
| SQUARE | 7 | rectangle 80 wide, 40 high at depth 50, long sides in two halves | elevation |
| CUBE | 16 | cube X 120-200, height 60-140, depth 40-120 | elevation (faces coincide); CUBE_perspective.png |
| CIRCPLAN | 13 | 12-sided circle (30 deg), radius 40, horizontal, centre (140,50,50) | plan |
| CIRCELEV | 13 | the same circle drawn in elevation | elevation |
| CIRCLAT | 13 | the same size circle drawn in lateral elevation, centre (140,50,50), start at depth 90 | lateral |
| CIRCLE | 91 | circle at 4 deg, radius 40, centre at X 140, depth 50, height 112 | plan |
| ARC | 4 | three 30 deg arc sectors | plan |
| BASE | 4 | three lines along X, depth, height: (100,50,50) (180,50,50) (180,50,90) (180,90,90) | plan |
| YAW | 4 | BASE yawed 90 about c(140,70,70) | plan |
| ROLL | 4 | YAW then rolled 90 | elevation |
| PITCH | 4 | ROLL then pitched 90 | lateral |
| REFPLAN | 4 | PITCH then f5 (front/back) | plan |
| REFELEV | 4 | then f4 (upside down) | elevation |
| REFLAT | 4 | then f3 (left/right) | plan |
| EXPAND | 4 | then X with factor 2 | plan |
| MOVED | 4 | EXPAND moved +20 X, +20 depth | plan |
| COPY | 8 | MOVED plus a copy +40 X | plan |
| BLKEXP | 9 | SQUARE with a three-line block expanded x2 (block comes away) | elevation |
| BLKCOPY | 13 | a turned, reflected, moved block and a copy of it +40 X | elevation |
| BLKDEL | 6 | SQUARE with two lines deleted as a block | elevation |
| APPEND | 11 | SQUARE with ARC appended (the arc starts with a move) | plan |
| STAIR | 7 | staircase made by a command list | plan |
| MOUSE | 4 | mouse drawing: line, Shift-click gap, line; height 50 | plan |
| ELASTIC | 3 | two lines with the elastic band mouse | plan |

`STAIR.CML`: the command list that made STAIR (Right x5, Insert, Up x5, Insert; repeat count stored 3).

## film/ (the drawing made in the film, 1 unit = 1 inch)

`CHOIR.ASC` (text) and `CHOIR.DEE` (binary, same model, 173 points): a winding stair of 14 steps (rise 8, 36 degrees each, treads from height 28 to 132, a rail 36 above them) on a post 8 across (height 20 to 176) with middle at X 180, depth 112; a church floor at height 20 and a loft floor at 140, each a rectangle with a 24-sided hole of radius 40. `film/CHOIR.png` is the .DEE opened after a restart (the .ASC opens the same). `WINDER.CML` is the command list of 61 keys that draws one step. In the film 13 repeats were typed after the first step; the file's first word, the repeat count, reads 14.
