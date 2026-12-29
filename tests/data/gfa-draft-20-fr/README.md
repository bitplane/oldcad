# Test drawings, GFA Draft 2.0 (French, Atari ST, 1986, Kress & Nagengast / GFA Systemtechnik)

Made in the program on a mono ST (Hatari). Files are as the program wrote them (drawings have no extension; 512 bytes).
`NAME.png` is NAME opened again in the program after a restart (scale 0.25 mm a pixel; y mm = (376 - pixel)/4, x mm = (pixel - 1)/4).
Coordinates in mm from the bottom left. Line width 0.3 and solid unless said. Bytes after the used part are left over from earlier drawings.

| File | What is in it |
|---|---|
| ESSAI1 | two segments (24.75,69)-(74.75,69)-(74.75,44) |
| LINE | one line (10,20)-(60,40). The pair base for the next four |
| DASH2, DASH3, DASHDOT | the same line in line types 2 (dashes), 3 (spaced dashes), 4 (dash-dot) |
| WIDE15 | the same line, width 1.5 mm (drawn thin in the picture: "Montrer épaisseur" is off) |
| RECT | Tracer rectangle (3,39.5)-(23,49.5) |
| POLY | closed line by five clicks, (30,32)-(90,62) (clicked at y 30 and 60: the view had shifted 2 mm, see notes) |
| CIRCLE | Tracer cercle, centre (40,50), radius 8 |
| ELLIPSE | Tracer ellipse, centre (93,49.5), half axes 20 x 10 |
| SEGCIRC | circle segment, centre (33,49), radius 8, arc of 260 degrees |
| SEGELL | ellipse segment, centre (50,50), half axes 20 x 10, 270 degrees |
| ARC3 | three-point arc through (3,49.5), (23,69.5), (43,49.5) |
| CORNER, ROUNDED | pair: lines (10,30)-(40,30)-(40,60); then Arrondir angle, radius 5 |
| TEXT | "ABC abc 123" at (20,62), default size |
| DIM | rectangle (30,32)-(90,62) with one dimension, arrows, 0 decimals, figure "60" at (60,22) |
| HATCH | rectangle (30,30)-(70,55), Hachurer 45 and -45 degrees, 3.0 mm |
| TRI, TRIMIR | pair: triangle (30,30) (60,30) (30,50); then window, Symétrie/verticale. TRIMIR also holds a lone "move" to (120,70), left by a click before the window |
| TRIROT | TRI after window, Rotation 90 degrés (the program moved it: points (97,79) (97,109) (77,79), partly off the view). Same lone move at (120,70) |
| TRISYM.SYM | TRI's lines stored with Sauvegarder symbole |
| SYMPLACE | TRISYM.SYM loaded into an empty drawing |
| HATCH_NECP6.prn | what Imprimante > Début impression sent to the printer port for HATCH (NEC P6 driver) |
| FBASE | right triangle (30,30) (60,30) (30,50), closed by four line clicks. The base of the next four |
| FZOOM | FBASE after window, Fenêtre > Zoom contenu, factor 2.00 |
| FROT45 | FBASE after window, Rotation (en degrés) 45; the program put it at the top of the view, partly above it |
| FSTRETCH | FBASE after window, Etirer/comprimer, right side of the window dragged out |
| FDISTORT | FBASE after window, Distorsion, top right corner of the window dragged up and right |
| LTRIM | lines (20,40)-(80,40) and (50,20)-(50,60), then Tronquer ligne clicking (70,40) and (50,55): left (20,40)-(50,40) and (50,20)-(50,40) |
| TEXTRZ | "ABC" typed at (30,40) with character rotation 90 and size 2. Also one lone "move" record at (100,45) |
