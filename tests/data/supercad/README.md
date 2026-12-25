# SuperCAD test drawings

We drew all of these for this purpose in SuperCAD (Atari ST, German, 1987), under EmuTOS. There are no names in them, and none of the makers' symbols.

| Ending | What it is |
|---|---|
| `.zng` | a drawing, as the program saved it: up to six layers and one symbol file |
| `.bid` | one layer saved by itself |
| `.smd` | a symbol file saved by itself |
| `screen/` | every file opened again after a restart, in the normal view, without the program's frame. 4 units are one dot, and the picture begins at y 4. For the two symbol files it's the page of symbols. `-zoom1` and `-zoom2` in a name: zoomed in once, 2 units a dot, and twice, 1 unit a dot |

Positions are x,y in the units of the file, y down, zero at the upper left corner of the sheet. A unit is 1/320 inch, 0.0794 mm. We clicked the points with the mouse and then checked the numbers in the files. Angles are in degrees, counterclockwise from the right; the files have tenths. Lines have type 1 (solid), width 1 and plain ends, and everything is on layer 1, except where it says so. The order is the order of drawing.

The sheet, the unit, the zoom and the background aren't in the files. We also saved `plinie` with A4 sideways, with A3, in inches, on a black background and zoomed in, and got the same bytes each time.

| File | What is in it |
|---|---|
| leer.zng | Nothing but an empty layer 1 |
| linien.zng | 22 lines. 600 across and 20 down from 120,128, 120,208 ... 120,528: types 1 to 6. 600 across and 40 down from 120,728, 120,848, 120,968, 120,1088: widths 1, 3, 5, 7. 800 across and 40 down from 1200,128, 1200,248 ... 1200,1088: width 3, begin and end 0 0, 0 1, 0 2, 1 0, 1 1, 1 2, 2 0, 2 1, 2 2, where 0 is plain, 1 an arrow, 2 round. A chain 2160,128 2400,248 2240,488 2440,728, width 3 |
| formen.zng | Filled with pattern 1: slice 240,188 radius 120, 30 to 130 degrees; elliptic slice 640,188, 160 by 80, 200 to 330; rectangle 920,88 1240,288; circle 1480,188 radius 120; ellipse 1880,188, 160 by 80. The same five hollow, 400 lower, type 2, width 3; the program draws them solid. Arc 240,1048 radius 160 and elliptic arc 640,1048, 200 by 100, both 20 to 130, with an arrow at the begin and a round end. Four lines, width 3: 1040,928 1440,888 1600,1128 1160,1248 and back. A flood fill from 1280,1048, pattern 10 |
| muster.zng | Filled rectangles 200 by 112 with patterns 0 to 35, nine in a column, at x 120, 400, 680, 960 and y 48, 200 ... 1264. Then at the right a rectangle 1360,48 1560,160, pattern 0; circle 1460,368 radius 112, pattern 30; ellipse 1460,648, 160 by 80, pattern 19; slice 1360,1008 radius 200, 20 to 90 degrees, pattern 9; elliptic slice 1360,1288, 240 by 100, 20 to 90, pattern 8 |
| text.zng | Height 10, plain, not turned, except where it says so. "Tor 4" 120,108. "Dach 5" 120,228, height 16. "Holz 6" 120,348, 18. "Blech 9" 120,468, 22. "Rohr 1" 120,588, 5. "Glas 3" 120,708, 9. At x 720: "Fett" y 108 bold, "Hell" 228 light, "Schief" 348 slanted, "Strich" 468 underlined, "Hohl" 588 outlined, "Schatten" 708 shadow, "Beides" 848 bold and slanted. "W90" 1360,408, "W180" 1840,168, "W270" 2160,168, turned by those degrees. At x 120: "A" 968, "AB" 1048, "ABC" 1128, "A B C D E F" 1208, "Tor 12 mm breit" 1288 |
| ebenen.zng | Six layers. On layer n, with d = 360(n-1) and e = 80(n-1): lines 160,168 400,168 400,568 160,328, moved by d,e, of type n, and the text "E" and n at 160,728 moved by d,e |
| ebenenv.zng | The same, saved with layer 3 hidden and after layer 2 had been saved by itself. Only the length at the start of layer 2 differs, 61 for 0. Hiding isn't saved |
| ebene2.bid | Layer 2 of `ebenen` |
| fuell.zng | An outline of four lines, 1040,928 1440,888 1600,1128 1160,1248 and back, with a flood fill from 1280,1048, pattern 10. On top a filled rectangle 1200,968 1360,1088 and a circle 600,528 radius 160, both pattern 32, and a circle 760,528 radius 160, pattern 2, which covers a part of the first one |
| fuellauf.zng | The same outline without its last side, and the same fill. **It fills the whole sheet** |
| spalt.zng | **At which gap does a fill leak?** Drawn zoomed in twice. Six solid cells, rectangles 180 by 150, at x 8, 208, 408 and y 12, 182. In each a chain of five lines, a box 36,42 160,130 in the first cell, with a gap in its lower side that begins at x 96 and is 1, 2, 3, 4, 6 and 8 wide. Then a flood fill in each, 96,82 in the first cell, pattern 10. A leak fills the rest of the cell. In the normal view the last one leaks, zoomed in once the last three, zoomed in twice all but the first |
| strich.zng | **Does a dashed outline hold a fill?** Six solid rectangles 360 by 280, at x 40, 440, 840 and y 32, 352. In each a rectangle 200 by 152, 80 further right and 64 further down, of types 1 to 6. Then a flood fill in each, 180 right and 140 down, pattern 10. Only the solid one holds. **Zoomed in once, the program hangs at the fifth fill**, so that picture ends there |
| strich2.zng | The same with type 2 in all five dashed cells. This one can be zoomed |
| bidtest.zng | `fuell`, with `ebene2.bid` loaded as layer 5. Layers 2, 3, 4 and 6 aren't there |
| symbole.zng | A symbol file with one symbol, WINKEL: lines -120,-120 120,-120 120,120 -120,0 and back, a filled rectangle -96,-104 -40,-72, pattern 8, a circle 60,-40 radius 32, "R" at 0,-60. On the layer first the shapes that it was made from, with the middle at 360,288. Then 11 copies, 360 apart, five in a row, from 800,248. In order: as it is; turned 90; turned 270; mirrored left to right (2); mirrored upside down (1); scale 12; scale 9; turned 90, then mirrored left to right, **stored as turn 90, mirror 1**; turned 180; scale 14; scale 8 |
| winkel.smd | The symbol file of `symbole` |
| symbole.bid | The layer of `symbole`, saved after opening it again. So it has the name SYMBOLE for symbol file 1. **It hasn't got the symbol itself**. For the picture we loaded `winkel.smd` as well |
| ring.smd | One symbol, RING: a circle -20,0 radius 80 and a rectangle -60,-40 100,40 |
| zweidat.bid | A layer with symbols from two files, WINKEL as file 1 and RING as file 2. A filled rectangle 240,168 360,288, pattern 0, WINKEL at 1400,248 and RING at 1000,248. The program can't save a whole drawing with two symbol files |
| plinie.zng | One line, 240,168 to 644,248 |
| pfein.zng | `plinie` and a line 211,86 to 309,166, drawn zoomed in once |
| pfeiner.zng | `pfein` and a line 110,43 to 159,83, drawn zoomed in twice |
| kasten.zng | A practice drawing, a nesting box at 1:4. Layer 1: the front, a rectangle 480,408 952,1168, its hole, a circle 716,608 radius 52, and the roof, a filled rectangle 440,360 992,408, pattern 29. In section, the walls 1440,1168 1440,408 1920,288 1920,1168 and 1472,1136 1472,432 1888,328 1888,1136, the roof 1392,420 1952,280 1952,248 1392,388, and a flood fill from 1456,728 with pattern 25. Four copies of the symbol SCHRAUBE, a circle of radius 16 with a line across, at 520,468, 912,468, 520,1108 and 912,1108. Layer 2: four lines with arrows at both ends, 480,1248 952,1248, 360,408 360,1168, 1440,1248 1920,1248, 2040,288 2040,1168, and the numbers "150" 664,1316, "152" 1632,1316, "240" 336,832 and "280" 2112,776, the last two turned by 90. Layer 3: "NEST BOX 1:4" 960,128, bold, height 18 |
