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
