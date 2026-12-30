# VariCAD Demo 7.0-1.6 (1999): test files

The demo cannot save. Its batch converter (Soubor > Export/Import, "z dxf") does write `.dwb`. Each `.dxf` here is our own,
written by `../notes/tools/make_dxf.py` (ASCII R12, CRLF); the `.dwb` of the same name is what the demo made of it.
`pics/NAME.png` is that `.dwb` opened from disk in the demo (Soubor > Otevřít), view "drawing format" (`zfo`) so all are
to the same scale; `text_cz.png` is zoomed (`zau`). All 19 `.dwb` were also opened one after
another from a fresh program start (29 December 2026): each showed what the table says (the point is too small to see). VariCAD is by VariCAD s.r.o., Liberec. Coordinates are in mm; layer is "0" unless said.

| name | in the DXF | on screen / in the .dwb |
|---|---|---|
| empty | no entities | nothing; 536 bytes |
| line_a | LINE (10,20)-(110,70) | a 2-point polyline |
| line_b | LINE (10,20)-(110,**80**) | differs from line_a in one number |
| lines2 | line_a + LINE (20,90)-(120,90) | two records |
| circle_a | CIRCLE centre (50,40) r 20 | |
| circle_b | CIRCLE centre (50,40) r **25** | |
| arc | ARC centre (50,40) r 20, 30 to 120 degrees | |
| text_a | TEXT "ABC 123" at (10,20), height 5 | |
| text_b | same, height **10**, rotated **30** | |
| text_cz | TEXT "žluťoučký kůň" at (10,20), h 5, bytes in **cp852** | all accents right |
| text_1250 | the same words, bytes in **cp1250** | accented letters become spaces, ý becomes ř |
| pline | open POLYLINE (10,10) (60,10) (60,40) (90,70) | one polyline, 4 points |
| point | POINT (30,40) | a point record; not visible at this zoom |
| solid | SOLID corners (10,10) (60,10) (10,40) (60,40) | only the closed outline, not filled |
| layers2 | layers AAA (colour 1) and BBB (colour 3): LINE y=20 on AAA, y=40 on BBB, x 10..110 | red and green; layer table 0, AAA, BBB |
| colors2 | the same two lines on layer 0 with entity colour 1 and 3 | red and green, no layer table |
| dashed | LINE (10,20)-(110,20), linetype DASHED | dashed (style 5) |
| dim | DIMENSION with block *D1: extension lines x=10 and 110 from y=20 to 42, dimension line y=40, text "100" at (55,41) | one dimension entity |
| block | BLOCK SQ (10x10 square) inserted at (30,40) | member polyline + block record "SQ" |

Not covered: ellipse, spline, hatching (R12 DXF has none as such). IGES import was not tried.

## The film drawing: a clothesline pulley

No file: the demo writes no drawing and the 3D model is gone when it quits. Only pictures from `pics/film-pulley-3d.png` (the finished assembly) and `pics/film-pulley-side.png` (square side view).
