# GammaCAD PRO test drawings

These were all drawn for these tests in GammaCAD PRO 3.00 (Windows, shareware, 1996), which ran in Wine. The program saved every one of them.

- `*.gc1`: the drawings, in its own format.
- `*.sym`: two symbols. The program saves them in the same format, with their base point.
- `*.dxf`: each drawing from File > Dxf export. The program has no other formats for whole drawings.
- `screen/NAME.png`: what the program shows for each one, cut down to its drawing area, 858x660. The green line is the edge of the page and the dashed one is the part that prints. Most are from View > Zoom page. `settings.png`, `flag.png` and `wheel.png` have the view that is saved in the file.
- `screen/steam-engine-dxf.png`: what the program shows after File > Dxf import of `steam-engine.dxf`.
- `check.bmp`: the picture in `bitmap.gc1`. A script made it.

There are no printed references. Printing to a file gave no file here.

Pages are upright Letter with 0,0 at the bottom left and units of an inch, unless it says otherwise. In the screen pictures of upright Letter pages, X inches is at 6 + 58.3 X pixels across and Y inches at 653 - 58.3 Y down, about. In `steam-engine.png` it's 13.5 + 75.4 X and 652 - 75.4 Y.

Every drawing was opened in the program again, and every DXF was imported into an empty one. There are no names of people, serial numbers or paths in them. The program's own `D_ARROW` symbol is not in them either. See "The arrow head" below.

## Whole drawings

**`steam-engine.gc1`**: a small steam engine from the side, on Letter paper turned sideways, 11 by 8.5. It was drawn with the mouse at a steady hand speed, with a grid snap of .25 and some typed positions. Lines are black and of the thinnest width unless it says otherwise, and the shapes are in the order that they're in the file. Colours are red, green, blue.

- Layer TRACK. Ballast: closed polyline .25,1 10.75,1 10.25,1.5 .75,1.5, diagonal cross hatch in 128,128,128. Eight sleepers .5 wide from y 1.5 to 1.75, starting at x 1, 2.25, 3.5, 4.75, 6, 7.25, 8.5 and 9.75, filled 128,64,0. The rail: rectangle .5,1.75 to 10.5,2, filled 128,128,128.
- Layer ENGINE, locked. The left buffer is a mirror image of the right one: rectangles 9.5,2.75 to 9.75,3.5, filled 128,0,0, then 9.75,3 to 10,3.25 and 10,2.75 to 10.25,3.5, filled black. They were mirrored over x 5.5.
- The frame: rectangles 1.5,3 to 9.5,3.5, filled 128,0,0, and 1.25,3.5 to 9.75,3.75, filled black. The cylinder: 7,2.25 to 8,2.75, filled 128,128,128.
- Four copies of the symbol WHEEL: at 4.25,2.75 and 6,2.75 at scale .75, then at 2.25,2.5 and 8.75,2.5 at scale .5.
- The dome: ellipse at 5.5,6 with half axes .5 and .75, filled 200,150,50. The program saves an ellipse as a polyline with 54 points.
- The boiler and tank: rectangles 3.5,4.25 to 7.75,6 and 3.5,3.75 to 6.75,5.25, filled 0,128,64.
- The smokebox and chimney: rectangles 7.75,3.75 to 9,6 and 8,6 to 8.75,7, filled black, and 7.75,7 to 9,7.25, filled 200,150,50.
- The cab: closed polyline 1.5,3.75 3.5,3.75 3.5,6.75 2.5,7 1.5,6.75, filled 0,128,64. Its roof: arc from 3.75,6.75 round 2.5,4.5 to 1.25,6.75, width .3. The smokebox door: arc from 9,4 round 8,4.75 to 9,5.5, width .1.
- Layer TRIM. The window: rectangle 2,5.25 to 3,6.25, filled 255,255,128. The line on the tank: a rectangle 3.75,4 to 6.5,5, width .05, 255,255,128, exploded, and then its corners rounded with fillets of .25. It ends as four lines and four arcs.
- The rods, 192,192,192: line 4.25,2.5 to 6,2.5, width .15, and 6,2.5 to 7,2.5, width .08. Two black circles of radius .05 and width .1, at 4.25,2.5 and 6,2.5.
- Layer NOTES. Two dimensions, 9.50 from .75,3 to 10.25,3 at y .5, and 5.25 from 10.5,2 to 9,7.25 at x 10.5. The program saves them as lines, texts and copies of `D_ARROW`. The title: "STEAM ENGINE" at 4,7.75 in Arial, .5 high.

The fills cover what comes before them in the file, so the order matters.

**`wheel.sym`**: its wheel, base point 4,4. Black circles at 4,4 with width .1 and radius .95 and .8. Four spokes in 128,0,0 with width .08: 4,3.25 to 4,4.75, 3.25,4 to 4.75,4, 4.53,3.47 to 3.47,4.53, 3.47,3.47 to 4.53,4.53. A hub in 128,0,0: circle at 4,4, radius .1, width .2.

**`gate.gc1`**: a garden gate, drawn by hand with a grid snap of .25, on A4. Two posts 1,2 to 1.5,7 and 6.5,2 to 7,7, hatched `/`. Rails 1.75,2.5 to 6.25,3 and 1.75,5 to 6.25,5.5. Nine bars, .25 wide, from y 2.25 to 6. Arc from 6.25,6.5 round 4,5 to 1.75,6.5. Ground .5,2 to 7.5,2. Two dimensions of 5.00, and a title. It was saved after a DXF export, so its texts carry extra DXF records.

## One thing at a time

"Script" means that a script gave the program the coordinates through its automation, and "hand" means the mouse and the coordinate box. Everything is on the layer MAIN, solid, black and of the thinnest width unless it says otherwise.

| File | How | What |
|---|---|---|
| `empty` | script | nothing |
| `objects` | hand | line 1,1 to 4,1. Arc from 3,3 round 2,3 to 1,3. Circle at 6,3, radius 1. Point 1,5. Text "Sample" at 1,6. Ellipse at 6,6, half axes 1.5 and 1. Rectangle 1,7 to 3,8. Open polyline 1,9 2,10 3,9 4,10. Closed polyline 5,9 6,10 7,9 |
| `lines` | script | x 1 to 5: types 0 to 4 at y 1, 1.5, 2, 2.5, 3; widths .05 .1 .2 .3 at y 4, 4.5, 5, 5.5; dashed with width .1 at y 6. Upright, y 7 to 9, at x 1 to 4.5 in steps of .5: red, green, blue, yellow, cyan, magenta, 128,128,128 and 18,52,86 |
| `arcs` | script | centre, start, end: 2,2 3,2 2,3. 5,2 5,3 5,1. 2,5 2,4 3,5. 5,5 6,5 5,4. Dotted red 2,8 3,8 1,8. Blue, width .1: 5,8 6,8 4,8. Circles: 7,2 radius .5; 7,5 radius .75, width .1, 0,128,0; 7,8 radius 1, dash-dot, 0,128,0 |
| `ellipses` | script | centre, end of one axis, length of the other: 2,2 3.5,2 2,3. 6,2 6,3.5 6.5,2. Tilted: 3,6 4,7 2.5,6.5 |
| `points` | script | plus, x, circle, box at 1,1 2,1 3,1 4,1 in the normal size .1, and in red with size .5 at y 3 |
| `polylines` | script | open 1,1 2,2 3,1 4,2. Closed 1,3 2,4 3,3 4,4. Rectangles 1,5 to 4,6; blue, width .1, 5,5 to 7,6; dashed red 5,3 to 7,4 |
| `text` | script | "Plain" 1,1 System font .1 high. "Half" 1,2 System .5. Then Arial .25: "Arial" 1,3; "Bold red" 1,3.5; "Italic blue" 1,4; "Underline" 1,4.5; "Strikeout" 1,5; "Times" (Times New Roman) 1,5.5; "Angle 30" 1,6; "Angle 90" 4,6; "Orient" 5,6 with orientation 90; "Wide" 1,8 width 2; "Narrow" 1,8.5 width .5 |
| `justify` | script | a point and an Arial .25 text at 4,1 to 4,9: top left, top centre, top right, base left, base centre, base right, bottom left, bottom centre, bottom right |
| `fills` | script | seven rectangles 2 across and 1 high at x 1, from y 1 in steps of 1.3, and seven closed triangles beside them at x 4 to 6. From the bottom: solid, horizontal, vertical, `\`, `/`, cross, diagonal cross. Rectangles black; triangles red, green, blue, yellow, cyan, magenta, 128,128,128 |
| `layers` | script | MAIN: lines at y 1 and 7. WALLS: red line y 2, circle 2,3 radius .5. PIPES, locked: blue dashed line y 4. NOTES, not printed: text 1,5. HIDDEN, off: line y 6. EMPTY has nothing. NEWNAME was renamed from OLDNAME. Lines go from x 1 to 7 |
| `flag.sym` | script | a symbol with base point 1,1: line 1,1 to 1,3, closed triangle 1,3 2,2.5 1,2 filled red, circle 1,1 radius .1. No DXF |
| `symbol-plain` | script | flag at 2,1 |
| `symbols` | script | flag at 2,1; at 5,1 twice the size; at 3,6 turned 45 degrees; at 6,6 with x scale 1 and y scale 2; at 3,9 mirrored, x scale -1 |
| `bitmap` | script | `check.bmp` in 1,1 to 3,3; in 4,1 to 7,2; and unscaled at 1,5 |
| `dimensions` | hand | rectangle 2,3 to 6,5, line 2,7 to 5,9, circle 6,8 radius .75. Dimensions: horizontal 4.00, vertical 2.00, parallel 3.61, radial 0.75. Leader from 6,5 to 7,6 "Corner". Arial .2, arrows .2 |
| `settings` | script | line 1,1 to 5,5. Grid .5 x .25 from .1,.2, shown. Feet and inches to sixteenths. Base point 1.5,2.5. Metric plot scale 2. Page corner at -1,-2. Arrow .2, offset .15, point size .3, text .4 |
| `scaletext` | script | plot scale 4: Arial .25 "Scale 4" at 4,4, line 4,3 to 8,3 |
| `defaults` | script | each setting for new objects has its own value: line colour 1,2,3, type 3, width .05; Arial, text colour 4,5,6, height .35, width 1.5, angle 30, orientation 45, top centre; point colour 7,8,9, circle, .25; fill colour 10,11,12, cross; arrow .15; offset .12. Text "Set" at 1,5 |

## Things to know

**The bitmap.** `check.bmp` is 16 by 16 dots, 24 bit, in blue and yellow squares of 4 dots. The square at its top left is red. BMP files start with the bottom row, so the red square's rows are the last four in the file. `bitmap.gc1` holds the rows in the same order, bottom row of `check.bmp` first and the red ones last, with a height of 16. On the screen, the program shows the red square at the bottom left, as in `screen/bitmap.png`. That was in Wine, and nobody has compared it with Windows.

**The arrow head.** The program puts a symbol called `D_ARROW` in every drawing with dimensions. Its help says that you can use one of your own, so `dimensions`, `gate` and `steam-engine` have ours. It's a filled triangle 0,0 1,.2 1,-.2 on MAIN, with base point 0,0.

**The DXFs.** The program leaves fills and bitmaps out, so `fills.dxf` has only the outlines and `bitmap.dxf` has no objects. That's why `steam-engine-dxf.png` is all outlines. Only polylines keep their width. Closed polylines have no mark that says they're closed, and the last corner isn't repeated, so they come back open. Points lose their kind and size, and none showed after importing `points.dxf`.

**Fonts.** Arial and Times New Roman here were the ones on a Linux machine. Imported DXF texts come in another font. Letter shapes in `screen` can differ a little from those in Windows.
