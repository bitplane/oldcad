# Finer test drawings: FLASH! CAD 1.8 (menu says Rel. 1.89)

FLASH! CAD is by DIGITARCH (A. Durbe', D. Tommei, F. Farhat). DOS, run in DOSBox-X. Made by us in the program, each from empty tables, by script,
with positions typed at F10. Units INCHA (a number is inches) unless said; level 11; colour 1 (green); operator name the default `ARCHI`;
description `test` (DESCLONG apart). Coordinates in the files are 1/16 inch.

For each NAME there are:

- `NAME.DGB`: the program's own file (SAVE FILES > SAVE).
- `NAME.DXF`: SAVE FILES > DXF of the same drawing.
- `NAME.PLT`: PLOTTER > HPGL > FILE of the same drawing. ALLBITS0 also has `ALLHPGL2.PLT` (HPGL2), `ALLDMPLX.PLT` (DM/PL) and `ALLCALCX.PLT` (CalComp).
- `pictures/NAME.png`: the DGB loaded with LOAD FILES > NEW after a restart and shown with F1. The grey rectangle and the banner are the overview's, not part of the drawing.
- `pictures/NAME-saved.png` (six files): the work screen just before saving. F1 centres the drawing, so where things are on the board only shows here (and in the file).

**All DGB files opened again.** The DXF and PLT files were not loaded back into the program. The reader (`../../notes/tools/readdgb.py`) reads all of them,
and every line agrees with the DXF, except that arrow heads, slashes and dots of dimensions are characters in the DGB and blocks of lines in the DXF.

## Lines and colours (one green line on level 11 is the base)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| LINEBASE | one line, 10 to the right | base | pictures/LINEBASE.png | yes |
| LINELONG | 20 to the right | LINEBASE: length | pictures/LINELONG.png | yes |
| LINEVERT | 10 up | LINEBASE: direction | pictures/LINEVERT.png | yes |
| LINENEGA | to (-10,-5) | LINEBASE: negative numbers | pictures/LINENEGA.png | yes |
| LINEFRAC | to (10.5,2.25) | LINEBASE: fractions | pictures/LINEFRAC.png | yes |
| LINESTEP | to (0.0625,0), one unit long | LINEBASE: smallest | pictures/LINESTEP.png | yes |
| LINEBIG0 | to (1000,500) | LINEBASE: very large | pictures/LINEBIG0.png | yes |
| LINEREDD | LINEBASE in colour 2 red | LINEBASE: colour | pictures/LINEREDD.png | yes |
| LINEYELL | colour 3 gold | LINEBASE: colour | pictures/LINEYELL.png | yes |
| LINEBLUE | colour 4 blue | LINEBASE: colour | pictures/LINEBLUE.png | yes |
| LINECYAN | colour 5 darkcyan | LINEBASE: colour | pictures/LINECYAN.png | yes |
| LINEMAGE | colour 6 magenta | LINEBASE: colour | pictures/LINEMAGE.png | yes |
| LINELV00 | on level 200 | LINEBASE: level | pictures/LINELV00.png | yes |
| LINEDASH | DASHEDLINE DASHD, 10 long: three pieces | LINEBASE: dashed | pictures/LINEDASH.png | yes |
| LINEDTDS | DASHEDLINE DTDSH, 10 long: dash, dot, dash | LINEDASH: dot-dash | pictures/LINEDTDS.png | yes |
| DASHPARM | DASH PARAM answered 4, 2, 1, then a dashed line 20 long: pieces of 4 with gaps of 2 | LINEDASH: dash sizes (and length) | pictures/DASHPARM.png | yes |
| TWOLINES | a line 10 right, then the next line started at the same point 5 up: stored as three vectors (out, back, up), one group | LINEBASE: more lines | pictures/TWOLINES.png | yes |
| TWOGROUP | green line 10 right as one group; red line 5 up from its start as a second group | TWOLINES: two groups | pictures/TWOGROUP.png | yes |
| THREECOL | green 10 right, red 5 up, blue to (-10,-5), all from one point; the way back along each is stored in the next colour | TWOLINES: colours in one group | pictures/THREECOL.png | yes |
| SIXCOLRS | six lines from one point to (10,0), (10,1) ... (10,5), colours 1 to 6 in turn, with the ways back | all six colour slots | pictures/SIXCOLRS.png | yes |
| DESCLONG | LINEBASE saved with the description `A description of 30 characters` | LINEBASE: description | pictures/DESCLONG.png | yes |
| UNITMILL | units MILLI, line typed 100 (63 units of 1/16 inch stored; the DXF is in mm) | LINEBASE: units | pictures/UNITMILL.png | yes |
| UNITDECI | units INCHD (decimal inches), line 10 | LINEBASE: units | pictures/UNITDECI.png | yes |
| UNITFEET | units FEETD (decimal feet), line typed 10 (1920 units; the DXF is in feet) | LINEBASE: units | pictures/UNITFEET.png | yes |

## Shapes (numbers are what was typed at F10, each from the point before)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| RECT8X40 | rectangle from centre and corner (4,2): 8 x 4 | base for RECT pairs | pictures/RECT8X40.png | yes |
| RECTDASH | 8 x 4 with DASHD | RECT8X40: dashed | pictures/RECTDASH.png | yes |
| RECTDTDS | 8 x 4 with DTDSH | RECT8X40: dot-dash | pictures/RECTDTDS.png | yes |
| RECTCONC | CONCN: corner (4,2) then (2,1) more: 8 x 4 inside 12 x 6 | RECT8X40: concentric | pictures/RECTCONC.png | yes |
| PLATEHOL | rectangle 8 x 6 with a circle of radius 2 at its centre | a shape with a hole | pictures/PLATEHOL.png | yes |
| CIRCLE05 | circle, radius 5 (25 pieces) | base for circles | pictures/CIRCLE05.png | yes |
| CIRCLE10 | radius 10 (33 pieces) | CIRCLE05: radius | pictures/CIRCLE10.png | yes |
| CIRCDASH | radius 5, DASHD | CIRCLE05: dashed | pictures/CIRCDASH.png | yes |
| CIRCTHRE | 3P circle through (0,0), (8,0), (4,4): radius 4 | CIRCLE05: by three points | pictures/CIRCTHRE.png | yes |
| ARC00090 | ARCS: centre, start (5,0), end (-5,5) from the start: quarter circle from 0 to 90 degrees | base for arcs | pictures/ARC00090.png | yes |
| ARC00270 | centre, start (0,5), end (5,0): 270 degrees, from 90 round to 0 | ARC00090: sweep | pictures/ARC00270.png | yes |
| ARCZERO0 | centre, start (0,-5), end (0,5): half circle through 0 degrees | ARC00090: across 0 | pictures/ARCZERO0.png | yes |
| ELLIPSE1 | ellipse: centre, then (4,2); the program tilts it | base | pictures/ELLIPSE1.png | yes |
| ELLIPSE2 | centre, then (4,-2) | ELLIPSE1: tilt the other way | pictures/ELLIPSE2.png | yes |
| POLYGON6 | hexagon: centre, corner (4,0) | base | pictures/POLYGON6.png | yes |
| POLYGON3 | NSIDES 3, corner (4,0) | POLYGON6: sides | pictures/POLYGON3.png | yes |
| CURVEOPN | open curve through (0,0), (3,3), (6,0), (9,3) | base for curves | pictures/CURVEOPN.png | yes |
| CURVEOP8 | open curve through (0,0), (4,0), (6,2), (6,4), (4,6), (0,6), (-2,4), (-2,2) | CURVECLS: open | pictures/CURVEOP8.png | yes |
| CURVECLS | CLOSD curve through the same eight points | CURVEOP8: closed | pictures/CURVECLS.png | yes |
| GRID8X40 | GRID: cell 2 x 1, grid 8 x 4 | base | pictures/GRID8X40.png | yes |
| GRIDMANY | cell 1 x 1, grid 19 x 9 | GRID8X40: many lines | pictures/GRIDMANY.png | yes |
| WALL0001 | a line 10 long with OFFSETS WALLS, thickness 1 | LINEBASE: wall | pictures/WALL0001.png | yes |
| FILLET01 | 8 x 4 rectangle, FILLETCRNR radius 1 on the top right corner | RECT8X40: fillet | pictures/FILLET01.png | yes |
| BEVEL001 | 8 x 4 rectangle, BEVELS on the top right corner (the program's own size, 0.625 off each side) | RECT8X40: bevel | pictures/BEVEL001.png | yes |

## Hatching (HATCH CC on an 8 x 6 rectangle)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| HATCHDEF | as the program comes: 45 degrees, lines 2 apart | base | pictures/HATCHDEF.png | yes |
| HATCHANG | ANGLE 30 | HATCHDEF: angle | pictures/HATCHANG.png | yes |
| HATCHSPC | SPACE 0.5 | HATCHDEF: spacing | pictures/HATCHSPC.png | yes |
| HATCHDBL | DOUBL | HATCHDEF: double | pictures/HATCHDBL.png | yes |
| HATCHCRS | CROSS | HATCHDEF: crossed | pictures/HATCHCRS.png | yes |
| HATCHHOL | with a circle of radius 2 inside: the hatch leaves the hole | HATCHDEF: hole | pictures/HATCHHOL.png | yes |

## Text (`ABC123`, 2 wide x 3 high, font FONT27, unless said)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| TEXTBASE | left justified | base | pictures/TEXTBASE.png, TEXTBASE-saved.png | yes |
| TEXTCENT | CENTR | TEXTBASE: justification (see the -saved picture) | pictures/TEXTCENT.png, TEXTCENT-saved.png | yes |
| TEXTRGHT | RIGHT | TEXTBASE: justification (see the -saved picture) | pictures/TEXTRGHT.png, TEXTRGHT-saved.png | yes |
| TEXTSIZ4 | the program's starting size, 4 x 6 | TEXTBASE: size | pictures/TEXTSIZ4.png | yes |
| TEXTSIZ3 | 8 x 12 | TEXTBASE: size | pictures/TEXTSIZ3.png | yes |
| TEXTREDD | red | TEXTBASE: colour | pictures/TEXTREDD.png | yes |
| TEXTROTA | ROTAT, Space, 45 typed: climbs to the right (stored +45, anticlockwise) | TEXTBASE: angle | pictures/TEXTROTA.png | yes |
| TEXTFNT1 | LOAD FONTS `FONT1` | TEXTBASE: font | pictures/TEXTFNT1.png | yes |
| TEXTFNT2 | `FONT2` | TEXTBASE: font | pictures/TEXTFNT2.png | yes |
| TEXTFNT3 | `FONT3` | TEXTBASE: font | pictures/TEXTFNT3.png | yes |
| TEXTPROP | `MiWl 1.`, proportional (the default) | base for MONO | pictures/TEXTPROP.png | yes |
| TEXTMONO | `MiWl 1.` with MONO | TEXTPROP: equal spacing | pictures/TEXTMONO.png | yes |
| TEXTPUNC | `abcxyz !?&%()+-*/=@#` | small letters and punctuation | pictures/TEXTPUNC.png | yes |
| TEXTLONG | `THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 THE QUICK BROWN FOX` | long string | pictures/TEXTLONG.png | yes |
| TEXTSYMB | `45`, Ctrl+Backspace (degree), ` 1`, Ctrl+Y (plus-minus), `2 `, Ctrl+Z (vertical bar sign) | the program's special characters | pictures/TEXTSYMB.png | yes |
| TEXTMULT | MULTI: FIRST, SECOND, THIRD; lines 4 apart, three groups | several lines | pictures/TEXTMULT.png | yes |
| TEXTTWO0 | `ONE`, then `TWO` 8 above it | two texts | pictures/TEXTTWO0.png | yes |

## Dimensions (10 long, line 4 below the points, text 2 x 3, unless said)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| DIMOFSET | OFSET dimension | base | pictures/DIMOFSET.png | yes |
| DIMINLIN | INLIN: dimension on the measured line itself | DIMOFSET: kind | pictures/DIMINLIN.png | yes |
| DIMARROW | ARROW ends | DIMOFSET: ends | pictures/DIMARROW.png | yes |
| DIMDOTSS | DOT ends | DIMOFSET: ends | pictures/DIMDOTSS.png | yes |
| DIMVERTI | points (0,0), (0,8), line 4 to the right; reads 8 | DIMOFSET: upright | pictures/DIMVERTI.png | yes |
| DIMPERPN | PERPN pressed | DIMOFSET: text direction | pictures/DIMPERPN.png | yes |
| DIMDIAMS | DIAM: diameter sign before the number | DIMOFSET: diameter | pictures/DIMDIAMS.png | yes |
| DIMDUALS | DUAL, answered 1: the text is `10'' (????????)`, the program wrote question marks for the metric value | DIMOFSET: dual units | pictures/DIMDUALS.png | yes |
| DIMANGLE | ANGLE: points (8,0), (0,8) from the centre; reads 270.00 (measured the long way) | angular dimension | pictures/DIMANGLE.png | yes |

## Done to a group (the base is a right triangle 8 x 4, one group)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| TRIBASE0 | the triangle | base | pictures/TRIBASE0.png, TRIBASE0-saved.png | yes |
| TRICOPY1 | copied 8 up (COPY RANDOM) | TRIBASE0: copy | pictures/TRICOPY1.png | yes |
| TRINAMES | the same, DXF saved with "Keep the group (block) names?" answered Y; the DXF is byte for byte that of TRICOPY1 | TRICOPY1: DXF option | pictures/TRINAMES.png | yes |
| TRIROT90 | copy with +90, placed 12 to the left | TRIBASE0: turned copy | pictures/TRIROT90.png | yes |
| TRIR1800 | copy with 180 | TRIROT90: angle | pictures/TRIR1800.png | yes |
| TRIRM900 | copy with -90 | TRIROT90: angle | pictures/TRIRM900.png | yes |
| TRIROTAT | copy with ROTAT 30 (stored as -30 degrees: clockwise) | TRIROT90: free angle | pictures/TRIROTAT.png | yes |
| TRIMIRRX | copy with MIR X (stored: mirrored, 180 degrees) | TRIBASE0: mirrored | pictures/TRIMIRRX.png | yes |
| TRIMIRRY | copy with MIR Y (stored: mirrored, 0 degrees) | TRIMIRRX: other axis | pictures/TRIMIRRY.png | yes |
| TRILINEA | LINEAR copy: SPACE 6 up, QTY 4 | four copies in a row | pictures/TRILINEA.png | yes |
| TRIRADIA | RADIAL copy about a point 4 to the left, QTY 4 | four copies round | pictures/TRIRADIA.png | yes |
| TRIMOVE1 | moved by (10,5) (see the -saved pictures) | TRIBASE0: moved | pictures/TRIMOVE1.png, TRIMOVE1-saved.png | yes |
| TRIERASE | copied 8 up, then the first one erased: the file is as long as TRIBASE0, nothing of the erased group stays (see -saved) | TRIBASE0: erase | pictures/TRIERASE.png, TRIERASE-saved.png | yes |
| TRILEVL2 | drawn with the current level set to 2 | TRIBASE0: level | pictures/TRILEVL2.png | yes |
| TRICHLEV | drawn on 11, then CHANGE level to 3 | TRILEVL2: level changed afterwards | pictures/TRICHLEV.png | yes |

## 3D (3D BLOCKS on the triangle 8 x 4; the pictures are plan views, so heights do not show)

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| BLOCK3D0 | height 6, as the program comes | base | pictures/BLOCK3D0.png | yes |
| BLOCK3H2 | height 12 | BLOCK3D0: height | pictures/BLOCK3H2.png | yes |
| BLOCK3Z4 | start 4 above zero | BLOCK3D0: base height | pictures/BLOCK3Z4.png | yes |
| BLOCK3XY | XY: bottom face | BLOCK3D0: flag | pictures/BLOCK3XY.png | yes |
| BLOCKXYZ | XY@Z: top face | BLOCK3D0: flag | pictures/BLOCKXYZ.png | yes |
| BLOCKTRN | TRANS | BLOCK3D0: flag | pictures/BLOCKTRN.png | yes |
| VIEWPNT1 | the block and a view point: height 8, vertical rotation 45 | base | pictures/VIEWPNT1.png | yes |
| VIEWPNT2 | height 20, vertical rotation 30 | VIEWPNT1: view point | pictures/VIEWPNT2.png | yes |

## Everything at once

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| ALLBITS0 | rectangle 12 x 8, circle radius 2, red and blue lines, text `ALLBITS`, an offset dimension of 12, darkcyan line and gold curve on level 3; 12 stored groups (the dimension parts are on level 10) | all of it; also plotted in the other three plotter languages | pictures/ALLBITS0.png | yes |

## Pictures that look the same

- LINEBASE, DESCLONG, LINELV00, UNITDECI: the difference (description, level, unit setting) is not visible.
- TRIBASE0, TRIMOVE1, TRIERASE, TRILEVL2, TRICHLEV and the six BLOCK files: one triangle seen from above; F1 centres it.
- TEXTBASE, TEXTCENT, TEXTRGHT: the same, see the -saved pictures. TRICOPY1 and TRINAMES: the same drawing. VIEWPNT1 and VIEWPNT2: eye height and rotation do not show in plan.

## Not here

- An empty drawing: with nothing on the screen no file is written.
- A perspective or hidden-line picture of the 3D drawings: F2 only redrew the screen in this run. SLOPE, PROFI, ELEVA, 3D EDITING and animation.
- Scaled or unevenly scaled copies (the SCALE button asked nothing), nested and named symbols (groups have no names or nesting as far as we found).
- ROTAT, TILTED and CE/1P variants of rectangle, ellipse, polygon and arc; HATCHMULTI; STRETCH, MOVE POINT, CHANGCOLOR, TANG, FILLETCIRC.
- Line width: the program has none on screen. Accented letters. LASERPRINT output. DGL and DGI files.
