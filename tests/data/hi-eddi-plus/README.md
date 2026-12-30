# Test files from Hi-Eddi Plus (C64, "HI-EDDI+ 1985 BY HANS HABERL")

Made by us in the program (VICE 3.9), saved with C=+S and taken off the disk as PRG (load address included). Coordinates are
pixels, x 0-319 from the left, y 0-199 from the top, **as read from the files**. `render/` holds the reader's drawing of each
(`../notes/tools/hieddi.py`); `reopened/` holds a VICE screenshot of each file loaded again into a freshly started program
(sprites: stamped with S; `pfeil-m.png` shows both arrows, `pfeil` on the left in an earlier stamp and `pfeil-m` bottom right).
G files have no colour, so they show in the program's current colours (blue on cyan).

| file | type | exact content |
|---|---|---|
| empty | G | nothing set |
| dots | G | 4 single pixels in the four corners (freehand D, one fire each) |
| line | G | one line (20,20)-(120,60) |
| line2 | G | one line (20,20)-(104,61): differs from `line` in the end point |
| rect | G | rectangle outline x 40..136, y 40..100 |
| rectchk | G | `rect` filled with paint + SHIFT (50 % chequer): pair with `rect` |
| rectfill | G | `rect` filled solid with paint (5917 pixels): pair with `rect` and `rectchk` |
| circle | G | one full circle, centre (160,100), x 108..212, y 48..152 (C tool) |
| text | G | `HI-EDDI+ 1985` typed with the T tool in the built-in upper case font, 8 px steps, x 38..139, y 37..43 |
| grund1 | G | line (20,20)-(120,60), rectangle (140,20)-(220,80), circle centre (60,130) through (90,130), circle centre (180,130) through (240,150) |
| rectinv | G | a rectangle outline with the whole picture inverted (I): everything set but the outline |
| farbe-a, farbe-b | F | the same rectangle outline, whole-picture colours; colour bytes all $53 (green on cyan) in a, $63 (blue on cyan) in b |
| farbe1 | F | grund1's drawing with the program's colours at start |
| sprite1 | S | 32 bytes set: a box open on the left (rows 0 and 20 columns 0-21, column 21 in all rows) and a two-pixel-wide diagonal from (0,18) up to (6,12) |
| pfeil, pfeil-m | S | pixels set in pfeil: (18,18) (18,19) (18,20) (20,20) (21,20) (22,20); pfeil-m is the same mirrored in Zoom (M): pair |
| zeichen | Z | blank except screen codes 1 (a diagonal), 2 (a box), 41 and 42 (one or two dots each) |
| mill1, mill2, mill3 | F | the film's garden windmill (8 px = 3 in; shaft at (160,72)): ground line y 176 and painted grass, tower (132,176)-(143,80) and (187,176)-(176,80), cap, door (152,144)-(167,175), window, sun, sprayed tree, fence, sail-tip circle radius 64, lettering `GARDEN MILL`, `4 FT SAILS`, `3 IN CLEAR`, and four sails (25 to 62 px from the shaft, 16 px wide) upright in mill1, turned 30 degrees in mill2, 60 in mill3: three frames of one animation |
