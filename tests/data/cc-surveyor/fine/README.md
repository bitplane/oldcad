# CC-SURVeyor 4 test drawings, one of each kind

Made on 1 January 2027 in the shareware version of CC-SURVeyor 4 (CC-COGO and CC-PLOT of 13 December 1990, by CIVILcomp), in DOSBox-X. All numbers were typed. The land is invented and there are no names in the files. A first set of 17 surveys of bigger jobs is in `../../testdata`.

Each survey is `.ccc` (points, heights, descriptions, lines, curves), `.lay` (layer names, line types, point ranges) and `.dxf` (exported by CC-PLOT "by object" with 4 decimals, after opening the survey again). Coordinates in the table are north, east, in feet; in the DXF east is x. Points are on layer 1, CONTROL, line type 1, unless it says otherwise. "Curve 1-2 round 3" is from point 1 to point 2 with centre 3.

Every survey was opened again in a freshly started CC-COGO. Its picture shows the screen plot (above) and the program's list of the points (below). The screen plot zooms to the points, so where there are curves it was zoomed out twice. The list shows at most the last 17 points.

A number typed with more than 12 characters is cut by the program: the last character typed takes the 12th place (`2043.30127019` is stored as `2043.3012709`).

**`many99.dxf` is not complete.** CC-PLOT, opening `many99`, shows and exports 86 of its 99 points and 79 of its 90 lines: points 1 to 7, 32, 33 and 96 to 99 are missing, both "by object" and "by layer". CC-COGO shows all of them. Why isn't known.

**Big numbers are written wrong in exports.** `ptlarge.ccx` has `C%` in place of the first two characters of each number, and `ptlarge.dxf` has `%` in two of its texts' fields (`C%000.00`, `%10000001.12380`). `ptlarge.ccc` and the DXF point are right.

## Surveys

| File | What is in it | Pair of | What differs | Picture | Opened again |
|---|---|---|---|---|---|
| `altlayer` | points 1 to 7 in a row, 2 4 6 moved to layer 2, chain 1 to 7 | line | layers alternate | `pictures/altlayer.png` | yes |
| `circle3` | full circle of radius 50 as three 120 degree curves 1-2, 2-4, 4-1 | curvecw | three curves | `pictures/circle3.png` | yes |
| `curlay4` | current layer set to 4 (EASEMENT) before the points were entered | line | layer, set beforehand | `pictures/curlay4.png` | yes |
| `curve170` | 170 degree curve clockwise from north of the centre | curvecw | angle | `pictures/curve170.png` | yes |
| `curveccw` | the same arc drawn from 2 to 1: anticlockwise | curvecw | direction | `pictures/curveccw.png` | yes |
| `curvecw` | quarter curve from 1 (north of centre) to 2 (east of it), centre 3: clockwise | - | - | `pictures/curvecw.png` | yes |
| `curveeas` | 90 degree curve across east of the centre, from bearing 45 to 135 | curvenor | where it lies | `pictures/curveeas.png` | yes |
| `curvenor` | 90 degree curve across north of the centre, from bearing 315 to 45 | - | - | `pictures/curvenor.png` | yes |
| `curveune` | curve 1 to 2 round 3 where the two radii differ: 50 and 80 | curvecw | radii differ: no curve stored | `pictures/curveune.png` | yes |
| `dshape` | line 1 2 and curve from 2 to 1 round 3 (half circle, 180 degrees) | curvecw | line and half circle | `pictures/dshape.png` | yes |
| `every` | a bit of everything: 9 points, boundary 1-2-3-4-1 on layer 3 (line type 5), curve 6 to 7 round 5 on layer 1 (line type 3), one point on layer 2 and one on layer 7, heights and descriptions | - | - | `pictures/every.png` | yes |
| `hole` | square of side 200 (points 11 to 14) with the circle of circle3 inside | circle3 | square round it | `pictures/hole.png` | yes |
| `lay1st` | line, only point 1 on layer 3 | line | layer of point 1 | `pictures/lay1st.png` | yes |
| `lay2nd` | line, only point 2 on layer 3 | line | layer of point 2 | `pictures/lay2nd.png` | yes |
| `laydash` | line, linetype of layer 1 changed to 2 (dashed) | line | line type of layer 1 | `pictures/laydash.png` | yes |
| `layer3` | line, both points changed to layer 3 (BOUNDARY) | line | layer | `pictures/layer3.png` | yes |
| `layer7` | line on layer 7 (UTILITY) | layer3 | layer | `pictures/layer7.png` | yes |
| `laylong` | line, layer 1 renamed, typed "Ab c,d-123456" | layname | name too long | `pictures/laylong.png` | yes |
| `layname` | line, layer 1 renamed from CONTROL to FENCE | line | name of layer 1 | `pictures/layname.png` | yes |
| `line` | as twopts, plus line 1 2 | twopts | the line | `pictures/line.png` | yes |
| `lineeras` | line 1 2 drawn, then erased | line | line erased: as twopts | `pictures/lineeras.png` | yes |
| `lineover` | BROKEN BY THE PROGRAM. As many99, but 178 lines were typed (9 along the rows of 11, then 11 along the columns of 9). The file was saved with lines scrambled and the descriptions of points 1 to 12 overwritten; opened again, it shows no lines, heights or descriptions | many99 | too many lines | `pictures/lineover.png` | yes |
| `linepdel` | line 1 2 drawn, then point 2 deleted | line | end point deleted | `pictures/linepdel.png` | yes |
| `linerev` | as line, drawn from 2 to 1 | line | direction | `pictures/linerev.png` | yes |
| `linetwic` | as line, drawn twice | line | nothing: same files | `pictures/linetwic.png` | yes |
| `linetwir` | line 1 2 drawn, then drawn again from 2 to 1 | line | nothing: same files | `pictures/linetwir.png` | yes |
| `many99` | 99 points in 9 rows of 11, 20 apart from (1000,2000), heights 0.1 to 9.9, descriptions R1C1 to R9C11; 90 lines along the rows. The points were read in with File > Import, the lines typed | - | - | `pictures/many99.png` | yes |
| `moved` | line 1 2 moved 50 north and 50 east with Rotate/translate: now (1050,2050)-(1050,2150) | line | moved | `pictures/moved.png` | yes |
| `point` | point 1 at N 1000, E 2000; no height, no description | - | - | `pictures/point.png` | yes |
| `polyopen` | open chain 1 2 3: (1000,2000) (1000,2100) (1100,2100) | line | a second line | `pictures/polyopen.png` | yes |
| `ptaccent` | point 1, description typed as caf and Alt+130 on the number pad (é in code page 437) | ptdesc | a letter above 127 | `pictures/ptaccent.png` | yes |
| `ptagain` | point 1 at 1000,2000 height 5 OLD, then entered again at 1050,2050 height 6 NEW | point | point entered twice | `pictures/ptagain.png` | yes |
| `ptbase` | point 1 at N 1000, E 2000, height 12.5, description POST | pthgt | description | `pictures/ptbase.png` | yes |
| `ptdel` | points 1 2 3, then point 2 deleted | ptorder | point 2 deleted | `pictures/ptdel.png` | yes |
| `ptdesc` | as point, description POST | point | description | `pictures/ptdesc.png` | yes |
| `ptdesc12` | as point, description typed as ABCDEFGHIJKLMN (14 characters) | ptdesc | long description | `pictures/ptdesc12.png` | yes |
| `pthgt` | as point, height 12.5 | point | height | `pictures/pthgt.png` | yes |
| `pthzero` | point 1, height typed as 0, ZERO | ptdesc | height typed as 0: same bytes but the word | `pictures/pthzero.png` | yes |
| `ptlarge` | point 1 typed as N 9999999.12345678, E 8888888.5, height 9999.999, LARGE | point | size of numbers | `pictures/ptlarge.png` | yes |
| `ptlower` | as point, description post in lower case | ptdesc | lower case | `pictures/ptlower.png` | yes |
| `ptneg` | point 1 at N -1000.5, E -2000.25, height -3.25, NEG | point | signs | `pictures/ptneg.png` | yes |
| `ptnum99` | point number 99 instead of 1 | point | point number | `pictures/ptnum99.png` | yes |
| `ptorder` | points entered in the order 3, 1, 2 | twopts | a third point, entry order | `pictures/ptorder.png` | yes |
| `ptpunct` | as point, description typed as a,b;"c" d | ptdesc | spaces, comma | `pictures/ptpunct.png` | yes |
| `ptsmall` | point 1 typed as N 0.00000001, E 0.5, height 0.001, SMALL | point | size of numbers | `pictures/ptsmall.png` | yes |
| `rectangl` | rectangle 60 north by 100 east: 1 (1000,2000), 2 (1000,2100), 3 (1060,2100), 4 (1060,2000) | triangle | shape | `pictures/rectangl.png` | yes |
| `scaled` | line 1 2 scaled by 2 about point 1 | line | scaled | `pictures/scaled.png` | yes |
| `triangle` | closed chain 1 2 3 1 | polyopen | closing line | `pictures/triangle.png` | yes |
| `turned` | line 1 2 turned about point 1 from bearing N90E to N60E | line | turned | `pictures/turned.png` | yes |
| `twolines` | two separate lines 1 2 and 3 4 | polyopen | not joined | `pictures/twolines.png` | yes |
| `twopts` | points 1 (1000,2000) and 2 (1000,2100), no line | point | second point | `pictures/twopts.png` | yes |

## Plot settings

The survey `every` saved under another name, opened in CC-PLOT, one setting changed, and plotted. Each is also there as `.ccc`, `.lay` and `.dxf`. `NAME.set` is what the program wrote beside the survey, `NAME.plf` the plot file. The picture is CC-PLOT's screen after a restart and opening the survey again (above) and our own drawing of the `.plf` (below). The program reads the `.set` back: `slayoff` comes up with the layer off and `stext` with the height 0.2. The rotation isn't stored, so `srot30` comes up unturned. The pictures of `sbase`, `ssheetb`, `ssheete` and `suser` are the same, since the sheet size only moves the numbers in the plot file.

| Files | Setting | Picture |
|---|---|---|
| `sbase` | scale 40 ft to 1 inch, sheet A, HPGL | `pictures/sbase.png` |
| `sscale` | scale 20 | `pictures/sscale.png` |
| `ssheetb` | sheet B | `pictures/ssheetb.png` |
| `ssheete` | sheet E | `pictures/ssheete.png` |
| `suser` | user sheet, 12 and 15 typed | `pictures/suser.png` |
| `srot30` | view rotated 30 degrees | `pictures/srot30.png` |
| `stext` | text height 0.2 inch | `pictures/stext.png` |
| `sparts` | point numbers and heights switched off | `pictures/sparts.png` |
| `slayoff` | layer BOUNDARY switched off | `pictures/slayoff.png` |
| `spens` | multi-pen plotter: lines pen 2, BOUNDARY pen 5 | `pictures/spens.png` |
| `sdm` | Houston Instruments (DM/PL) instead of HPGL | `pictures/sdm.png` |

## Exports and prints

| File | What it is |
|---|---|
| `every.dxf` | by object, 4 decimals |
| `everylay.dxf` | the same survey "by layer": no colours or line types |
| `everyd0.dxf` | by object, typed 0 decimals |
| `every.ccx`, `ptpunct.ccx`, `ptaccent.ccx`, `ptlarge.ccx`, `ptsmall.ccx`, `ptneg.ccx` | points exported by CC-COGO |
| `every-serial.plf` | raw bytes that Pen plot sent to the serial port |
| `every-dot.prn` | raw bytes of a dot matrix plot (Epson LQ, paper width 8) |

## Not here

- Text, dimensions, hatching, symbols, blocks, fills, polylines, circles, ellipses and splines: the program has none of them. A circle is three curves (`circle3`), and a chain of lines is stored as single lines.
- An empty survey: Save is grey while there are no points.
- Curves of 180 degrees and more, which come out wrong: see `curvbig` in the first set. `dshape` has one of exactly 180.
- Contours and nets: the shareware copy can't make them. The first set has a hand-written `.net` and `.tic`.
- More than 99 points: the shareware limit.
- Heights of 99999.999: the field didn't take it.
