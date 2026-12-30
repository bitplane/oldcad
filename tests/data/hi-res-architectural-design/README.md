# Test pictures, Hi Res Architectural Design (Don Fudge, Avant-Garde Creations, Apple II, 1982)
Drawn in the program, saved with menu 6, taken off the DOS 3.3 disk. Each is 8192 bytes, hi-res page 1 (load $2000);
see `../notes/format.md`. Each was loaded again with menu 7 after a restart and gave the same screen, byte for byte.
The `.png` beside each shows it (made from the file). Coordinates are screen dots x,y from the top left.
Screen scale 100 ft, shape scale 1, white unless said.

| File | Contents |
|---|---|
| `LINE.bin` | thin line 42,56 to 182,56 (`.` `-`) |
| `LINE-DOTTED.bin` | the same, dotted (`;`) |
| `LINE-THICK.bin` | the same, thick (`,`), 5 dots |
| `LINE-GREEN.bin` | the same as LINE in colour 1 (green): every other dot lit |
| `BOX-THICK.bin` | box 42,28 to 126,98 with `,`: notched corners |
| `BOX-CORNERS.bin` | the same box with `<`: filled corners |
| `DOOR-UP.bin` | shape 69 (door) at 140,84, not turned |
| `DOOR-TURNED.bin` | the same, turned one quarter clockwise |
| `TEXT.bin` | `HI RES 123` at 42,42; `12'6" 90° 3m` (typed `12'6" 90@ 3]`) at 42,63; vertical `SIDE` at 231,42 |
| `SHAPES-A.bin` | shapes 1-16 then 49-76, in order, 8 to a row; cursor points at x = 14+35*col, y = 24+31*row |
| `SHAPES-B.bin` | shapes 17-48 (arcs), 8 to a row; cursor points at x = 35*col, y = 36+40*row |
| `PLAN.bin` | the worked floor plan of the guide: 60x40 ft walls, two inner walls, cut openings, two windows, open door 70, doors 69, bathtub 53, toilet 49, washbowl 51, circles 8 and 5, rectangle 13, stairs 75, labels LIVING, KITCHEN, BATH, 60' X 40' |
| `POOL.bin` | the drawing of the film, saved by the program (`6`, `"POOL,D2"`, DOS 3.3 binary `A$2000,L$2000`): screen scale 28 (10 dots per foot); `<` walls through 40,12 / 230,12 / 230,142 / 40,142 (19 x 13 ft); opening cut in the left wall y 58-86 (`,` in colour 0); open door 70 at shape scale 3 at 40,86; table outline with `-`, 95,66 to 175,106 (8 x 4 ft); six solid squares 66 (`M`) at shape scale 1; rack of three `-` lines 148,86 / 163,78 / 163,94; circle 5 at 112,101; label `BACK ROOM 19' X 13'` at 68,1; dotted (`;`) box 45,16 to 225,156 (5 ft from the table); one `-` line 112,104 to 112,152 (the cue, 4' 9.6"). `POOL.png` was made from the file; loaded again after a restart in the film |
