# Fine test drawings: Micro CADAM Cornerstone 1.3C (DOS, 1993)

One kind of thing in each drawing, with typed positions, and pairs that differ in one thing. All were drawn and filed in the program itself, by script (`tools/`), under FreeDOS 1.4 in QEMU with the clock fixed at 1 June 1993. The program was then started again, each drawing was called, and the picture is what it showed.

- `drawings/LINE`, `CURV`, `DIMS`, `PART`: four groups as the program keeps them. A drawing is `MC0nnnnn.XXX`; `DATA00.XXX`, `DATA11.XXX` and `GROUPCTL.XXX` are the directory of the group. Copy a folder to `\MCADAM\` and log on as `LINE,DATA`.
- `dxf/`: every drawing from the program's own translator (`OUTPP`, `ETMAINP`, `CMLDXF`). `cml/`: the file the translator writes on the way.
- `plot/`: HPGL from `PLOT`, for the five drawings with plot data. The others have none, and then the program sends nothing. PLOT-ANGLE-90 gives only pen commands: turned about its corner, the drawing falls outside the paper.
- `pictures/`: the program's screen, 640 x 480. Window scale 1, 75 pixels to the inch, 0,0 at pixel 320,242.

Units are inches unless the table says so. "About" marks a place that was clicked: the true value is the nearest pixel (1/75 inch), and `read_mc.py` lists it. Unless something else is said, a drawing has the point 0,0 that every new drawing gets, and a line drawn between two points also makes a point at each end. A circle makes one at its centre.

A pair differs in what the table says, and always also in the name, file number and time in the header.

## The drawings
| drawing | file | what is in it | pair of | picture, DXF, CML | opened again |
|---|---|---|---|---|---|
| EMPTY | LINE/MC010001.XXX | nothing drawn; only the point at the origin that every new drawing has |  | empty | yes |
| POINT | LINE/MC010002.XXX | one point (1,1) | EMPTY | point | yes |
| POINT-NEGATIVE | LINE/MC010003.XXX | one point (-1.5,-0.75) | POINT | point-negative | yes |
| LINE | LINE/MC010004.XXX | line (-2,-1) to (2,1), drawn point to point, the base of most pairs | EMPTY | line | yes |
| LINE-REVERSED | LINE/MC010005.XXX | the same line from (2,1) to (-2,-1) | LINE | line-reversed | yes |
| LINE-LEVEL | LINE/MC010006.XXX | line (-2,1) to (2,1) | LINE | line-level | yes |
| LINE-UPRIGHT | LINE/MC010007.XXX | line (1,-1) to (1,1) | LINE | line-upright | yes |
| LINE-FRACTIONS | LINE/MC010008.XXX | line (-1.23456,-0.98765) to (2.71828,1.41421) | LINE | line-fractions | yes |
| LINE-HUGE | LINE/MC010009.XXX | line (-9000,-8000) to (9000,8000) | LINE | line-huge | yes |
| LINE-TINY | LINE/MC010010.XXX | line (0,0) to (0.002,0.001) | LINE | line-tiny | yes |
| LINE-LENGTH | LINE/MC010011.XXX | /HORIZ/LENGTH/: level line from (-1,1), 1.5 long, to the right | LINE-LEVEL | line-length | yes |
| LINE-HORIZ-UNLIM | LINE/MC010012.XXX | /HORIZ/UNLIM/ at Y 1: level line without ends | LINE-LENGTH | line-horiz-unlim | yes |
| LINE-VERT-UNLIM | LINE/MC010013.XXX | /VERT/UNLIM/ at X 1: upright line without ends | LINE-HORIZ-UNLIM | line-vert-unlim | yes |
| LINE-DASH | LINE/MC010014.XXX | style DASH | LINE | line-dash | yes |
| LINE-CL | LINE/MC010015.XXX | style CL (centre line) | LINE | line-cl | yes |
| LINE-PHAN | LINE/MC010016.XXX | style PHAN (phantom) | LINE | line-phan | yes |
| LINE-NC | LINE/MC010017.XXX | style NC | LINE | line-nc | yes |
| LINE-BRK | LINE/MC010018.XXX | style BRK (break line) | LINE | line-brk | yes |
| LINE-HEAVY | LINE/MC010019.XXX | style SOLID, weight H | LINE | line-heavy | yes |
| LINE-MEDIUM | LINE/MC010020.XXX | style SOLID, weight M | LINE | line-medium | yes |
| LINE-LIGHT | LINE/MC010021.XXX | style SOLID, weight L | LINE | line-light | yes |
| LINE-DASH-HEAVY | LINE/MC010022.XXX | style DASH, weight H | LINE-DASH | line-dash-heavy | yes |
| LINE-COLOR1 | LINE/MC010023.XXX | colour 1 (green) | LINE | line-color1 | yes |
| LINE-COLOR2 | LINE/MC010024.XXX | colour 2 (cyan) | LINE | line-color2 | yes |
| LINE-COLOR3 | LINE/MC010025.XXX | colour 3 (red) | LINE | line-color3 | yes |
| LINE-COLOR11 | LINE/MC010026.XXX | colour 11 (R,G,B 33,0,33) | LINE | line-color11 | yes |
| LINE-COLOR7 | LINE/MC010027.XXX | colour 7 | LINE | line-color7 | yes |
| LINES-CHAIN | LINE/MC010028.XXX | two lines in chain mode: (-2,-1) (1,-1) (2,1) | LINE | lines-chain | yes |
| LINES-CLOSED | LINE/MC010029.XXX | three lines in chain mode: (-2,-1) (1,-1) (2,1) and back | LINES-CHAIN | lines-closed | yes |
| MULTILINE | LINE/MC010030.XXX | /MLT/ with grid 0.25: (-2,-1) (0,-1) (0,1) (1,1), indicated, so on the grid | LINES-CHAIN | multiline | yes |
| LINE-HIDDEN | LINE/MC010031.XXX | the line put in NO SHOW | LINE | line-hidden | yes |
| LINE-ERASED | LINE/MC010032.XXX | the line erased; its end points stay | LINE | line-erased | yes |
| LINE-ERASED-PACK | LINE/MC010033.XXX | the line erased, then /PACK/ | LINE-ERASED | line-erased-pack | yes |
| LINE-SHORTENED | LINE/MC010034.XXX | line (-2,0) to (2,0), right end moved to about (1,0) with RL /ENDS/ | LINE-BROKEN | line-shortened | yes |
| LINE-BROKEN | LINE/MC010035.XXX | line (-2,0) to (2,0), broken at about (0.5,0) with RL /BREAK/ | LINE-SHORTENED | line-broken | yes |
| CORNER-SHARP | LINE/MC010036.XXX | lines (-0.5,-1)-(1,-1) and (-1,-0.5)-(-1,1) brought together, radius 0 |  | corner-sharp | yes |
| CORNER-ROUND | LINE/MC010037.XXX | lines (-1,-1)-(1,-1) and (-1,-1)-(-1,1), corner radius 0.5 |  | corner-round | yes |
| CORNER-NOTRIM | LINE/MC010038.XXX | the same with /NO TRIM/ | CORNER-ROUND | corner-notrim | yes |
| CORNER-CONCAVE | LINE/MC010039.XXX | the same with /CONCAVE/ | CORNER-ROUND | corner-concave | yes |
| CORNER-PIGTAIL | LINE/MC010040.XXX | the same with /PIGTAIL/ | CORNER-ROUND | corner-pigtail | yes |
| CHAMFER | LINE/MC010041.XXX | the same two lines, chamfer 0.5 at 45 degrees | CORNER-ROUND | chamfer | yes |
| OFFSET-ONE | LINE/MC010042.XXX | line (-2,-1) to (2,-1) and an offset copy 0.4 above |  | offset-one | yes |
| OFFSET-THREE | LINE/MC010043.XXX | the same with three copies, 0.4 apart | OFFSET-ONE | offset-three | yes |
| POINT-GRID | LINE/MC010044.XXX | a point grid defined: origin 0,0, spacing 0.5 x 0.5, no limits | EMPTY | point-grid | yes |
| POINT-SPACE | LINE/MC010045.XXX | line (-2,0) to (2,0) and 6 points along it, 0.8 apart, both ends included |  | point-space | yes |
| FILE-TEXT | LINE/MC010046.XXX | LINE with FL /TEXT/ "HELLO THERE" | LINE | file-text | yes |
| PLOT-NONE | LINE/MC010047.XXX | line (-2,-1)-(2,1), circle (0,0) r 1, note PLOT at about (-1,1.3), size 0.2; no plot data |  | plot-none | yes |
| PLOT-DATA | LINE/MC010048.XXX | the same with plot data: scale 1, angle 0, about (-2.5,-1.5) to (2.5,1.8) | PLOT-NONE | plot-data +plot | yes |
| PLOT-SCALE-2 | LINE/MC010049.XXX | plot scale 2 | PLOT-DATA | plot-scale-2 +plot | yes |
| PLOT-ANGLE-90 | LINE/MC010050.XXX | plot angle 90 | PLOT-DATA | plot-angle-90 +plot | yes |
| PLOT-NOTESCALE-2 | LINE/MC010051.XXX | plot note scale 2 | PLOT-DATA | plot-notescale-2 +plot | yes |
| PLOT-SIZE | LINE/MC010052.XXX | plot height 4, width 6 | PLOT-DATA | plot-size +plot | yes |
| CIRCLE | CURV/MC010001.XXX | circle (0,0) radius 1 |  | circle | yes |
| CIRCLE-OFF | CURV/MC010002.XXX | circle (1.5,-0.5) radius 0.75 | CIRCLE | circle-off | yes |
| CIRCLE-TINY | CURV/MC010003.XXX | circle (0,0) radius 0.001 | CIRCLE | circle-tiny | yes |
| CIRCLE-DASH | CURV/MC010004.XXX | style DASH | CIRCLE | circle-dash | yes |
| CIRCLES-TWO | CURV/MC010005.XXX | circles (0,0) radius 1 and 0.5 | CIRCLE | circles-two | yes |
| CIRCLE-HIDDEN | CURV/MC010006.XXX | the circle put in NO SHOW | CIRCLE | circle-hidden | yes |
| CIRCLE-3POINTS | CURV/MC010011.XXX | circle through (1,0) (0,1) (-1,0) | CIRCLE | circle-3points | yes |
| ELLIPSE | CURV/MC010007.XXX | centre (0,0), diameters 3 and 1.5, angle 0 |  | ellipse | yes |
| ELLIPSE-TURNED | CURV/MC010008.XXX | the same at 20 degrees | ELLIPSE | ellipse-turned | yes |
| ELLIPSE-UPRIGHT | CURV/MC010009.XXX | the same at 90 degrees | ELLIPSE | ellipse-upright | yes |
| ARC-QUARTER | CURV/MC010010.XXX | arc mode: from (1,0) to (0,1), centre indicated at (0,0); 0 to 90 degrees | CIRCLE | arc-quarter | yes |
| ARC-3POINTS | CURV/MC010012.XXX | arc mode: from (1,0) to (0,1) on the circle through (-1,0); 0 to 90 degrees | ARC-REVERSED | arc-3points | yes |
| ARC-REVERSED | CURV/MC010013.XXX | arc mode: from (-1,0) to (0,1) on the circle through (1,0); 180 to 450 degrees, the long way round | ARC-3POINTS | arc-reversed | yes |
| ARC-ACROSS-0 | CURV/MC010014.XXX | arc mode: from (0,-1) to (1,0) on the circle through (0,1); -90 to 0 degrees, a negative start angle | ARC-3POINTS | arc-across-0 | yes |
| SPLINE | CURV/MC010015.XXX | through (-3,-1) (-2,1) (-1,-0.5) (0,1) |  | spline | yes |
| SPLINE-3POINTS | CURV/MC010016.XXX | through the first three of these | SPLINE | spline-3points | yes |
| SPLINE-SLOPE | CURV/MC010017.XXX | SPLINE with slope 90 degrees at the first point | SPLINE | spline-slope | yes |
| CONIC | CURV/MC010018.XXX | conic (-1,-1) to (1,-1) touching the lines to (0,1), ratio 0.5; the two lines are in the file |  | conic | yes |
| LINEAR-SPLINE | CURV/MC010019.XXX | /LIN SPL/ (-2,-1) (-1,1) (0,-1) (1,1) | SPLINE | linear-spline | yes |
| NOTE | CURV/MC010020.XXX | ABC 123, size 0.2, angle 0, indicated at about (-2,0): the base of the notes |  | note | yes |
| NOTE-SIZE | CURV/MC010021.XXX | size 0.4 | NOTE | note-size | yes |
| NOTE-15DEG | CURV/MC010022.XXX | angle 15 | NOTE | note-15deg | yes |
| NOTE-90DEG | CURV/MC010023.XXX | angle 90 | NOTE | note-90deg | yes |
| NOTE-CENTRED | CURV/MC010024.XXX | /CTR/ | NOTE | note-centred | yes |
| NOTE-RIGHT | CURV/MC010025.XXX | /RH/ | NOTE | note-right | yes |
| NOTE-FILLED | CURV/MC010026.XXX | /FILL/ | NOTE | note-filled | yes |
| NOTE-SLANT | CURV/MC010027.XXX | slant 20 degrees | NOTE | note-slant | yes |
| NOTE-WIDE | CURV/MC010028.XXX | character width 0.3 | NOTE | note-wide | yes |
| NOTE-SPACED | CURV/MC010029.XXX | character spacing 0.4 | NOTE | note-spaced | yes |
| NOTE-NOSCALE | CURV/MC010030.XXX | /NO-SCL/ | NOTE | note-noscale | yes |
| NOTE-SIGNS | CURV/MC010031.XXX | the text +-*/=()#%&;:'".,?!<>, at about (-3.5,0) | NOTE | note-signs | yes |
| NOTE-LOWERCASE | CURV/MC010032.XXX | the text abc xyz | NOTE | note-lowercase | yes |
| NOTE-LONG | CURV/MC010033.XXX | size 0.1 at about (-3.5,0): THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 | NOTE | note-long | yes |
| NOTES-TWO | CURV/MC010034.XXX | FIRST at about (-2,1), SECOND at about (-2,0) | NOTE | notes-two | yes |
| NOTE-RED | CURV/MC010035.XXX | colour 3 | NOTE | note-red | yes |
| NOTE-BOXED | CURV/MC010036.XXX | with a rectangle symbol round it | NOTE | note-boxed | yes |
| NOTE-EDITED | CURV/MC010037.XXX | /CHG/EDIT/: ABC typed over with XYZ | NOTE | note-edited | yes |
| SY-ARROW | DIMS/MC010001.XXX | arrow, head at (-1,0), tail (1,0) |  | sy-arrow | yes |
| SY-ARROW-REV | DIMS/MC010002.XXX | head at (1,0), tail (-1,0) | SY-ARROW | sy-arrow-rev | yes |
| SY-ARROW-SLOPE | DIMS/MC010003.XXX | head at (-1,-1), tail (1,1) | SY-ARROW | sy-arrow-slope | yes |
| SY-ARROW-TEXT | DIMS/MC010004.XXX | with the text NOTE A at about (1.5,0) | SY-ARROW | sy-arrow-text | yes |
| SY-ARROW-BENT | DIMS/MC010005.XXX | head (-1,0), tail (0,1), then a click at (1,1), which adds nothing | SY-ARROW | sy-arrow-bent | yes |
| SY-TRI | DIMS/MC010006.XXX | triangle symbol at (0,0), angle 0, width 0.5, to the right |  | sy-tri | yes |
| SY-TRI-90 | DIMS/MC010007.XXX | angle 90, upwards | SY-TRI | sy-tri-90 | yes |
| SY-TRI-FILL | DIMS/MC010008.XXX | /FILL/ | SY-TRI | sy-tri-fill | yes |
| SY-RECT | DIMS/MC010009.XXX | rectangle symbol (-1,-0.5) to (1,0.5) |  | sy-rect | yes |
| SY-RECT-FILL | DIMS/MC010010.XXX | /FILL/ | SY-RECT | sy-rect-fill | yes |
| SY-RIVET | DIMS/MC010011.XXX | rivet symbol at (0,0), angle 30 |  | sy-rivet | yes |
| SY-DOT | DIMS/MC010012.XXX | dot symbol at (0,0), radius 0.25 |  | sy-dot | yes |
| SY-DOT-FILL | DIMS/MC010013.XXX | /FILL/ | SY-DOT | sy-dot-fill | yes |
| SY-BALLOON | DIMS/MC010014.XXX | balloon (-1,0) radius 0.3, text A1 |  | sy-balloon | yes |
| SY-BALLOON-LINE | DIMS/MC010015.XXX | the same, with a leader from about (1,1), arrowhead there | SY-BALLOON | sy-balloon-line | yes |
| SY-DELTA | DIMS/MC010016.XXX | delta symbol at (0,0), text A |  | sy-delta | yes |
| SY-SECTION | DIMS/MC010017.XXX | section arrow at the upper end of the line (-1,-1)-(-1,1), to the right |  | sy-section | yes |
| SY-SPECIAL | DIMS/MC010018.XXX | symbol 4 of the program's table SYMTB000 at (0,0), scale 1, angle 0 |  | sy-special | yes |
| SY-SPECIAL-SCL3 | DIMS/MC010019.XXX | scale 3 | SY-SPECIAL | sy-special-scl3 | yes |
| SY-SPECIAL-ROT45 | DIMS/MC010020.XXX | angle 45 | SY-SPECIAL | sy-special-rot45 | yes |
| SY-SPECIAL-XFLIP | DIMS/MC010021.XXX | /XFLIP/ | SY-SPECIAL | sy-special-xflip | yes |
| SY-SPECIAL-HATCH | DIMS/MC010022.XXX | /HTCH+45/ | SY-SPECIAL | sy-special-hatch | yes |
| SY-SPECIAL-FILL | DIMS/MC010048.XXX | /FIL/ | SY-SPECIAL | sy-special-fill | yes |
| DIM-HZ | DIMS/MC010023.XXX | lines (-2,0)-(-2,1) and (2,0)-(2,1); horizontal dimension 4.000 at y -0.8: the base of the dimensions |  | dim-hz | yes |
| DIM-HZ-2PLACES | DIMS/MC010024.XXX | two decimal places | DIM-HZ | dim-hz-2places | yes |
| DIM-HZ-ONE-EXT | DIMS/MC010025.XXX | left extension line off | DIM-HZ | dim-hz-one-ext | yes |
| DIM-HZ-OUTSCALE | DIMS/MC010026.XXX | /OUT-SCL/ | DIM-HZ | dim-hz-outscale | yes |
| DIM-HZ-JUST | DIMS/MC010027.XXX | figure moved to about x 1 | DIM-HZ | dim-hz-just | yes |
| DIM-VERT | DIMS/MC010028.XXX | lines (0,-1)-(1,-1) and (0,1)-(1,1); vertical dimension 2.000 at about x -1 |  | dim-vert | yes |
| DIM-ALIGNED | DIMS/MC010029.XXX | line (-1,-1)-(1,1); aligned dimension 2.828 |  | dim-aligned | yes |
| DIM-ANGLE | DIMS/MC010030.XXX | lines (-1,-1)-(1,-1) and (-1,-1)-(1,1); angle 45°0'0" |  | dim-angle | yes |
| DIM-RADIUS | DIMS/MC010031.XXX | circle (0,0) radius 1; 1.000 R |  | dim-radius | yes |
| DIM-DIAMETER | DIMS/MC010032.XXX | the same circle; 2.000 DIA | DIM-RADIUS | dim-diameter | yes |
| DIM-CURVE | DIMS/MC010033.XXX | the same circle; length along the curve 6.283 | DIM-RADIUS | dim-curve | yes |
| DIM-CHAIN | DIMS/MC010034.XXX | upright lines at x -2, 0, 1 (y 0 to 1); chain dimensions |  | dim-chain | yes |
| DIM-BASE | DIMS/MC010035.XXX | the same lines; base line dimensions, spacing 0.4 | DIM-CHAIN | dim-base | yes |
| DIM-TOLERANCED | DIMS/MC010036.XXX | TOLERANCED, upper 0.05, lower 0.02 | DIM-HZ | dim-toleranced | yes |
| DIM-LIMITS | DIMS/MC010037.XXX | LIMITED, upper 0.05, lower 0.02 | DIM-TOLERANCED | dim-limits | yes |
| DIM-LABEL | DIMS/MC010038.XXX | trailing label REF | DIM-HZ | dim-label | yes |
| DIM-SECOND-MM | DIMS/MC010039.XXX | secondary unit MM | DIM-HZ | dim-second-mm | yes |
| DIM-ISO | DIMS/MC010040.XXX | ISO standard, arrowhead as set at first | DIM-HZ | dim-iso | yes |
| DIM-ISO-NOARROW | DIMS/MC010041.XXX | arrowhead NONE | DIM-ISO | dim-iso-noarrow | yes |
| DIM-ISO-DOT | DIMS/MC010042.XXX | arrowhead DOT | DIM-ISO | dim-iso-dot | yes |
| DIM-ISO-DOTPLUS | DIMS/MC010043.XXX | arrowhead DOT+ | DIM-ISO | dim-iso-dotplus | yes |
| DIM-ISO-SLASH | DIMS/MC010044.XXX | arrowhead SLASH+ | DIM-ISO | dim-iso-slash | yes |
| DIM-ISO-45ARROW | DIMS/MC010045.XXX | arrowhead 45ARW | DIM-ISO | dim-iso-45arrow | yes |
| DIM-ISO-60ARROW | DIMS/MC010046.XXX | arrowhead 60ARW | DIM-ISO | dim-iso-60arrow | yes |
| DIM-HIDDEN | DIMS/MC010047.XXX | dimensions in no show | DIM-HZ | dim-hidden | yes |
| DETAIL-UNUSED | PART/MC010001.XXX | detail 1, a triangle (0,0) (1,0) (0,0.5), not placed |  | detail-unused | yes |
| DITTO | PART/MC010002.XXX | placed at (1,0.5) | DETAIL-UNUSED | ditto | yes |
| DITTO-TWICE | PART/MC010003.XXX | placed at (1,0.5) and (-2,-1) | DITTO | ditto-twice | yes |
| DITTO-HATCH-135 | PART/MC010004.XXX | hatched at 135 | DITTO | ditto-hatch-135 | yes |
| DITTO-HATCH-45 | PART/MC010005.XXX | hatched at 45 | DITTO-HATCH-135 | ditto-hatch-45 | yes |
| DITTO-FILL | PART/MC010006.XXX | filled | DITTO | ditto-fill | yes |
| DITTO-TURNED | PART/MC010007.XXX | the placed detail turned 30 degrees about the origin with GP | DITTO | ditto-turned | yes |
| DITTO-SCALED | PART/MC010008.XXX | scaled 2 about the origin with GP | DITTO | ditto-scaled | yes |
| DITTO-NESTED | PART/MC010009.XXX | detail 2 holds detail 1 twice, at (0,0) and (0,1); detail 2 placed at (1,0) | DITTO | ditto-nested | yes |
| DETAILS-TWO | PART/MC010010.XXX | the triangle at (1,0.5); detail 2, a circle radius 0.5, at (-2,0) | DITTO | details-two | yes |
| GROUP-BASE | PART/MC010011.XXX | lines (0,0)-(1,0) and (1,0)-(1,0.5) |  | group-base | yes |
| GROUP-MOVED | PART/MC010012.XXX | moved by (-2,-1) | GROUP-BASE | group-moved | yes |
| GROUP-COPIED | PART/MC010013.XXX | copied by (-2,-1) | GROUP-MOVED | group-copied | yes |
| GROUP-TURNED | PART/MC010014.XXX | turned 30 degrees about the origin | GROUP-BASE | group-turned | yes |
| GROUP-SCALED | PART/MC010015.XXX | scaled 2 about the origin | GROUP-BASE | group-scaled | yes |
| GROUP-MIRRORED | PART/MC010016.XXX | reflected in the upright line | GROUP-BASE | group-mirrored | yes |
| GROUP-ATTRIBUTE | PART/MC010017.XXX | line (0,0)-(1,0) with attribute 1 STEEL |  | group-attribute | yes |
| GROUP-SET | PART/MC010018.XXX | both lines in a set PARTS (application USER) | GROUP-BASE | group-set | yes |
| VIEW-AUX | PART/MC010019.XXX | lines (-3,0)-(-2,0)-(-2,1); second view SI from the upright line, circle (0.5,0.5) radius 0.25 in it |  | view-aux | yes |
| VIEW-AUX-SCALE2 | PART/MC010020.XXX | the view at scale 2 | VIEW-AUX | view-aux-scale2 | yes |
| VIEW-ISO | PART/MC010021.XXX | an isometric view IS at about (1,0), scale 1.2247, circle (0.5,0.5) radius 0.25 in it |  | view-iso | yes |
| ORIGIN-MOVED | PART/MC010022.XXX | second origin at (1,1), angle 0; circle (1,0) radius 0.25 from it |  | origin-moved | yes |
| ORIGIN-TURNED | PART/MC010023.XXX | angle 30 | ORIGIN-MOVED | origin-turned | yes |
| ORIGIN-SCALE2 | PART/MC010024.XXX | scale 2 | ORIGIN-MOVED | origin-scale2 | yes |
| UNIT-INCH | PART/MC010029.XXX | circle (0,0) radius 1 |  | unit-inch | yes |
| UNIT-FEET | PART/MC010025.XXX | unit FEET, circle radius 0.1 | UNIT-INCH | unit-feet | yes |
| UNIT-MM | PART/MC010026.XXX | unit MM, circle radius 25.4 | UNIT-INCH | unit-mm | yes |
| UNIT-CM | PART/MC010027.XXX | unit CM, circle radius 2.54 | UNIT-INCH | unit-cm | yes |
| UNIT-METER | PART/MC010028.XXX | unit METER, circle radius 0.0254 | UNIT-INCH | unit-meter | yes |
| FIRST-ANGLE | PART/MC010030.XXX | first-angle view convention | UNIT-INCH | first-angle | yes |
| MANY-LINES | PART/MC010031.XXX | line (-2,-2)-(2,-2) with 99 copies 0.04 apart, line (-3,-2)-(-3,2) with offset copies 0.01 apart |  | many-lines | yes |
| MIXED | PART/MC010032.XXX | a bit of everything: two lines (one dashed), circle, point, note, dimension, arrow, placed detail, spline |  | mixed | yes |

## Good to know
- LINE-MEDIUM is the same as LINE and LINE-ERASED-PACK the same as LINE-ERASED, apart from the header: medium is what a new line gets, and `/PACK/` changed nothing here.
- FIRST-ANGLE is the same as UNIT-INCH: the setting is not kept in the drawing.
- NOTE-CENTRED, NOTE-RIGHT and NOTE-FILLED differ from NOTE by one number in the file, and look the same on the screen.
- A `!` in a note is drawn as a degree sign (NOTE-SIGNS, DIM-ANGLE), and is `%%D` in the DXF.
- In DIM-LIMITS both limits lie above the size, 4.050 and 4.020: the lower number was typed without a minus.
- LINE-NC has 7 in the file as its style, and is drawn as a solid line.
- The DXF is not the whole drawing. It leaves out points, hidden things, attributes, sets, the point grid and the letter in SY-DELTA. It puts the text of the two balloons 0.08 inch too far right; the screen agrees with the drawing file. It writes some symbols twice, arrowheads as lines, a break line as a polyline, and an ellipse as a block.

## Not here, and why
- Electrical schematics and parts lists: a separate part of the program, not tried.
- Section properties, distances and other analysis: they give numbers on the screen, not things in a drawing.
- Three-view work beyond one added view and one isometric view, and symbol libraries of our own: not tried.
- The closed spline: the program did not accept it the way we tried.
- Colour 63: refused at the prompt. Colours 1, 2, 3, 7 and 11 are here.
- Drawings read in from DXF: `DXFIN` in the folder above is one.
