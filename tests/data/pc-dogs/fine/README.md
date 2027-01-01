# PC-DOGS 3.1B: one of each, and pairs

Small test drawings for a reader of PC-DOGS drawings. We drew them for this purpose in the free edition of PC-DOGS 3.1B for DOS (PAFEC Ltd. of Nottingham, January 1988), run in DOSBox-X. They add to the first set in `programs/pc-dogs/testdata`, which has the larger drawings.

## Files

For every name:

- `NAME`, with no extension, is the program's own drawing.
- `NAME.CPS` is the same drawing as text, made by "Compress Drawing File" in the main menu. It holds the same numbers as `NAME`.
- `NAME.PLT` is its plot file (`FA17`), made after it was opened again. The initials `XX` and the date 1 January 1988 in it were set for this.
- `NAME.HP` is that plot as HP-GL, which `HPGL.EXE` from the same disks sent to the serial port. 40 steps are 1 mm.
- `pictures/NAME.png` is the program's screen after a restart with the drawing opened again. `pictures/NAME-zoom.png` is a window of it (`VS9`), for letters and numbers that are too small on the whole sheet, which the program draws as a bow tie.

Every drawing was opened again after a restart and saved. That changes only the two counters of openings (numbers 101 and 500 of block 1). `ALLWIN.PLT` is a plot file of `ALL` made with a window on the screen, from 30,30: the program plots the window only, with its lower left corner as 0,0, and cuts lines and arcs at its edges (the drawing was a copy called `WIN`, which is the name in the file).

Each drawing was made by a parametric file, in a fresh start of the program, in the drawings folder. The symbol `FLAG` comes from the first set's `testdata/SSPUBL`; the drawings can be read without it.

Sizes are mm on paper, as they are in the file, x,y from the lower left corner, y up. Unless a row says otherwise: sheet 420 by 297, unit mm, scale 1:1, view 1, pen 1, solid line, text 5 high, upright, held at the left.

Some pictures are the same, because the difference doesn't show on the screen: `LINE` and `LINEV0` (another view), `LINEPEN2` and `LINEPCH` (the same drawing by two ways), `LINEDEL` and `SYMDEL` (nothing left), and on the whole sheet `TXT`, `TXTSLNT`, `TXTUND` (small letters are a bow tie; see the zooms) and `TXTBIG`, `TXTRESIZ`.

## The pairs

"Line" is `LINE`: one line from 40,40 to 140,40.

| File | What is in it | Pair of, and what differs |
|---|---|---|
| LINE | The line | base |
| LINEPEN2 | Line in pen 2 | LINE: pen |
| LINEPCH | Line drawn in pen 1, then changed to pen 2 (`LT20`) | LINEPEN2: how it got there (the drawing is the same) |
| LINEDASH | Line in short dashes (`LT2`) | LINE: line type |
| LINEV0 | Line in view 0 | LINE: view |
| LINEDEL | Line, then deleted (`DE2`): it stays in the file | LINE: deleted |
| LINEMOV | Line, then moved up by 30 (`DR1`): the old one stays as deleted, the new one is 40,70 to 140,70 | LINE: moved |
| LINEROT | Line, then turned 30 degrees round 40,40 (`DR4`), ending at 126.60,90 | LINE: turned |
| LINEMIR | Line, a chain line 30,60 to 160,60, and the line mirrored in it (`DR3`) to y 80 | LINE: mirrored |
| LINEORIG | User origin moved to 20,20 (`FA2`), then a line typed from 20,20: the same place on the sheet as LINE | LINE: the origin, which is stored with the view |
| ORDAB | 40,40 to 140,100 in pen 1, then 40,100 to 140,40 in pen 2 | ORDBA: order |
| ORDBA | The same two, pen 2 first | ORDAB |
| RECT | Four lines, 40,40 to 140,100 | POLYOPEN: closed |
| POLYOPEN | The first three of them, drawn as one run (`LN1`) | RECT |
| CIRCLE | Circle, centre 100,100, radius 30, drawn with an end of `A=360`: the sweep is 360.000032 | |
| ARCACW | Arc round 100,100 from 130,100, 90 degrees anticlockwise (`LN5`) | ARCCW: direction |
| ARCCW | The same clockwise (`LN4`) | ARCACW |
| ARCZERO | Arc round 100,100 from -45 to 45 degrees, across 0 | |
| PERPANG | LINE's line, a perpendicular from 60,100 down to it (`LN9`), and a line from 100,40 at 30 degrees to it (`LN10`), 69.5 long | |
| TANGENT | Circles round 60,100 radius 20 and 160,100 radius 30, and their common tangent (`LN11`) | |
| PARALLEL | LINE's line and three parallels 10 apart above it (`LN14`) | |
| FIXARC | Circle of fixed radius 25 through 80,100 and 110,100 (`LN28`): the short arc, centre 95,120 | FIXFULL |
| FIXFULL | The same after `LN27`: the whole circle | FIXARC: arc or circle |
| TXT | "ABC 123" at 40,40 | base for the text rows |
| TXTBIG | 10 high | TXT: height |
| TXTRESIZ | TXT, then its height changed to 10 (`TE23`): the old text stays as deleted | TXTBIG: history |
| TXTANG | At 45 degrees | TXT: angle |
| TXTSLNT | Slanted letters (`TE10`) | TXT: slant |
| TXTUND | Underlined (`TE16`) | TXT: underline |
| TXTMID | Held in the middle (`TE30`), at 40,40. The file has the lower left corner, 25,40 | TXT: justification |
| TXTLONG | "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 TWICE OVER", 65 letters | TXT: length |
| TXTACC | "é ü ñ Å ° ± µ £", typed as bytes of code page 437, which is how they are stored. The screen draws only some of them, and as other signs | TXT: letters |
| DIM | A line 40,40 to 140.25,40 and its length (`DI2`), "100", placed at 90,70 | base for the dimension rows |
| DIMBRK | Arrows broken for the number (`DI3`) | DIM: arrows |
| DIMOUT | Arrows outside (`DI4`) | DIM: arrows |
| DIMDEC | Two decimals (`DI13`): "100.25" | DIM: decimals |
| DIMTOL | Tolerance 0.5 (`DI14`): "100*0.5", drawn with a plus-minus sign | DIM: text |
| DIMOWN | Own text (`DI26`): "ABOUT A HUNDRED" | DIM: text |
| DIMCOPY | DIM, and a copy of it at half size (`CP1`) with its line from 60,140. The copy's number is worked out again: "50", 2.5 high | DIMCPOFF |
| DIMCPOFF | The same after `DI34`, recalculation off: the copy says "100" | DIMCOPY: the copy's number |
| DIMARROW | A line 40,40 to 140,100 dimensioned level (`DI11`, 0 degrees): "100" | DIM: direction |
| HATBOX | Box 40,40 to 120,100, hatched with `HA2`: 5 apart at 135 degrees | base for the hatch rows |
| HATSPACE | 10 apart (`HA12`) | HATBOX: spacing |
| HATANG | At 30 degrees (`HA16`) | HATBOX: angle |
| NUMFRAC | A line 10.01,20.002 to 133.466,20.791, and one 0.001 long at 50,50 | |
| NUMNEG | User origin at 200,150, then a line from -160,-110 with length 100: on the sheet 40,40 to 140,40 | LINE: typed with negative numbers |
| NUMEDGE | Points typed off the sheet are put on its edge: from -20,50 with length 60 is 0,50 to 60,50; from 400,100 with length 60 ends at 420,100; from 40,200 with length -60 ends at 0,200 | |
| NUMBIG | Unit m, scale 1:1000: a line 150 m long at 20,30 m, so 20,30 to 170,30 on the sheet, and its length "150" | |
| SCALE21 | Scale 2:1: a line typed from 10,20 with length 50, stored 20,40 to 120,40 | |
| SYMTURN | FLAG at 100,100, turned a quarter anticlockwise | first set's SYM1: angle |
| SYMDEL | FLAG at 40,40, then deleted (`DE6`): header and four members stay, marked deleted | first set's SYM1: deleted |
| COPYROT | LINE's line and three turned copies of it (`CP5`, `CP4`): 30, 60 and 90 degrees round 40,40 | |
| SHEETA0 | On an A0 sheet (`PAP=A0`), 1189 by 841: LINE's line and "A0" at 1000,700 | LINE: sheet |
| ALL | A bit of everything: box, circle (start and end the same, sweep exactly 360), hatching 6 apart, dimension, clockwise arc, chain line, dashed line in pen 2, text 10 high, FLAG, a construction point at 350,50, and a line in view 0 | |

## What isn't here

- The free edition writes no DXF, no IGES and no archive, and has only views 0, 1 and C and no private symbol file.
- Ellipses and fills other than close hatching lines aren't in the program's menus.
- Tables of several hundred objects, tiles, user line types, view C and parametric sizes are in the first set.

## How they were read

`notes/tools/fine_pars.py` holds the lines of every parametric file, `fine_run.py` and `fine_hp.sh` are how they were run, and `check_fine.py` (beside `pcdogs.py`) compares every drawing and its `.CPS` with the numbers above: no differences.
