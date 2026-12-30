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
| film-rowhome.crd | from a boat landing with two leading marks, a dock, a boathouse, a shoreline and a ledge of rock (91 entries). Front mark at (100,110): post z 2..20, board point up (88..112, tip z 34). Rear mark at (100,20): post z 2..44, board point down (82..118, z 44..62). Shore y 130. Dock x 130..152, y 130..180, raised with H by 8. Boathouse x 20..55, y 60..100, raised by 22, roof ridge z 36. Ledge x 40..72, y 150..176. |
| film-boat.po | observer saved in AL 90, BE 0, GA 0, PH 15, XV 100, YV 320, ZV 10, view 1 (perspective only); the two marks stand one over the other. `film-rowhome-boat.png` shows it. |
