# Easy Draft test drawings

We drew all of these for this purpose, in the freeware version of Easy Draft. Its title screen says 2.8, its manual 2.6. There are no names in them.

A drawing is a file `DW` with a number, and has no extension. `DRAW.DAT` is the program's own list of names and numbers, and goes with them. The program itself needs its other files too. We opened all the drawings again with this list. `DW1` was one of the program's own samples, so it isn't here, and neither is its line in the list.

Positions are screen dots, y down, 16 to a foot, so one dot is 3/4 of an inch. "File" means where the numbers in the file lead, if you use the program's own angles and lengths (see below). The program itself rounds each line to a whole dot when it draws, so its pictures in `screen/` are up to 16 dots off. `printed/floor.png` is what the Print command shows on the screen, in the old CGA mode. The program has no other output.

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
| DW17 | deck | A practice drawing: a small deck on four posts, made at twice normal zoom, with an object POST and three copies. It shows how a drawing slips. The posts aren't in line |
| DW18 | floor | A practice drawing: a floor frame of 24 by 16 feet, with 11 joists of 1 1/2 inches, a dotted beam, four posts, steps, and two sizes as lines and text |
