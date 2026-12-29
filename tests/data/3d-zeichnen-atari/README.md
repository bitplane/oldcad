# Test drawings: 3D-Zeichnen (Atari ST), by Louis Vincent, Schiltigheim, 1986

All made in the program. `.crd` = drawing, `.po` = observer position. ASCII, CR LF. Coordinates are whole program units, x,y,z.
Each `.png` shows the `.crd` of the same name loaded after a restart: top left X right / Y down; top right Z right / Y down;
bottom right Z right / X down; bottom left perspective (partly off screen at the start position). Lines on a window's edge (z=0, x=0) don't show.

| file | contents |
|---|---|
| line0.crd | one line (20,30,0)-(120,30,0) |
| line50.crd | the same line at z=50 (only z differs from line0) |
| rect.crd | closed rectangle x 20..120, y 30..100, z=0 (5 points) |
| prism.crd | that rectangle raised by 60 with H (5 points, not ended with * first): bottom, top at z=60, 5 uprights (the first corner's twice) |
| wall.crd | line0 raised by 40 with H (2 points): bottom, top, two uprights |
| two.crd | two separate lines, at y=30 and y=80, z=0 |
| merged.crd | line0 loaded, line50 merged into it |
| axes.crd | three lines from (20,30,10): to x=170, to y=90, to z=130 |
| default.po | position at program start: AL 90, BE 35, GA 0, PH 10, XV -290, YV 770, ZV 130, 8th value 0 |
| al95.po | the same with AL 95 (only the first value differs) |
