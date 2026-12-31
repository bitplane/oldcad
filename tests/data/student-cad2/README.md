# STudent-CAD2 test drawings

We drew all of these for this purpose in STudent-CAD2 3.5d (Atari ST, German, 1990), under EmuTOS. There are no names in them, and none of the maker's symbols.

| Ending | What it is |
|---|---|
| `.zei` | the drawing, as the program saved it |
| `.pi3` | the window with the same drawing, saved by the program as a DEGAS picture, 640 by 400, black and white |
| `.prn` | the same window printed by the program to a file, for a Taxan KP-810 (Epson codes, 240 dots an inch across) |
| `screen/` | every drawing opened again after a restart, at factor 1.0, only `rand` as a full page, and `hallrund`, `hall`, `onerow`, `chair`, `table` and `row` at factor 3.0. The frame of the program is cut off. A few single dots near the rows in `hall` and `row` are left from the program's marks and aren't in the files |
| `printed/` | the two prints, drawn from the print files at 100 dots an inch. The page is turned a quarter |

Files called a macro file below were saved with Macro > Sichern. The others were saved with Datei > Sichern.

Positions are x,y in the units of the file, y down, zero at the upper left. 1000 units are 1.0 cm at scale 1/1, as the program counts. The points were set on a grid of 100 with the mouse, in the hall drawings on one of 150 or 30, and we checked the numbers in the files. Objects have line type 0, width 0 and ends 0 (all plain solid), an outline, no filling and colour 1, except where it says so. The order is the order of drawing.

Texts can have the end of an older text behind them, such as "tten" from "Schatten". The program leaves it there.

| File | What is in it |
|---|---|
| leer | Nothing. The file has 0 bytes |
| linien | 23 lines. 1200 across and 100 down from 500,500, 500,700 ... 500,1500: types 1 to 6, width 1. The same from 2200,500, 2200,800 ... 2200,1700: type 1, widths 1, 3, 5, 7, 9. 1300 across and 100 down from 4000,300, 4000,600 ... 4000,2700: width 5, with end and begin 1 1, 2 1, 3 1, 1 2, 2 2, 3 2, 1 3, 2 3, 3 3, where 1 is an arrow, 2 round, 3 flat. Then thin 1700,2200 to 500,2900, 2200,2600 to 3000,2600, 3400,2900 to 3400,2100 |
| formen | One of each of the 13 kinds. Line 500,500 1500,1000. Rectangle 2000,500 3000,900. Rounded 3300,500 4500,1200. Circle 5300,700 radius 400. Ellipse 1100,1600, 800 by 300. Arc 2500,2000 radius 500, 0 to 90 degrees. Elliptic arc 4000,2000, 800 by 300, 0 to 90. The fillable ones, not filled: rectangle 300,2300 700,2900, rounded 900,2300 1500,2800, circle 2000,2600 radius 290, ellipse 3000,2700, 500 by 200, slice 5200,2000 radius 400, 0 to 90, elliptic slice 4900,2900, 800 by 100, 0 to 90 |
| muster | 41 objects. Rectangles 500 by 300, six in a row, at x 300, 1000, 1700, 2400, 3100, 3800. At y 200, 600, 1100 and 1500: filling 2 with patterns 1, 2, 2, 4, 5 ... 19, 21, 21, 22, 23, 24. At y 2000 and 2400: filling 3 with hatchings 1 to 9, 11, 11, 12. We hit the wrong square three times, so patterns 3 and 20 and hatching 10 are missing. They are in `nachtrag`. Rectangle 4700,900 5900,1300 without filling. Then with hatching 1: circle 5000,1900 radius 290, slice 5700,2000 radius 300, 0 to 90 degrees, rectangle 4700,2500 5300,2900 without outline, and 5500,2500 6000,2900 with it. The last two have type 1, width 1, ends 3 |
| bogenm | A macro file, all marked. Six columns at x 500 to 5500, from 0 to 90, 30 to 120, 90 to 270, 200 to 310, 270 to 45 and 10 to 350 degrees. In each: arc at y 400 radius 300, elliptic arc at y 1100, 300 by 200, slice at y 1900 radius 300, elliptic slice at y 2600, 300 by 100 |
| text | Sizes 12, 4, 9, 18, 24, 30: "Tuer 90" 500,500, "Holz" 500,800, "Blech" 500,1200, "Rohr" 500,1500, "Dach" 500,1900, "Tor" 500,2200. Size 12, one style each: "Fett" bold 2200,500, "Hell" light 2200,900, "Schief" slanted 2200,1200, "Strich" underlined 2200,1600, "Umriss" outlined 2200,1900, "Schatten" shadow 2200,2300. Turned: "W90" 4600,1500, "W180" 5900,500, "W270" 5200,1900. Size 9: "Groesse 12.5 m" 4000,2700 |
| ventil | A macro file. Our own symbol, the macro VENTIL: rectangle 300,300 900,700, circle 700,500 radius 100, line 900,500 1300,400, arc 1300,700 radius 200, 0 to 90 |
| macros | `ventil` and what the editing commands do to copies of it. The original. Its copy moved to 3000,300. A copy turned to the left, 4600,200 5200,1400. Those two together in the macro PAAR. A copy turned upside down, 800,1700 2000,2300, **hidden**. A copy mirrored left to right, 2100,1700 3300,2300. A copy 1.5 times as big, 3600,1900 5400,2800. 31 records |
| macload | Rectangle 4000,300 5000,900. Then `ventil` loaded as a macro and moved by 1000,1500 |
| aufgel | `ventil` loaded and taken apart. Four objects without a macro |
| satz | The macro SATZ: rectangle 500,500 900,700. Line 2000,500 2400,700 with an arrow at the end. Ellipse 1500,700, 300 by 100. Elliptic arc 600,1100, 400 by 200, 20 to 70 degrees. Slice 1600,1400 radius 300, 20 to 70. Rounded 2200,1000 2800,1200. "Tor" 2200,1500, size 12. All but the rectangle have type 1, width 1, ends 3 |
| satzl, satzr | Macro files. `satz` turned a quarter to the left, and three quarters |
| satzrund | A macro file. Turned four times. The same as `satz` but for the order of the records and the addresses |
| satzh, satzv | Macro files. `satz` turned upside down (Spiegeln hor.), and left to right (Spiegeln ver.) |
| satz15 | A macro file. `satz` made 1.5 times as big |
| einhcm, einhmt | Line 500,500 1700,900 and rectangle 2200,500 3400,1200. Drawn with cm at 1/100, and with m at 1/10. The two files are the same |
| edit | What the editing commands leave. Three lines 300 across and 800 down from 500,500, 1500,500 and 2000,500. A rectangle 4000,1200 4600,1700, after a move. "Neu" at 500,2000, which was "Alt" first. One line was deleted |
| rest | Rectangle 500,500 1500,1000. Circle 3000,1000 radius 400, and its copy at 3500,1500 |
| rand | Rectangle 360,360 24360,12360. A line near the lower right end of the sheet, 27700,11400 30700,12900 |
| garten | A practice drawing, the wiring of a garden shed. Five macros: LAMPE twice, SCHALTER, DOSE twice. Five hatched walls, a black fuse box, a bench, five dashed lines for wires, a length with two arrows, four words, and the door last |
| hallrund | A supper hall with six round tables. One unit is a millimeter of the real hall, so scale 1/10. In order: two macros THREE, 6300,2100 15000,4500 and 6300,5250 15000,7650. Each has three macros ROUND, 2400 by 2400, 3150 apart. In the first ROUND: a circle with hatching 1 at 7500,3300 radius 740, and eight circles of radius 150 at 7500,2250, 8250,2550, 8550,3300, 8250,4050, 7500,4350, 6750,4050, 6450,3300, 6750,2550. The walls are black rectangles, filling 2 with pattern 8: 3300,1650 10050,1800; 10950,1650 16950,1800; 16800,1800 16950,6900; 16800,7800 16950,7950; 3300,7950 6000,8100; 7800,7950 12300,8100; 14100,7950 16950,8100; 300,1650 3300,1800; 300,1800 450,7950; 300,7950 3300,8100; 3150,1800 3300,3600; 3150,6000 3300,6900; 3150,7800 3300,7950. The hatch, a rectangle 3150,3600 3300,6000. The counter, a rectangle 450,1800 1050,7950. The sink, rounded, 600,2850 900,3600. The stove, circles of radius 150 at 750,5250 and 750,5700. The food table, filling 2 with pattern 22, 3300,3600 4050,6000. "FOOD" 4200,4950 and "KITCHEN" 1200,4950. The doors: lines 10050,1650 10050,750 and 16950,7800 17850,7800, arcs of radius 900, 0 to 90 degrees, at 10050,1650 and 16950,7800. "SIDE DOOR" 11100,1500 and "DOOR" 17100,6600. "6 x 8 = 48" 3300,8700, size 18; the other words are size 12. 90 records |
| hall | The same hall with 64 seats, finished. Two macros ROW, 6150,2880 15750,4470 and 6150,5280 15750,6870. A ROW is two SIXTEEN, a SIXTEEN two EIGHT, 2400 apart. An EIGHT is the table, 2400 by 750 with hatching 1, and two FOUR, the lower one turned upside down. A FOUR is two TWO, 1200 apart, a TWO is two CHAIR, 600 apart. The first table is 6150,3300 8550,4050. The walls and the rest as in `hallrund`, but with "8 x 8 = 64". Then, with type 1, width 1 and ends 3: the clear way, filling 2 with pattern 15 and no outline, 3300,1800 16800,2700; 15900,2700 16800,7950; 3300,7050 15900,7950. The windows, rectangles 6000,7950 7800,8100 and 12300,7950 14100,8100. "SUPPER FOR 60" 300,1350, size 18. A bar of six meters: black 10800,8400 12300,8700 and 13800,8400 15300,8700, empty 12300,8400 13800,8700 and 15300,8400 16800,8700. "6 m" 16950,8700, size 12. 301 records, with macros six deep |
| onerow | `hall` without the second ROW, and with "4 x 8 = 32". 170 records |
| chair | A macro file. CHAIR out of `hall`: a black back 6240,2880 6660,2940 and a seat, a rectangle 6240,2940 6660,3300 |
| table | A macro file. The first EIGHT out of `hall`, 6150,2880 8550,4470, with eight chairs. 32 records |
| row | A macro file. The first ROW out of `hall`, 6150,2880 15750,4470, with 32 chairs. 131 records |
| nachtrag | The three fillings that `muster` doesn't have. Rectangles 1000 by 600 at 500,500, 2000,500 and 3500,500: pattern 3, pattern 20, hatching 10 |

## Files that other software wrote

The ones in `written/` were put together record by record, to see what STudent-CAD2 does with things that its menus don't make. It opened them all, and the pictures are its whole screen at factor 1.0, only `MADE` at 1.4. Position 0,0 is at 1,61 from the upper left.

| File | What is in it |
|---|---|
| ORDR | Black and patterned squares over each other, some in macros. Things are drawn in the order of their own records, wherever the record of the macro is. White boxes, lines and a white text on nothing |
| BACK | Texts, dashed lines and white things on a black rectangle. A text has white paper behind it, and so have the gaps in a line. A white text is a white block |
| SMAL, BIGT | "Qg Hxp" in sizes 16 and 4, and 18 and 24: plain, bold, light, slanted, underlined, outlined, and bold and slanted |
| ENDS | Arrows and round ends on lines of widths 1 to 9 and others. A line that's too short for its arrow gets a round end |
| ARCS | Arcs and slices with odd angles, and small rounded boxes |
| MADE_OURS, MADE | One of each thing that a writer can say, and the same after STudent-CAD2 saved it |
| CHNG | `macros` with a macro renamed, one line fewer, and a text and a grey triangle more, saved by STudent-CAD2 |
