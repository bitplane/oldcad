# Easy Draft test drawings

We drew all of these for this purpose, in the freeware version of Easy Draft. Its title screen says 2.8, its manual 2.6. There are no names in them.

A drawing is a file `DW` with a number, and has no extension. `DRAW.DAT` is the program's own list of names and numbers, and goes with them. The program itself needs its other files too. We opened all the drawings again in the program: `DW2` to `DW18` with a list that ended there, and `objects`, `wide`, `floor`, `door` and `stage` with this one. `DW1` was one of the program's own samples, so it isn't here, and neither is its line in the list.

Positions are screen dots, y down, 16 to a foot, so one dot is 3/4 of an inch, except in `wide` and `stage`. "File" means where the numbers in the file lead, if you use the program's own angles and lengths (see below). The program itself rounds each line to a whole dot when it draws, so its pictures in `screen/` are up to 16 dots off. `printed/floor.png` is what the Print command shows on the screen, in the old CGA mode. The program has no other output.

**The angles and lengths in the files are the program's own approximation.** For a step of dx and dy feet, with l the longer, s the shorter and t = s/l, the length is l + s²/(2.5 l), and the angle from the nearest axis is t (45 + 14 min(t, 1−t)) degrees. A step of 4 by 3 feet is 4.9 long, at 126.375 degrees clockwise from up.

Each drawing starts with a blue line of 1 foot at the start point, from the program itself.

| File | Name | What is in it |
|---|---|---|
| DW2 | paint | A red box 64,80 to 160,160 filled yellow. A green circle, centre 286,118, radius 40, filled light blue |
| DW3 | lines | White lines: 64,80 to 320,80. 64,112 to 64,304. 112,112 to 208,208. 272,112 to 336,160. 272,208 to 400,144. 560,240 to 432,240. 480,400 to 480,304. 240,400 to 80,320. The file is exact |
| DW4 | colors | 30 lines, 192 long, 24 apart from y 64. Colours 1 to 15 from x 48, 16 to 30 (dotted) from x 336. The file is exact |
| DW5 | circles | Colour 3: centre 96,112 radius 48. Centre 240,112 through 272,136, so saved with a radius of 2.45 ft, 39.2 dots. Centre 400,144 radius 80. Colour 18, the same centre, radius 16. A line 64,320 to 128,320, colour 13 |
| DW6 | arcs | Colour 10, counter-clockwise, as centre, start, end, in the file: 112,144 160,144 112,96. 270,143 270,95 222,143. 429,144 397,144 429,176. 143,321 207,273 79,273. 400,321 464,337 400,385. A line 512,404 to 576,404, colour 12 |
| DW7 | walls | Colour 7. Four kinds, 4 1/2, 6 1/2, 1 1/2 and 3 1/2 inches wide. Of each: one to the right, 160 long. One down, 144 long. One 64 right and 48 down. One 64 left and 48 up. First edges in the file: from 64,80 288,80 64,288 160,432. From 62,129 350,81 190,289 286,433. From 63,176 415,80 319,288 415,432. From 68,225 484,81 452,289 548,433 |
| DW8 | empty | Nothing but the blue line |
| DW9 | joined | Colour 14, drawn with Connected on: 64,96 192,96 256,160 192,224 64,224 64,96. Colour 4, with Straight on: 320,96 to 480,96 and 320,160 to 320,288 |
| DW10 | text | Colour 2: DECK 12, 24 inches high, at 64,112. UP, 12 inches, at -90, 90 and 30 degrees. 8'-6", 6 inches. A line of colour 11, 128 long. Text is saved as lines |
| DW11 | erased | Four lines 64 to 192, at y 96, 128, 160 and 192, colour 4. The fourth undone, then the second erased, which stays in the file with colour 0. A line 253,97 to 253,193, colour 2 |
| DW12 | objects | An object BOX, 96 by 64 with a diagonal, colour 4, and a copy of it further right. A line, 384 long, colour 7. The top of each box isn't quite level, 94 by 1 dot |
| DW13 | turned | The same, with the first BOX turned by 30 degrees and changed to colour 14 |
| DW14 | hidden | The same, with the first BOX hidden. Its lines are in the file, and the third number of its entry is 1 |
| DW15 | detail | A line 160,120 to 224,120, colour 2. Two lines of colour 3, drawn with the view zoomed in, so not on whole dots: 0.9656 ft level, and 0.975 ft right by 0.4688 ft up |
| DW16 | wide | A sheet of 100 ft across, so 6.4 dots to a foot. Colour 6: 50 ft level, and 10 ft right by 7.5 ft down |
| DW17 | deck | A practice drawing: a small deck on four posts, made at twice normal zoom, with an object POST and three copies. It shows how a drawing slips. See below |
| DW18 | floor | A practice drawing: a floor frame of 24 by 16 feet, with 11 joists, a dotted beam, four posts, steps, and two sizes as lines and text. See below |
| DW19 | door | From the film: a doorway, and two frames seen from the end. See below |
| DW20 | stage | From the film, its main drawing: a low stage of 16 by 8 feet in four frames that are carried in through a door. See below |

`DW19` and `DW20` were saved while the film was made, as numbers 9 and 10 in another folder. Only the file names and the list were changed, and the program opened both again under these numbers. Work on a copy if you save anything here. The list has 19 names but goes up to number 20, and with another list that we had shortened, the program gave a new drawing a number that was already taken.

The places below are where the file leads, with objects put at their distance from the start. Walls and boards are given by the edge that the file has. The other edge is on the right of that direction.

## stage

A sheet 20 feet across, so 32 dots to a foot. It starts at 4,369, with the blue line to 36,369.

Four objects called FRAME, one drawn and three copied. Each is 4 by 8 feet on the outside, with these boards of 1 1/2 inches:

| Boards | Colour | In each frame |
|---|---|---|
| 2 long ones | 14 | 8 feet: up the left side, down the right side |
| 9 short ones | 11 | 3.75 feet, between the long ones. The first at the bottom, the next ones 12 inches apart, and 10 1/2 up to the last |

| Frame | Left edge | Right edge | Top | Bottom |
|---|---|---|---|---|
| 1 | 63.38 | 191.38 | 71.43 | 327.43 |
| 2 | 192.56 | 320.56 | 71.66 | 327.66 |
| 3 | 320.58 | 448.58 | 71.8 | 327.8 |
| 4 | 448.57 | 576.57 | 71.76 | 327.76 |

The frames should touch. The gap of 1.18 dots between the first two is less than half an inch, and comes from the program's rounding. In the first frame the short boards go, from the bottom up: 187.38 to 67.38 at y 327.43. 67.38 to 187.38 at 291.43. Then in turns at 263.43, 227.43, 199.43, 163.43, 135.43, 99.43 and 75.43.

Each object begins with a dot, 1 dot wide, because the first line of an object is never drawn as a board. One short board was drawn in the wrong place and undone, so its move is still there, in all four.

Below, in colour 15: a line 63,352 to 575,352, which is 16 feet, and ticks at both ends from y 344 to 360. 16'-0", 6 inches high, at 289,376. The other text is 7 inches high: 8 LONG 8'-0" in colour 14 at 63.36,424, 36 SHORT 3'-9" in colour 11 at 320.03,423, and 26 BOARDS IN ALL in colour 15 at 64.89,456.

## door

16 dots to a foot. In colour 15 the floor, 160,400 to 480,400, and a doorway 296,400 296,293 344,293 344,400, which is 3 feet by 6.6875. Two boards of 3 1/2 inches: 244,400 to 244,272 in colour 12, 8 feet, and 322,400 to 322,336 in colour 10, 4 feet.

## floor

16 dots to a foot. Boards of 1 1/2 inches, colour 6: 96,96 to 480,96 to 480,352 to 96,352 to 96,96. Eleven more, colour 7, from y 96 to 352 or back, at x 128, 160, 192 and so on to 448.

| Part | Colour | Places |
|---|---|---|
| Beam | 29 | 478,219 to 94,219, and 94,227 to 478,227 |
| Four posts, 10 by 10 dots | 4 | right edges at x 478, 358, 224 and 104, y 218 to 228 |
| Steps | 3 | 238,351 to 238,396. 334,396 to 334,351. Level lines between them at y 366, 381 and 396 |
| Size lines | 15 | 478,429 to 94,429, with ticks from y 421 to 437. 518,351 to 518,95, with ticks from x 510 to 526 |

24'-0" at 248,425 and 16'-0" at about 539,249, both 12 inches high. Single dots at 446,219, 104,351, 478,396, 518,437, 248,351 and 539,425 are left from double clicks.

## deck

16 dots to a foot. The start is at 0,0.

| Part | Type, colour | Places |
|---|---|---|
| House wall, 6 1/2 inches | 10, 7 | 365,274.5 to 589,274.5 |
| Rim boards, 1 1/2 inches | 11, 6 | 383,284.5 to 575,284.5, and 575,416.5 to 383,416.5 |
| Seven joists, 1 1/2 inches | 11, 6 | down from y 286.5 to 414.5, at x 385, 417, 449, 481, 513, 545 and 575 |
| Beam | 1, 29 | 385.5 to 577.5, at y 380.5 and 384.5 |
| Steps | 1, 3 | 457.5 to 505.5 at y 425, 438.5 and 452. Both sides from y 412.5 to 452 |
| Size lines | 1, 15 | 385.5,462.5 to 577.5,462.5, and 601.5,279.5 to 601.5,411.5 |

The four objects POST are 8 dots wide. The lower right corners are at 391.4,391.9, 450.35,392.53, 514,393.56 and 570.27,393.73. Their top edge is only partly there and slopes, because the program had moved the pen before the first line. 12'-0" is at 513.5,459.5 and 8'-3" at 611.7,354.5, both 6 inches high.
