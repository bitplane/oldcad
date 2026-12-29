# Home Plan Pro finer test drawings

Made by us in Home Plan Pro 5.2.19.13 (by Home Plan Software), shareware trial, in Wine. No names in them.

41 drawings. Each has `NAME.pln`, `NAME.png` (the program's screen, the plan opened again after a restart) and `NAME-2000.dxf` (DXF for AutoCAD 2000). Each picture was compared with the table below.

- `kinds0`, `doorfh`, `wall8`, `kinddash`, `threewal` also have `-r14.dxf` and `.emf`; `wall8` and `threewal` also `.bmp`.
- `contline` also has `.GIF`, `.jpg`, `.pdf` and `.clp`.

On opening, the program picks a zoom that fits the drawing and moves the drawing to the start of the rulers. So pictures differ in scale, and don't show places. Nothing was saved again.

Coordinates are inches from the ruler's 0 as typed or clicked, y down. In the file: (inches + 24) x 32, zoom 1 inch a pixel, unless said. Default line: thin, black, "Base Layer".
Default wall: 6 inches, framing 2 thick every 16.

| Drawing | Exact contents. Compare with |
|---|---|
| contline | Auto Draw > Contiguous Lines from 100,50: 96 in at 0 degrees, 72 at 270 (down), 48 at 180. Three lines |
| contdim | Contiguous Dimensions from 100,50: 96 at 0, 72 at 270. Two dimensions |
| contbez | Contiguous Bezier Curves: ends 100,100 200,100, then on to 300,100. Handles in the file 150,75 150,125 and 250,75 250,125. (The handle clicks were at 120,60 180,140 and 220,60 280,140; why the file differs is not known. The picture matches the file) |
| twowalls | Walls 100,100 to 300,100 and 100,200 to 300,200 |
| wdimin | twowalls + "Dimension between two parallel Walls", Inside. The dimension is at x 227, y 106 to 200 |
| wdimctr | the same, Center to Center, at x 415, y 103 to 203 |
| column0 | Fast text (Arial 24) "One", "Two", "Six", clicked at 100,100, 250,160, 180,240. Stored x1,y1 is 25 higher: 100,75, 250,135, 180,215 |
| column1 | column0 after Text > Create a Column from Selected text, single space, put down near 100,300. x1 is 70 for all three; y1 about 249, 283, 317. x2,y2 of "Two" and "Six" no longer fit their x1,y1 |
| three | Lines from x 100: to 200 at y 50, to 250 at y 100, to 300 at y 150 |
| threedel | three, middle line deleted |
| threemov | three, first line moved; it now runs 350,300 to 450,300 |
| threeord | three, first line "Bring to Front" (Ctrl+F) |
| threewal | three, third line "Convert This Line to a Wall" |
| door0 | Door: hinge 100,100, latch 136,100, swung down |
| doorfh | door0 flipped horizontally |
| doorfv | the same door drawn again and flipped vertically |
| arc0 | Arc 100,100 to 200,100 through 150,60 |
| arcfh | arc0 flipped horizontally. In the file 200.94,100 to 100.94,100 through 150.94,60 |
| text0 | Fast text "Abc", clicked at 100,100, stored at 100,75 |
| textfh | text0 after flip horizontal: nothing changed |
| pages | 29 figures, the first cell of every page of the figure window. Row y 80: figure tab, top button first, x 80, 180 ... 780. Row y 200: the ten symbol buttons, x 60, 140 ... 780. Row y 340: the eleven window and door buttons, x 60, 135 ... 810 |
| kinds0 | Rectangle 100,50 to 200,100. Ellipse centre 300,100 radii 50,30. Arc 400,100 500,100 through 450,60. Door hinge 100,200 latch 136,200. Window 200,200 to 260,200, light blue with navy outline. Dimension 300,200 to 400,200. Wall 100,300 to 300,300. Fast text "Abc" clicked at 400,300, stored at 400,275 |
| kindred | kinds0, all selected, colour changed to red. The window stays light blue with a red outline; the wall's fill (its framing) is red, its outline black |
| kindthk | kindred, all selected, line style: thick |
| kinddash | kindthk, all selected, line style: dashes |
| wall6 | Default wall 100,100 to 300,100 |
| wall8 | 8 inches thick |
| wall6h | 6 and 16/32 inches thick |
| wallsp24 | framing spacing 24 |
| wallfr4 | framing thickness 4 |
| wallctr | setting "Always draw a center line": same bytes as wall6 |
| wallout | outline colour red |
| wallfill | fill colour fuchsia, outline black |
| walldiv0 | = wall6, before dividing |
| walldiv1 | walldiv0 after Tools > Divide a Wall Into Two Walls at 200,100 |
| zoom1 | Line 100,50 to 200,50 at 1 inch a pixel |
| zoom2 | zoom1 saved after choosing the zoom dot that gives header 64 (2 inches a pixel); the program moved the line to ruler 0,0 |
| zoom3 | then 1/32 inch a pixel (header 1) |
| window4 | Window 100,100 to 160,100, thickness 4 inches (the usual setting) |
| window8 | the same window with Preferences > Windows > 8 inches |
| door45 | door0 with Preferences > Doors > opening angle 45 degrees (door0 is 90) |
